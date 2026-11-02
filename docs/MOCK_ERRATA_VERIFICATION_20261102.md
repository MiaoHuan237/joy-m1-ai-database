# 模拟卷11道待审题Joy勘误入库（2026-11-02）

11题已逐题重新推导全部小问，通过独立内容复核后作为6组绑定历史证据的勘误补充包接收。七题不改题干，只另存正确完整解答；四题作明确的Joy模型修订。原题ID、raw文字、原MS、原图及历史待审记录均保留，不把Joy修订冒称学校/出版社/官方勘误。

当前候选存储680完整题、1949小问标签，包含正式564题；未发布116题。本批模拟卷已提供的116完整题均已进入候选，当前模拟卷待审0。HLMSS仍仅有甲部8题，未提供乙部；历史数学王估计课后Q4仍缺题干，未伪造入库。正式564题/1581标签及release保持不变；无promotion、无GitHub推送，本地web-data仍564正式快照。

| 题目ID | 勘误及正确结论 |
|---|---|
| m1mock-bhjs-ch2022-000001 | 排除导致条件概率大于1的分支；P(B)=0.4、P(A′)=0.72，两事件不互斥。 |
| m1mock-hlmss-ch2023-000006 | 因式分解补乘因子4；最大8、最小−√6/2。 |
| m1mock-hlmss-ch2023-000008 | 代入导数保留负号；k=1，所求极限−4。 |
| m1mock-carmel-ch2022-000005 | 修正三次项误写；a=3，三次系数−2152/3。 |
| m1mock-carmel-ch2022-000009 | 修正源解温度上界笔误；m=35.9、σ=2.5按原正态表，最少25杯；最后两项概率约0.457623、0.661278。 |
| m1mock-carmel-ch2022-000011 | 弱下界不足以反驳命题；以16段梯形严格下界及精确有理数证书证明V/β>0.9，应同意Carl。 |
| m1mock-spc-ch2019-000011 | 使用一致未过早舍入值B1≈42.436384786、B2≈41.435114352；百分误差>2.359462%，不同意少于2%的说法。 |
| m1mock-dbs-ch2021-000011 | 用户选择改求灰松鼠四年净增加量，约1.3694千只；红松鼠数与净增量之比>1.1796648>1.1，不同意。 |
| m1mock-dbs-ch2022-000011 | 用户选择(b)为独立重新拟合模型并求最小k；可行整数5、6、…，最小5，不沿用前模型的衔接上界。 |
| m1mock-dbs-ch2022-000012 | P车路程变化率改为有向速度；A=25/104、极值时刻7.5秒、k=2/15、B≈3.5818。 |
| m1mock-carmel-ch2022-000012 | 用户选择局部关系P=(5/2)e^(w²−1)，非负w；最大增长时w=1且P=2.5兼容，w′=ln2≈0.6931>0.2。 |

这些是关键结论摘要；库内Joy解保存每题全部小问的推导。原来源答案可能有已知错误，教学使用必须读取question_text_normalized与provenance.independent_solution。

## 验证证据

- 作者与内容复核者独立：simple/models两位作者，mock_errata_engineering逐题看原页并重新计算，六组review绑定最终batch/scope SHA及八项检查。Carmel11采用精确Fraction认证，未以数值积分冒充证明。
- 工程改动仅放行已登记精确学校/年份模拟卷配对的绑定勘误；无通用前缀通道。独立工程审查无阻碍。
- 57项全套测试通过；新集成测试确有修改前失败、修改后通过证据。合成数据与真实候选分离。
- 原669候选记录及provenance逐字段不变；原564正式查询完全相同。11题raw、原MS、原图及其来源绑定逐项保留，所有Joy完整解答回读通过。
- 六组重复accept未增加重复记录，每组抽1题通过公开只读query；全部11题在全量查询中回读核验。
- 备份`backups/m1-mock-errata-20261102`，恢复`backups/restored/m1-mock-errata-20261102-check`；4873份文件SHA及恢复后的正式/候选完整查询一致。

## 本地读取

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 query --dataset candidate --search m1mock-carmel-ch2022-000012
```

默认query仍仅正式564题。候选680不等于正式680；后续正式发布需要另行准备提案及明确批准。

证据目录：data/staging/mock-errata-20261102/。实际用户选择user-choices.json；逐题全解simple/draft.json、models/draft.json；独立复核review/content-review.md及independent-recomputation.json；各来源batch/scope/review/acceptance；verification.json、idempotence.json、readback.json及recovery-verification.json。历史mock-papers-20261102记录完全保留，旧held_reason是当时的审查记录，不代表当前仍待审。
