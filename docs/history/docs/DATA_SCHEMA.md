# Question JSON Schema（Task 4.1 兼容性修订）

## Version

- Schema version: `0.3.0`
- Status: Frozen for chapter-file Task 5A
- Source/source-part registration contract: `INGESTION_STANDARD.md`

`0.3.0` 是 Task 4.1 所需的最小破坏性修订：新增 `source_part_id`，并把 question identity 改为 source-part-local sequence，使 chapter PDFs 可以独立上传而不改变题目身份。

## Record Boundary

一道完整题目对应一个 JSON record。题干及 `(a)(b)(c)` 等所有小问必须完整保存在同一个 `question_text_raw` 中，不得拆成多个 records。`subquestion_labels` 只记录和校验小问结构，不产生独立题目 ID。

## Stable ID

`question_id` 格式为：

```text
<source_part_id>-<六位 source-part-local 序号>
```

第一批 logical source 预留 `source_id = "m1qd"`。例如 Chapter 7 使用 `source_part_id = "m1qd-ch07"`，题目 ID 为 `m1qd-ch07-000001`。序号只依据当前 source-part PDF 内的 deterministic reading order 分配，不表示原书题号或页码，也不受 chapter 上传顺序影响。ID 进入 reviewed 后不得因内容或 metadata 修订而改变。

## Source Metadata Boundary

教材级 metadata 由 logical-source registration 管理；物理 PDF 的 `file_name`、`page_count` 等由 source-part registration 管理。Question record 同时保存 `source_id` 和 `source_part_id` 外键及题目级 provenance。`source_chapter` 继续保留在 question record，使记录可独立阅读；其值必须与 source-part registration 一致。

## Field Summary

| Field | Type | Required | Rule |
|---|---|---:|---|
| `schema_version` | string | Yes | 当前固定为 `0.3.0` |
| `question_id` | string | Yes | corpus 内稳定且唯一 |
| `source_id` | string | Yes | 必须引用已注册 logical source；首批预留 `m1qd` |
| `source_part_id` | string | Yes | 必须引用属于该 source 的稳定 chapter part |
| `source_chapter` | string or null | Yes | 原书章节标题；无法确认时为 `null` 并进入 review |
| `canonical_chapter_id` | string or null | Yes | taxonomy 主章节；不确定时为 `null` 并进入 review |
| `pdf_page_start` | integer | Yes | 1-based PDF 起始页，含该页 |
| `pdf_page_end` | integer | Yes | 1-based PDF 结束页，含该页 |
| `printed_page_start` | string or null | Yes | 原书可见起始页码 |
| `printed_page_end` | string or null | Yes | 原书可见结束页码 |
| `source_question_number` | string | Yes | printed question number，原样保存 |
| `question_text_raw` | string | Yes | 完整原始题目文本，含全部小问 |
| `question_text_normalized` | string or null | Yes | 仅安全、确定性格式规范化；可为 `null` |
| `subquestion_labels` | string array | Yes | 按 reading order 保存完整路径；无小问为空数组 |
| `assets` | object array | Yes | diagram/table/image/formula 依赖；无依赖为空数组 |
| `status` | string | Yes | `staged`、`review_needed` 或 `reviewed` |
| `topic_ids` | string array | Yes | secondary topics；第一阶段允许为空数组 |
| `difficulty` | string or null | Yes | `easy`、`medium`、`hard` 或 `null` |
| `tags` | string array | Yes | 第一阶段允许为空数组 |
| `answer` | string or null | Yes | 第一阶段允许为 `null` |
| `solution` | string or null | Yes | 第一阶段允许为 `null` |

## JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://joy.local/schemas/m1-question-0.3.0.schema.json",
  "title": "Joy M1 Question Record",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "question_id",
    "source_id",
    "source_part_id",
    "source_chapter",
    "canonical_chapter_id",
    "pdf_page_start",
    "pdf_page_end",
    "printed_page_start",
    "printed_page_end",
    "source_question_number",
    "question_text_raw",
    "question_text_normalized",
    "subquestion_labels",
    "assets",
    "status",
    "topic_ids",
    "difficulty",
    "tags",
    "answer",
    "solution"
  ],
  "properties": {
    "schema_version": {
      "const": "0.3.0"
    },
    "question_id": {
      "type": "string",
      "pattern": "^[a-z][a-z0-9-]*-ch[0-9]{2,}-[0-9]{6}$"
    },
    "source_id": {
      "type": "string",
      "pattern": "^[a-z][a-z0-9-]*$"
    },
    "source_part_id": {
      "type": "string",
      "pattern": "^[a-z][a-z0-9-]*-ch[0-9]{2,}$"
    },
    "source_chapter": {
      "type": ["string", "null"],
      "minLength": 1
    },
    "canonical_chapter_id": {
      "type": ["string", "null"],
      "pattern": "^m1-(fk|ca|st|fl)-[0-9]{2}-[a-z0-9-]+$"
    },
    "pdf_page_start": {
      "type": "integer",
      "minimum": 1
    },
    "pdf_page_end": {
      "type": "integer",
      "minimum": 1
    },
    "printed_page_start": {
      "type": ["string", "null"],
      "minLength": 1
    },
    "printed_page_end": {
      "type": ["string", "null"],
      "minLength": 1
    },
    "source_question_number": {
      "type": "string",
      "minLength": 1
    },
    "question_text_raw": {
      "type": "string",
      "minLength": 1
    },
    "question_text_normalized": {
      "type": ["string", "null"],
      "minLength": 1
    },
    "subquestion_labels": {
      "type": "array",
      "uniqueItems": true,
      "items": {
        "type": "string",
        "minLength": 1
      }
    },
    "assets": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["asset_type", "pdf_page", "reference"],
        "properties": {
          "asset_type": {
            "type": "string",
            "enum": ["diagram", "table", "image", "formula", "other"]
          },
          "pdf_page": {
            "type": "integer",
            "minimum": 1
          },
          "reference": {
            "type": "string",
            "minLength": 1
          },
          "caption": {
            "type": ["string", "null"],
            "minLength": 1
          }
        }
      }
    },
    "status": {
      "type": "string",
      "enum": ["staged", "review_needed", "reviewed"]
    },
    "topic_ids": {
      "type": "array",
      "uniqueItems": true,
      "items": {
        "type": "string",
        "minLength": 1
      }
    },
    "difficulty": {
      "type": ["string", "null"],
      "enum": ["easy", "medium", "hard", null]
    },
    "tags": {
      "type": "array",
      "uniqueItems": true,
      "items": {
        "type": "string",
        "minLength": 1
      }
    },
    "answer": {
      "type": ["string", "null"]
    },
    "solution": {
      "type": ["string", "null"]
    }
  }
}
```

## Minimal Example

以下仅展示字段形状，不代表已经从 PDF 提取的数据：

```json
{
  "schema_version": "0.3.0",
  "question_id": "m1qd-ch07-000001",
  "source_id": "m1qd",
  "source_part_id": "m1qd-ch07",
  "source_chapter": "Applications of Differentiation",
  "canonical_chapter_id": "m1-ca-06-applications-of-differentiation",
  "pdf_page_start": 3,
  "pdf_page_end": 4,
  "printed_page_start": "87",
  "printed_page_end": "88",
  "source_question_number": "1",
  "question_text_raw": "Example question text with parts (a) and (b).",
  "question_text_normalized": null,
  "subquestion_labels": ["(a)", "(b)"],
  "assets": [],
  "status": "staged",
  "topic_ids": [],
  "difficulty": null,
  "tags": [],
  "answer": null,
  "solution": null
}
```

## Cross-Field Validation

JSON Schema 负责字段类型、必填字段及基本格式。以下规则由后续 validator 按 `INGESTION_STANDARD.md` 机械检查，本阶段不实现：

- `question_id` 在 corpus 中唯一，前缀与 `source_part_id` 一致，local sequence 在该 part 内唯一；
- `source_id` 引用完整且有效的 logical-source registration；
- `source_part_id` 引用完整且有效的 source-part registration，且该 part 属于 record 的 `source_id`；
- reviewed record 的 `source_chapter` 非空并与 source part 一致，`canonical_chapter_id` 存在于 `M1_TAXONOMY.md`；
- `pdf_page_start <= pdf_page_end <= source_part.page_count`；
- printed page 两字段同时为 `null`，或共同描述有效 source 范围；
- `subquestion_labels` 与 raw 中的小问层级、顺序和数量一致；
- asset reference 可解析，且 `pdf_page` 落在题目 PDF page range 内；
- 任一 unresolved REVIEW 问题均禁止 `status = "reviewed"`；
- question suffix 与 source-part-local deterministic reading order 一致；
- `question_text_raw` 包含完整题干及全部依赖内容。
