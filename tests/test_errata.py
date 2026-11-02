import copy
import unittest
import test_core
from pypdf import PdfWriter
from joy_m1.core import Store,encode,digest,MATHKING_INTEGRATION_FILES

class ErrataTests(unittest.TestCase):
    setUp=test_core.StoreTests.setUp
    tearDown=test_core.StoreTests.tearDown
    fixture=test_core.StoreTests.fixture

    def prepared(self, quick_drill=False):
        _,_,batch=self.fixture();entries=[]
        names=[p.name for p in self.files] if quick_drill else MATHKING_INTEGRATION_FILES
        for name in names:
            p=self.inbox/name
            if quick_drill:
                entries.append(self.store.register(p));continue
            w=PdfWriter();w.add_blank_page(width=100,height=100)
            w.add_metadata({'/Title':'SYNTHETIC '+name})
            with p.open('wb') as f:w.write(f)
            entries.append(self.store.register(p))
        source='m1qd' if quick_drill else 'm1mk'
        part=source+'-ch05';one=part+'-000001';two=part+'-000002'
        batch['source'].update(source_id=source,source_title='M1 Quick Drill' if quick_drill else '數學王 M1')
        batch['part'].update(source_id=source,source_part_id=part,part_order=5,file_name=entries[0]['file_name'],file_sha256=entries[0]['sha256'])
        old=batch['records'][0]['question_id'];batch['records'][0].update(question_id=one,source_id=source,source_part_id=part)
        batch['provenance'][one]=batch['provenance'].pop(old);batch['provenance'][one]['answers'][0]['sha256']=entries[1]['sha256']
        full=copy.deepcopy(batch);q=copy.deepcopy(full['records'][0]);q.update(question_id=two,question_text_raw='SYNTHETIC held original',status='review_needed')
        full['records'].append(q);full['provenance'][two]=copy.deepcopy(full['provenance'][one])
        scope=self.store.json('config/intake-scope.json');scope.update(expected_files=list(names),source_hashes={e['file_name']:e['sha256'] for e in entries},source_part_id=part,question_ids=[one,two],candidate_question_ids=[one],held_question_ids=[two],held_reasons={two:'SYNTHETIC source error'})
        review=self.review(batch,scope)
        for name,obj in [('base',batch),('base-scope',scope),('base-review',review),('originals',full)]:self.store.write('data/staging/'+name+'.json',encode(obj))
        package=self.store.accept('data/staging/base.json','data/staging/base-review.json','data/staging/base-scope.json')
        new=copy.deepcopy(full);new['records']=[copy.deepcopy(q)];new['provenance']={two:copy.deepcopy(full['provenance'][two])}
        new['records'][0].update(status='reviewed',tags=['joy_erratum'],question_text_normalized='SYNTHETIC Joy corrected question')
        new['provenance'][two]['independent_solution']={'kind':'joy_corrected_solution','text':'SYNTHETIC corrected full derivation','author':'synthetic-extractor','not_official':True}
        new['provenance'][two]['erratum']={'kind':'joy_local_erratum_v1','reason':'SYNTHETIC wrong answer','basis':'SYNTHETIC arithmetic proof','correction_summary':'SYNTHETIC repaired answer','original_record_sha256':digest(encode(q)),'original_provenance_sha256':digest(encode(full['provenance'][two])),'not_publisher_erratum':True}
        scope.update(candidate_question_ids=[two],previously_accepted_question_ids=[one],held_question_ids=[],held_reasons={},supplement_of={'package_path':str(package.relative_to(self.root)),'package_sha256':digest(package.read_bytes()),'all_records_path':'data/staging/originals.json','all_records_sha256':digest(encode(full))})
        return new,scope,two

    def review(self,b,s):
        r=self.store.json('data/staging/review.json');r.update(batch_sha256=digest(encode(b)),scope_sha256=digest(encode(s)));return r

    def check(self,b,s):return self.store._validate(encode(b),encode(s),encode(self.review(b,s)))

    def test_held_supplement_preserves_originals_and_restores(self):
        b,s,qid=self.prepared();r=self.check(b,s);self.assertTrue(r['can_accept'],r)
        for name,obj in [('errata',b),('errata-scope',s),('errata-review',self.review(b,s))]:self.store.write('data/staging/'+name+'.json',encode(obj))
        args=('data/staging/errata.json','data/staging/errata-review.json','data/staging/errata-scope.json')
        self.assertEqual(self.store.accept(*args),self.store.accept(*args))
        self.assertEqual(self.store.query('candidate')['complete_questions'],2)
        self.assertEqual(self.store.query('candidate',qid)['records'][0]['question_text_raw'],'SYNTHETIC held original')
        backup=self.store.backup('errata');restored=self.store.restore(backup,'errata')
        self.assertEqual(Store(restored).query('candidate'),self.store.query('candidate'))

    def test_quick_drill_bound_supplement_and_source_isolation(self):
        b,s,qid=self.prepared(quick_drill=True)
        result=self.check(b,s);self.assertTrue(result['can_accept'],result)
        for name,obj in [('qd',b),('qd-scope',s),('qd-review',self.review(b,s))]:
            self.store.write('data/staging/'+name+'.json',encode(obj))
        args=('data/staging/qd.json','data/staging/qd-review.json','data/staging/qd-scope.json')
        self.assertEqual(self.store.accept(*args),self.store.accept(*args))
        self.assertEqual(self.store.query('candidate')['complete_questions'],2)
        for source in ('m2qd','unknown','m1mk'):
            changed=copy.deepcopy(b);changed['source']['source_id']=source
            self.assertFalse(self.check(changed,s)['can_accept'])

    def test_forged_or_unbound_correction_rejected(self):
        b,s,qid=self.prepared()
        mutations=[lambda b,s:b['records'][0].update(question_text_raw='changed original'),
            lambda b,s:b['provenance'][qid]['answers'][0].update(text='forged source'),
            lambda b,s:b['provenance'][qid].pop('erratum'),
            lambda b,s:b['provenance'][qid].update(independent_solution=None),
            lambda b,s:s.update(previously_accepted_question_ids=[]),
            lambda b,s:s['supplement_of'].update(all_records_sha256='0'*64),
            lambda b,s:s['supplement_of'].update(package_sha256='0'*64),
            lambda b,s:b['records'][0].update(question_text_normalized=None)]
        for mutate in mutations:
            bb,ss=copy.deepcopy(b),copy.deepcopy(s);mutate(bb,ss)
            self.assertFalse(self.check(bb,ss)['can_accept'])

    def test_false_alarm_resolution_preserves_every_original_content_field(self):
        from joy_m1.core import SafetyError
        b,s,qid=self.prepared()
        original=self.store.json('data/staging/originals.json')
        q=copy.deepcopy(original['records'][1]);q['status']='reviewed'
        p=copy.deepcopy(original['provenance'][qid])
        p['review_resolution']={'kind':'source_verified_without_revision',
            'original_record_sha256':digest(encode(original['records'][1])),
            'original_provenance_sha256':digest(encode(original['provenance'][qid])),
            'reason':'SYNTHETIC suspected sign error disproved',
            'evidence':'SYNTHETIC full-size source page confirms original positive sign'}
        b['records']=[q];b['provenance']={qid:p}
        self.assertTrue(self.check(b,s)['can_accept'],self.check(b,s))
        for mutate in (lambda bb:bb['records'][0].update(question_text_raw='tampered'),
                       lambda bb:bb['records'][0].update(question_text_normalized='new content'),
                       lambda bb:bb['provenance'][qid]['answers'][0].update(text='changed answer'),
                       lambda bb:bb['provenance'][qid]['review_resolution'].update(original_record_sha256='0'*64),
                       lambda bb:bb['provenance'][qid]['review_resolution'].update(evidence='')):
            bad=copy.deepcopy(b);mutate(bad)
            self.assertFalse(self.check(bad,s)['can_accept'])
        for name,obj in [('resolved',b),('resolved-scope',s),('resolved-review',self.review(b,s))]:
            self.store.write('data/staging/'+name+'.json',encode(obj))
        args=('data/staging/resolved.json','data/staging/resolved-review.json','data/staging/resolved-scope.json')
        self.assertEqual(self.store.accept(*args),self.store.accept(*args))
        result=self.store.query('candidate',qid)
        self.assertNotIn('joy_erratum',result['records'][0]['tags'])
        self.assertEqual(result['provenance'][qid]['answers'],original['provenance'][qid]['answers'])
