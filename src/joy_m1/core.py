"""Guarded local storage. Immutable approved publication; no remote database or M2 fallback."""
import fcntl
import hashlib
import io
import json
import os
from pathlib import Path
import re
import stat
from contextlib import contextmanager
from uuid import uuid4

from jsonschema import Draft202012Validator
from pypdf import PdfReader

ROOT = Path('/Users/miaohuanjoy/Desktop/joy-m1-ai-database')
EXPECTED = ('M1 Quick Drill-定积分题目.pdf', '定积分答案1.pdf', '定积分答案2.pdf')
DIFFERENTIATION_FILES = ('M1 Quick Drill-求导法的应用.pdf', 'quick Drill-求导法的应用MSM1_CH03_SOL.pdf', 'quickdrill-求导法的应用乙部MS-M1_CH_B1_SOL.pdf')
MATHKING_INTEGRATION_FILES = ('数学M1王-不定积分及其应用.pdf', 'M1 数学王-不定积分及其应用 ch5_solution.pdf')
MATHKING_DIFFERENTIATION_FILES = ('数学M1王-求导法应用.pdf', 'M1 数学王-求导法的应用 ch4_solution (1).pdf')
PROBABILITY_FILES = ('M1 Quick Drill-进阶概率.pdf', '进阶概率MS-M1_CH06_SOL.pdf')
MATHKING_PROBABILITY_FILES = ('数学M1王 进阶概率章节.pdf', '数学王m1-进阶概率答案 ch7_solution.pdf')
MATHKING_DISCRETE_FILES = ('数学M1王 离散随机变量章节.pdf', '数学王m1-离散分布答案ch8_solution.pdf')
MATHKING_NORMAL_FILES = ('数学M1王 正态分布章节.pdf', '数学王M1-正态分布答案ch9_solution.pdf')
ESTIMATION_FILES = ('M1 Quick Drill-点估计与置信区间.pdf', '点估计与置信区间甲部-M1_CH08_SOL.pdf', '点估计和置信区间乙部MS-M1_CH_B4_SOL.pdf')
MATHKING_ESTIMATION_FILES = ('数学M1王 点估计和区间估计章节.pdf', '数学王m1点估计和区间估计课后题答案ch10_solution.pdf')
RANDOM_VARIABLE_FILES = ('M1 Quick Drill-随机变量.pdf', '随机变量-甲部-M1_CH07_SOL.pdf', '随机变量乙部MS-M1_CH_B3_SOL.pdf')
MATHKING_DEFINITE_FILES = ('数学M1王-定积分及其应用.pdf', '数学王m1-定积分及其应用答案ch6_solution.pdf')
SOURCE_SETS = (EXPECTED, DIFFERENTIATION_FILES, MATHKING_INTEGRATION_FILES, MATHKING_DIFFERENTIATION_FILES, PROBABILITY_FILES,
               MATHKING_PROBABILITY_FILES, MATHKING_DISCRETE_FILES, MATHKING_NORMAL_FILES, ESTIMATION_FILES, MATHKING_ESTIMATION_FILES, RANDOM_VARIABLE_FILES, MATHKING_DEFINITE_FILES)
SOURCE_IDENTITIES = {files: ('m1qd', 'M1 Quick Drill') if files in (EXPECTED, DIFFERENTIATION_FILES, PROBABILITY_FILES, ESTIMATION_FILES, RANDOM_VARIABLE_FILES)
                     else ('m1mk', '數學王 M1') for files in SOURCE_SETS}
