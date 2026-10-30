# Minimal Ingestion Standard

- Status: Frozen for chapter-file Task 5A
- Contract version: `1.1`
- Frozen: 2026-09-08
- Scope: M1 source registration through staged-record validation

## 1. Purpose and Scope

本标准定义任何 M1 PDF 进入 corpus 时必须遵守的最小 ingestion contract。一本教材是一个 logical source；用户可预先按原书章节拆成多个 source-part PDFs，并逐个上传和 ingestion：

```text
raw source
→ source registration
→ chapter mapping
→ question segmentation
→ staged records
→ validation
→ reviewed records
→ database import
```

Task 4 与 Task 4.1 只冻结前六步及进入 `reviewed` 的最低门槛，不执行 PDF ingestion。当前不包含 OCR 实现、SQLite、正式 pipeline、audit、release 或 migration framework。

## 2. Core Invariants

以下规则优先于提取便利性：

1. 一个原书题号对应一个完整 question record。
2. `(a)(b)(c)` 及更深层小问不得拆成独立 records。
3. 跨页题仍是一个 record。
4. 原始文本与数学语义不得被静默改写。
5. 每个 record 必须可追溯到已注册 logical source、source part 和明确 PDF 页范围。
6. 不确定内容必须进入 `review_needed`，不得猜测。
7. `question_id` 与 M2 项目、页码、chapter 上传顺序及可修改内容完全解耦。
8. 一本教材的多个 chapter PDFs 共用一个 `source_id`，每个物理 PDF 使用独立稳定的 `source_part_id`。

## 3. Folder Responsibilities

| Path | Purpose |
|---|---|
| `sources/` | 保存 logical-source / source-part registrations 及对应 source-part 文件；PDF 视为只读输入 |
| `data/raw/` | 保存尚未组成 question records 的原始提取材料；不得覆盖 source 文件 |
| `data/staged/` | 保存已分题、尚未达到 reviewed 门槛的 records |
| `data/reviewed/` | 只保存通过最低质量门槛的 records |
| `data/database/` | 预留给后续 SQLite 数据库；Task 4 不创建内容 |
| `scripts/` | 预留给后续 ingestion/validation 工具；Task 4 不创建实现 |
| `tests/` | 预留给后续机械校验测试；Task 4 不创建实现 |
| `output/` | 预留给后续用户可读导出结果 |

## 4. Logical Source Registration

Source registration 表示整本教材或完整逻辑资料，不表示某一个物理 PDF 文件。每个 logical source 在登记 source parts 前必须完成一条 registration。建议后续存为 `sources/<source_id>/source.json`；Task 4.1 只定义逻辑结构，不创建 registration 文件。

| Field | Type | Required | Rule |
|---|---|---:|---|
| `source_id` | string | Yes | 人工分配的稳定 ID；不得从文件名自动生成 |
| `source_title` | string | Yes | logical source 的正式或封面标题 |
| `source_type` | string | Yes | logical content 类型，例如 `textbook`；不是物理文件格式 |
| `subject` | string | Yes | 本项目固定为 `M1` |
| `edition` | string or null | Yes | 无法确认时为 `null` |
| `publisher` | string or null | Yes | 无法确认时为 `null` |
| `publication_year` | integer or null | Yes | 四位年份；无法确认时为 `null` |
| `language` | string | Yes | 单语使用 BCP 47 tag；多语使用 `mul` |
| `notes` | string or null | Yes | logical-source 级说明；没有时为 `null` |

ID 约束：

- `source_id` 使用小写 ASCII 字母、数字和连字符，并以字母开头。
- ID 一经用于 question record，不得因文件改名而改变或复用。
- 同一教材的所有 chapter PDFs 必须引用同一 logical-source registration，不得为每章创建新 `source_id`。
- 若教材题目集合发生实质改变，必须先人工判断是否属于新 edition；不得自动覆盖既有 source identity。

第一本书只预留以下已确认值，其他字段留待 Task 5A 只读 reconnaissance 后登记：

```text
source_id = m1qd
source_title = M1 Quick Drill
subject = M1
```

## 5. Source-Part Registration

每个 chapter PDF 对应一条 source-part registration。建议后续存为 `sources/<source_id>/parts/<source_part_id>.json`；Task 4.1 不创建实际文件。

