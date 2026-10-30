# M1 Chapter Taxonomy（初稿）

## 目的

本 taxonomy 为 M1 题目提供稳定的 `canonical_chapter_id`，以支持未来按章节检索。初稿依据香港教育局《Learning Units of Module 1 (Calculus and Statistics) of Senior Secondary Mathematics Curriculum》的学习单元建立。

官方资料：<https://www.edb.gov.hk/attachment/en/curriculum-development/kla/ma/curr/ME_KLACG_eng_2017_12_08.pdf>

书本中的章节标题不直接充当 canonical ID。处理数据源时，应把原书章节标题原样保存在 `source_chapter`，再映射到下列一个 `canonical_chapter_id`。

## ID 规则

```text
m1-<domain>-<official-unit-number>-<slug>
```

领域代码：

- `fk`: Foundation Knowledge
- `ca`: Calculus
- `st`: Statistics
- `fl`: Further Learning Unit

已发布的 ID 应保持稳定；显示名称可以修订，但不得复用或静默更换 ID。

## Canonical Chapters

### Foundation Knowledge

| Unit | `canonical_chapter_id` | Official learning unit | 中文工作名 |
|---:|---|---|---|
| 1 | `m1-fk-01-binomial-expansion` | Binomial expansion | 二项式展开 |
| 2 | `m1-fk-02-exponential-logarithmic-functions` | Exponential and logarithmic functions | 指数函数与对数函数 |

### Calculus

| Unit | `canonical_chapter_id` | Official learning unit | 中文工作名 |
|---:|---|---|---|
| 3 | `m1-ca-03-derivative-of-a-function` | Derivative of a function | 函数的导数 |
| 4 | `m1-ca-04-differentiation-of-a-function` | Differentiation of a function | 函数的微分法 |
| 5 | `m1-ca-05-second-derivatives` | Second derivatives | 二阶导数 |
| 6 | `m1-ca-06-applications-of-differentiation` | Applications of differentiation | 微分法的应用 |
| 7 | `m1-ca-07-indefinite-integration-and-applications` | Indefinite integration and its applications | 不定积分及其应用 |
| 8 | `m1-ca-08-definite-integration-and-applications` | Definite integration and its applications | 定积分及其应用 |
| 9 | `m1-ca-09-trapezoidal-rule` | Approximation of definite integrals using the trapezoidal rule | 梯形法则近似定积分 |

### Statistics

| Unit | `canonical_chapter_id` | Official learning unit | 中文工作名 |
|---:|---|---|---|
| 10 | `m1-st-10-conditional-probability-bayes-theorem` | Conditional probability and Bayes' theorem | 条件概率与贝叶斯定理 |
| 11 | `m1-st-11-discrete-random-variables` | Discrete random variables | 离散随机变量 |
| 12 | `m1-st-12-probability-distribution-expectation-variance` | Probability distribution, expectation and variance | 概率分布、期望值与方差 |
| 13 | `m1-st-13-binomial-distribution` | The binomial distribution | 二项分布 |
| 14 | `m1-st-14-poisson-distribution` | The Poisson distribution | 泊松分布 |
| 15 | `m1-st-15-applications-binomial-poisson` | Applications of the binomial and the Poisson distributions | 二项分布与泊松分布的应用 |
| 16 | `m1-st-16-normal-distribution-basics` | Basic definition and properties of the normal distribution | 正态分布的定义与性质 |
| 17 | `m1-st-17-standardisation-normal-table` | Standardisation of a normal variable and use of the standard normal table | 正态变量标准化与标准正态分布表 |
| 18 | `m1-st-18-applications-normal-distribution` | Applications of the normal distribution | 正态分布的应用 |
| 19 | `m1-st-19-sampling-distribution-point-estimates` | Sampling distribution and point estimates | 抽样分布与点估计 |
| 20 | `m1-st-20-confidence-interval-population-mean` | Confidence interval for a population mean | 总体均值的置信区间 |

### Further Learning Unit

| Unit | `canonical_chapter_id` | Official learning unit | 中文工作名 |
|---:|---|---|---|
| 21 | `m1-fl-21-inquiry-investigation` | Inquiry and investigation | 探究与研究 |

## 初始归类规则

1. 每道 reviewed 题目必须指定一个主要 `canonical_chapter_id`。
2. 归类依据是题目的主要考核目标，不是关键词或页码。
3. 跨章节题仍只指定一个主要 `canonical_chapter_id`；其他概念以后写入 `topic_ids`。
4. `source_chapter` 保存原书章节标题，不替代 `canonical_chapter_id`。
5. 如果无法可靠归类，`canonical_chapter_id` 应为 `null`，record 状态应为 `review_needed`，不得猜测章节。

## 当前限制

- 这是 syllabus-aligned 初稿，不代表 `M1 Quick Drill.pdf` 的实际目录结构。
- 尚未定义细粒度 topic taxonomy；`topic_ids` 在第一阶段可以为空数组。
- 尚未读取或处理 `M1 Quick Drill.pdf`，因此没有建立 source chapter mapping。
