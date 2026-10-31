import copy
import hashlib
import json
import os
from pathlib import Path
import tempfile
import unittest
from pypdf import PdfWriter

from joy_m1.core import Store, ROOT, SafetyError, digest


class StoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=ROOT / 'data/test-runs')
        self.root = Path(self.tmp.name)
        (self.root / 'config').mkdir()
        for name in ('question.schema.json', 'taxonomy.json', 'intake-scope.json'):
            (self.root / 'config' / name).write_bytes((ROOT / 'config' / name).read_bytes())
        self.store = Store(self.root)
        self.inbox = self.root / 'data/inbox'
        self.inbox.mkdir(parents=True)
        self.files = []
        for name in ('M1 Quick Drill-定积分题目.pdf', '定积分答案1.pdf', '定积分答案2.pdf'):
            path = self.inbox / name
            writer = PdfWriter(); writer.add_blank_page(width=100, height=100)
            writer.add_metadata({'/Title': name})
            with path.open('wb') as f: writer.write(f)
            self.files.append(path)

    def tearDown(self):
        self.tmp.cleanup()

    def fixture(self):
        registrations = [self.store.register(p) for p in self.files]
        q = dict(schema_version='0.3.0', question_id='m1qd-ch99-000001', source_id='m1qd',
                 source_part_id='m1qd-ch99', source_chapter='SYNTHETIC',
                 canonical_chapter_id='m1-ca-08-definite-integration-and-applications',
                 pdf_page_start=1, pdf_page_end=1, printed_page_start=None, printed_page_end=None,
                 source_question_number='1', question_text_raw='SYNTHETIC 1. (a) Evaluate 1+1.',
                 question_text_normalized=None, subquestion_labels=['(a)'], assets=[],
                 status='reviewed', topic_ids=[], difficulty=None, tags=[], answer=None, solution=None)
        batch = {'subject': 'M1', 'source': {'source_id': 'm1qd', 'subject': 'M1', 'source_title':'M1 Quick Drill',
                 'source_type':'textbook', 'edition':None, 'publisher':None, 'publication_year':None,
                 'language':'mul', 'notes':'SYNTHETIC fixture'},
                 'part': {'source_part_id': 'm1qd-ch99', 'source_id': 'm1qd', 'part_order': 99,
                          'source_chapter': 'SYNTHETIC', 'file_sha256': registrations[0]['sha256'], 'page_count': 1,
                          'file_name': self.files[0].name, 'notes':None},
                 'records': [q], 'provenance': {q['question_id']: {
                     'answers': [{'kind': 'source_final_answer', 'text': '2',
                                  'sha256': registrations[1]['sha256'], 'pdf_page': 1}],
                     'assets': {}, 'independent_solution': None, 'adaptations': [],
                     'joy_topics': [], 'marks': None}}, 'transcriber': 'synthetic-extractor'}
        scope = {'subject':'M1','authorization_type':'delegated_candidate_execution','status':'ready',
                 'expected_files':[p.name for p in self.files],
                 'source_hashes':{r['file_name']:r['sha256'] for r in registrations},
                 'question_ids':[q['question_id']], 'source_part_id':'m1qd-ch99','release_authorized':False}
        (self.root/'config/intake-scope.json').write_text(json.dumps(scope))
        batch_path = self.root/'data/staging/batch.json'; batch_path.parent.mkdir(exist_ok=True)
        batch_path.write_text(json.dumps(batch))
        review = {'kind':'independent_review','reviewer':'synthetic-reviewer','batch_sha256':digest(batch_path.read_bytes()),
                  'scope_sha256':digest((self.root/'config/intake-scope.json').read_bytes()),
                  'findings':[], 'checks':{k:True for k in ('mapping','boundaries','subquestions','math','assets','answers','printed_pages','reading_order')}}
        review_path = self.root/'data/staging/review.json'; review_path.write_text(json.dumps(review))
        return batch_path, review_path, batch

    def test_partition_preserves_ids_and_rejects_hidden_or_held_records(self):
        b,r,batch=self.fixture()
        first=batch['records'][0]['question_id']; second='m1qd-ch99-000002'
        batch['records'][0]['question_id']=second
        batch['provenance'][second]=batch['provenance'].pop(first)
        b.write_text(json.dumps(batch))
        scope_path=self.root/'config/intake-scope.json'
        scope=json.loads(scope_path.read_text())
        scope.update(question_ids=[first,second], candidate_question_ids=[second],
                     held_question_ids=[first], held_reasons={first:'SYNTHETIC unresolved source condition'})
        def check(value):
            scope_path.write_text(json.dumps(value))
            review=json.loads(r.read_text())
            review.update(batch_sha256=digest(b.read_bytes()),scope_sha256=digest(scope_path.read_bytes()))
            r.write_text(json.dumps(review))
            return self.store.validate(b,r)['can_accept']
        self.assertTrue(check(scope))
        for field,value in [('held_question_ids',[]),('held_reasons',{}),
                            ('candidate_question_ids',[first,second]),
                            ('question_ids',[second,first]),('question_ids',[second])]:
            bad=copy.deepcopy(scope); bad[field]=value
            self.assertFalse(check(bad),field)
        self.assertTrue(check(scope))
        self.store.accept(b,r); self.store.accept(b,r)
        self.assertEqual(self.store.query('candidate')['records'][0]['question_id'],second)

    def test_two_chapters_preserve_old_package_and_reject_cross_source(self):
        b,r,batch=self.fixture(); old=self.store.accept(b,r); old_bytes=old.read_bytes()
        names=['M1 Quick Drill-求导法的应用.pdf','quick Drill-求导法的应用MSM1_CH03_SOL.pdf','quickdrill-求导法的应用乙部MS-M1_CH_B1_SOL.pdf']
        entries=[]
        for name in names:
            path=self.inbox/name; writer=PdfWriter(); writer.add_blank_page(width=200,height=100)
            writer.add_metadata({'/Title':'SYNTHETIC '+name})
            with path.open('wb') as f:writer.write(f)
            try: entries.append(self.store.register(path))
            except SafetyError as exc:self.fail('Authorized second chapter rejected: '+str(exc))
        new=copy.deepcopy(batch); old_id=new['records'][0]['question_id']; qid='m1qd-ch98-000001'
        new['part'].update(source_part_id='m1qd-ch98',part_order=98,file_sha256=entries[0]['sha256'],file_name=names[0])
        new['records'][0].update(question_id=qid,source_part_id='m1qd-ch98')
        new['provenance'][qid]=new['provenance'].pop(old_id)
        new['provenance'][qid]['answers'][0]['sha256']=entries[1]['sha256']
        scope=json.loads((self.root/'config/intake-scope.json').read_text())
        scope.update(expected_files=names,source_hashes={e['file_name']:e['sha256'] for e in entries},question_ids=[qid],source_part_id='m1qd-ch98')
        sp=self.root/'config/new-scope.json'; sp.write_text(json.dumps(scope)); b.write_text(json.dumps(new))
        review=json.loads(r.read_text());review.update(batch_sha256=digest(b.read_bytes()),scope_sha256=digest(sp.read_bytes()));r.write_text(json.dumps(review))
        self.assertTrue(self.store.validate(b,r,scope_path=sp)['can_accept'])
        self.store.accept(b,r,scope_path=sp); self.store.accept(b,r,scope_path=sp)
        self.assertEqual(self.store.query('candidate')['complete_questions'],2)
        self.assertEqual(old.read_bytes(),old_bytes)
        self.assertFalse(self.store.validate(b,r)['can_accept'])
        new['provenance'][qid]['answers'][0]['sha256']=batch['provenance'][old_id]['answers'][0]['sha256']
        b.write_text(json.dumps(new));review['batch_sha256']=digest(b.read_bytes());r.write_text(json.dumps(review))
        self.assertFalse(self.store.validate(b,r,scope_path=sp)['can_accept'])
        unknown=self.inbox/'unknown.pdf';unknown.write_bytes(self.files[0].read_bytes())
        with self.assertRaises(SafetyError):self.store.register(unknown)

    def test_boundary_rejects_external_m2_and_parent(self):
        for p in ('/Users/miaohuanjoy/Desktop/joy-m2-ai-database-current/out.json', '/tmp/m1-out.json', '../escape.json'):
            with self.subTest(p=p), self.assertRaises(SafetyError): self.store.export(p, 'candidate')
        with self.assertRaises(SafetyError): Store(Path('/tmp'))

    def test_symlink_and_hardlink_rejected(self):
        link = self.inbox/'link.pdf'; link.symlink_to(self.files[0])
        with self.assertRaises(SafetyError): self.store.register(link)
        link.unlink(); os.link(self.files[0], link)
        with self.assertRaises(SafetyError): self.store.register(self.files[0])

    def test_registration_idempotent_and_raw_byte_identity(self):
        first = self.store.register(self.files[0]); second = self.store.register(self.files[0])
        self.assertEqual(first, second)
        self.assertEqual(len(self.store.registry()), 1)
        self.assertEqual((self.root/first['raw_path']).read_bytes(), self.files[0].read_bytes())
        self.assertEqual(first['page_count'], 1)

    def test_source_changed_does_not_replace_identity(self):
        self.store.register(self.files[0]); self.files[0].write_bytes(self.files[1].read_bytes())
        with self.assertRaises(SafetyError): self.store.register(self.files[0])
        self.assertEqual(len(self.store.registry()), 1)

    def test_no_formal_fallback_and_readonly(self):
        b,r,_ = self.fixture(); self.store.accept(b,r)
        before = {str(p):p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        result = self.store.query()
        self.assertEqual(result['status'], 'no_formal_release')
        self.assertEqual(result['records'], [])
        self.assertEqual(before, {str(p):p.read_bytes() for p in self.root.rglob('*') if p.is_file()})

    def test_candidate_idempotent_trace_and_export(self):
        b,r,_ = self.fixture()
        self.assertTrue(self.store.validate(b,r)['can_accept'])
        self.store.accept(b,r); self.store.accept(b,r)
        result = self.store.query('candidate')
        self.assertEqual(result['complete_questions'], 1)
        self.assertEqual(result['subquestions'], 1)
        self.assertEqual(result['records'][0]['question_id'], 'm1qd-ch99-000001')
        self.assertEqual(result['source_parts']['m1qd-ch99']['file_sha256'],hashlib.sha256(self.files[0].read_bytes()).hexdigest())
        self.assertEqual(result['provenance']['m1qd-ch99-000001']['answers'][0]['text'], '2')
        p = self.store.export('exports/questions.json', 'candidate')
        self.assertEqual(json.loads(p.read_text())['complete_questions'],1)
        with self.assertRaises(SafetyError): self.store.export('releases/current.json', 'candidate')

    def test_gate_empty_scope_missing_review_and_stale_review(self):
        b,r,batch = self.fixture()
        self.assertFalse(self.store.validate(b)['can_accept'])
        batch['records'][0]['question_text_raw'] += ' Changed.'
        b.write_text(json.dumps(batch))
        self.assertFalse(self.store.validate(b,r)['can_accept'])
        with self.assertRaises(SafetyError): self.store.accept(b,r)
        (self.root/'config/intake-scope.json').write_bytes((ROOT/'config/intake-scope.json').read_bytes())
        self.assertFalse(self.store.validate(b,r)['can_accept'])

    def test_bad_schema_page_id_and_unknown_asset_are_rejected(self):
        b,r,batch = self.fixture()
        for field,value in [('pdf_page_end',2),('question_id','m1qd-ch01-000001'),('difficulty','invented'),('question_text_raw','')]:
            bad=copy.deepcopy(batch); bad['records'][0][field]=value; b.write_text(json.dumps(bad))
            self.assertTrue(self.store.validate(b,r)['errors'])
        bad=copy.deepcopy(batch); bad['records'][0]['assets']=[{'asset_type':'image','pdf_page':1,'reference':'missing.png'}]
        b.write_text(json.dumps(bad)); self.assertTrue(self.store.validate(b,r)['errors'])

    def test_source_tamper_detected_even_on_read(self):
        b,r,batch = self.fixture(); self.store.accept(b,r)
        entry=self.store.registry()[0]; (self.root/entry['raw_path']).write_bytes(b'tamper')
        with self.assertRaises(SafetyError): self.store.query('candidate')

    def test_image_binding_survives_export_and_detects_tamper(self):
        b,r,batch=self.fixture()
        image=self.root/'data/raw/synthetic-image.bin'; image.write_bytes(b'SYNTHETIC IMAGE')
        q=batch['records'][0]; q['assets']=[{'asset_type':'image','pdf_page':1,'reference':'data/raw/synthetic-image.bin'}]
        batch['provenance'][q['question_id']]['assets']={'data/raw/synthetic-image.bin':{
            'sha256':hashlib.sha256(b'SYNTHETIC IMAGE').hexdigest(), 'source_sha256':batch['part']['file_sha256']}}
        b.write_text(json.dumps(batch)); review=json.loads(r.read_text()); review['batch_sha256']=hashlib.sha256(b.read_bytes()).hexdigest(); r.write_text(json.dumps(review))
        self.store.accept(b,r)
        result=self.store.query('candidate')
        self.assertEqual(result['records'][0]['assets'][0]['pdf_page'],1)
        self.assertEqual(result['provenance'][q['question_id']]['assets']['data/raw/synthetic-image.bin']['source_sha256'],batch['part']['file_sha256'])
        image.write_bytes(b'changed')
        with self.assertRaises(SafetyError): self.store.query('candidate')

    def test_answer_range_and_image_binding(self):
        b,r,batch=self.fixture(); answer=batch['provenance']['m1qd-ch99-000001']['answers'][0]
        asset=self.root/'data/raw/answer-image.bin'; asset.write_bytes(b'SYNTHETIC ANSWER IMAGE')
        answer.update(pdf_page_end=1,assets=[{'reference':'data/raw/answer-image.bin',
            'sha256':digest(asset.read_bytes()),'source_sha256':answer['sha256'],'pdf_page':1}])
        def check():
            b.write_text(json.dumps(batch)); review=json.loads(r.read_text())
            review['batch_sha256']=digest(b.read_bytes()); r.write_text(json.dumps(review))
            return self.store.validate(b,r)['can_accept']
        self.assertTrue(check())
        answer['pdf_page_end']=2; self.assertFalse(check()); answer['pdf_page_end']=1
        answer['assets'][0]['source_sha256']='wrong'; self.assertFalse(check())
        answer['assets'][0]['source_sha256']=answer['sha256']; self.assertTrue(check())
        self.store.accept(b,r)
        asset.write_bytes(b'changed')
        with self.assertRaises(SafetyError): self.store.query('candidate')

    def test_same_reviewer_cannot_accept(self):
        b,r,batch=self.fixture(); review=json.loads(r.read_text()); review['reviewer']=batch['transcriber']; r.write_text(json.dumps(review))
        with self.assertRaises(SafetyError): self.store.accept(b,r)

    def test_export_parent_symlink_and_hardlink_are_rejected(self):
        directory=self.root/'exports'; directory.symlink_to(self.root/'data',target_is_directory=True)
        with self.assertRaises(SafetyError): self.store.export('exports/out.json','candidate')
        directory.unlink(); directory.mkdir(); os.link(self.files[0],directory/'out.json')
        with self.assertRaises(SafetyError): self.store.export('exports/out.json','candidate')
        self.assertEqual(self.files[0].read_bytes()[:5],b'%PDF-')

    def test_restore_traversal_rejected(self):
        self.fixture(); snapshot=self.store.backup('traversal')
        manifest=json.loads((snapshot/'manifest.json').read_text())
        manifest['files'][0]['path']='../../outside'
        (snapshot/'manifest.json').write_text(json.dumps(manifest))
        with self.assertRaises(SafetyError): self.store.restore(snapshot,'traversal')

    def test_missing_registry_blocks_candidate_read(self):
        b,r,_=self.fixture(); self.store.accept(b,r)
        (self.root/'data/state/registry.json').unlink()
        with self.assertRaises(SafetyError): self.store.query('candidate')

    def test_stored_review_findings_block_candidate_read(self):
        b,r,_=self.fixture(); candidate=self.store.accept(b,r)
        package=json.loads(candidate.read_text()); package['review']['checks']['math']=False
        package['review']['findings']=['unresolved formula']; candidate.write_text(json.dumps(package))
        with self.assertRaises(SafetyError): self.store.query('candidate')

    def test_accept_uses_exact_validated_snapshot(self):
        b,r,_=self.fixture()
        original=self.store.read; count=0
        def mutate_after_read(name):
            nonlocal count
            data=original(name)
            if self.store.path(name)==b:
                count+=1
                if count==1:
                    changed=json.loads(data); changed['records'][0]['question_text_raw']='CHANGED AFTER READ'
                    b.write_text(json.dumps(changed))
            return data
        self.store.read=mutate_after_read
        try:
            self.store.accept(b,r)
        except SafetyError:
            self.assertEqual(self.store.query('candidate')['complete_questions'],0)
        else:
            self.assertEqual(self.store.query('candidate')['records'][0]['question_text_raw'],'SYNTHETIC 1. (a) Evaluate 1+1.')

    def test_incomplete_logical_source_or_part_is_rejected(self):
        b,r,batch=self.fixture()
        for section,field in [('source','source_title'),('part','file_name')]:
            bad=copy.deepcopy(batch); del bad[section][field]; b.write_text(json.dumps(bad))
            review=json.loads(r.read_text()); review['batch_sha256']=digest(b.read_bytes()); r.write_text(json.dumps(review))
            self.assertFalse(self.store.validate(b,r)['can_accept'])

    def test_backup_restore_candidate_and_files_identical(self):
        b,r,_ = self.fixture(); self.store.accept(b,r)
        snapshot=self.store.backup('test-snapshot')
        recovered=self.store.restore(snapshot, 'test-restore')
        self.assertEqual(Store(recovered).query('candidate'), self.store.query('candidate'))
        for item in json.loads((snapshot/'manifest.json').read_text())['files']:
            self.assertEqual((snapshot/item['path']).read_bytes(), (recovered/item['path']).read_bytes())
        with self.assertRaises(SafetyError): self.store.restore(snapshot, 'test-restore')

    def test_backup_tamper_rejected_before_restore(self):
        b,r,_=self.fixture(); self.store.accept(b,r); snapshot=self.store.backup('bad')
        (snapshot/'data/staging/batch.json').write_text('{}')
        with self.assertRaises(SafetyError): self.store.restore(snapshot,'must-not-exist')
        self.assertFalse((self.root/'backups/restored/must-not-exist').exists())

if __name__ == '__main__': unittest.main()
