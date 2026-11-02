"""Bound local errata for previously held records; never replaces source text."""
from .core import MOCK_PAPERS, SafetyError, digest, encode


def originals(store, scope, batch):
    binding=scope['supplement_of']
    mock = MOCK_PAPERS.get(tuple(scope.get('expected_files', ())))
    authorized_mock = (mock is not None and batch['source']['source_id'] == mock[0]
                       and batch['source'].get('publication_year') == mock[2])
    if batch['source']['source_id'] not in ('m1mk','m1qd') and not authorized_mock:
        raise SafetyError('Errata intake requires authorized M1 textbook or exact school/year mock pair')
    paths=[binding['package_path'],binding['all_records_path']]
    if not paths[0].startswith('data/candidates/') or not paths[1].startswith('data/staging/'):
        raise SafetyError('Invalid errata evidence location')
    for path,key in zip(paths,('package_sha256','all_records_sha256')):
        if digest(store.read(path)) != binding[key]:
            raise SafetyError('Errata evidence bytes changed')
    package=store.json(paths[0]); original=store.json(paths[1])
    base_scope=package['scope']; base=package['batch']
    if 'supplement_of' in base_scope:
        raise SafetyError('Recursive errata supplements are not supported')
    # This checks the immutable package snapshots, sources and actual review contract.
    store._candidate_query([package])
    previous=[q['question_id'] for q in base['records']]
    if scope.get('previously_accepted_question_ids') != previous:
        raise SafetyError('Previously accepted partition differs from bound package')
    for key in ('source_part_id','question_ids','expected_files','source_hashes','record_kind','example_page_ranges'):
        if scope.get(key) != base_scope.get(key):
            raise SafetyError('Supplement changed original chapter/source scope')
    if (original['part'] != base['part'] or original['source'] != base['source']
        or batch['part'] != base['part'] or batch['source'] != base['source']
        or [q['question_id'] for q in original['records']] != scope['question_ids']
        or set(original['provenance']) != set(scope['question_ids'])):
        raise SafetyError('Original complete chapter evidence mismatch')
    records={q['question_id']:q for q in original['records']}
    for q in base['records']:
        if records[q['question_id']] != q or original['provenance'][q['question_id']] != base['provenance'][q['question_id']]:
            raise SafetyError('Original evidence changed previously accepted content')
    if not set(scope['candidate_question_ids']).issubset(base_scope.get('held_question_ids',[])):
        raise SafetyError('Errata may only intake previously held identities')
    return records, original['provenance']


def validate_record(q, prov, old, old_prov):
    if old['status'] != 'review_needed':
        raise SafetyError('Erratum original must be held for review')
    if 'review_resolution' in prov:
        expected=dict(old); expected['status']='reviewed'
        resolution=prov['review_resolution']
        if (q != expected or {k:v for k,v in prov.items() if k != 'review_resolution'} != old_prov
            or not isinstance(resolution,dict)
            or resolution.get('kind') != 'source_verified_without_revision'
            or resolution.get('original_record_sha256') != digest(encode(old))
            or resolution.get('original_provenance_sha256') != digest(encode(old_prov))
            or any(not isinstance(resolution.get(k),str) or not resolution[k].strip() for k in ('reason','evidence'))):
            raise SafetyError('Review resolution must preserve all original content and bind verification evidence')
        return
    expected=dict(old)
    expected.update(status='reviewed',tags=old['tags']+['joy_erratum'],
                    question_text_normalized=q['question_text_normalized'])
    if q != expected or not isinstance(q['question_text_normalized'],str) or not q['question_text_normalized'].strip():
        raise SafetyError('Erratum altered original identity/text or lacks corrected question')
    erratum=prov['erratum']; solution=prov['independent_solution']
    preserved={k:v for k,v in prov.items() if k not in ('erratum','independent_solution')}
    if preserved != {k:v for k,v in old_prov.items() if k != 'independent_solution'}:
        raise SafetyError('Erratum changed original source answers or provenance')
    if (erratum.get('kind') != 'joy_local_erratum_v1' or erratum.get('not_publisher_erratum') is not True
        or erratum.get('original_record_sha256') != digest(encode(old))
        or erratum.get('original_provenance_sha256') != digest(encode(old_prov))
        or any(not isinstance(erratum.get(k),str) or not erratum[k].strip()
               for k in ('reason','basis','correction_summary'))):
        raise SafetyError('Incomplete or unbound local erratum')
    if (not isinstance(solution,dict) or solution.get('kind') != 'joy_corrected_solution'
        or solution.get('not_official') is not True
        or any(not isinstance(solution.get(k),str) or not solution[k].strip() for k in ('text','author'))):
        raise SafetyError('Complete identified Joy correction solution required')
