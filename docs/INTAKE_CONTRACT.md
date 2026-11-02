# M1候选实施补充（不改变 question schema 0.3.0）

历史合同 v1.1 原文见 docs/history/docs/INGESTION_STANDARD.md。历史文档中的阶段、章号、PASS、估计题数和下一步均仅是历史证据。当前任务以用户 2026-10-30 要求及本补充为准。旧项目没有可复用代码、数据库或批准链。

## 资料登记

首章接受 data/inbox 中这三个确切文件名：M1 Quick Drill-定积分题目.pdf、定积分答案1.pdf、定积分答案2.pdf。读取 PDF 结构及实际页数，拒绝加密/空 PDF；原字节复制至 data/raw/<sha256>.pdf；登记原路径、角色、页数和 SHA。不同内容同名、不同角色相同内容均拒绝。登记只证明文件可读与身份，不证明教材真实性或正确映射。

## 候选文件与边界

data/staging 中 batch JSON 包含 subject=M1、source、part、records、provenance、transcriber。source 保存 v1.1 全部 logical registration 字段：source_id、subject、source_title、source_type、edition、publisher、publication_year、language、notes；未知 metadata 如实为 null。part 保存 file_name、notes，并明确原书 source_part_id、part_order、source_chapter、file_sha256、page_count。records 完全沿用旧 question schema，answer/solution 置 null，由 sidecar 区分来源答案和独立解析。

provenance 按 question_id 键控，包含 answers、assets、independent_solution、adaptations、joy_topics、marks。answers 每项包括 kind（source_final_answer / source_partial_solution / source_full_solution）、text、sha256、pdf_page，可含经验证的 pdf_page_end；答案专属图片放该 answer.assets，逐项保存 reference、sha256、source_sha256、pdf_page，验证文件身份和答案页范围。assets 以 record 的 reference 为键，保存 sha256 与 source_sha256；图片原件或裁图放 data/raw，页码取 record 中 asset.pdf_page。独立解析与改编题不冒称来源答案。不缺原题即可明确保存空答案、空难度和空分值。

config/intake-scope.json 只记录本轮委托执行，绝非逐批用户精确批准。初始化时 status=blocked_missing_sources、hashes/IDs 空；2026-10-31 三份原件到齐并核验原书章号、全章题目边界、reading order、映射后，已将实际 SHA 与完整34题 ID 列表写入 scope。scope ready 只证明委托范围已固化，不代替独立批次复核。不得以文件名或旧报告估计题数启用。先验证少量结构，再连续处理可用全章；完整边界未确认时不得分配最终 ID。

accept 按已确认全章范围建立稳定 ID；question_ids 保留完整连续章序，不得减少 scope 掩盖缺题。允许 candidate_question_ids 显式列出本批核验通过的完整题，held_question_ids 列出其余题且 held_reasons 逐题说明。两组必须互斥、穷尽全章、保持原顺序；候选批次必须严格匹配 candidate_question_ids，不能跳过待审后重编号。没有分区字段时仍要求全章全部通过。不完整、来源冲突或缺独立复核的单元保留 staging。候选修改须先重新复核，现有同 ID 不自动覆盖。future revisions 的发布合并不是本轮功能。

独立复核 JSON 必须记录 kind=independent_review、reviewer（与 transcriber 不同）、精确 batch 原字节 SHA、scope 原字节 SHA、findings=[]，并对 mapping/boundaries/subquestions/math/assets/answers/printed_pages/reading_order 逐项 checks=true。复核者必须实际对照资料；这些 JSON 字段是审计证据，不是数字签名、权限系统，也不会证明填写者真实独立。工程测试仅验证门槛执行，不代替内容复核。结构/页码/来源/资产问题机械拒绝；语义、完整题边界、小问层级与图片归属由真实独立复核确认。

## 查询、导出与恢复

默认 formal 查询当前无正式库时返回 no_formal_release，绝不回退。正式 release 格式及 promotion 尚未建立，即使有人手工放入 releases/current.json 也报错，不擅自读取未批准数据。

显式 candidate 查询/导出返回原题和 sidecar，计数区分完整题与小问标签数（嵌套标签含父标签，非叶子计分单元数）。导出只写 exports，拒绝覆盖不同内容。

backup 备份 config、raw、staging、candidates 及独立登记状态，逐文件 SHA。恢复只到 backups/restored/<新名称>，逐文件校验、回读，不覆盖活动状态或正式库。该恢复包不是 release，也不含凭证、虚拟环境或整个旧 Git。代码/文档由本地 Git 保存。

