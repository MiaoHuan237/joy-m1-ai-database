import copy
import unittest
import test_release
from pypdf import PdfWriter
from joy_m1.core import encode,digest,SafetyError

class MathKingTests(unittest.TestCase):
    setUp=test_release.ReleaseTests.setUp
    tearDown=test_release.ReleaseTests.tearDown
    fixture=test_release.ReleaseTests.fixture
    prepare=test_release.ReleaseTests.prepare

    def test_new_source_preserves_formal_and_rejects_mixed_identity(self):
        args=self.prepare();self.store.promote(*args);formal=self.store.query()
        original=self.store.json('data/staging/batch.json')
        groups=[('数学M1王-不定积分及其应用.pdf','M1 数学王-不定积分及其应用 ch5_solution.pdf'),
                ('数学M1王-求导法应用.pdf','M1 数学王-求导法的应用 ch4_solution (1).pdf')]
        entries=[]
        for names in groups:
            group=[]
            for name in names:
                p=self.inbox/name;writer=PdfWriter();writer.add_blank_page(width=100,height=100);writer.add_metadata({'/Title':'SYNTHETIC '+name})
                with p.open('wb') as f:writer.write(f)
                try:group.append(self.store.register(p))
                except SafetyError as exc:self.fail('Authorized Math King source rejected: '+str(exc))
            entries.append(group)
        for i,ch in enumerate((5,4)):
            batch=copy.deepcopy(original);qid=f'm1mk-ch{ch:02d}-000001';part=f'm1mk-ch{ch:02d}'
            batch['source'].update(source_id='m1mk',source_title='數學王 M1')
            batch['part'].update(source_id='m1mk',source_part_id=part,part_order=ch,file_name=groups[i][0],file_sha256=entries[i][0]['sha256'])
            old=batch['records'][0]['question_id'];batch['records'][0].update(question_id=qid,source_id='m1mk',source_part_id=part)
            batch['provenance'][qid]=batch['provenance'].pop(old);answer=batch['provenance'][qid]['answers'][0];answer['sha256']=entries[i][1]['sha256']
            scope=self.store.json('config/intake-scope.json');scope.update(expected_files=list(groups[i]),source_hashes={e['file_name']:e['sha256'] for e in entries[i]},question_ids=[qid],source_part_id=part)
            scope_bytes=encode(scope)
            def validate(b):
                review=self.store.json('data/staging/review.json');review.update(batch_sha256=digest(encode(b)),scope_sha256=digest(scope_bytes))
                return self.store._validate(encode(b),scope_bytes,encode(review)),review
            report,review=validate(batch);self.assertTrue(report['can_accept'],report)
            wrong=copy.deepcopy(batch);wrong['source'].update(source_id='m1qd',source_title='M1 Quick Drill')
            self.assertFalse(validate(wrong)[0]['can_accept'])
            wrong=copy.deepcopy(batch);wrong['provenance'][qid]['answers'][0]['sha256']=entries[1-i][1]['sha256']
            self.assertFalse(validate(wrong)[0]['can_accept'])
            for name,value in [('batch',batch),('scope',scope),('review',review)]:self.store.write(f'data/staging/mk{ch}-{name}.json',encode(value))
            b=f'data/staging/mk{ch}-batch.json';r=f'data/staging/mk{ch}-review.json';s=f'data/staging/mk{ch}-scope.json'
            self.assertEqual(self.store.accept(b,r,s),self.store.accept(b,r,s))
        self.assertEqual(self.store.query(),formal)
        self.assertEqual(self.store.query('candidate')['complete_questions'],3)
        backup=self.store.backup('mk'); restored=self.store.restore(backup,'mk')
        self.assertEqual(type(self.store)(restored).query(),formal)
        self.assertEqual(type(self.store)(restored).query('candidate'),self.store.query('candidate'))
