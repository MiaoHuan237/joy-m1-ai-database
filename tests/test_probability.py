import copy
import unittest
import test_core
from pypdf import PdfWriter
from joy_m1.core import encode,digest,Store,SafetyError

class ProbabilityTests(unittest.TestCase):
    setUp=test_core.StoreTests.setUp
    tearDown=test_core.StoreTests.tearDown
    fixture=test_core.StoreTests.fixture

    def test_probability_source_contract_idempotence_and_recovery(self):
        _,_,b=self.fixture();entries=[]
        for name in ('M1 Quick Drill-进阶概率.pdf','进阶概率MS-M1_CH06_SOL.pdf'):
            p=self.inbox/name;w=PdfWriter();w.add_blank_page(width=100,height=100);w.add_metadata({'/Title':'SYNTHETIC '+name})
            with p.open('wb') as f:w.write(f)
            entries.append(self.store.register(p))
        old=b['records'][0]['question_id'];qid='m1qd-ch06-000001'
        b['records'][0].update(question_id=qid,source_part_id='m1qd-ch06',canonical_chapter_id='m1-st-10-conditional-probability-bayes-theorem')
        b['provenance'][qid]=b['provenance'].pop(old);b['provenance'][qid]['answers'][0]['sha256']=entries[1]['sha256']
        b['part'].update(source_part_id='m1qd-ch06',part_order=6,file_name=entries[0]['file_name'],file_sha256=entries[0]['sha256'])
        scope=self.store.json('config/intake-scope.json');scope.update(expected_files=[e['file_name'] for e in entries],source_hashes={e['file_name']:e['sha256'] for e in entries},source_part_id='m1qd-ch06',question_ids=[qid])
        r=self.store.json('data/staging/review.json');r.update(batch_sha256=digest(encode(b)),scope_sha256=digest(encode(scope)))
        for name,obj in [('probability',b),('probability-scope',scope),('probability-review',r)]:self.store.write('data/staging/'+name+'.json',encode(obj))
        args=('data/staging/probability.json','data/staging/probability-review.json','data/staging/probability-scope.json')
        self.assertTrue(self.store.validate(*args)['can_accept'])
        wrong=copy.deepcopy(b);wrong['provenance'][qid]['answers'][0]['sha256']=self.store.registry()[1]['sha256']
        rr=dict(r,batch_sha256=digest(encode(wrong)))
        self.assertFalse(self.store._validate(encode(wrong),encode(scope),encode(rr))['can_accept'])
        self.assertEqual(self.store.accept(*args),self.store.accept(*args))
        self.assertEqual(self.store.query('candidate')['complete_questions'],1)
        self.assertEqual(self.store.query()['complete_questions'],0)
        backup=self.store.backup('probability');restored=self.store.restore(backup,'probability')
        self.assertEqual(Store(restored).query('candidate'),self.store.query('candidate'))