适用单用户本地工作目录；操作入口检查链接与越界并对自身写操作加锁，不是针对另一个同时恶意改变目录的本机进程设计的 OS 沙箱。不能以 CLI 保护代替文件系统权限。

## 求导法应用模块扩展（2026-11-01）

用户明确请求继续求导法应用入库后，新增一组精确来源名：`M1 Quick Drill-求导法的应用.pdf`、`quick Drill-求导法的应用MSM1_CH03_SOL.pdf`、`quickdrill-求导法的应用乙部MS-M1_CH_B1_SOL.pdf`。没有开放其他文件名、教材或课程。

`check`、`validate`、`accept`可传`--scope config/intake-scope-differentiation.json`；默认仍为首章`config/intake-scope.json`。每个scope只准使用它的三个来源。题干和答案不能跨模块混用；每次查询仍核验所有已登记原PDF及候选内的scope/review快照。新增资料不能改变首章候选字节、ID或授权。

第3章范围固化为30完整练习，6例题排除，ID为m1qd-ch03-000001至000030；候选与待审分区穷尽此范围。原题PDF、两份答案PDF及三辅助ZIP原字节均按SHA保存；MMD行范围仅用于辅助追溯，PDF页码来自原件逐页核对。错误来源也可以类型为source_full_solution：这表示完整覆盖所问部分，不表示内容正确；有冲突的完整题仍留staging，不进候选。

## 數學王兩章擴展（2026-11-01）

用户本轮明确指定数学王不定积分及其应用、求导法应用。新增logical source `m1mk`，source_title `數學王 M1`，不重用m1qd身份。仅新增四个确切PDF名（两组，不允许跨章借答案）：

- ch05：数学M1王-不定积分及其应用.pdf；M1 数学王-不定积分及其应用 ch5_solution.pdf。
- ch04：数学M1王-求导法应用.pdf；M1 数学王-求导法的应用 ch4_solution (1).pdf。

scope分别为config/intake-scope-mathking-ch05.json与config/intake-scope-mathking-ch04.json。原PDF确认应试练习Q1–Q13与Q1–Q18，分别采用m1mk-ch05-000001..000013及m1mk-ch04-000001..000018。讲解例题独立登记排除；题目完整保留英文及中文，若两种语言条件影响数学结果则待审，不擅自优先一种语言。

PDF页码与印刷页码由原页目视核对，MMD行范围单独存question-index。原MMD字节保留，转录补漏记录与教材本身的冲突分开。完整来源解答保存于provenance.answers；答案正负表以文字及绑定原PDF的整页影像保留，影像caption明确同页可能有别题，仅按本题号回查。分值来自题目，评分为教材评分，不称官方评分。

schema和taxonomy以及原两章scope均不改动，新来源映射由精确文件组限定；默认正式查询仍核验原46题不可变release。本轮仅候选接入，不建立新release或更换current指针。正式合同已建立，见RELEASE_CONTRACT.md；上文关于尚无promotion的描述为早期接入阶段记录。

## 数学王例题分区（2026-11-01）

用户已明确将数学王两章例题全部纳入接入范围。logical source仍为m1mk；例题source-part为m1mk-ex-ch05及m1mk-ex-ch04，分别按原例题1–16及1–24编号。原练习m1mk-ch05/ch04身份、内容与批准链不变。schema v0.3.0不变；record.tags包含worked_example，scope.record_kind为worked_example。

仅这两个精确数学王章节允许题目原PDF内的随题解答作为来源答案，必须同一SHA且页码位于scope.example_page_ranges逐题完整范围中；题干起页与范围起页相同。普通练习仍须专用答案PDF，不允许跨章混绑。每次读写仍重验原PDF/资产SHA、完整候选与待审分区及真实独立review绑定。

全例题保存在staging的all-records，只有无阻断冲突者进入候选；待审不伪装候选。答案整页影像保留表格及教材评分位置，caption说明可能同页含其他例题；源解答、源勘误注记与独立解析分开。标签误植可保留原文字并明确索引对应，不静默改题。教材评分不冒称官方评分；源数学内容冲突仍待可信勘误。

## 数学王本地勘误补充包（2026-11-01）

用户明确授权对数学王14待审题勘误后继续候选入库。原ID、原题question_text_raw、原来源answers/图片及历史待审记录不可覆盖。带joy_erratum标签的记录使用question_text_normalized提供完整Joy勘误题文，provenance.independent_solution(kind=joy_corrected_solution)提供完整勘误解答；这不是出版社或HKEAA勘误，不冒称官方评分。原来源答案继续按原字节保存，可能包含已记录错误；教学使用应读取勘误题文和勘误解答。

