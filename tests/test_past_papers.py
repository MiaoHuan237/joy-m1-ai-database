"""Synthetic annual-paper identity and isolation regression checks."""
import copy
import json
import unittest
from pypdf import PdfWriter
import test_core
from joy_m1.core import SafetyError, digest


class PastPaperTests(unittest.TestCase):
    setUp = test_core.StoreTests.setUp
    tearDown = test_core.StoreTests.tearDown
    fixture = test_core.StoreTests.fixture
    def paper_fixture(self):
        b, r, batch = self.fixture()
        entries = []
        for name in ('2012_M1.pdf', 'M1_2012ms.pdf'):
            p = self.inbox / name
            w = PdfWriter(); w.add_blank_page(width=100, height=100)
            w.add_metadata({'/Title': 'SYNTHETIC ' + name})
            with p.open('wb') as f: w.write(f)
            try: entries.append(self.store.register(p))
            except SafetyError as e: self.fail('Authorized annual PP/MS rejected: ' + str(e))
        old = batch['records'][0]['question_id']; qid = 'm1pp-ch2012-000001'
        batch['source'].update(source_id='m1pp', source_title='HKDSE Mathematics M1 Past Papers',
                               source_type='exam_paper', publication_year=2012)
        batch['part'].update(source_id='m1pp', source_part_id='m1pp-ch2012', part_order=2012,
                             file_name=entries[0]['file_name'], file_sha256=entries[0]['sha256'])
        batch['records'][0].update(question_id=qid, source_id='m1pp', source_part_id='m1pp-ch2012')
        batch['provenance'][qid] = batch['provenance'].pop(old)
        batch['provenance'][qid]['answers'][0]['sha256'] = entries[1]['sha256']
        sp = self.root / 'config/intake-scope.json'; scope = json.loads(sp.read_text())
        scope.update(expected_files=[e['file_name'] for e in entries],
                     source_hashes={e['file_name']:e['sha256'] for e in entries},
                     question_ids=[qid], source_part_id='m1pp-ch2012')
        sp.write_text(json.dumps(scope))
        return b, r, batch

    def validate_paper(self, b, r, batch):
        b.write_text(json.dumps(batch))
        review = json.loads(r.read_text())
        review.update(batch_sha256=digest(b.read_bytes()),
                      scope_sha256=digest((self.root/'config/intake-scope.json').read_bytes()))
        r.write_text(json.dumps(review))
        return self.store.validate(b, r)

    def test_annual_paper_acceptance_and_wrong_year_rejection(self):
        b, r, batch = self.paper_fixture()
        self.assertTrue(self.validate_paper(b, r, batch)['can_accept'])
        for field, value in [('publication_year',2013), ('source_type','textbook')]:
            bad = copy.deepcopy(batch); bad['source'][field] = value
            self.assertFalse(self.validate_paper(b,r,bad)['can_accept'])
        bad = copy.deepcopy(batch); bad['part']['part_order'] = 2013
        self.assertFalse(self.validate_paper(b,r,bad)['can_accept'])
        self.assertTrue(self.validate_paper(b,r,batch)['can_accept'])
        self.store.accept(b,r); self.store.accept(b,r)
        self.assertEqual(self.store.query('candidate')['complete_questions'],1)
        self.assertEqual(self.store.query()['status'],'no_formal_release')

    def test_unauthorized_paper_year_rejected(self):
        p = self.inbox/'2026_M1.pdf'
        p.write_bytes(self.files[0].read_bytes())
        with self.assertRaises(SafetyError): self.store.register(p)

    def test_answer_from_another_exam_year_is_rejected(self):
        b, r, batch = self.paper_fixture()
        p = self.inbox/'M1_2013ms.pdf'
        w = PdfWriter(); w.add_blank_page(width=101, height=100)
        w.add_metadata({'/Title':'SYNTHETIC other-year marking reference'})
        with p.open('wb') as f: w.write(f)
        other = self.store.register(p)
        next(iter(batch['provenance'].values()))['answers'][0]['sha256'] = other['sha256']
        self.assertFalse(self.validate_paper(b,r,batch)['can_accept'])

    def test_supplementary_table_must_bind_original_paper_and_bytes(self):
        b, r, batch = self.paper_fixture()
        data = b'SYNTHETIC TABLE'; ref = 'data/raw/table.png'
        self.store.write(ref, data)
        binding = {'reference':ref, 'sha256':digest(data),
                   'source_sha256':batch['part']['file_sha256'], 'pdf_page':1}
        prov = next(iter(batch['provenance'].values()))
        prov['supplementary_assets'] = [binding]
        self.assertTrue(self.validate_paper(b,r,batch)['can_accept'])
        for key,value in [('sha256','0'*64),('source_sha256','0'*64),('pdf_page',2),('reference','../outside.png')]:
            bad = copy.deepcopy(batch)
            next(iter(bad['provenance'].values()))['supplementary_assets'][0][key] = value
            self.assertFalse(self.validate_paper(b,r,bad)['can_accept'],key)
