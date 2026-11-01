"""Explicit digest confirmation for immutable first and successor M1 releases."""
import json
import os
import re
from uuid import uuid4
from .core import Store, SafetyError, digest, encode


def require(condition, message):
    if not condition:
        raise SafetyError(message)


class EvidenceStore(Store):
    """Read bound errata evidence from the release, never live staging/candidates."""
    def __init__(self, store, evidence):
        super().__init__(store.root)
        self.evidence=evidence

    def read(self, name):
        path=self.path(name);rel=str(path.relative_to(self.root))
        if rel.startswith(('data/candidates/','data/staging/')):
            require(rel in self.evidence, 'Missing frozen errata evidence')
            return self.evidence[rel].encode()
        return super().read(name)


def validate(store, payload, seen=None):
    proposal_bytes=payload['proposal_bytes'].encode();approval=payload['approval']
    operation='successor_formal_release' if payload['contract']=='m1-successor-release-v1' else 'first_formal_release'
    sha=digest(proposal_bytes)
    require(approval.get('kind')=='user_digest_confirmation' and approval.get('operation')==operation
            and approval.get('proposal_sha256')==sha and approval.get('user_message','').strip()==sha, 'Missing exact release confirmation')
    return validate_contents(store,payload,seen)


def validate_contents(store, payload, seen=None):
    """Read-only preflight, not an approval or a publication entry point."""
    contract=payload['contract']
    successor=contract=='m1-successor-release-v1'
    require(contract in ('m1-first-release-v1','m1-successor-release-v1'), 'Unknown release contract')
    proposal_bytes=payload['proposal_bytes'].encode()
    proposal=json.loads(proposal_bytes)
    require(proposal['subject']=='M1' and proposal['kind']=='proposed_release_scope_not_a_release', 'Not M1 release scope')
    for entry in proposal['configuration']:
        require(digest(store.read(entry['path']))==entry['sha256'], 'Frozen configuration changed')
    registered=store.registry()
    for entry in proposal['sources']:
        require(entry in registered and digest(store.read(entry['raw_path']))==entry['sha256'], 'Frozen source changed')
    for path, sha in proposal['assets'].items():
        require(digest(store.read(path))==sha, 'Frozen asset changed')
    require(len(payload['candidate_bytes'])==len(proposal['candidate_packages']), 'Package count mismatch')
    packages=[]
    for raw, entry in zip(payload['candidate_bytes'],proposal['candidate_packages']):
        package=json.loads(raw)
        require(digest(raw.encode())==entry['sha256'] and package['batch_sha256']==entry['batch_sha256']
                and digest(package['scope_bytes'].encode())==entry['scope_sha256']
                and digest(encode(package['review']))==entry['review_sha256'], 'Frozen candidate changed')
        packages.append(package)
    view=store
    if successor:
        require(proposal.get('release_contract')==contract, 'Successor contract mismatch')
        evidence=payload['evidence_bytes']
        required={p['scope']['supplement_of']['all_records_path']:p['scope']['supplement_of']['all_records_sha256']
                  for p in packages if 'supplement_of' in p['scope']}
        require(proposal['evidence']==required and set(evidence)==set(required), 'Errata evidence manifest mismatch')
        for path, sha in required.items():
            require(path.startswith('data/staging/') and digest(evidence[path].encode())==sha, 'Frozen errata evidence changed')
        bound=dict(evidence)
        for raw,entry in zip(payload['candidate_bytes'],proposal['candidate_packages']):
            require(entry['path'].startswith('data/candidates/') and entry['path'] not in bound, 'Invalid candidate evidence path')
            bound[entry['path']]=raw
        view=EvidenceStore(store,bound)
    snapshot_bytes=payload['snapshot_bytes'].encode()
    require(digest(snapshot_bytes)==proposal['candidate_snapshot']['sha256'], 'Snapshot identity mismatch')
    snapshot=json.loads(snapshot_bytes)
    require(view._candidate_query(packages)==snapshot, 'Snapshot differs from verified packages')
    ids=[q['question_id'] for q in snapshot['records']]
    require(ids==proposal['question_ids'] and len(ids)==proposal['complete_questions']
            and snapshot['subquestions']==proposal['subquestion_labels'], 'Frozen question range mismatch')
    held=[qid for p in packages for qid in p['scope'].get('held_question_ids',[])]
    if successor:
        held=set(held)-set(ids)
    require(set(held)==set(proposal['held_question_ids']) and not set(ids).intersection(held), 'Held partition mismatch')
    if successor:
        previous,_=read_version(store,proposal['previous_release_digest'],seen)
        byid={q['question_id']:q for q in snapshot['records']}
        for q in previous['records']:
            qid=q['question_id']
            require(byid.get(qid)==q and snapshot['provenance'].get(qid)==previous['provenance'][qid], 'Successor changed or removed a formal question')
        for part,value in previous['source_parts'].items():
            require(snapshot['source_parts'].get(part)==value, 'Successor changed a formal source part')
        oldids={q['question_id'] for q in previous['records']}
        added=[qid for qid in ids if qid not in oldids]
        require(added and added==proposal['added_question_ids'], 'Added question range mismatch')
    return snapshot