PAST_PAPER_YEARS = {(f'{year}_M1.pdf', f'M1_{year}ms.pdf'): year for year in range(2012, 2026)}
SOURCE_SETS += tuple(PAST_PAPER_YEARS)
SOURCE_IDENTITIES.update({files: ('m1pp', 'HKDSE Mathematics M1 Past Papers') for files in PAST_PAPER_YEARS})
# Exact user-supplied school mock pairs; school/year identities never share PP IDs.
MOCK_PAPERS = {
    ('M1模拟卷wyk_2122_M1 - Nicole Lam.pdf', 'M1模拟卷MS-wyk_2122_M1_marking - Nicole Lam.pdf'): ('m1mock-wyk', 'M1 School Mock Papers (WYK)', 2022),
    ('BHJS_2122_paper1 - [6E08] HUI KA HIN SERGIO 許嘉軒.pdf', 'BHJS_2122_paper1_marking - [6E08] HUI KA HIN SERGIO 許嘉軒.pdf'): ('m1mock-bhjs', 'M1 School Mock Papers (BHJS)', 2022),
    ('DBS 2021 G12 M1 Mock Que - Tommy Cha.pdf', 'DBS 2021 G12 M1 Mock ANS - Tommy Cha.pdf'): ('m1mock-dbs', 'M1 School Mock Papers (DBS)', 2021),
    ('DBS 2022 G12 M1 Mock Exam - QUESTION - Tommy Cha.pdf', 'DBS 2022 G12 M1 Mock Exam - ANS - Tommy Cha.pdf'): ('m1mock-dbs', 'M1 School Mock Papers (DBS)', 2022),
    ('SJC_2021_Maths M1 Question.pdf', 'SJC_2021_Maths M1 Answer.pdf'): ('m1mock-sjc', 'M1 School Mock Papers (SJC)', 2021),
    ('SJC_2122_Maths M1 Question.pdf', 'SJC_2122_Maths M1 Answer.pdf'): ('m1mock-sjc', 'M1 School Mock Papers (SJC)', 2022),
    ('SMCC_2122_paper.pdf', 'SMCC_2122_marking.pdf'): ('m1mock-smcc', 'M1 School Mock Papers (SMCC)', 2022),
    ('hlmss_2223_maths m1 section A  - Jeff Yau.pdf', 'hlmss_2223_maths m1 section A answer - Jeff Yau.pdf'): ('m1mock-hlmss', 'M1 School Mock Papers (HLMSS)', 2023),
    ('olr_2122_M1_Paper1_Q - ng kenneth.pdf', 'olr_2122_M1_Paper1_A - ng kenneth.pdf'): ('m1mock-carmel', 'M1 School Mock Papers (CARMEL)', 2022),
    ('spc_1819_M1 - Nicole Lam.pdf', 'spc_1819_M1_marking - Nicole Lam.pdf'): ('m1mock-spc', 'M1 School Mock Papers (SPC)', 2019),
    ('模拟卷2/Canossa_M1_question paper.pdf', '模拟卷2/Canossa_M1_marking.pdf'): ('m1mock-canossa', 'M1 School Mock Papers (Canossa College)', 2022),
    ('模拟卷2/2122F6M1SectionAQAB.pdf', '模拟卷2/2122F6M1SectionAMS.pdf'): ('m1mock-spc', 'M1 School Mock Papers (SPC)', 2022),
    ('模拟卷2/2122F6M1SectionBQAB.pdf', '模拟卷2/2122F6M1SectionBMS.pdf'): ('m1mock-spc', 'M1 School Mock Papers (SPC)', 2022),
    ('模拟卷2/12_2016-17_HYE_S6_Math_M1_Q.pdf', '模拟卷2/12_2016-17_HYE_S6_Math_M1_Ans.pdf'): ('m1mock-qc', 'M1 Mock Papers (Queen’s College)', 2017),
    ('模拟卷2/F6M(1)1617ME_AB.pdf', '模拟卷2/F6M(1)1617ME_MS.pdf'): ('m1mock-waying', 'M1 Mock Papers (Wa Ying College)', 2017),
    ('模拟卷2/F6M(1)1718ME_AB.pdf', '模拟卷2/F6M(1)1718ME_MS.pdf'): ('m1mock-waying', 'M1 Mock Papers (Wa Ying College)', 2018),
    ('模拟卷2/1819s6m1mock.pdf', '模拟卷2/1819s6m1mocksol.pdf'): ('m1mock-shcc', 'M1 Mock Papers (Sacred Heart Canossian College)', 2019),
    ('模拟卷2/S6 M1 mock 19-20.pdf', '模拟卷2/S6 M1 Mock 19-20 soln.pdf'): ('m1mock-shcc', 'M1 Mock Papers (Sacred Heart Canossian College)', 2020),
    ('模拟卷2/1920 S6 M1 Mock Exam 2.pdf', '模拟卷2/1920 S6 M1 Mock Exam 2 Marking.pdf'): ('m1mock-siuming', 'M1 Mock Papers (Siu Ming Catholic Secondary School)', 2020),
    ('模拟卷2/Mock_EC_M1_Question Paper.pdf', '模拟卷2/Mock_EC_M1_Answer.pdf'): ('m1mock-evangel', 'M1 Mock Papers (Evangel College)', 2020),
    ('模拟卷2/Mock_SMS_M1_Question Paper.pdf', '模拟卷2/Mock_SMS_M1_Answer.pdf'): ('m1mock-sms-unidentified', 'M1 Mock Papers (Unidentified school; SMS filename)', 2020),
    ('模拟卷2/_root_sy-pastpaper_bin_files_2019_F6_M1_MOCK_PAPER1_QUESTION_PAPER (1).pdf', '模拟卷2/_root_sy-pastpaper_bin_files_2019_F6_M1_MOCK_PAPER1_ANSWER_KEY (1).pdf'): ('m1mock-singyin', 'M1 Mock Papers (Sing Yin Secondary School)', 2020),
    ('模拟卷2/M1 模拟卷2122.pdf', '模拟卷2/M1模拟卷2122MS.pdf'): ('m1mock-unidentified-feb15', 'M1 Mock Papers (Unidentified school; 15 February 2022)', 2022),
    ('模拟卷2/M1 set1.pdf', '模拟卷2/M1模拟卷1解析.pdf'): ('m1mock-panlloyds', 'Pan Lloyds M1 Mock Papers', 2012),
    ('模拟卷2/M1 set2.pdf', '模拟卷2/M1模拟卷2解析.pdf'): ('m1mock-panlloyds', 'Pan Lloyds M1 Mock Papers', 2012),
    ('模拟卷2/M1 set3.pdf', '模拟卷2/M1模拟卷3解析.pdf'): ('m1mock-panlloyds', 'Pan Lloyds M1 Mock Papers', 2012),
    ('模拟卷2/M1 set4.pdf', '模拟卷2/M1模拟卷4解析.pdf'): ('m1mock-panlloyds', 'Pan Lloyds M1 Mock Papers', 2012),
    ('模拟卷2/M1 set5.pdf', '模拟卷2/M1模拟卷5解析.pdf'): ('m1mock-panlloyds', 'Pan Lloyds M1 Mock Papers', 2012),
    ('模拟卷2/M1 set6.pdf', '模拟卷2/M1模拟卷6解析.pdf'): ('m1mock-panlloyds', 'Pan Lloyds M1 Mock Papers', 2012),
}
SOURCE_SETS += tuple(MOCK_PAPERS)
SOURCE_IDENTITIES.update({files: metadata[:2] for files, metadata in MOCK_PAPERS.items()})
# Exact split-paper boundaries. Order encodes year/section; native numbers stay unchanged.
MOCK_PARTS = {
    ('模拟卷2/2122F6M1SectionAQAB.pdf', '模拟卷2/2122F6M1SectionAMS.pdf'): (202201, 1),
    ('模拟卷2/2122F6M1SectionBQAB.pdf', '模拟卷2/2122F6M1SectionBMS.pdf'): (202202, 9),
    ('模拟卷2/M1 set1.pdf', '模拟卷2/M1模拟卷1解析.pdf'): (1, 1),
    ('模拟卷2/M1 set2.pdf', '模拟卷2/M1模拟卷2解析.pdf'): (2, 1),
    ('模拟卷2/M1 set3.pdf', '模拟卷2/M1模拟卷3解析.pdf'): (3, 1),
    ('模拟卷2/M1 set4.pdf', '模拟卷2/M1模拟卷4解析.pdf'): (4, 1),
    ('模拟卷2/M1 set5.pdf', '模拟卷2/M1模拟卷5解析.pdf'): (5, 1),
    ('模拟卷2/M1 set6.pdf', '模拟卷2/M1模拟卷6解析.pdf'): (6, 1),
}
FILE_ROLES = {name: ('questions' if i == 0 else 'source_answers') for files in SOURCE_SETS for i, name in enumerate(files)}
CHECKS = ('mapping', 'boundaries', 'subquestions', 'math', 'assets', 'answers', 'printed_pages', 'reading_order')


