import copy
import unittest
import test_core
from pypdf import PdfWriter
from joy_m1.core import encode, digest, MATHKING_INTEGRATION_FILES

class ExampleTests(unittest.TestCase):
    setUp = test_core.StoreTests.setUp
    tearDown = test_core.StoreTests.tearDown
    fixture = test_core.StoreTests.fixture

    def test_same_pdf_solution_requires_exact_example_scope_and_boundaries(self):
        _, _, batch = self.fixture()
        entries=[]
        for name in MATHKING_INTEGRATION_FILES:
            p=self.inbox/name
            w=PdfWriter()
            for _ in range(3): w.add_blank_page(width=100,height=100)
            w.add_metadata({'/Title':'SYNTHETIC '+name})
            with p.open('wb') as f: w.write(f)
            entries.append(self.store.register(p))
        qid='m1mk-ex-ch05-000001'; part='m1mk-ex-ch05'
        batch['source'].update(source_id='m1mk',source_title='數學王 M1')
        batch['part'].update(source_id='m1mk',source_part_id=part,part_order=5,page_count=3,
                            file_name=entries[0]['file_name'],file_sha256=entries[0]['sha256'])
        q=batch['records'][0]; old=q['question_id']
        q.update(question_id=qid,source_id='m1mk',source_part_id=part,tags=['worked_example'])
        batch['provenance'][qid]=batch['provenance'].pop(old)
        a=batch['provenance'][qid]['answers'][0]
        a.update(kind='source_full_solution',sha256=entries[0]['sha256'],pdf_page=1,pdf_page_end=2)
        scope=self.store.json('config/intake-scope.json')
        scope.update(record_kind='worked_example',expected_files=list(MATHKING_INTEGRATION_FILES),
                     source_hashes={e['file_name']:e['sha256'] for e in entries},
                     question_ids=[qid],source_part_id=part,example_page_ranges={qid:[1,2]})
        def check(b,s):
            review=self.store.json('data/staging/review.json')
            review.update(batch_sha256=digest(encode(b)),scope_sha256=digest(encode(s)))
            return self.store._validate(encode(b),encode(s),encode(review)),review
        report,review=check(batch,scope)
        self.assertTrue(report['can_accept'],report)
        for field,value in [('record_kind','exercise'),('example_page_ranges',{}),
                            ('example_page_ranges',{qid:[1,1]}),('example_page_ranges',{qid:[True,2]})]:
            bad=copy.deepcopy(scope); bad[field]=value
            self.assertFalse(check(batch,bad)[0]['can_accept'],field)
        for mutate in [lambda b:b['records'][0].update(tags=[]),
                       lambda b:b['part'].update(part_order=4),
                       lambda b:b['provenance'][qid]['answers'][0].update(sha256=entries[1]['sha256']),
                       lambda b:b['records'][0].update(pdf_page_end=3)]:
            bad=copy.deepcopy(batch);mutate(bad)
            self.assertFalse(check(bad,scope)[0]['can_accept'])
        # A valid exercise identity must still reject answers from the question PDF.
        exercise=copy.deepcopy(batch); ordinary=copy.deepcopy(scope)
        exercise_id='m1mk-ch05-000001'; exercise_part='m1mk-ch05'
        exercise['part']['source_part_id']=exercise_part
        exercise['records'][0].update(question_id=exercise_id,source_part_id=exercise_part,tags=[])
        exercise['provenance'][exercise_id]=exercise['provenance'].pop(qid)
        ordinary.update(record_kind='exercise',source_part_id=exercise_part,question_ids=[exercise_id])
        self.assertTrue(any(e['code']=='E_ANSWER' for e in check(exercise,ordinary)[0]['errors']))
        exercise['provenance'][exercise_id]['answers'][0]['sha256']=entries[1]['sha256']
        self.assertTrue(check(exercise,ordinary)[0]['can_accept'])
        for name,value in [('example',batch),('scope',scope),('review',review)]:
            self.store.write('data/staging/ex-'+name+'.json',encode(value))
        args=('data/staging/ex-example.json','data/staging/ex-review.json','data/staging/ex-scope.json')
        self.assertEqual(self.store.accept(*args),self.store.accept(*args))
        self.assertEqual(self.store.query('candidate')['complete_questions'],1)
        backup=self.store.backup('examples'); restored=self.store.restore(backup,'examples')
        self.assertEqual(type(self.store)(restored).query('candidate'),self.store.query('candidate'))
