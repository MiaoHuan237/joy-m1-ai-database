# Task 5A — M1 Quick Drill Chapter 8 Reconnaissance

## 1. Task 5A status

**PASS**

本报告只登记 source/source part、观察题目边界并制定 pilot 计划；未创建 question record、SQLite、ingestion pipeline 或 OCR framework。

## 2. Source-part registration

Logical source：

| Field | Value |
|---|---|
| `source_id` | `m1qd` |
| `source_title` | `M1 Quick Drill` |
| `source_type` | `textbook` |
| `subject` | `M1` |
| `edition` | `null` |
| `publisher` | `Hong Kong Educational Publishing Company Ltd.` |
| `publication_year` | `null` |
| `language` | `mul` |

Source part：

| Field | Value |
|---|---|
| `source_part_id` | `m1qd-ch08` |
| `source_id` | `m1qd` |
| `part_order` | `8` |
| `source_chapter` | `Point Estimation and Confidence Interval / 點估計與置信區間` |
| `file_name` | `M1 Quick Drill-点估计与置信区间.pdf` |
| `page_count` | `32` |
| `file_hash` | `sha256:e9dfe53edce1b2cf0db446e54bcfaf5d3af18342720e9f770e0a81c37d785ff4` |

两份答案 PDF 只用于核对 section 与题号对应关系，不建立新的 `source_id`、`source_part_id` 或 answer records：

- 甲部答案：7 页，SHA-256 `7d8951374cd8bd34d39059d36fb5a8a91425aeaa5a0e1172ad37e5c85c8e7294`
- 乙部答案：10 页，SHA-256 `ad0b71d3671a4b868acb6a90bdcb1a6e9380c3ae14f0e9846da1060819e017a4`

## 3. Chapter mapping

| Field | Value |
|---|---|
| `source_chapter` | `Point Estimation and Confidence Interval / 點估計與置信區間` |
| Primary `canonical_chapter_id` | `m1-st-20-confidence-interval-population-mean` |
| Additional covered unit | `m1-st-19-sampling-distribution-point-estimates` |
| `mapping_confidence` | `medium` |

该教材章把点估计、抽样分布和总体均值置信区间合并在同一 source chapter，而 canonical taxonomy 将其拆为相邻两个学习单元。章节级 primary mapping 取 unit 20；Task 5B 应按每道题的实际内容在 unit 19 与 unit 20 之间选择，不强制整章使用同一 canonical chapter。

## 4. PDF/page structure

- PDF 页码采用当前 source part 内的 1-based 编号：`1–32`。
- 原书印刷页码完整覆盖 `223–254`，每页都可见；稳定关系为 `printed_page = pdf_page + 222`。
- 无独立封面页、无横向页、无旋转页、无缺失印刷页码的页面。
- PDF page 7（printed page 229）是横线书写空间，属于正常版面，不是空白或异常页；不含新题目文字。
- 正文 PDF 每页均为整页图像，未检测到可用 text layer。

## 5. Question structure

按自然阅读顺序观察到三个正式练习 section：

| Section | PDF pages | Printed numbering | Count estimate |
|---|---:|---|---:|
| `應試訓練 8` | 6–12 | 1–4 | 4 |
| `甲部應試特訓 8` | 13–17 | 1–8 | 8 |
| `乙部應試特訓 4` | 24–32 | 1–8 | 8 |

- 第一题是 `應試訓練 8` 的 Q1；最后一题是 `乙部應試特訓 4` 的 Q8。
- 各 section 内题号连续，未发现 skipped number 或异常重复。
- 全章 printed question number 会重复，因为三个 section 都重新从 Q1 编号；这属于正常 section-local numbering。
- PDF pages 4–5、9–10、18–23 含 `應試技巧` / `Section B Train-up Zone (IV)` 的 worked examples 与完整解答；按 frozen ingestion contract 不计作正式练习题 records。
- 小问层级包括 `(a)(b)`、`(a)(i)(ii)`、`(b)(i)(ii)(iii)`，并出现 `(b)(iii)(1)(2)`。
- 多小问题共享同一道题的 stem；未发现跨不同 printed questions 的专用 shared stem。乙部有 section-wide 作答精度说明，后续 extraction 应作为共享上下文保留。

## 6. Estimated question count

`estimated_question_count = 20`，置信度为 high。

估算依据为三个正式练习 section 的 `4 + 8 + 8`；两份答案 PDF 分别覆盖前两组与乙部 Q1–Q8，独立支持该题号结构。该数字仍是 reconnaissance estimate，不分配正式 `question_id`。

## 7. Layout / cross-page / asset findings

