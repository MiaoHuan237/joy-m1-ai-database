import copy
import unittest
import test_release
import test_errata
from joy_m1.core import Store, SafetyError, encode, digest


class WebExportTests(unittest.TestCase):
    setUp = test_release.ReleaseTests.setUp
    tearDown = test_release.ReleaseTests.tearDown
    fixture = test_release.ReleaseTests.fixture
    prepare = test_release.ReleaseTests.prepare

    def test_portable_export_preserves_status_and_bound_image_bytes(self):
        # Catches accidental promotion, dropped source answers, and broken image links.
        self.store.promote(*self.prepare())
        b = self.store.json('data/staging/batch.json')
        q = b['records'][0]; old = q['question_id']; new = 'm1qd-ch99-000002'
        q['question_id'] = new; q['question_text_raw'] = 'SYNTHETIC second question'
        b['provenance'][new] = b['provenance'].pop(old)
        pixels = b'\x89PNG\r\n\x1a\nSYNTHETIC image bytes'
        sha = digest(pixels); ref = f'data/raw/{sha}.png'; self.store.write(ref, pixels)
        q['assets'] = [{'asset_type':'diagram','pdf_page':1,'reference':ref,'caption':'SYNTHETIC'}]
        b['provenance'][new]['assets'] = {ref:{'sha256':sha,'source_sha256':b['part']['file_sha256']}}
        q['question_text_raw'] += f' ![diagram]({ref})'
        scope = self.store.json('config/intake-scope.json')
        scope.update(question_ids=[old,new],candidate_question_ids=[new],held_question_ids=[old],held_reasons={old:'Synthetic partition, excluded from this package only'})
        review = self.store.json('data/staging/review.json')
        review.update(batch_sha256=digest(encode(b)),scope_sha256=digest(encode(scope)))
        for name,value in [('new-batch',b),('new-scope',scope),('new-review',review)]:
            self.store.write(f'data/staging/{name}.json',encode(value))
        self.store.accept('data/staging/new-batch.json','data/staging/new-review.json','data/staging/new-scope.json')
        before = self.store.query()
        self.assertTrue(hasattr(self.store,'web_export'), 'Portable export entry point is missing')
        dest = self.store.web_export('exports/web')
        payload = self.store.json(dest/'questions.json'); manifest = self.store.json(dest/'manifest.json')
        records = {r['question_id']:r for r in payload['records']}
        self.assertEqual(manifest['complete_questions'],2)
        self.assertEqual(manifest['formal_questions'],1)
        self.assertEqual(records[old]['publication_status'],'formal')
        self.assertEqual(records[new]['publication_status'],'candidate')
        self.assertEqual(payload['provenance'][new]['answers'][0]['text'],'2')
        self.assertIn(f'assets/{sha}.png', records[new]['question_text_raw'])
        self.assertEqual(self.store.read(dest/f'assets/{sha}.png'),pixels)
        self.assertNotIn('data/raw/',self.store.read(dest/'questions.json').decode())
        self.assertNotIn('origin_path',self.store.read(dest/'sources.json').decode())
        self.assertEqual(self.store.web_export('exports/web'),dest)
        self.assertEqual(self.store.query(),before)
        for entry in manifest['files']:
            self.assertEqual(digest(self.store.read(dest/entry['path'])),entry['sha256'])
        self.assertFalse(list(dest.rglob('*.pdf')))

    def test_export_does_not_fallback_when_formal_is_corrupt(self):
        self.store.promote(*self.prepare())
        self.assertTrue(hasattr(self.store,'web_export'))
        (self.root/'releases/current.json').write_text('{}')
        with self.assertRaises((SafetyError,KeyError)):
            self.store.web_export('exports/web')
        self.assertFalse((self.root/'exports/web').exists())

    def test_export_rejects_external_and_linked_outputs(self):
        self.assertTrue(hasattr(self.store,'web_export'))
        for path in ('../outside','/Users/miaohuanjoy/Desktop/joy-m2-ai-database-current/exports/web','data/web'):
            with self.assertRaises(SafetyError): self.store.web_export(path)
        (self.root/'exports').mkdir()
        (self.root/'exports/link').symlink_to(self.root/'data')
        with self.assertRaises(SafetyError): self.store.web_export('exports/link/web')

    def test_joy_teaching_view_preserves_original_and_corrected_answers(self):
        # Catches accidentally presenting the known-wrong source answer as Joy's answer.
        self.review = lambda b,s: test_errata.ErrataTests.review(self,b,s)
        b,scope,qid = test_errata.ErrataTests.prepared(self)
        for label,obj in [('errata',b),('scope',scope),('review',self.review(b,scope))]:
            self.store.write('data/staging/web-'+label+'.json',encode(obj))
        self.store.accept('data/staging/web-errata.json','data/staging/web-review.json','data/staging/web-scope.json')
        dest = self.store.web_export('exports/joy')
        d = self.store.json(dest/'questions.json')
        q = next(q for q in d['records'] if q['question_id']==qid)
        self.assertEqual(q['question_text_raw'],'SYNTHETIC held original')
        self.assertEqual(q['teaching_question_text'],'SYNTHETIC Joy corrected question')
        self.assertEqual(q['teaching_solution']['text'],'SYNTHETIC corrected full derivation')
        self.assertEqual(d['provenance'][qid]['answers'][0]['text'],'2')
        self.assertEqual(q['publication_status'],'candidate')
        self.assertEqual(self.store.json(dest/'manifest.json')['formal_questions'],0)
        (dest/'questions.json').write_text('changed snapshot')
        with self.assertRaises(SafetyError): self.store.web_export('exports/joy')

    def test_auxiliary_answer_image_uses_verified_pdf_page_without_local_path(self):
        # A transcription crop path must not leak or be blindly copied; the bound source page is complete.
        bp,rp,b=self.fixture();qid=b['records'][0]['question_id'];a=b['provenance'][qid]['answers'][0]
        pixels=b'\x89PNG\r\n\x1a\nSYNTHETIC answer page';sha=digest(pixels);ref=f'data/raw/{sha}.png'
        self.store.write(ref,pixels)
        a['text']='2; '+r'\includegraphics[width=3cm]{'+str(self.root/'data/staging/aux.png')+'}'
        original=a['text']
        a['assets']=[{'reference':ref,'sha256':sha,'source_sha256':a['sha256'],'pdf_page':1}]
        self.store.write(bp,encode(b),replace=True)
        review=self.store.json(rp);review['batch_sha256']=digest(encode(b));self.store.write(rp,encode(review),replace=True)
        self.store.accept(bp,rp)
        dest=self.store.web_export('exports/aux')
        exported=self.store.json(dest/'questions.json')['provenance'][qid]['answers'][0]
        self.assertNotIn('/Users/',exported['text'])
        self.assertIn('assets/'+sha+'.png',exported['text'])
        self.assertIn('2;',exported['text'])
        self.assertIn('export_transcription_note',exported)
        self.assertEqual(self.store.query('candidate')['provenance'][qid]['answers'][0]['text'],original)
