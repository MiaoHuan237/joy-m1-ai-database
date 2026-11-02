"""Synthetic mocks must remain isolated by school, year and exact file pair."""
import copy,json,unittest
from pypdf import PdfWriter
import test_core,test_past_papers
from joy_m1.core import SafetyError

class MockPaperTests(unittest.TestCase):
    setUp=test_core.StoreTests.setUp
    tearDown=test_core.StoreTests.tearDown
    fixture=test_core.StoreTests.fixture
    paper_fixture=test_past_papers.PastPaperTests.paper_fixture
    validate_paper=test_past_papers.PastPaperTests.validate_paper
    def mock_fixture(self):
        b,r,batch=self.paper_fixture();entries=[]
        names=('DBS 2022 G12 M1 Mock Exam - QUESTION - Tommy Cha.pdf','DBS 2022 G12 M1 Mock Exam - ANS - Tommy Cha.pdf')
        for name in names:
            p=self.inbox/name;w=PdfWriter();w.add_blank_page(width=102,height=100);w.add_metadata({'/Title':'SYNTHETIC '+name})
            with p.open('wb') as f:w.write(f)
            entries.append(self.store.register(p))
        old=batch['records'][0]['question_id'];qid='m1mock-dbs-ch2022-000001'
        batch['source'].update(source_id='m1mock-dbs',source_title='M1 School Mock Papers (DBS)',source_type='exam_paper',publication_year=2022)
        batch['part'].update(source_id='m1mock-dbs',source_part_id='m1mock-dbs-ch2022',part_order=2022,file_name=names[0],file_sha256=entries[0]['sha256'])
        batch['records'][0].update(question_id=qid,source_id='m1mock-dbs',source_part_id='m1mock-dbs-ch2022')
        batch['provenance'][qid]=batch['provenance'].pop(old);batch['provenance'][qid]['answers'][0]['sha256']=entries[1]['sha256']
        sp=self.root/'config/intake-scope.json';scope=json.loads(sp.read_text());scope.update(expected_files=list(names),source_hashes={e['file_name']:e['sha256'] for e in entries},question_ids=[qid],source_part_id='m1mock-dbs-ch2022');sp.write_text(json.dumps(scope))
        return b,r,batch
    def test_exact_school_year_and_idempotent_acceptance(self):
        b,r,batch=self.mock_fixture();self.assertTrue(self.validate_paper(b,r,batch)['can_accept'])
        for key,value in [('source_id','m1pp'),('publication_year',2021),('source_type','textbook')]:
            bad=copy.deepcopy(batch);bad['source'][key]=value;self.assertFalse(self.validate_paper(b,r,bad)['can_accept'])
        self.assertTrue(self.validate_paper(b,r,batch)['can_accept']);self.store.accept(b,r);self.store.accept(b,r)
        self.assertEqual(self.store.query('candidate')['complete_questions'],1);self.assertEqual(self.store.query()['status'],'no_formal_release')
    def test_other_pair_ms_and_unlisted_file_rejected(self):
        b,r,batch=self.mock_fixture();foreign=next(e for e in self.store.registry() if e['file_name']=='M1_2012ms.pdf')
        next(iter(batch['provenance'].values()))['answers'][0]['sha256']=foreign['sha256'];self.assertFalse(self.validate_paper(b,r,batch)['can_accept'])
        p=self.inbox/'DBS 2023 M1 Mock.pdf';p.write_bytes(self.files[0].read_bytes())
        with self.assertRaises(SafetyError):self.store.register(p)
