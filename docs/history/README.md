# Joy-M1-AI-Database

香港中学文凭考试数学延伸部分单元一（M1：微积分与统计）的独立题目 corpus 项目。

本项目与任何 Joy M2 AI Database 完全隔离，不读取、依赖或修改 M2 的代码、数据库、schema、测试或文档。

## 当前范围

当前已完成 Phase 1 的 Task 1–4.1：

1. 初始化项目；
2. 定义 M1 chapter taxonomy 初稿；
3. 定义 question JSON schema 初稿；
4. 冻结最小 ingestion contract 与 validation rules；
5. 完成 chapter-file ingestion compatibility patch。

尚未开始 PDF reconnaissance、拆分、题目 ingestion、SQLite 导入或 query smoke test。

## 数据原则

- 一道完整题目对应一个 record。
- `(a)(b)(c)` 等小问保留在同一 record 中，不拆题。
- `question_text_raw` 保存完整原始题目文本。
- 每条记录使用稳定且唯一的 `question_id`。
- 一本教材是一个 logical source；按 chapter 拆分的 PDFs 使用独立 `source_part_id`，但共用同一个 `source_id`。
- `question_id` 使用 source-part-local reading order，不受 chapter 上传顺序影响。
- 第一阶段允许 `difficulty`、`tags`、`answer` 和 `solution` 为空。
- 第一阶段优先保证题目完整性、章节归属及 source/page provenance。

## 目录

```text
Joy-M1-AI-Database/
├── README.md
├── PROJECT_STATE.md
├── docs/
│   ├── M1_TAXONOMY.md
│   ├── DATA_SCHEMA.md
│   └── INGESTION_STANDARD.md
├── data/
│   ├── raw/
│   ├── staged/
│   ├── reviewed/
│   └── database/
├── sources/
├── scripts/
├── tests/
└── output/
```

## 第一批正式数据源

Logical source：`M1 Quick Drill`（`source_id = "m1qd"`）。允许按原书 chapter 拆成多个 source-part PDFs 后分别上传。

尚未读取、复制或处理任何 chapter PDF。
