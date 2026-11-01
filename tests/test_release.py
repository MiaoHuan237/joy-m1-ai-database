import json
import unittest
import test_core
from joy_m1.core import Store, SafetyError, encode, digest

class ReleaseTests(unittest.TestCase):
    setUp = test_core.StoreTests.setUp
    tearDown = test_core.StoreTests.tearDown
    fixture = test_core.StoreTests.fixture

    def prepare(self):
        b,r,_ = self.fixture(); p = self.store.accept(b,r)
        package=self.store.json(p); snapshot=self.store.query('candidate')
        self.store.write('data/staging/snapshot.json',encode(snapshot))
        proposal={'subject':'M1','kind':'proposed_release_scope_not_a_release',
            'candidate_packages':[{'path':str(p.relative_to(self.root)), 'sha256':digest(p.read_bytes()),
            'batch_sha256':package['batch_sha256'],'scope_sha256':digest(package['scope_bytes'].encode()),
            'review_sha256':digest(encode(package['review']))}],
            'candidate_snapshot':{'path':'data/staging/snapshot.json','sha256':digest(encode(snapshot))},
            'question_ids':[q['question_id'] for q in snapshot['records']], 'held_question_ids':[],
            'complete_questions':1,'subquestion_labels':1,'assets':{},'sources':self.store.registry(),
            'configuration':[{'path':'config/'+n,'sha256':digest(self.store.read('config/'+n))} for n in ('question.schema.json','taxonomy.json','intake-scope.json')]}
        self.store.write('data/staging/proposal.json',encode(proposal))
        sha=digest(encode(proposal))
        self.store.write('data/staging/approval.json',encode({'kind':'user_digest_confirmation','proposal_sha256':sha,'user_message':sha,'operation':'first_formal_release'}))
        return 'data/staging/proposal.json','data/staging/approval.json'

    def test_publish_read_idempotence_and_recovery(self):
        args=self.prepare(); result=self.store.promote(*args)
        self.assertEqual(result,self.store.promote(*args))
        candidate=self.store.query('candidate'); formal=self.store.query()
        self.assertEqual(formal['records'],candidate['records'])
        self.assertEqual(formal['provenance'],candidate['provenance'])
        self.assertEqual(formal['status'],'published')
        self.assertEqual(self.store.query(search='held')['complete_questions'],0)
        backup=self.store.backup('formal'); restored=self.store.restore(backup,'formal')
        self.assertEqual(Store(restored).query(),formal)
        for p in (self.root/'data/candidates').glob('*.json'): p.unlink()
        self.assertEqual(self.store.query(),formal)
        self.store.export('exports/formal.json')

    def test_reject_changed_inputs_before_publication(self):
        args=self.prepare()
        for name in ('data/staging/approval.json','data/staging/snapshot.json', 'config/taxonomy.json'):
            path=self.root/name; original=path.read_bytes(); path.write_bytes(b'{}')
            with self.assertRaises((SafetyError,KeyError)): self.store.promote(*args)
            self.assertFalse((self.root/'releases/current.json').exists()); path.write_bytes(original)

    def test_tampered_release_never_falls_back(self):
        args=self.prepare(); result=self.store.promote(*args)
        p=self.root/'releases'/ (result['release_digest']+'.json'); p.write_bytes(b'{}')
        with self.assertRaises(SafetyError): self.store.query()
        with self.assertRaises(SafetyError): self.store.promote(*args)

    def test_release_write_boundary_and_no_overwrite(self):
        args=self.prepare()
        with self.assertRaises(SafetyError): self.store.write('releases/current.json',b'{}')
        (self.root/'releases').mkdir(); (self.root/'releases/current.json').write_bytes(b'{}')
        with self.assertRaises((SafetyError,KeyError)): self.store.promote(*args)
        self.assertEqual((self.root/'releases/current.json').read_bytes(),b'{}')

    def test_source_tampering_blocks_formal_read_and_publish(self):
        args=self.prepare(); self.store.promote(*args)
        raw=self.root/self.store.registry()[0]['raw_path']; raw.write_bytes(b'changed')
        with self.assertRaises(SafetyError): self.store.query()
        with self.assertRaises(SafetyError): self.store.promote(*args)

    def test_candidate_change_and_release_symlink_rejected(self):
        args=self.prepare()
        candidate=next((self.root/'data/candidates').glob('*.json'))
        original=candidate.read_bytes(); candidate.write_bytes(b'{}')
        with self.assertRaises((SafetyError,KeyError)): self.store.promote(*args)
        candidate.write_bytes(original)
        (self.root/'releases').symlink_to(self.root/'exports')
        with self.assertRaises(SafetyError): self.store.promote(*args)