def read_version(store, sha, seen=None):
    require(isinstance(sha,str) and re.fullmatch('[a-f0-9]{64}',sha), 'Invalid release digest')
    seen=set() if seen is None else set(seen)
    require(sha not in seen, 'Cyclic release history');seen.add(sha)
    raw=store.read('releases/'+sha+'.json')
    require(digest(raw)==sha, 'Formal release digest mismatch')
    payload=json.loads(raw)
    return validate(store,payload,seen),payload


def immutable_write(store, name, data):
    require(name=='current.json' or re.fullmatch(r'[a-f0-9]{64}\.json',name), 'Invalid release path')
    path=store.path('releases/'+name)
    path.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    if path.exists():
        require(store.read(path)==data, 'Formal release cannot be overwritten')
        return
    temporary=store.path(path.parent/('.tmp-'+uuid4().hex))
    try:
        fd=os.open(temporary,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
        with os.fdopen(fd,'wb') as stream:
            stream.write(data); stream.flush(); os.fsync(stream.fileno())
        store.path(path)
        require(not path.exists(), 'Release destination appeared during write')
        os.replace(temporary,path)
    finally:
        if temporary.exists(): temporary.unlink()


def switch_current(store, data, expected):
    """Compare-and-swap only the pointer; called under the M1 lock."""
    path=store.path('releases/current.json')
    require(store.read(path)==expected, 'Formal pointer changed before switch')
    temporary=store.path(path.parent/('.tmp-'+uuid4().hex))
    try:
        fd=os.open(temporary,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
        with os.fdopen(fd,'wb') as stream:
            stream.write(data);stream.flush();os.fsync(stream.fileno())
        store.path(path)
        require(store.read(path)==expected, 'Formal pointer changed during switch')
        os.replace(temporary,path)
    finally:
        if temporary.exists():temporary.unlink()


def promote(store, proposal_path, approval_path):
    with store.lock():
        raw=store.read(proposal_path);proposal=json.loads(raw)
        contract=proposal.get('release_contract','m1-first-release-v1')
        payload={'contract':contract,'proposal_bytes':raw.decode(),
                 'approval':store.json(approval_path),
                 'candidate_bytes':[store.read(e['path']).decode() for e in proposal['candidate_packages']],
                 'snapshot_bytes':store.read(proposal['candidate_snapshot']['path']).decode()}
        if contract=='m1-successor-release-v1':
            payload['evidence_bytes']={p:store.read(p).decode() for p in proposal['evidence']}
        snapshot=validate(store,payload)
        data=encode(payload);sha=digest(data)
        pointer=encode({'subject':'M1','contract':contract,'release_digest':sha})
        current=store.path('releases/current.json');existing=store.read(current) if current.exists() else None
        if existing==pointer:
            read(store)
            return {'release_digest':sha,'complete_questions':len(snapshot['records'])}
        if contract=='m1-successor-release-v1':
            require(existing is not None, 'Successor requires an existing formal release')
            active=read(store)
            require(active['release_digest']==proposal['previous_release_digest'], 'Stale predecessor; current release differs')
        else:
            require(existing is None, 'Existing formal release cannot be replaced by first release')
        immutable_write(store,sha+'.json',data)
        frozen,_=read_version(store,sha)
        require(frozen==snapshot, 'Stored release read-back mismatch')
        if existing is None:immutable_write(store,'current.json',pointer)
        else:switch_current(store,pointer,existing)
        require(read(store)['records']==snapshot['records'], 'Published read-back mismatch')
        return {'release_digest':sha,'complete_questions':len(snapshot['records'])}


def read(store, search=None):
    pointer=store.json('releases/current.json')
    sha=pointer.get('release_digest','')
    require(pointer.get('subject')=='M1' and pointer.get('contract') in ('m1-first-release-v1','m1-successor-release-v1')
            and re.fullmatch('[a-f0-9]{64}',sha), 'Invalid formal pointer')
    result,payload=read_version(store,sha)
    require(payload['contract']==pointer['contract'], 'Pointer contract mismatch')
    result.update(dataset='formal',status='published',release_digest=sha,
                  proposal_digest=digest(payload['proposal_bytes'].encode()))
    if search is not None:
        result['records']=[q for q in result['records'] if search in q['question_id'] or search in q['question_text_raw']]
        ids={q['question_id'] for q in result['records']}
        result['provenance']={k:v for k,v in result['provenance'].items() if k in ids}
        parts={q['source_part_id'] for q in result['records']}
        result['source_parts']={k:v for k,v in result['source_parts'].items() if k in parts}
        result['complete_questions']=len(ids)
        result['subquestions']=sum(len(q['subquestion_labels']) for q in result['records'])
    return result
