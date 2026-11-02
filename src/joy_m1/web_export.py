"""Portable read-only content snapshot; never promotes candidates or copies PDFs."""
import copy
from pathlib import Path
import re
from .core import SafetyError, digest, encode

IMAGE_REF = re.compile(r'data/raw/[a-f0-9]{64}\.(?:png|jpg|jpeg)\b')


def export(store, output):
    destination = store.path(output, write=True)
    if not destination.is_relative_to(store.root/'exports') or destination == store.root/'exports':
        raise SafetyError('Web export requires a directory under exports/')
    with store.lock():
        # Both queries must pass their original source/review/release contracts.
        candidate = store.query('candidate')
        formal = store.query()
        records = {q['question_id']:copy.deepcopy(q) for q in candidate['records']}
        provenance = copy.deepcopy(candidate['provenance'])
        parts = copy.deepcopy(candidate.get('source_parts', {}))
        formal_ids = {q['question_id'] for q in formal['records']}
        for q in formal['records']:
            qid = q['question_id']
            if qid in records and (records[qid] != q or provenance[qid] != formal['provenance'][qid]):
                raise SafetyError('Formal/candidate content conflict: '+qid)
            records[qid] = copy.deepcopy(q)
            provenance[qid] = copy.deepcopy(formal['provenance'][qid])
        parts.update(formal.get('source_parts', {}))
        for qid,q in records.items():
            q['publication_status'] = 'formal' if qid in formal_ids else 'candidate'
            corrected = 'joy_erratum' in q['tags']
            solution = provenance[qid].get('independent_solution')
            if corrected and (not q.get('question_text_normalized') or not solution):
                raise SafetyError('Joy revision lacks teaching text/solution: '+qid)
            q['teaching_question_text'] = q['question_text_normalized'] if corrected else q['question_text_raw']
            q['teaching_solution'] = solution
        # Auxiliary transcription crops are not source bindings. In the portable answer
        # view replace their local-only LaTeX links with the already verified PDF page images.
        auxiliary_image = re.compile(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}')
        for prov in provenance.values():
            for answer in prov['answers']:
                def source_page(match):
                    path = match.group(1)
                    if not path.startswith(str(store.root/'data/staging')+'/'):
                        return match.group(0)
                    pages = answer.get('assets', [])
                    if not pages:
                        raise SafetyError('Local auxiliary answer image has no verified source page')
                    answer['export_transcription_note'] = 'Local auxiliary crop links are replaced by the complete verified source answer page images; original local records are unchanged.'
                    return '\n'+'\n'.join(f'![原答案PDF第{a["pdf_page"]}頁]({a["reference"]})' for a in pages)+'\n'
                answer['text'] = auxiliary_image.sub(source_page, answer['text'])
        payload = {'format':'joy-m1-web-content-v1','subject':'M1','default_publication_status':'formal',
                   'records':[records[k] for k in sorted(records)],'provenance':provenance,'source_parts':parts}
        serialized = encode(payload).decode()
        files = {}
        for ref in sorted(set(IMAGE_REF.findall(serialized))):
            data = store.read(ref); name = Path(ref).name
            if digest(data) != name.split('.')[0]:
                raise SafetyError('Portable image identity mismatch: '+ref)
            if not (data.startswith(b'\x89PNG\r\n\x1a\n') or data.startswith(b'\xff\xd8\xff')):
                raise SafetyError('Only PNG/JPEG images may enter web content')
            portable = 'assets/'+name
            files[portable] = data
            serialized = serialized.replace(ref, portable)
        if 'data/raw/' in serialized:
            raise SafetyError('Unresolved raw file reference in web content')
        if '/Users/' in serialized or '/home/' in serialized:
            raise SafetyError('Local absolute path in web content requires review')
        files['questions.json'] = serialized.encode()
        source_hashes = {p['file_sha256'] for p in parts.values()}
        for prov in provenance.values():
            source_hashes.update(a['sha256'] for a in prov['answers'])
        source_entries = [{k:e[k] for k in ('file_name','sha256','page_count','role')}
                          for e in store.registry() if e['sha256'] in source_hashes]
        if {e['sha256'] for e in source_entries} != source_hashes:
            raise SafetyError('Portable source identity missing')
        files['sources.json'] = encode(source_entries)
        manifest = {'format':'joy-m1-web-content-v1','subject':'M1',
                    'complete_questions':len(records),'formal_questions':len(formal_ids),
                    'unpublished_candidate_questions':len(records)-len(formal_ids),
                    'subquestion_labels':sum(len(q['subquestion_labels']) for q in records.values()),
                    'default_publication_status':'formal','formal_release_digest':formal.get('release_digest'),
                    'raw_pdfs_included':False,'source_page_images_may_contain_answers':True,
                    'files':[{'path':p,'sha256':digest(data),'bytes':len(data)} for p,data in sorted(files.items())]}
        files['manifest.json'] = encode(manifest)
        # Validate all destination paths and existing bytes before writing any file.
        for name,data in files.items():
            path = store.path(destination/name, write=True)
            if path.exists() and store.read(path) != data:
                raise SafetyError('Use a new export directory; snapshot differs')
        if destination.exists():
            existing = {str(p.relative_to(destination)) for p in destination.rglob('*') if p.is_file()}
            if existing-set(files): raise SafetyError('Unexpected files in export destination')
        for name,data in files.items(): store.write(destination/name,data)
        return destination
