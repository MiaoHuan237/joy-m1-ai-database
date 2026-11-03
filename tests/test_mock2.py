"""Synthetic exact-folder intake boundaries; no real question content."""
import unittest
from pypdf import PdfWriter
import test_core
from joy_m1.core import SafetyError

class Mock2Tests(unittest.TestCase):
    setUp=test_core.StoreTests.setUp
    tearDown=test_core.StoreTests.tearDown

    def pdf(self,path):
        path.parent.mkdir(parents=True,exist_ok=True)
        w=PdfWriter();w.add_blank_page(width=120,height=110)
        with path.open('wb') as f:w.write(f)
        return path

    def test_exact_folder_registers_original_bytes_once(self):
        p=self.pdf(self.inbox/'模拟卷2'/'Canossa_M1_question paper.pdf')
        first=self.store.register(p)
        self.assertEqual(first,self.store.register(p))
        self.assertEqual(self.store.read(first['raw_path']),p.read_bytes())
        self.assertEqual(first['file_name'],'模拟卷2/Canossa_M1_question paper.pdf')
        self.assertEqual(first['origin_path'],str(p))
        self.assertEqual(len(self.store.registry()),1)

    def test_other_folder_name_and_links_rejected(self):
        for rel in ('other/Canossa_M1_question paper.pdf','模拟卷2/unlisted.pdf','模拟卷2/nested/Canossa_M1_question paper.pdf'):
            with self.assertRaises(SafetyError):self.store.register(self.pdf(self.inbox/rel))
        external=self.pdf(self.root/'data/elsewhere.pdf')
        p=self.inbox/'模拟卷2'/'Canossa_M1_question paper.pdf';p.symlink_to(external)
        with self.assertRaises(SafetyError):self.store.register(p)

    def test_section_b_retains_original_nine_and_rejects_wrong_order_or_start(self):
        import copy,json
        self.fixture=test_core.StoreTests.fixture.__get__(self)
        self.paper_fixture=__import__('test_past_papers').PastPaperTests.paper_fixture.__get__(self)
        self.validate_paper=__import__('test_past_papers').PastPaperTests.validate_paper.__get__(self)
        b,r,batch=self.paper_fixture()
        names=['模拟卷2/2122F6M1SectionBQAB.pdf','模拟卷2/2122F6M1SectionBMS.pdf'];entries=[]
        for idx,name in enumerate(names):
            p=self.inbox/name;p.parent.mkdir(parents=True,exist_ok=True)
            w=PdfWriter();w.add_blank_page(width=120+idx,height=110)
            with p.open('wb') as f:w.write(f)
            entries.append(self.store.register(p))
        old=batch['records'][0]['question_id'];qid='m1mock-spc-ch202202-000009'
        batch['source'].update(source_id='m1mock-spc',source_title='M1 School Mock Papers (SPC)',publication_year=2022)
        batch['part'].update(source_id='m1mock-spc',source_part_id='m1mock-spc-ch202202',part_order=202202,file_name=names[0],file_sha256=entries[0]['sha256'])
        batch['records'][0].update(question_id=qid,source_id='m1mock-spc',source_part_id='m1mock-spc-ch202202',source_question_number='9')
        batch['provenance'][qid]=batch['provenance'].pop(old);batch['provenance'][qid]['answers'][0]['sha256']=entries[1]['sha256']
        sp=self.root/'config/intake-scope.json';scope=json.loads(sp.read_text());scope.update(expected_files=names,source_hashes={e['file_name']:e['sha256'] for e in entries},question_ids=[qid],source_part_id='m1mock-spc-ch202202');sp.write_text(json.dumps(scope))
        self.assertTrue(self.validate_paper(b,r,batch)['can_accept'])
        bad=copy.deepcopy(batch);bad['part']['part_order']=2022
        self.assertFalse(self.validate_paper(b,r,bad)['can_accept'])
        scope['question_ids']=['m1mock-spc-ch202202-000001'];sp.write_text(json.dumps(scope))
        self.assertFalse(self.validate_paper(b,r,batch)['can_accept'])
