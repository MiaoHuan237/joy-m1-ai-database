import copy
import json
import unittest
from unittest.mock import patch
from pathlib import Path
import test_errata
from joy_m1.core import Store, SafetyError, encode, digest


class SuccessorTests(unittest.TestCase):
    setUp=test_errata.ErrataTests.setUp
    tearDown=test_errata.ErrataTests.tearDown
    fixture=test_errata.ErrataTests.fixture
    prepared=test_errata.ErrataTests.prepared
    review=test_errata.ErrataTests.review
    def proposal(self, tag, previous=None):
        s=self.store; packages=[]; evidence={}; held=set()
        for p in sorted(s.path('data/candidates').glob('*.json')):
            obj=s.json(p);scope=obj['scope']
            packages.append({'path':str(p.relative_to(s.root)),'sha256':digest(s.read(p)),
                'batch_sha256':obj['batch_sha256'],'scope_sha256':digest(obj['scope_bytes'].encode()),
                'review_sha256':digest(encode(obj['review']))})
            held.update(scope.get('held_question_ids',[]))
            if 'supplement_of' in scope:
                path=scope['supplement_of']['all_records_path'];evidence[path]=digest(s.read(path))
        snapshot=s.query('candidate');ids=[q['question_id'] for q in snapshot['records']]
        p={'subject':'M1','kind':'proposed_release_scope_not_a_release','candidate_packages':packages,
           'candidate_snapshot':{'path':f'data/staging/{tag}-snapshot.json','sha256':digest(encode(snapshot))},
           'question_ids':ids,'complete_questions':len(ids),'subquestion_labels':snapshot['subquestions'],
           'held_question_ids':sorted(held-set(ids)),'assets':{},'sources':s.registry(),
           'configuration':[{'path':'config/'+n,'sha256':digest(s.read('config/'+n))} for n in ('question.schema.json','taxonomy.json','intake-scope.json')]}
        operation='first_formal_release'
        if previous:
            old=s.query();oldids={q['question_id'] for q in old['records']}
            p.update(release_contract='m1-successor-release-v1',previous_release_digest=previous,
                     added_question_ids=[i for i in ids if i not in oldids],evidence=evidence)
            operation='successor_formal_release'
        s.write(p['candidate_snapshot']['path'],encode(snapshot))
        s.write(f'data/staging/{tag}-proposal.json',encode(p))
        sha=digest(encode(p));s.write(f'data/staging/{tag}-approval.json',encode({'kind':'user_digest_confirmation','proposal_sha256':sha,'user_message':sha,'operation':operation}))
        return f'data/staging/{tag}-proposal.json',f'data/staging/{tag}-approval.json'

    def ready(self):
        b,scope,_=self.prepared(quick_drill=True)
        first=self.store.promote(*self.proposal('first'));old=self.store.query()
        for name,obj in [('new',b),('new-scope',scope),('new-review',self.review(b,scope))]:
            self.store.write('data/staging/'+name+'.json',encode(obj))
        self.store.accept('data/staging/new.json','data/staging/new-review.json','data/staging/new-scope.json')
        return self.proposal('second',first['release_digest']),old

    def test_successor_frozen_errata_idempotence_and_restore(self):
        args,old=self.ready();result=self.store.promote(*args)
        self.assertEqual(result,self.store.promote(*args))
        current=self.store.query();self.assertEqual(current['complete_questions'],2)
        self.assertIn(old['records'][0],current['records'])
        self.assertTrue((self.root/'releases'/(old['release_digest']+'.json')).exists())
        for p in (self.root/'data/candidates').glob('*.json'):p.unlink()
        (self.root/'data/staging/originals.json').unlink()
        self.assertEqual(self.store.query(),current)
        backup=self.store.backup('successor');restored=self.store.restore(backup,'successor')
        self.assertEqual(Store(restored).query(),current)

    def test_successor_rejects_stale_range_and_changed_original(self):
        args,old=self.ready();p=self.root/args[0];raw=p.read_bytes()
        for mutate in [lambda x:x.update(previous_release_digest='0'*64),lambda x:x.update(added_question_ids=[]),
                       lambda x:x.update(evidence={}),lambda x:x.update(held_question_ids=['m1qd-ch05-000002'])]:
            changed=json.loads(raw);mutate(changed);p.write_bytes(encode(changed))
            # Even a matching synthetic approval cannot authorize an invalid proposal.
            sha=digest(p.read_bytes());a=self.store.json(args[1]);a.update(proposal_sha256=sha,user_message=sha)
            (self.root/args[1]).write_bytes(encode(a))
            with self.assertRaises((SafetyError,KeyError,FileNotFoundError)):self.store.promote(*args)
            self.assertEqual(self.store.query(),old)
        p.write_bytes(raw)

    def test_successor_wrong_confirmation_and_failed_switch_preserve_current(self):
        args,old=self.ready();a=self.root/args[1];original=a.read_bytes();obj=json.loads(original);obj['user_message']='approved'
        a.write_bytes(encode(obj))
        with self.assertRaises(SafetyError):self.store.promote(*args)
        a.write_bytes(original)
        import os
        real_replace=os.replace
        def fail_pointer(src,dst):
            if Path(dst).name=='current.json':raise OSError('SYNTHETIC interrupted pointer switch')
            return real_replace(src,dst)
        with patch('joy_m1.release.os.replace',side_effect=fail_pointer):
            with self.assertRaises(OSError):self.store.promote(*args)
        self.assertEqual(self.store.query(),old)
        self.assertEqual(self.store.promote(*args)['complete_questions'],2)

    def test_missing_approval_and_corrupt_frozen_evidence_fail_closed(self):
        args,old=self.ready()
        approval=self.root/args[1];raw=approval.read_bytes();approval.unlink()
        with self.assertRaises(FileNotFoundError):self.store.promote(*args)
        self.assertEqual(self.store.query(),old);approval.write_bytes(raw)
        result=self.store.promote(*args)
        path=self.root/'releases'/(result['release_digest']+'.json')
        payload=json.loads(path.read_bytes());key=next(iter(payload['evidence_bytes']))
        payload['evidence_bytes'][key]='{}'
        # Rehashing the outer package cannot hide evidence that contradicts the approved proposal.
        changed=encode(payload);sha=digest(changed)
        (self.root/'releases'/(sha+'.json')).write_bytes(changed)
        (self.root/'releases/current.json').write_bytes(encode({'subject':'M1','contract':'m1-successor-release-v1','release_digest':sha}))
        with self.assertRaises(SafetyError):self.store.query()