class SafetyError(ValueError):
    """Fail closed on unknown identity, unsafe path, or missing evidence."""


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + '\n').encode()


class Store:
    def __init__(self, root=ROOT):
        self.root = Path(os.path.abspath(root))
        if not self.root.is_relative_to(ROOT) or ROOT.resolve() != ROOT:
            raise SafetyError('M1 root must remain inside the authorized project')
        self.path('.')

    def path(self, name, write=False):
        p = Path(name)
        p = Path(os.path.abspath(p if p.is_absolute() else self.root / p))
        if not p.is_relative_to(self.root):
            raise SafetyError('Path outside this M1 store')
        # Reject links on every component, including dangling symlinks.
        for part in (p, *p.parents):
            if part.is_symlink():
                raise SafetyError('Symbolic links are forbidden')
            if part.exists():
                st = part.stat()
                if stat.S_ISREG(st.st_mode) and st.st_nlink != 1:
                    raise SafetyError('Hard links are forbidden')
                if not stat.S_ISREG(st.st_mode) and not stat.S_ISDIR(st.st_mode):
                    raise SafetyError('Only regular files/directories are allowed')
        if write:
            rel = p.relative_to(self.root)
            if not rel.parts or rel.parts[0] not in ('data', 'exports', 'backups'):
                raise SafetyError('Writes allowed only in data, exports, backups; never releases')
        return p

    def read(self, name):
        return self.path(name).read_bytes()

    def json(self, name):
        return json.loads(self.read(name))

    def write(self, name, data, replace=False):
        p = self.path(name, write=True)
        p.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        if p.exists() and not replace:
            if self.read(p) == data:
                return p
            raise SafetyError('Refusing to overwrite different content: ' + str(p))
        tmp = self.path(p.parent / ('.tmp-' + uuid4().hex), write=True)
        try:
            fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
            with os.fdopen(fd, 'wb') as stream:
                stream.write(data); stream.flush(); os.fsync(stream.fileno())
            self.path(p, write=True)
            if p.exists() and not replace:
                raise SafetyError('Destination appeared during write')
            os.replace(tmp, p)
        finally:
            if tmp.exists(): tmp.unlink()
        return p

    @contextmanager
    def lock(self):
        p = self.path('data/state/m1.lock', write=True)
        p.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        fd = os.open(p, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600)
        with os.fdopen(fd, 'r+') as handle:
            fcntl.flock(handle, fcntl.LOCK_EX)
            yield

    def registry(self):
        p = self.path('data/state/registry.json')
        return self.json(p) if p.exists() else []

    def register(self, filename):
        p = self.path(filename)
        inbox = self.root / 'data/inbox'
        name = p.relative_to(inbox).as_posix() if p.is_relative_to(inbox) else None
        if name not in FILE_ROLES:
            raise SafetyError('Only explicitly authorized module files in data/inbox may be registered')
        data = self.read(p)
        if not data.startswith(b'%PDF-'):
            raise SafetyError('Not a PDF')
        try:
            pdf = PdfReader(io.BytesIO(data), strict=True)
            if pdf.is_encrypted: raise SafetyError('Encrypted PDF requires review')
            pages = len(pdf.pages)
        except Exception as exc:
            raise SafetyError('Unreadable PDF: ' + str(exc)) from exc
        if pages < 1: raise SafetyError('Empty PDF')
        sha = digest(data)
        entry = {'file_name':name, 'origin_path':str(p), 'sha256':sha,
                 'raw_path':f'data/raw/{sha}.pdf', 'page_count':pages,
                 'role':FILE_ROLES[name]}
        with self.lock():
            registry = self.registry()
            for previous in registry:
                if previous['file_name'] == name:
                    if previous['sha256'] != sha:
                        raise SafetyError('Changed source identity; preserve old registration and review')
                    if digest(self.read(previous['raw_path'])) != sha:
                        raise SafetyError('Stored raw source corrupted')
                    return previous
                if previous['sha256'] == sha:
                    raise SafetyError('Same bytes assigned to different source roles')
            self.write(entry['raw_path'], data)
            self.write('data/state/registry.json', encode(registry + [entry]), replace=True)
        return entry

    def _sources(self):
        entries = self.registry()
        by_hash = {}
        for entry in entries:
            if not entry['raw_path'].startswith('data/raw/'):
                raise SafetyError('Invalid raw location')
            if digest(self.read(entry['raw_path'])) != entry['sha256']:
                raise SafetyError('Source hash mismatch')
            if entry['sha256'] in by_hash:
                raise SafetyError('Duplicate source identity')
            by_hash[entry['sha256']] = entry
        return by_hash

    def validate(self, batch_path, review_path=None, scope_path='config/intake-scope.json'):
        try:
            return self._validate(self.read(batch_path), self.read(scope_path),
                                  self.read(review_path) if review_path is not None else None)
        except (OSError, ValueError, TypeError) as exc:
            return {'errors':[{'record_id':None,'code':'E_INPUT','severity':'ERROR','message':str(exc)}],
                    'review_needed':[], 'warnings':[], 'can_accept':False}

    def _validate(self, data, scope_bytes, review_bytes):
        """Validate immutable input snapshots; used both at intake and on every read."""
        errors, reviews, warnings = [], [], []
        def issue(code, message, qid=None, severity='ERROR'):
            item={'record_id':qid,'code':code,'severity':severity,'message':message}
            {'ERROR':errors,'REVIEW':reviews,'WARNING':warnings}[severity].append(item)
        try:
            batch=json.loads(data)
            scope=json.loads(scope_bytes)
            all_sources=self._sources()
            expected=tuple(scope.get('expected_files',()))
            if expected not in SOURCE_SETS:
                raise SafetyError('Unknown authorized module source set')
            source_id, source_title = SOURCE_IDENTITIES[expected]
            exam_year = PAST_PAPER_YEARS.get(expected)
            if expected in MOCK_PAPERS:
                exam_year = MOCK_PAPERS[expected][2]
            part_order, first_number = MOCK_PARTS.get(expected, (exam_year, 1))
            sources={sha:e for sha,e in all_sources.items() if e['file_name'] in expected}
            schema=self.json('config/question.schema.json')
            validator=Draft202012Validator(schema)
            taxonomy=self.json('config/taxonomy.json')['canonical_ids']
            records=batch['records']; part=batch['part']; source=batch['source']
            source_schema = {
                'type':'object',
                'required':['source_id','subject','source_title','source_type','edition','publisher','publication_year','language','notes'],
                'properties': {
                    'source_id':{'const':source_id}, 'subject':{'const':'M1'},
                    'source_title':{'const':source_title}, 'source_type':{'const':'exam_paper' if exam_year else 'textbook'},
                    'edition':{'type':['string','null']}, 'publisher':{'type':['string','null']},
                    'publication_year':{'type':['integer','null'],'minimum':1000,'maximum':9999},
                    'language':{'type':'string','minLength':1}, 'notes':{'type':['string','null']}}}
            if batch.get('subject') != 'M1' or not Draft202012Validator(source_schema).is_valid(source):
                issue('E002','Incomplete or invalid M1 logical source registration')
            if exam_year and (source.get('publication_year') != exam_year or part.get('part_order') != part_order):
                issue('E014','Exam year must match the exact authorized question/MS source pair')
            if any(source.get(k) is None for k in ('edition','publisher','publication_year','notes')):
                issue('W001','Source metadata is incomplete',severity='WARNING')
            if not isinstance(part.get('source_chapter'),str) or not part['source_chapter'].strip():
                issue('R002','Part chapter is unknown',severity='REVIEW')
            if 'notes' not in part or (part['notes'] is not None and not isinstance(part['notes'],str)):
                issue('E013','Part notes field missing or invalid')
            if not isinstance(records,list) or not records:
                raise SafetyError('Empty or invalid record list')
            source_hash=part['file_sha256']; registered=sources.get(source_hash)
            if not registered or registered['role'] != 'questions':
                raise SafetyError('Unregistered question source')
            if part.get('file_name') != registered['file_name']:
                issue('E013','Part file name does not match registered source')
            if type(part['page_count']) is not int or part['page_count'] != registered['page_count']:
                issue('E006','Part page count differs from actual PDF')
            worked_example = scope.get('record_kind') == 'worked_example'
            if worked_example and (expected, part['part_order']) not in (
                (MATHKING_INTEGRATION_FILES, 5), (MATHKING_DIFFERENTIATION_FILES, 4),
                (MATHKING_PROBABILITY_FILES, 7), (MATHKING_DISCRETE_FILES, 8), (MATHKING_NORMAL_FILES, 9), (MATHKING_ESTIMATION_FILES, 10),
                (MATHKING_DEFINITE_FILES, 6), (EXPECTED, 5), (DIFFERENTIATION_FILES, 3),
                (PROBABILITY_FILES, 6), (RANDOM_VARIABLE_FILES, 7), (ESTIMATION_FILES, 8)):
                issue('E014','Worked examples require the exact authorized source and chapter')
            prefix = source_id + ('-ex' if worked_example else '')
            if type(part['part_order']) is not int or part['part_order'] < 1 or part['source_part_id'] != f"{prefix}-ch{part['part_order']:02d}" or part['source_id'] != source_id:
                issue('E014','Part identity/order mismatch')
            full_ids=scope.get('question_ids',[])
            candidate_ids=scope.get('candidate_question_ids',full_ids)
            if not isinstance(full_ids,list) or not full_ids or full_ids != [f"{part['source_part_id']}-{n:06d}" for n in range(first_number,first_number+len(full_ids))]:
                issue('R_SCOPE','Full chapter identity sequence is incomplete',severity='REVIEW')
            original_records = original_provenance = None
            previous = scope.get('previously_accepted_question_ids', [])
            if 'supplement_of' in scope:
                from .errata import originals
                original_records, original_provenance = originals(self, scope, batch)
            elif previous:
                raise SafetyError('Previously accepted partition requires bound supplement evidence')
            if 'candidate_question_ids' in scope:
                held=scope.get('held_question_ids',[])
                reasons=scope.get('held_reasons',{})
                if (not isinstance(candidate_ids,list) or not isinstance(held,list) or not isinstance(previous,list)
                    or not all(isinstance(x,str) for x in candidate_ids+held+previous)
                    or len(set(candidate_ids+held+previous)) != len(candidate_ids+held+previous)
                    or set(candidate_ids+held+previous) != set(full_ids)
                    or candidate_ids != [x for x in full_ids if x not in held+previous]
                    or held != [x for x in full_ids if x not in candidate_ids+previous]
                    or not isinstance(reasons,dict) or set(reasons) != set(held)
                    or any(not isinstance(v,str) or not v.strip() for v in reasons.values())):
                    issue('R_SCOPE','Candidate and held partitions must exhaust full scope with reasons',severity='REVIEW')
            example_ranges = scope.get('example_page_ranges', {})
            if worked_example and (not isinstance(example_ranges, dict) or set(example_ranges) != set(full_ids)
                or any(not isinstance(r, list) or len(r) != 2 or any(type(p) is not int for p in r)
                       or not 1 <= r[0] <= r[1] <= part['page_count'] for r in example_ranges.values())):
                raise SafetyError('Complete verified example page ranges are required')
            ids=[]; texts=set(); positions=[]
            for index,q in enumerate(records,1):
                qid=q.get('question_id'); ids.append(qid)
                structural=list(validator.iter_errors(q))
                for error in structural: issue('E012',error.message,qid)
                if structural: continue
                if index > len(candidate_ids) or qid != candidate_ids[index-1]: issue('E011','IDs must preserve scoped chapter reading order',qid)
                if q['source_id'] != source_id or q['source_part_id'] != part['source_part_id']: issue('E015','Source foreign key mismatch',qid)
                if q['source_chapter'] != part['source_chapter'] or not q['source_chapter']: issue('R002','Source chapter unresolved',qid,'REVIEW')
                if q['canonical_chapter_id'] not in taxonomy: issue('R001','Canonical mapping unresolved',qid,'REVIEW')
                if not 1 <= q['pdf_page_start'] <= q['pdf_page_end'] <= part['page_count']: issue('E006','Invalid PDF range',qid)
                positions.append(q['pdf_page_start'])
                if worked_example:
                    start, end = example_ranges[qid]
                    if ('worked_example' not in q['tags'] or q['pdf_page_start'] != start
                        or q['pdf_page_end'] > end):
                        issue('E_EXAMPLE','Example kind or stem boundaries mismatch',qid)
                if (q['printed_page_start'] is None) != (q['printed_page_end'] is None): issue('R006','Inconsistent printed pages',qid,'REVIEW')
                if not q['question_text_raw'].strip() or '[UNREADABLE]' in q['question_text_raw']: issue('R004','Unresolved question text',qid,'REVIEW')
                if q['question_text_raw'] in texts: issue('E008','Duplicate question text',qid)
                texts.add(q['question_text_raw'])
                if q['status'] != 'reviewed': issue('R005','Record has not completed review',qid,'REVIEW')
                if q['answer'] is not None or q['solution'] is not None: issue('E_ANSWER','Keep typed answers/independent solutions in provenance sidecar',qid)
                prov=batch['provenance'][qid]
                if original_records is not None:
                    from .errata import validate_record
                    validate_record(q, prov, original_records[qid], original_provenance[qid])
                elif 'erratum' in prov or 'review_resolution' in prov or 'joy_erratum' in q['tags']:
                    raise SafetyError('Erratum requires a bound supplement scope')
                if not all(k in prov for k in ('answers','assets','independent_solution','adaptations','joy_topics','marks')):
                    issue('E_PROVENANCE','Incomplete content separation',qid)
                # Content stays data; paths are resolved by the guarded store, never executed.
                asset_refs={a['reference'] for a in q['assets']}
                if set(prov['assets']) != asset_refs: issue('E009','Asset provenance mismatch',qid)
                for asset in q['assets']:
                    if not q['pdf_page_start'] <= asset['pdf_page'] <= q['pdf_page_end']: issue('E009','Asset outside question pages',qid)
                    binding=prov['assets'][asset['reference']]
                    if binding['source_sha256'] != source_hash: issue('E009','Asset bound to different source',qid)
                    ref=asset['reference']
                    if not ref.startswith('data/raw/'): issue('E009','Assets must be project raw files',qid)
                    if digest(self.read(ref)) != binding['sha256']: issue('E009','Asset bytes changed',qid)
                for asset in prov.get('supplementary_assets', []):
                    # Tables supplied elsewhere in the same exam are not stem pages.
                    ref = asset['reference']
                    if (asset['source_sha256'] != source_hash
                        or type(asset.get('pdf_page')) is not int
                        or not 1 <= asset['pdf_page'] <= part['page_count']
                        or not ref.startswith('data/raw/')
                        or digest(self.read(ref)) != asset['sha256']):
                        issue('E009','Supplementary source table binding invalid',qid)
                for answer in prov['answers']:
                    entry=sources.get(answer.get('sha256'))
                    if answer.get('kind') not in ('source_final_answer','source_partial_solution','source_full_solution') or not isinstance(answer.get('text'),str) or not answer['text'].strip():
                        issue('E_ANSWER','Invalid source answer kind/text',qid)
                    valid_role = entry and (answer.get('sha256') == source_hash if worked_example else entry['role'] == 'source_answers')
                    if not valid_role or type(answer.get('pdf_page')) is not int or not 1 <= answer['pdf_page'] <= entry['page_count']:
                        issue('E_ANSWER','Answer source/page missing',qid)
                    else:
                        end=answer.get('pdf_page_end',answer['pdf_page'])
                        if type(end) is not int or not answer['pdf_page'] <= end <= entry['page_count']:
                            issue('E_ANSWER','Invalid answer page range',qid)
                        else:
                            if worked_example and not example_ranges[qid][0] <= answer['pdf_page'] <= end <= example_ranges[qid][1]:
                                issue('E_EXAMPLE','Source solution outside its verified example range',qid)
                            for asset in answer.get('assets',[]):
                                ref=asset['reference']
                                if (asset['source_sha256'] != answer['sha256'] or type(asset.get('pdf_page')) is not int
                                    or not answer['pdf_page'] <= asset['pdf_page'] <= end
                                    or not ref.startswith('data/raw/') or digest(self.read(ref)) != asset['sha256']):
                                    issue('E009','Answer asset binding invalid',qid)
                if q['difficulty'] is None or not prov['answers'] or prov['marks'] is None:
                    issue('W004','Difficulty, marks or source answer absent',qid,'WARNING')
            if positions != sorted(positions): issue('E011','Reading order page reversal')
            if len(set(ids)) != len(ids): issue('E008','Duplicate question IDs')
            if set(batch['provenance']) != set(ids): issue('E_PROVENANCE','Orphan or missing sidecar')
            actual_hashes={e['file_name']:e['sha256'] for e in sources.values()}
            if scope.get('subject') != 'M1' or scope.get('status') != 'ready' or scope.get('authorization_type') != 'delegated_candidate_execution' or scope.get('release_authorized') is not False:
                issue('R_SCOPE','Delegated candidate scope not ready',severity='REVIEW')
            if set(actual_hashes) != set(expected) or scope.get('source_hashes') != actual_hashes or candidate_ids != ids or scope.get('source_part_id') != part['source_part_id']:
                issue('R_SCOPE','File identities and complete question range not bound to scope',severity='REVIEW')
            if review_bytes is None:
                issue('R_REVIEW','Independent review is required',severity='REVIEW')
            else:
                review=json.loads(review_bytes)
                if review.get('kind') != 'independent_review' or not review.get('reviewer') or not batch.get('transcriber') or review['reviewer'] == batch['transcriber']:
                    issue('R_REVIEW','Independent reviewer identity absent or same as transcriber',severity='REVIEW')
                if review.get('batch_sha256') != digest(data) or review.get('scope_sha256') != digest(scope_bytes):
                    issue('R_REVIEW','Review does not match exact batch and scope bytes',severity='REVIEW')
                if review.get('findings') != [] or any(review.get('checks',{}).get(k) is not True for k in CHECKS):
                    issue('R_REVIEW','Completeness checks/findings unresolved',severity='REVIEW')
        except (KeyError, TypeError, ValueError, OSError) as exc:
            issue('E_INPUT',str(exc))
        return {'errors':errors,'review_needed':reviews,'warnings':warnings,'can_accept':not errors and not reviews}

    def accept(self, batch_path, review_path, scope_path='config/intake-scope.json'):
        with self.lock():
            batch_bytes=self.read(batch_path)
            scope_bytes=self.read(scope_path)
            review_bytes=self.read(review_path)
            report=self._validate(batch_bytes,scope_bytes,review_bytes)
            if not report['can_accept']: raise SafetyError(json.dumps(report,ensure_ascii=False))
            batch=json.loads(batch_bytes)
            batch_sha=digest(batch_bytes)
            target=f'data/candidates/{batch_sha}.json'
            if self.path(target).exists():
                self.query('candidate')
                return self.path(target)
            existing={q['question_id'] for q in self.query('candidate')['records']}
            if existing.intersection(q['question_id'] for q in batch['records']):
                raise SafetyError('Existing identity changed: stage a revision, never overwrite candidate')
            package={'subject':'M1','authorization_type':'delegated_candidate_execution',
                     'batch':batch,'batch_sha256':batch_sha,'batch_bytes':batch_bytes.decode(),
                     'review':json.loads(review_bytes),'scope':json.loads(scope_bytes),
                     'scope_bytes':scope_bytes.decode(), 'validation':report}
            return self.write(target,encode(package))

    def query(self, dataset='formal', search=None):
        if dataset not in ('formal','candidate'): raise SafetyError('Unknown dataset')
        if dataset == 'formal':
            release=self.path('releases/current.json')
            if not release.exists():
                return {'subject':'M1','dataset':'formal','status':'no_formal_release','complete_questions':0,'subquestions':0,'records':[],'provenance':{}}
            from .release import read
            return read(self,search)
        directory=self.path('data/candidates')
        return self._candidate_query([self.json(p) for p in sorted(directory.glob('*.json'))],search)

    def promote(self, proposal, approval):
        from .release import promote
        return promote(self,proposal,approval)

    def _candidate_query(self, packages, search=None):
        self._sources()
        records=[]; provenance={}; source_parts={}; seen=set()
        for package in packages:
            batch=package['batch']
            if package['subject'] != 'M1' or batch['subject'] != 'M1' or digest(package['batch_bytes'].encode()) != package['batch_sha256'] or json.loads(package['batch_bytes']) != batch:
                raise SafetyError('Invalid candidate identity')
            if package['review']['batch_sha256'] != package['batch_sha256'] or package['review']['scope_sha256'] != digest(package['scope_bytes'].encode()) or json.loads(package['scope_bytes']) != package['scope']:
                raise SafetyError('Candidate review binding changed')
            report=self._validate(package['batch_bytes'].encode(),package['scope_bytes'].encode(),encode(package['review']))
            if not report['can_accept']:
                raise SafetyError('Stored candidate no longer meets source/review contract: ' + json.dumps(report,ensure_ascii=False))
            for q in batch['records']:
                qid=q['question_id']
                if qid in seen: raise SafetyError('Duplicate stored question identity')
                seen.add(qid)
                for ref,binding in batch['provenance'][qid]['assets'].items():
                    if digest(self.read(ref)) != binding['sha256']: raise SafetyError('Asset changed')
                if search is None or search in qid or search in q['question_text_raw']:
                    records.append(q); provenance[qid]=batch['provenance'][qid]
                    source_parts[batch['part']['source_part_id']]=batch['part']
        return {'subject':'M1','dataset':'candidate','status':'unpublished_candidates',
                'complete_questions':len(records),'subquestions':sum(len(q['subquestion_labels']) for q in records),
                'records':records,'provenance':provenance,'source_parts':source_parts}

    def check(self, scope_path='config/intake-scope.json'):
        scope=self.json(scope_path)
        expected=tuple(scope.get('expected_files',()))
        if expected not in SOURCE_SETS: raise SafetyError('Unknown authorized module source set')
        sources=self._sources()
        missing=[n for n in expected if n not in {s['file_name'] for s in sources.values()}]
        candidate=self.query('candidate')
        return {'subject':'M1','root':str(self.root),'formal':self.query()['status'],
                'registered_files':len(sources),'missing_files':missing,
                'candidate_complete_questions':candidate['complete_questions'],
                'candidate_subquestions':candidate['subquestions'],
                'scope_status':scope['status']}

    def export(self, output, dataset='formal'):
        p=self.path(output,write=True)
        if not p.is_relative_to(self.root/'exports'): raise SafetyError('Export must be under exports/')
        return self.write(p,encode(self.query(dataset)))

    def web_export(self, output):
        from .web_export import export
        return export(self, output)

    @staticmethod
    def _tag(tag):
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,79}',tag): raise SafetyError('Invalid backup name')

    def backup(self, tag):
        self._tag(tag)
        with self.lock():
            self.check()
            target=self.path('backups/'+tag,write=True)
            if target.exists(): raise SafetyError('Backup already exists')
            files=[]
            for folder in ('config','data/raw','data/staging','data/candidates','releases'):
                for p in sorted(self.path(folder).rglob('*')):
                    self.path(p)
                    if p.is_file(): files.append(p)
            registry=self.path('data/state/registry.json')
            if registry.exists(): files.append(registry)
            # Read and validate everything before creating the destination.
            contents={str(p.relative_to(self.root)):self.read(p) for p in files}
            target.mkdir(parents=True,mode=0o700)
            for rel,data in contents.items(): self.write(target/rel,data)
            self.write(target/'manifest.json',encode({'subject':'M1','kind':'m1-local-recovery-v1',
                'files':[{'path':rel,'sha256':digest(data)} for rel,data in contents.items()]}))
            return target

    def restore(self, backup, tag):
        self._tag(tag)
        with self.lock():
            source=self.path(backup)
            if not source.is_relative_to(self.root/'backups'): raise SafetyError('Restore source must be a local backup')
            manifest=self.json(source/'manifest.json')
            if manifest.get('subject') != 'M1' or manifest.get('kind') not in ('candidate-recovery-not-release','m1-local-recovery-v1'): raise SafetyError('Not M1 candidate recovery')
            contents={}
            for item in manifest['files']:
                rel=Path(item['path'])
                if rel.is_absolute() or '..' in rel.parts or str(rel) in contents or not (str(rel).startswith(('config/','data/raw/','data/staging/','data/candidates/')) or str(rel)=='data/state/registry.json' or (manifest['kind']=='m1-local-recovery-v1' and str(rel).startswith('releases/'))):
                    raise SafetyError('Unsafe recovery entry')
                data=self.read(source/rel)
                if digest(data) != item['sha256']: raise SafetyError('Backup hash mismatch')
                contents[str(rel)]=data
            target=self.path('backups/restored/'+tag,write=True)
            if target.exists(): raise SafetyError('Restore never overwrites an existing directory')
            target.mkdir(parents=True,mode=0o700)
            for rel,data in contents.items(): self.write(target/rel,data)
            for rel,data in contents.items():
                if self.read(target/rel) != data: raise SafetyError('Restore read-back mismatch')
            return target
