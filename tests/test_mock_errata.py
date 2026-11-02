"""Bound corrections for synthetic school mocks preserve original evidence."""
import copy
import unittest

import test_errata
import test_mock_papers
from joy_m1.core import encode, digest


class MockErrataTests(unittest.TestCase):
    setUp = test_mock_papers.MockPaperTests.setUp
    tearDown = test_mock_papers.MockPaperTests.tearDown
    fixture = test_mock_papers.MockPaperTests.fixture
    paper_fixture = test_mock_papers.MockPaperTests.paper_fixture
    mock_fixture = test_mock_papers.MockPaperTests.mock_fixture
    review = test_errata.ErrataTests.review
    check = test_errata.ErrataTests.check

    def prepared(self):
        _, _, batch = self.mock_fixture()
        one = batch['records'][0]['question_id']
        two = 'm1mock-dbs-ch2022-000002'
        original = copy.deepcopy(batch)
        held = copy.deepcopy(batch['records'][0])
        held.update(question_id=two, source_question_number='2',
                    question_text_raw='SYNTHETIC held mock original', status='review_needed')
        original['records'].append(held)
        original['provenance'][two] = copy.deepcopy(batch['provenance'][one])
        scope = self.store.json('config/intake-scope.json')
        scope.update(question_ids=[one, two], candidate_question_ids=[one],
                     held_question_ids=[two], held_reasons={two: 'SYNTHETIC wrong source answer'})
        for name, obj in [('base', batch), ('base-scope', scope),
                          ('base-review', self.review(batch, scope)), ('originals', original)]:
            self.store.write('data/staging/' + name + '.json', encode(obj))
        package = self.store.accept('data/staging/base.json', 'data/staging/base-review.json',
                                    'data/staging/base-scope.json')
        new = copy.deepcopy(original)
        new['records'] = [copy.deepcopy(held)]
        new['provenance'] = {two: copy.deepcopy(original['provenance'][two])}
        new['records'][0].update(status='reviewed', tags=['joy_erratum'],
                                question_text_normalized='SYNTHETIC corrected mock question')
        new['provenance'][two]['independent_solution'] = {
            'kind': 'joy_corrected_solution', 'text': 'SYNTHETIC corrected derivation',
            'author': 'synthetic-extractor', 'not_official': True}
        new['provenance'][two]['erratum'] = {
            'kind': 'joy_local_erratum_v1', 'reason': 'SYNTHETIC wrong source answer',
            'basis': 'SYNTHETIC arithmetic proof', 'correction_summary': 'SYNTHETIC correction',
            'original_record_sha256': digest(encode(held)),
            'original_provenance_sha256': digest(encode(original['provenance'][two])),
            'not_publisher_erratum': True}
        scope.update(candidate_question_ids=[two], previously_accepted_question_ids=[one],
                     held_question_ids=[], held_reasons={}, supplement_of={
                         'package_path': str(package.relative_to(self.root)),
                         'package_sha256': digest(package.read_bytes()),
                         'all_records_path': 'data/staging/originals.json',
                         'all_records_sha256': digest(encode(original))})
        return new, scope, two

    def test_bound_held_mock_correction_accepts_idempotently(self):
        batch, scope, qid = self.prepared()
        result = self.check(batch, scope)
        self.assertTrue(result['can_accept'], result)
        for name, obj in [('errata', batch), ('errata-scope', scope),
                          ('errata-review', self.review(batch, scope))]:
            self.store.write('data/staging/' + name + '.json', encode(obj))
        args = ('data/staging/errata.json', 'data/staging/errata-review.json',
                'data/staging/errata-scope.json')
        self.assertEqual(self.store.accept(*args), self.store.accept(*args))
        result = self.store.query('candidate', qid)
        self.assertEqual(result['records'][0]['question_text_raw'], 'SYNTHETIC held mock original')
        self.assertEqual(result['records'][0]['question_text_normalized'], 'SYNTHETIC corrected mock question')
        self.assertEqual(result['provenance'][qid]['answers'][0]['text'], '2')
        self.assertEqual(self.store.query('candidate')['complete_questions'], 2)
        self.assertEqual(self.store.query()['status'], 'no_formal_release')

    def test_unlisted_source_pair_and_wrong_year_are_rejected(self):
        batch, scope, _ = self.prepared()
        changes = [lambda b, s: b['source'].update(source_id='m1mock-unknown'),
                   lambda b, s: b['source'].update(publication_year=2021),
                   lambda b, s: s.update(expected_files=['DBS 2023 M1 Mock.pdf', 'DBS 2023 MS.pdf']),
                   lambda b, s: s.update(expected_files=['DBS 2021 G12 M1 Mock Que - Tommy Cha.pdf',
                                                        'DBS 2021 G12 M1 Mock ANS - Tommy Cha.pdf'])]
        for change in changes:
            b, s = copy.deepcopy(batch), copy.deepcopy(scope)
            change(b, s)
            self.assertFalse(self.check(b, s)['can_accept'])

    def test_original_source_provenance_and_binding_tamper_rejected(self):
        batch, scope, qid = self.prepared()
        changes = [lambda b, s: b['records'][0].update(question_text_raw='forged'),
                   lambda b, s: b['provenance'][qid]['answers'][0].update(text='forged'),
                   lambda b, s: b['provenance'][qid]['answers'][0].update(sha256='0' * 64),
                   lambda b, s: b['provenance'][qid]['erratum'].update(original_provenance_sha256='0' * 64),
                   lambda b, s: s['supplement_of'].update(package_sha256='0' * 64),
                   lambda b, s: s['supplement_of'].update(all_records_sha256='0' * 64)]
        for change in changes:
            b, s = copy.deepcopy(batch), copy.deepcopy(scope)
            change(b, s)
            self.assertFalse(self.check(b, s)['can_accept'])

    def test_previously_accepted_identity_cannot_be_revised(self):
        batch, scope, qid = self.prepared()
        one = scope['previously_accepted_question_ids'][0]
        batch['records'][0]['question_id'] = one
        batch['provenance'][one] = batch['provenance'].pop(qid)
        scope.update(candidate_question_ids=[one], previously_accepted_question_ids=[],
                     held_question_ids=[qid], held_reasons={qid: 'SYNTHETIC still held'})
        self.assertFalse(self.check(batch, scope)['can_accept'])
