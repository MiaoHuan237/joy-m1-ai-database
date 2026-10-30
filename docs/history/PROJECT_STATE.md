# Project State

- Project: `Joy-M1-AI-Database`
- Phase: Phase 1 — corpus ingestion workflow foundation
- Updated: 2026-09-10
- Scope boundary: M1 only; fully isolated from Joy M2 AI Database

## Task Status

| Task | Status | Current result |
|---|---|---|
| 1. 初始化项目 | Complete | 最小目录结构及基础文档已创建 |
| 2. 定义 M1 chapter taxonomy | Complete (draft) | 采用教育局 M1 官方学习单元作为 canonical taxonomy 初稿 |
| 3. 定义 question JSON schema | Complete (revised) | schema 已按 Task 4.1 contract 升至 `0.3.0` |
| 4. 建立 ingestion standard | Complete (frozen v1.0) | ingestion contract、lifecycle、validation 与 completeness rules 已冻结 |
| 4.1 Chapter-file ingestion compatibility patch | Complete (frozen v1.1) | 已冻结 logical source、source part 与 part-local question identity |
| 5A. M1 Quick Drill source reconnaissance | Complete (PASS) | 已登记 `m1qd-ch08`，确认 32-page page system、三组题号结构与 image/layout-first pilot 计划 |
| 5B. M1 Quick Drill Chapter 8 pilot extraction | Not started | 下一步只拆 10 道代表性题目；不得整章 ingestion |
| 5. 拆分 M1 Quick Drill | In progress | Task 5A 已完成；尚无正式 question records |
| 6. 校验 question count / chapter / page / subquestion completeness | Not started | 无实现 |
| 7. 导入 SQLite | Not started | 未创建数据库或 pipeline |
| 8. 最小 query smoke test | Not started | 无实现 |

## Confirmed Decisions

- M1 与 M2 数据、代码和项目状态完全隔离。
- `M1 Quick Drill` 是单一 logical source，source ID 预留为 `m1qd`；各 chapter PDF 不创建新 `source_id`。
- 已创建 logical-source registration `sources/m1qd/source.json`；edition 与 publication year 尚未确认。
- 已确认首个 source part 为 Chapter 8：`source_part_id = "m1qd-ch08"`、`part_order = 8`、`source_chapter = "Point Estimation and Confidence Interval / 點估計與置信區間"`。
- `m1qd-ch08` 题目 PDF 共 32 页；PDF pages 1–32 对应 printed pages 223–254，稳定关系为 `printed_page = pdf_page + 222`。
- Chapter 8 同时覆盖 canonical units 19 与 20；章节级 primary mapping 为 `m1-st-20-confidence-interval-population-mean`，mapping confidence 为 `medium`，后续按题目实际内容选择 unit 19 或 20。
- Chapter 8 正式练习题估算为 20 道（`應試訓練 8`：4、`甲部應試特訓 8`：8、`乙部應試特訓 4`：8）；该数字尚未形成正式 identities。
- Chapter 8 正文 PDF 无可用 text layer；Task 5B 冻结使用 image/layout-first strategy，pilot size 为 10。
- 两份答案 PDF 目前只用于 reconnaissance correspondence check，未建立 answer records 或独立 source identities。
- 每个 chapter PDF 使用依据原书章节顺序确定的稳定 `source_part_id`，例如 `m1qd-ch07`；`part_order` 不受上传顺序影响。
- `question_id` 使用 `<source_part_id>-<六位 part-local 序号>`，例如 `m1qd-ch07-000001`；ID 不受其他 chapters 上传顺序影响。
- reviewed ID 不得因 wording normalization、difficulty、tags 或其他 metadata 修订而改变。
- canonical chapter 采用 M1 官方学习单元并存为 `canonical_chapter_id`；书本原章节名另存为 `source_chapter`。
- 完整题目正文保存在 `question_text_raw`；安全的确定性规范化文本可另存为 `question_text_normalized`。
- 小问标签记录在 `subquestion_labels`，所有小问仍属于同一个 record。
- PDF provenance 使用当前 source-part PDF 内的 1-based `pdf_page_start` / `pdf_page_end`；printed pages 继续忠实保存原书页码。
- 题目依赖的 diagram、table、image 或图像型公式记录在 `assets`。
- record lifecycle 固定为 `staged`、`review_needed`、`reviewed`。

## Explicitly Out of Scope Now

- 整章 PDF 批量拆题或 OCR framework
- 通用 ingestion、审核或发布 pipeline
- SQLite schema、数据库文件及迁移
- audit、release、migration 基础设施
- worksheet、自动选题或检索功能

## Next Action

唯一推荐的下一步是 Task 5B：对 `m1qd-ch08` 执行 10-question image/layout-first pilot；先建立全章边界索引以固定 reading order，再只正式拆分 10 道代表性题目并逐题视觉校验，暂不整章 ingestion。