| Field | Type | Required | Rule |
|---|---|---:|---|
| `source_part_id` | string | Yes | 物理 chapter PDF 的稳定 ID |
| `source_id` | string | Yes | 必须引用已注册 logical source |
| `part_order` | integer | Yes | 原书 chapter 顺序，从 1 开始；不受上传顺序影响 |
| `source_chapter` | string | Yes | 原书 chapter 名称，原样保存 |
| `file_name` | string | Yes | 当前物理 PDF 文件名，不含目录 |
| `page_count` | integer | Yes | 当前 source-part PDF 的实际页数，必须大于 0 |
| `file_hash` | string or null | No | 可选内容指纹；如使用，格式为 `sha256:<64 lowercase hex>` |
| `notes` | string or null | Yes | source-part 级版式或例外说明；没有时为 `null` |

示例仅定义结构，不表示已经读取或登记该 PDF：

```json
{
  "source_part_id": "m1qd-ch07",
  "source_id": "m1qd",
  "part_order": 7,
  "source_chapter": "Applications of Differentiation",
  "file_name": "M1QD_07_Applications_of_Differentiation.pdf",
  "page_count": 18,
  "file_hash": null,
  "notes": null
}
```

身份规则：

- `source_part_id` 格式为 `<source_id>-ch<至少两位原书 chapter 序号>`，例如 `m1qd-ch07`。
- `ch` 后的数字必须等于零填充后的 `part_order`；例如 `part_order = 7` 对应 `ch07`。
- `source_part_id` 依据原书 chapter identity 人工确定，不得根据随机上传顺序或临时文件名自动生成。
- `part_order` 是原书 chapter 顺序，并在同一 logical source 内唯一。
- 即使 Chapter 7 是第一份上传文件，仍使用 `source_part_id = "m1qd-ch07"` 和 `part_order = 7`；不得改写为 Chapter 1。
- `source_part_id` 一经被 question record 引用，不得因文件改名或重复上传而变化或复用。
- `file_hash` 只用于识别输入是否变化；Task 4.1 不设计 content-addressed storage。

## 6. Question Identity

格式：

```text
<source_part_id>-<六位 source-part-local 序号>
```

例如：

```text
m1qd-ch07-000001
m1qd-ch07-000002
```

规则：

1. 完成当前 source part 的 question boundary 与 reading-order 判定后，在该 part 内按 deterministic reading order 从 `000001` 连续编号。
2. 序号不是原书题号、PDF 页码或 canonical chapter 编号。
3. 同一原书题号只有一个 `question_id`；所有小问共用该 ID。
4. 跨页题仍只分配一个 ID，并以题目开始位置参与排序。
5. 每个 question record 必须同时引用 `source_id` 和 `source_part_id`；后者必须属于前者。
6. Chapter 上传顺序不得影响 ID。Chapter 7 即使先于 Chapter 1 上传，其首题仍为 `m1qd-ch07-000001`。
7. 重复 ingestion 同一未改变 source part 时，必须按同一边界与顺序重建相同 IDs，并以 ID 更新既有 record，不得追加副本。
8. record 一经进入 `reviewed`，不得因 wording、normalization、tag、difficulty、answer 或 solution 修改而改变 ID。
9. 已使用的 ID 不得分配给另一道题。

## 7. Deterministic Reading Order

每个 source part 的 local sequence 必须按以下优先顺序生成：

1. **Source-part boundary**：只在当前 registered source part 内排序；其他 chapters 是否已上传不影响本 part。
2. **PDF page order**：按当前 source-part PDF 内的 1-based page index 从小到大。
3. **Single-column page**：同页从上到下。
4. **Multi-column page**：默认先完成最左栏从上到下，再依次处理右侧各栏；跨栏题在完整结束后才进入下一题。
5. **Explicit source cues**：若连续打印题号、箭头或明确版面指示与默认栏顺序冲突，以 source 明示顺序为准，并在 source `notes` 记录例外。
6. **Cross-page question**：归属于题目开始页与开始位置；下一页 continuation 在新题开始前并入同一 record。

内容是否计入题目：