- 版式：全章 A4 纵向单栏；自然 reading order 为每页自上而下，再按 PDF page 递增。
- 页眉页脚：章节标题、页码与 `M1 Quick Drill — 必備考題特訓` footer 稳定存在；不能并入题目正文。
- 版面元素：存在 question boxes、shaded solution/tip areas、数据表、stem-and-leaf/table-like layouts、normal-distribution diagrams；无双栏或横向页面。
- 跨页题：乙部 Q5 跨 PDF 28–29，Q6 跨 29–30，Q7 跨 30–31，Q8 跨 31–32。续页通常直接延续 subquestion，未见统一显式 `continued` 标记，边界识别必须查看相邻页。
- PDF page 7 的横线书写空间位于 `應試訓練 8` Q1 与 Q2 之间；它不应被误认作 Q1 的必要题面页。
- 数学内容包括 fractions、roots、powers、logarithms、summation、概率/统计符号、正态分布、样本均值/方差、置信区间以及数据表/图；未观察到 derivatives、integrals、matrices 或 piecewise expressions。
- `text_extraction_suitability = poor`：正文是 image-only PDF。主要损坏风险是 `μ`、`σ`、`λ`、上横线、上下标、根号、不等号、求和上下限、组合符号、小数与百分号被 OCR 错读或丢失。
- `asset_prevalence = medium`：题面中的表格和数据布局较常见，图形在 worked solutions 中也较多。Task 5B 对影响答题语义的表格、图形和图像型公式必须建立 `assets` references；本 Task 不裁图。

代表性边界观察样本（仅 reconnaissance notes，不是 staged records）：

| Sample | Page(s) | Observation |
|---|---:|---|
| 應試訓練 8 Q1 | 6 | 表格/数据布局；单页完整 |
| 應試訓練 8 Q2 | 8 | 公式与多小问；单页完整 |
| 應試訓練 8 Q3 | 11 | 概率分布内容；单页完整 |
| 應試訓練 8 Q4 | 12 | 表格与多小问；单页完整 |
| 甲部 Q1 | 13 | section reset；数据型题面 |
| 甲部 Q4 | 14 | 样本均值/概率表达 |
| 甲部 Q8 | 17 | 多层 subquestions |
| 乙部 Q1 | 24 | section reset；较深小问层级 |
| 乙部 Q5 | 28–29 | table/stem 跨页延续 |
| 乙部 Q8 | 31–32 | stem/subquestions 跨页延续 |

## 8. Extraction risk matrix

| Risk | Level | Reason |
|---|---|---|
| question boundary | MEDIUM | 三个 section 独立重编号，并夹有 worked examples、解答页与书写空间。 |
| reading order | LOW | 全章单栏纵向，section 与页序清晰。 |
| cross-page loss | HIGH | 乙部 Q5–Q8 连续跨页，续页直接延续小问且无统一 continuation 标记。 |
| math corruption | HIGH | 正文无 text layer，复杂统计符号、上下标和不等号必须从图像恢复。 |
| asset loss | MEDIUM | 表格与结构化数据会影响语义，部分题目/解答含图形。 |
| page provenance | LOW | 32 页均有连续印刷页码，且与 PDF page 存在稳定 `+222` offset。 |
| canonical mapping | MEDIUM | 一个 source chapter 同时覆盖 canonical units 19 与 20，需题目级判断。 |

## 9. Recommended Task 5B strategy

选择 **Strategy C — Image/layout-first**：

```text
page rendering and layout inspection
→ question-boundary index
→ image-based transcription
→ page-aware validation
→ visual verification of every pilot record
```

原因是题目 PDF 没有可用 text layer；两份答案 PDF 的文本层只能辅助核对题号和答案关系，不能替代题面图像转录。Task 5B 不应因此开发通用 OCR framework。

## 10. Recommended pilot size

推荐 `10 questions`。

10 道足以覆盖三个 section、section-local 重编号、表格/公式、多层 subquestions、单页题与跨页题，同时只处理估算 20 题中的一半，符合 pilot 而非整章 ingestion 的范围。

## 11. Open blockers

无 Task 5B pilot 的阻碍。

答案 companion files 目前没有单独的 registration contract；这不阻碍题目 pilot。若后续要正式导入 answer/solution，应先在既有最小 schema 范围内明确 companion provenance，不能在本 Task 临时扩展。

## 12. PROJECT_STATE

- Task 1–3：Complete
- Task 4：PASS / ingestion contract frozen v1.0
- Task 4.1：PASS / ingestion contract frozen v1.1
- Task 5A：PASS
- 已登记 logical source `m1qd` 与 source part `m1qd-ch08`
- 正式 question records：0
- SQLite database：未创建
- ingestion/OCR pipeline：未创建

## 13. 下一步唯一推荐行动

执行 **Task 5B — `m1qd-ch08` 10-question image/layout-first pilot**：先建立全章边界索引以固定 reading order，再只正式拆分 10 道代表性题目，并逐题进行题面完整性、subquestion、page provenance、数学符号与 asset-reference 视觉校验；暂不整章 ingestion。
