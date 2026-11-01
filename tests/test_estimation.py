import copy
import unittest
import test_release
from pypdf import PdfWriter
from joy_m1.core import Store,encode,digest

class EstimationIntakeTests(unittest.TestCase):
    setUp=test_release.ReleaseTests.setUp
    tearDown=test_release.ReleaseTests.tearDown
    fixture=test_release.ReleaseTests.fixture
    prepare=test_release.ReleaseTests.prepare

    def test_estimation_sources_examples_scope_idempotence_and_restore(self):
        self.store.promote(*self.prepare());formal=self.store.query()
        template=self.store.json('data/staging/batch.json')
        names=[('M1 Quick Drill-点估计与置信区间.pdf','点估计与置信区间甲部-M1_CH08_SOL.pdf','点估计和置信区间乙部MS-M1_CH_B4_SOL.pdf'),('数学M1王 点估计和区间估计章节.pdf','数学王m1点估计和区间估计课后题答案ch10_solution.pdf')]
        groups=[]
        for pair in names:
            group=[]
            for name in pair:
                path=self.inbox/name;w=PdfWriter();w.add_blank_page(width=100,height=100);w.add_metadata({'/Title':'SYNTHETIC '+name})
                with path.open('wb') as f:w.write(f)
                group.append(self.store.register(path))
            groups.append(group)
        for i,ch in enumerate((8,10)):
            for example in ((False,) if i==0 else (False,True)):
                source='m1qd' if i==0 else 'm1mk'
                part=source+('-ex' if example else '')+f'-ch{ch:02d}';qid=part+'-000001';b=copy.deepcopy(template)
                b['source'].update(source_id=source,source_title='M1 Quick Drill' if i==0 else '數學王 M1')
                b['part'].update(source_id=source,source_part_id=part,part_order=ch,file_name=names[i][0],file_sha256=groups[i][0]['sha256'])
                old=b['records'][0]['question_id'];b['records'][0].update(question_id=qid,source_id=source,source_part_id=part,tags=['worked_example'] if example else [])
                b['provenance'][qid]=b['provenance'].pop(old);b['provenance'][qid]['answers'][0]['sha256']=groups[i][0 if example else 1]['sha256']
                scope=self.store.json('config/intake-scope.json');scope.update(expected_files=list(names[i]),source_hashes={e['file_name']:e['sha256'] for e in groups[i]},source_part_id=part,question_ids=[qid])
                if example:scope.update(record_kind='worked_example',example_page_ranges={qid:[1,1]})
                def check(b,sc):
                    r=self.store.json('data/staging/review.json');r.update(batch_sha256=digest(encode(b)),scope_sha256=digest(encode(sc)))
                    return self.store._validate(encode(b),encode(sc),encode(r)),r
                report,review=check(b,scope);self.assertTrue(report['can_accept'],report)
                wrong=copy.deepcopy(b);wrong['provenance'][qid]['answers'][0]['sha256']=groups[(i+1)%2][1]['sha256']
                self.assertFalse(check(wrong,scope)[0]['can_accept'])
                if example:
                    bad=copy.deepcopy(scope);bad['example_page_ranges']={};self.assertFalse(check(b,bad)[0]['can_accept'])
                for label,obj in [('batch',b),('scope',scope),('review',review)]:self.store.write(f'data/staging/{part}-{label}.json',encode(obj))
                args=tuple(f'data/staging/{part}-{label}.json' for label in ('batch','review','scope'))
                self.assertEqual(self.store.accept(*args),self.store.accept(*args))
        self.assertEqual(self.store.query(),formal);self.assertEqual(self.store.query('candidate')['complete_questions'],4)
        backup=self.store.backup('statistics');restored=self.store.restore(backup,'statistics')
        self.assertEqual(Store(restored).query(),formal)
        self.assertEqual(Store(restored).query('candidate'),self.store.query('candidate'))