scope.supplement_of绑定原候选package及全章all-records的项目内路径和SHA；只接受原包held_question_ids中的ID，不能改已接收题。previously_accepted_question_ids必须等于原包真实记录，并与本批candidate及仍held三组互斥穷尽原全章ID。原包不得也是补充包，不创建递归修订链。每次候选查询都重验这些证据；这些已绑定staging文件不可再改写，恢复包必须包含它们。

勘误仅可改变status、tags及question_text_normalized；其他题目字段、来源answers和原provenance保持不变。erratum记录原record/provenance的SHA、问题、修正依据/摘要及not_publisher_erratum=true。保留的held_reason是历史问题说明，当前是否已解决以补充包及erratum为准，不能机械累加旧scope的历史待审数。每批新内容必须重新由真实独立复核者绑定batch/scope SHA；原review不自动批准勘误。发布仍须独立明确批准，本轮仅候选。


## Annual M1 past papers (2012–2025)

The independently registered source `m1pp` uses `exam_paper`, exact annual pairs `{year}_M1.pdf` / `M1_{year}ms.pdf`, and publication_year equal to the actual source year. `m1pp-chYYYY` retains the schema-compatible source-part syntax; YYYY denotes the examination year, not a curriculum chapter. Each full printed question receives one six-digit local ID. Language duplicates, answer space, formula tables and examiner comments are not additional questions. Existing QD/MK identities remain unchanged.

The scope binds the annual PDF hashes, complete question boundaries and exact candidate/held partition. The eight independent review checks and exact batch/scope byte hashes remain mandatory. Source answers may be typed excerpts (`source_partial_solution`) with full original MS page images; their marking annotations are source evidence, not Joy-created marking. Unknown printed page numbers remain null.

`provenance.supplementary_assets` may attach an original reference table outside the question stem range. Each entry must carry `reference`, `sha256`, `source_sha256` and `pdf_page`; the validator checks raw file bytes, same question-PDF identity and actual document page range on acceptance and every query. This does not broaden the question stem boundary or imply a new question. No PP promotion is authorized by candidate intake.

## Paired M1 school mock papers (2026-11-02)

The current user request authorizes candidate intake of the ten exact question/MS pairs listed in `data/staging/mock-papers-20261102/manifest.json`: WYK2022, BHJS2022, DBS2021/2022, SJC2021/2022, SMCC2022, HLMSS2023 Section A, Carmel2022 and SPC2019. `MOCK_PAPERS` restricts registration to these exact filenames and binds each pair to an independent `m1mock-<school>` identity and its source year. Carmel's supplied filenames begin `olr`; the original cover identifies Carmel Secondary School. Filename abbreviations are not sufficient evidence for unknown publisher metadata.

`m1mock-<school>-chYYYY-000NNN` retains original whole-question numbering. Similar or repeated questions from different schools retain separate source identities and their own MS; answers must never be borrowed from a similar paper. HLMSS has only the supplied Section A and is not represented as a complete full paper. Original question and marking-reference page images, original table appendices and PDF SHA identities remain separately bound. Source answer excerpts are `source_partial_solution`; MS images preserve the original marking instructions, not an independently authored solution.

The existing candidate/held partition and all eight independent review checks still apply. Printed page numbers are transcribed from the page, or null when absent; they are not inferred from PDF page positions. Source errors and material missing conditions remain held without guessing a repair. Original-table approximations can be preserved with explicit precision notes. Candidate intake does not authorize formal promotion or change the current release.

## Mock-paper correction supplements (2026-11-02)

The user separately requested mathematical review and correction of the eleven held mock questions. Existing bound `joy_local_erratum_v1` supplements now also accept an exact `MOCK_PAPERS` source pair with matching school identity and source year. No generic mock-prefix allowance is added. The previously accepted partition, frozen original package/all-records hashes, source scope and held-only identity checks remain mandatory; already accepted records cannot be overwritten.

Seven questions preserve the exact raw question as their corrected question body and replace only the independently labelled Joy solution. Four model corrections are explicitly described in `data/staging/mock-errata-20261102/user-choices.json` and the content-review report; the three substantive choices were selected by the user. Corrected content must carry `joy_erratum`, retain the original question/MS/assets, and supply the complete identified `joy_corrected_solution`. Formal publication still requires its own approved proposal.