- 页眉、页脚、装饰、版权行及独立页码不计入题目。
- 章节标题不作为 question record，但原样写入 `source_chapter`。
- 只要说明文字、shared stem 或 given information 约束该题，就必须并入该题的 `question_text_raw`；同一 shared stem 约束多题时，各相关 record 均须保留该上下文。
- 已完整示范并附解答的 worked example 不作为练习题 record；边界不清时设为 `review_needed`。
- 答案区不计入 `question_text_raw`；answer/solution 按第 13 节处理。

在相同 source part、相同 segmentation 与相同规则下，local question sequence 必须可重复生成。需要重建全书顺序时，先按 `part_order`，再按 part-local sequence 排序；不得按上传时间排序。

## 8. Complete Question Boundary

“一道完整题目”从一个 printed question number 开始，到下一道同层级 printed question number、章节结束或 source 结束前为止，并必须包含所有与作答有关的内容：

- printed question number；
- stem 与 shared stem；
- 全部 subquestions；
- formulas 及数学符号；
- tables；
- diagrams 或 image references；
- conditions、限制及 given values；
- marks，如原书存在；
- subsequent-page continuation。

例如：

```text
1.
(a)
(b)
(c)
```

以上整体只生成一个 record。若同一题号内的小问内容彼此独立，仍不得拆题。若题目边界、continuation 或 shared stem 无法可靠判断，保留可见内容并设 `status = "review_needed"`。

`subquestion_labels` 按深度优先 reading order 保存。嵌套小问使用完整路径避免歧义，例如：

```json
["(a)", "(a)(i)", "(a)(ii)", "(b)"]
```

## 9. Chapter Mapping

每条 question record 同时保存：

```text
canonical_chapter_id
source_chapter
```

规则：

- `source_chapter` 忠实保存 source 中的原始章节名称，不翻译、不润色，也不为适配 taxonomy 而改写。
- Question record 的 `source_chapter` 必须与其 source-part registration 一致。
- `canonical_chapter_id` 必须映射到 `M1_TAXONOMY.md` 中已存在的 ID。
- 每题默认只有一个 primary `canonical_chapter_id`。
- secondary concepts 可暂存于 `topic_ids`；Task 4 不定义复杂多标签 taxonomy。
- mapping 不确定时，`canonical_chapter_id` 为 `null` 且状态必须为 `review_needed`，不得猜测。
- source 章节无法确认时，`source_chapter` 为 `null` 且状态必须为 `review_needed`；进入 `reviewed` 前必须补为非空原文。

## 10. Page Provenance

每条 question record 必须包含：

```text
pdf_page_start
pdf_page_end
printed_page_start
printed_page_end
```

规则：

- `pdf_page_start` 和 `pdf_page_end` 使用当前 **source-part PDF 内部的 1-based page index**，两端均包含在范围内。
- 每个 source-part PDF 的第一页恒为 `1`，不受原书印刷页码影响。
- 两个 PDF page 字段必须是正整数、不得超过该 source part 的 registered `page_count`，且 start 不得大于 end。
- 单页题的 start 与 end 相同。
- 跨页题的范围覆盖 stem、全部 continuation、shared context 及依赖 assets 所在页。
- printed page 按 source 可见形式保存为字符串；单页时 start 与 end 相同。
- printed page 不存在或经核实不可见时，两字段均为 `null`。
- printed page 只是 source provenance，不参与 question identity。
- 不得假设 PDF page 与 printed page 相同。

例如，`source_part_id = "m1qd-ch07"`、`pdf_page_start = 3`、`pdf_page_end = 4` 表示 Chapter 7 PDF 内的第 3–4 页，而不是原书第 3–4 页。

## 11. Text Preservation and Normalization

### `question_text_raw`

- 最大限度忠实原题，包括 printed question number、stem、全部小问、条件、given values、marks 及必要 shared context。
- 不翻译、不润色、不改写数学内容，也不以 normalized 文本覆盖 raw。
- 保留有语义的换行、标签顺序和可辨认符号。
- 无法辨认处不得猜测；可明确标记 `[UNREADABLE]` 并设为 `review_needed`。

### `question_text_normalized`

这是必备但可为 `null` 的派生字段。只有在不改变数学语义时才可写入，允许操作限于：

- 统一换行符；
- 移除明确由 OCR 造成的重复空格或断词；
- 统一能一一对应且不会改变含义的 Unicode 符号；
- 保持题号、小问、条件、数字、变量、运算符及公式顺序不变。

