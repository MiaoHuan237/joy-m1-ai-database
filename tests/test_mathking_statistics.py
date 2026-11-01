import copy
import unittest
import test_release
from pypdf import PdfWriter
from joy_m1.core import Store,encode,digest

class StatisticsIntakeTests(unittest.TestCase):
    setUp=test_release.ReleaseTests.setUp
    tearDown=test_release.ReleaseTests.tearDown
    fixture=test_release.ReleaseTests.fixture
    prepare=test_release.ReleaseTests.prepare

    def test_three_chapters_examples_exercises_source_isolation_and_restore(self):
        self.store.promote(*self.prepare());formal=self.store.query()
        template=self.store.json('data/staging/batch.json')
        names=[('数学M1王 进阶概率章节.pdf','数学王m1-进阶概率答案 ch7_solution.pdf'),('数学M1王 离散随机变量章节.pdf','数学王m1-离散分布答案ch8_solution.pdf'),('数学M1王 正态分布章节.pdf','数学王M1-正态分布答案ch9_solution.pdf')]
        groups=[]
        for pair in names:
            group=[]
            for name in pair:
                path=self.inbox/name;w=PdfWriter();w.add_blank_page(width=100,height=100);w.add_metadata({'/Title':'SYNTHETIC '+name})
                with path.open('wb') as f:w.write(f)
                group.append(self.store.register(path))
            groups.append(group)
        for i,ch in enumerate((7,8,9)):
            for example in (False,True):
                part=f'm1mk'+('-ex' if example else '')+f'-ch{ch:02d}';qid=part+'-000001';b=copy.deepcopy(template)
                b['source'].update(source_id='m1mk',source_title='數學王 M1')
                b['part'].update(source_id='m1mk',source_part_id=part,part_order=ch,file_name=names[i][0],file_sha256=groups[i][0]['sha256'])
                old=b['records'][0]['question_id'];b['records'][0].update(question_id=qid,source_id='m1mk',source_part_id=part,tags=['worked_example'] if example else [])
                b['provenance'][qid]=b['provenance'].pop(old);b['provenance'][qid]['answers'][0]['sha256']=groups[i][0 if example else 1]['sha256']
                scope=self.store.json('config/intake-scope.json');scope.update(expected_files=list(names[i]),source_hashes={e['file_name']:e['sha256'] for e in groups[i]},source_part_id=part,question_ids=[qid])
                if example:scope.update(record_kind='worked_example',example_page_ranges={qid:[1,1]})
                def check(b,sc):
                    r=self.store.json('data/staging/review.json');r.update(batch_sha256=digest(encode(b)),scope_sha256=digest(encode(sc)))
                    return self.store._validate(encode(b),encode(sc),encode(r)),r
                report,review=check(b,scope);self.assertTrue(report['can_accept'],report)
                wrong=copy.deepcopy(b);wrong['provenance'][qid]['answers'][0]['sha256']=groups[(i+1)%3][1]['sha256']
                self.assertFalse(check(wrong,scope)[0]['can_accept'])
                if example:
                    bad=copy.deepcopy(scope);bad['example_page_ranges']={};self.assertFalse(check(b,bad)[0]['can_accept'])
                for label,obj in [('batch',b),('scope',scope),('review',review)]:self.store.write(f'data/staging/{part}-{label}.json',encode(obj))
                args=tuple(f'data/staging/{part}-{label}.json' for label in ('batch','review','scope'))
                self.assertEqual(self.store.accept(*args),self.store.accept(*args))
        self.assertEqual(self.store.query(),formal);self.assertEqual(self.store.query('candidate')['complete_questions'],7)
        backup=self.store.backup('statistics');restored=self.store.restore(backup,'statistics')
        self.assertEqual(Store(restored).query(),formal)
        self.assertEqual(Store(restored).query('candidate'),self.store.query('candidate'))
