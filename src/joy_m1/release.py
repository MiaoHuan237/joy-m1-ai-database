"""First-release contract: explicit digest confirmation, immutable local snapshot."""
import json
import os
import re
from uuid import uuid4
from .core import SafetyError, digest, encode


def require(condition, message):
    if not condition:
        raise SafetyError(message)


def validate(store, payload):
    require(payload['contract'] == 'm1-first-release-v1', 'Unknown release contract')
    proposal_bytes=payload['proposal_bytes'].encode()
    proposal=json.loads(proposal_bytes); approval=payload['approval']
    sha=digest(proposal_bytes)
    require(proposal['subject']=='M1' and proposal['kind']=='proposed_release_scope_not_a_release', 'Not M1 release scope')
    require(approval.get('kind')=='user_digest_confirmation' and approval.get('operation')=='first_formal_release'
            and approval.get('proposal_sha256')==sha and approval.get('user_message','').strip()==sha, 'Missing exact release confirmation')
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
    snapshot_bytes=payload['snapshot_bytes'].encode()
    require(digest(snapshot_bytes)==proposal['candidate_snapshot']['sha256'], 'Snapshot identity mismatch')
    snapshot=json.loads(snapshot_bytes)
    require(store._candidate_query(packages)==snapshot, 'Snapshot differs from verified packages')
    ids=[q['question_id'] for q in snapshot['records']]
    require(ids==proposal['question_ids'] and len(ids)==proposal['complete_questions']
            and snapshot['subquestions']==proposal['subquestion_labels'], 'Frozen question range mismatch')
    held=[qid for p in packages for qid in p['scope'].get('held_question_ids',[])]
    require(set(held)==set(proposal['held_question_ids']) and not set(ids).intersection(held), 'Held partition mismatch')
    return snapshot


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


def promote(store, proposal_path, approval_path):
    with store.lock():
        raw=store.read(proposal_path); proposal=json.loads(raw)
        payload={'contract':'m1-first-release-v1','proposal_bytes':raw.decode(),
                 'approval':store.json(approval_path),
                 'candidate_bytes':[store.read(e['path']).decode() for e in proposal['candidate_packages']],
                 'snapshot_bytes':store.read(proposal['candidate_snapshot']['path']).decode()}
        snapshot=validate(store,payload)
        data=encode(payload); sha=digest(data)
        pointer=encode({'subject':'M1','contract':'m1-first-release-v1','release_digest':sha})
        current=store.path('releases/current.json')
        if current.exists():
            require(store.read(current)==pointer, 'Existing formal release cannot be replaced')
            read(store)
        immutable_write(store,sha+'.json',data)
        immutable_write(store,'current.json',pointer)
        require(read(store)['records']==snapshot['records'], 'Published read-back mismatch')
        return {'release_digest':sha,'complete_questions':len(snapshot['records'])}


def read(store, search=None):
    pointer=store.json('releases/current.json')
    sha=pointer.get('release_digest','')
    require(pointer.get('subject')=='M1' and pointer.get('contract')=='m1-first-release-v1'
            and re.fullmatch('[a-f0-9]{64}',sha), 'Invalid formal pointer')
    raw=store.read('releases/'+sha+'.json')
    require(digest(raw)==sha,'Formal release digest mismatch')
    payload=json.loads(raw); result=validate(store,payload)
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