不得在 normalized 文本中推断缺字、修正数值、替换变量、补写公式或改写题意。若无法保证安全，保留 raw、令 normalized 为 `null`，并在需要人工判断时设为 `review_needed`。

Task 4.1 不开发 OCR。

## 12. Mathematical Content and Assets

### Mathematical content

- 分数、根号、指数、上下标、极限、矩阵、积分、概率符号及其他数学表达式不得静默改写。
- 不强制在第一阶段转换为 LaTeX。
- 无法可靠解析的表达式必须保留 source 位置并进入 `review_needed`，不得猜测。
- 图像型公式可以暂时作为 `formula` asset 引用。

### Diagrams, tables and images

题目依赖 diagram、table、image 或图像型公式时，必须在同一 record 的 `assets` 中登记。每个 asset 至少包含：

| Field | Rule |
|---|---|
| `asset_type` | `diagram`、`table`、`image`、`formula` 或 `other` |
| `pdf_page` | asset 所在的 1-based PDF page index |
| `reference` | 可解析的 local path 或 source-region reference |
| `caption` | 可选；source 中没有 caption 时可省略 |

Task 4.1 不实际抽图。即使本地 asset 尚未生成，`reference` 也必须明确指向 registered source part 的页或区域，使题目离开原 PDF 后仍能判断其依赖。asset 页必须落在该题 `pdf_page_start` 至 `pdf_page_end` 范围内。

## 13. Answers and Solutions

第一阶段允许：

```text
answer = null
solution = null
```

若 source 含答案或解法：

- 不得混入 `question_text_raw` 或 `question_text_normalized`；
- 应写入独立字段，或在后续设计中建立明确 linkage；
- 缺少 answer/solution 不阻止题目进入 `reviewed`；
- Task 4.1 不实现 answer extraction。

## 14. Minimal Record Lifecycle

| Status | Definition |
|---|---|
| `staged` | 已分出 record，但尚未完成人工或独立验证 |
| `review_needed` | 存在无法安全自动判断的问题，必须人工确认 |
| `reviewed` | 已满足进入数据库前的最低质量标准 |

最小转换规则：

- 新分题 record 从 `staged` 开始。
- 任一 `REVIEW` 问题会使状态变为 `review_needed`。
- 只有在零 `ERROR`、零未解决 `REVIEW` 且完成完整性检查时，才能进入 `reviewed`。
- `WARNING` 不阻止进入 `reviewed`，但必须保留在 validation result 中。
- 若 reviewed record 后来发现完整性或语义问题，应回到 `review_needed`；其 `question_id` 保持不变。

本规则不要求 workflow engine。

## 15. Validation Severity and Gate

### Severity

| Severity | Meaning | Reviewed gate |
|---|---|---|
| `ERROR` | 结构或引用确定无效 | 不允许进入 reviewed dataset |
| `REVIEW` | 无法安全自动判断，必须人工确认 | 未解决前不允许进入 reviewed dataset |
| `WARNING` | 数据可保留，但应记录非阻塞问题 | 允许进入 reviewed dataset |

### Mechanical Validation Checklist

