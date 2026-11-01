# 数学王14待审题勘误接入结果 — 2026-11-01

14题已全部完成Joy本地勘误、真实独立内容复核并接收入候选：不定积分例4/7/8/9/13/14共6题，求导应用例10/12/15/19/22共5题，求导应用课后Q9/Q10/Q17共3题。沿用原ID，不把勘误版本计为另一道新题；原题及原来源答案保留。

| 数学王章节 | 练习候选 | 例题候选 | 合计 | 当前待审 |
|---|---:|---:|---:|---:|
| 不定积分及应用 | 13 | 16 | 29 | 0 |
| 求导法应用 | 18 | 24 | 42 | 0 |
| 合计 | 31 | 40 | 71 | 0 |

M1候选存储累计117道（含已发布的46道），其他来源Quick Drill仍有18道待审，本轮未处理。正式可用仍46道，没有新发布或promotion，没有M2读写。

## 修订依据与读取方法

用户明确授权针对所发现问题勘误并继续导入，并明确选择：Q9采用英文已有k>0条件补齐中文；例14保留模型和初值，将时间范围改为0≤t≤√101−1，同步改天数描述。另将两道不连通定义域的“全域递增”命题修为各连续区间分别递增；Q17英文明确local extrema，对应中文极小/极大。

其他修订包括ln x答案与积分常数、ln|x|全定义域、错误表头/评分公式、负号/变量/时间代入、例19切线0条、Q17最小值0。每题完整推导见exports/mathking-errata-preview-20261101.md。这是Joy勘误版，不是出版社、HKEAA或官方评分；原教材错误记录未抹除。

- 原题：record.question_text_raw，仍是原已核对转录。
- 可用勘误题文：record.question_text_normalized，明确标注Joy勘误版。
- 原来源答案：provenance.answers，保留已知源错误及原页图片，不能当作勘误答案。
- 可用完整解答：provenance.independent_solution，kind=joy_corrected_solution、not_official=true。
- 勘误依据：provenance.erratum，含原记录/provenance SHA、原因、依据及修订摘要。

## 批次与独立验证

审计目录data/staging/mathking-errata-20261101：三组{name}-batch/scope/review（examples-ch05、examples-ch04、exercises-ch04）、user-decisions、accept-readback、mathematical-checks、recovery-check及review/content-audit、review/engineering。补充scope绑定旧候选package和完整all-records原字节；旧scope的held字段是历史快照，当前状态须结合补充包，不重复累计。

新候选批次SHA（不是release digest）：

- ch05例：519207dfda8445eb6146a24a43c3390dc9bff6c5153db65fea684cbd20079c07
- ch04例：68726395f39aa0b2cdd6f1a678bb5eb764a5dc6f0455249236fd81c874f53092
- ch04练：d5a1b51f27d6cd62f3e8c50d4bf32ff198834b7f817168fe249aafcf0607c174

内容复核者实际核对原PDF和全部14题修正推导，亲自生成精确SHA绑定的三份八项检查review。工程复核者独立跑32测试及额外7项路径/证据/分区/篡改检查，无阻断发现。主执行算术自检与独立复核分别记录；Q17草稿辅助二阶导数数值在入库前已修为−3648并重新核验。

三批预检均0错误/0待复核；未知难度及出版信息仍警告，不猜填。真实accept重复执行无重复；14/14逐题回读可取勘误题文、完整修正解答、原题原答案及源图片SHA。旧103候选记录/provenance、六旧候选包字节及正式46查询均保持不变。

32工程测试全部通过。新增测试先因旧分区限制失败，最小扩展后通过，覆盖来源和题文保留、缺勘误/独立解答拒绝、证据SHA篡改、伪造既有分区、重复执行及恢复。所有合成测试在项目内临时目录，不进入真实候选。

## 备份与使用

备份backups/m1-mathking-errata-20261101；恢复backups/restored/m1-mathking-errata-verify-20261101，625文件逐SHA相同，候选117及正式46查询等值。备份包含补充包依赖的旧package和staging原始证据。同盘本地备份，无外传。工程/文档使用本地Git及code bundle备份。

只读查一题：

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 query --dataset candidate --search m1mk-ch04-000017
```

数学王全71题导出exports/m1-mathking-after-errata-20261101.json；仅本轮14勘误题exports/m1-mathking-errata-20261101.json；全候选117题exports/m1-all-candidates-after-errata-20261101.json。默认query仍只读正式46题。本轮无待用户决定的勘误项目，正式发布需另行准备及明确批准。其他来源18待审题不在本轮范围。