| Code | Severity | Rule |
|---|---|---|
| `E001` | ERROR | `question_id` 格式正确，并在整个 corpus 中唯一 |
| `E002` | ERROR | logical `source_id` 已注册 |
| `E003` | ERROR | reviewed record 的 `canonical_chapter_id` 非空且存在于 `M1_TAXONOMY.md`；任何非空无效 ID 都是错误 |
| `E004` | ERROR | reviewed record 的 `source_chapter` 为非空字符串 |
| `E005` | ERROR | `question_text_raw` 为非空字符串 |
| `E006` | ERROR | PDF page range 为 source-part-local 1-based 正整数、未超过 `source_part.page_count`，且 start <= end |
| `E007` | ERROR | `subquestion_labels` 使用完整路径、顺序与 raw 一致，且没有重复路径 |
| `E008` | ERROR | 不存在重复 `question_id` 或完全相同的重复 question record |
| `E009` | ERROR | 每个 asset reference 非空、可解析，asset 页在题目范围内；不存在 orphan reference |
| `E010` | ERROR | `status` 只能是 `staged`、`review_needed` 或 `reviewed` |
| `E011` | ERROR | 初次 source-part ingestion 的 local ID 后缀与 deterministic reading order 一致，且从 `000001` 连续递增 |
| `E012` | ERROR | `schema_version` 与当前 question schema 一致，且所有必填字段存在 |
| `E013` | ERROR | `source_part_id` 格式正确，并在 source-part registrations 中唯一 |
| `E014` | ERROR | source part 引用的 `source_id` 存在；`part_order` 是正整数并在同一 source 内唯一；ID 的 `ch` 序号与 `part_order` 一致 |
| `E015` | ERROR | question 引用的 `source_part_id` 存在，且该 part 属于 question 的 `source_id` |
| `E016` | ERROR | `question_id` 前缀与 `source_part_id` 一致，六位 local sequence 在该 part 内唯一 |
| `R001` | REVIEW | canonical chapter mapping 缺失或不确定 |
| `R002` | REVIEW | source chapter 缺失或无法确认 |
| `R003` | REVIEW | question boundary、shared stem、双栏顺序或跨页 continuation 存在歧义 |
| `R004` | REVIEW | OCR、normalization 或数学表达式存在语义不确定性 |
| `R005` | REVIEW | 可能缺少题干、小问、条件、数值、marks、table、diagram 或 continuation |
| `R006` | REVIEW | printed page 无法确认且尚未核实为 source 本身不存在 |
| `R007` | REVIEW | 疑似重复题，但无法机械确认 |
| `R008` | REVIEW | asset 依赖或 source-region reference 无法可靠确认 |
| `R009` | REVIEW | 重复上传时 source-part 输入内容与既有 registration 或 reviewed data 不一致 |
| `W001` | WARNING | `edition`、`publisher`、`publication_year` 或 source `notes` 为空 |
| `W002` | WARNING | 已确认 source 没有 printed page，因此 printed page fields 为 `null` |
| `W003` | WARNING | raw 已人工确认可靠，但没有生成 normalized 文本 |
| `W004` | WARNING | `difficulty`、`tags`、`answer` 或 `solution` 尚为空 |

验证结果必须至少记录 record ID、rule code、severity 和 message。Task 4.1 只冻结输出要求，不实现 validator。

## 16. Completeness Gate

任何 record 进入 `reviewed` 前，必须逐项确认：

- printed question number 已保存；
- stem 与适用的 shared stem 完整；
- 所有 subquestions 及嵌套层级完整；
- formulas、符号、conditions、given values 完整；
- tables、diagrams、images 或 formula assets 已登记；
- marks 已保留，如 source 存在；
- 跨页 continuation 已并入；
- 页码范围覆盖所有依赖内容。

不允许为了方便 extraction 丢弃任何部分。无法确认完整性时必须使用：

```text
status = review_needed
```

不得生成看似完整但实际缺失内容的 reviewed record。

## 17. Idempotency and Re-ingestion

1. 相同 `source_id + source_part_id` 所指向的未改变输入，使用相同 segmentation 和 reading-order 规则时，必须生成相同 question boundaries 与 part-local `question_id` 顺序。
2. 当前 source part 的 segmentation 完成前，不得把临时页内编号当作最终 `question_id`。
3. 重复 ingestion 必须按 `question_id` upsert 或比较，不得盲目 append。
4. 与既有 record 内容相同的结果不得创建第二条 identity。
5. wording、normalized text、tags、difficulty、answer、solution 或 review status 的更新只修改原 record。
6. reviewed ID 永不重排、复用或因 metadata 修订而改变。
7. `file_hash` 如存在，可用于确认重复输入；缺少 hash 不改变 identity contract。
8. 若 source-part PDF 输入内容、题目边界、数学语义或 completeness 发生变化，必须报告输入变化并进入 `review_needed`，不得静默覆盖 reviewed 内容。

## 18. Task 5A Entry Condition

Task 4.1 通过后，下一步只能上传并对 `M1 Quick Drill` 的第一个 chapter PDF 做只读 source reconnaissance，确认：

- logical-source 与 source-part registration 缺失字段；
- 该 chapter 的 `source_part_id`、`part_order` 与原书 `source_chapter`；
- source-part PDF / printed page 系统；
- printed question number 模式；
- 单栏或双栏 reading order；
- diagrams、tables、图像型公式及跨页题情况。

该步骤只建立 registrations、分析题目结构并输出该 chapter 的 extraction plan，不整章批量拆题。
