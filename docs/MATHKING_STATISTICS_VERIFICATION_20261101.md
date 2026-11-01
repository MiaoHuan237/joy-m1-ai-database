# 数学王统计三章接入核验（2026-11-01）

本轮新增86道完整候选：数学王三章84题，以及Quick Drill进阶概率旧待审2题。当前候选存储累计234题、577个小问标签；其中135题已经正式发布，另99题尚未正式发布，不重复相加。已接入范围的内容待审为0。正式135题与旧148候选记录、provenance及旧候选包SHA全部不变；没有执行本轮promotion。

## 实际范围

| 章节 | 例题 | 课后练习 | 合计 | Joy修订 |
|---|---:|---:|---:|---:|
| 数学王进阶概率ch07 | 14 | 10 | 24 | 6 |
| 数学王离散分布ch08 | 28 | 9 | 37 | 17 |
| 数学王正态分布ch09 | 15 | 8 | 23 | 7 |
| 合计 | 57 | 27 | 84 | 30 |

例题与练习分别使用m1mk-ex-chNN和m1mk-chNN。各分区从000001连续编号至表中数量。另接收m1qd-ch06-000001、m1qd-ch06-000011的Joy修订，Quick Drill进阶概率当前15道练习全部可在候选中查询；历史3道Quick Drill讲解例题不在本次数学王例题授权范围内。

32项本地修订包括排印/计算更正、明确模型假设及1项用户选定的Joy改编，不表示32题原书计算均错误。数学王例25采用P(X=5)=0.4，明确标为Joy改编版；原题、原概率表、来源答案、原ID及其SHA保留。用户四项题意选择原文记录在本地user-content-choices.json，不冒称逐批发布批准。

所有Joy题保留question_text_raw和原来源答案。教学使用question_text_normalized及provenance.independent_solution；原书页可能仍有已知错误，不得以其覆盖修订解析。新增模型说明明确属于Joy版本，不声称出版社或官方勘误。未来数学王新上传章节所有例题与练习同样纳入，已写入AGENTS.md。

## 来源及覆盖

三章原题/答案PDF分别为31/9、55/8、31/5页，共6份原件；6份辅助MMD ZIP只作转录依据。原PDF在inbox保持不变，原字节副本及SHA已登记data/raw；原件与raw副本逐SHA一致。源文件清单及全部ID/题答页界映射保存在data/staging/mathking-statistics-20261101/chNN下。

84/84数学王题的完整题干、来源答案文字、原题及答案页影像可回查。来源答案文字全部标为source_partial_solution，因为没有逐字转录所有评分/提示；完整原页影像已保留。不存在未绑定的必要题图；题内表格已转录，来源解答图保留在原页。离散分布倒置扫描的PDF10、16、18、20页另存旋正衍生图，未改原PDF。来源整页资产标为other，可能含邻题或答案，只供来源核验，不直接放进学生卷。

缺失难度及出版版本信息保留为空；84题原书分值均已核对，原书评分不称官方评分。新30道数学王修订及2道Quick Drill修订有单独完整Joy解析；其他题不虚构独立详解。

## 独立复核与验证

来源草稿作者：mk_probability（ch07）、mk_discrete（ch08）、mk_normal（ch09）。独立交叉复核：mk_normal核ch07基础及ch08；mk_discrete核ch07修订；mk_probability核ch09、主执行编写的Quick Drill修订，并补核ch08五道模型题。均为独立代理复核，不冒称人工批准。13个本轮候选包分别绑定实际batch/scope SHA，全部检查通过后由现有accept入口接收；重复执行返回同一包，无重复ID。

- 39项工程测试通过；新测试覆盖三章例题/练习六种组合、跨章答案拒绝、例题页界、幂等及恢复。独立工程复核见MATHKING_STATISTICS_CODE_REVIEW.md。
- 全部86条新增记录及来源答案回读，133份不同图像文件逐SHA核验；17题独立只读搜索验收通过，未发布题未出现在正式查询中。
- 旧148候选及所有旧候选包SHA不变；正式135完整查询与本轮前快照完全相等。
- 本批待审0。base scope的held列表是不可变历史分区，已通过绑定原文的补充包处理；不能把历史列表直接当作当前待审队列。
- 旧正式版分类警告m1qd-ch05-000034保持原样，不在本轮修改范围内。

实际验证记录：data/staging/mathking-statistics-20261101/accepted-batches.json、readback-verification.json、tests-final.log及各章review文件。不存在新正式release digest或伪造发布批准。

## 备份与使用

数据恢复包backups/m1-mathking-statistics-20261101；恢复演练backups/restored/m1-mathking-statistics-verify-20261101。1224份文件SHA全部一致，恢复后的正式135及候选234查询与活动数据完全相等。候选导出在exports/m1-statistics-candidates-20261101.json。工程另以本地Git及backups/m1-mathking-statistics-code-20261101.bundle保存；这些均为本机同盘备份。

在项目根目录运行：

    PYTHONPATH=src .venv/bin/python -m joy_m1 check
    PYTHONPATH=src .venv/bin/python -m joy_m1 query --dataset candidate --search m1mk-ex-ch08-000025

默认query仍只返回正式135题。后续正式发布需独立准备具体提案并取得明确批准。本轮不上传真实数据；GitHub同步范围仅工程、配置、文档，推送回读记录保存在本地github-verification.json。M2未修改。

新资料继续放data/inbox并在聊天指定章节。文件名检查显示：数学王点估计和区间估计已有题PDF/辅助转录，尚缺对应答案文件；数学王定积分及Quick Drill随机变量、点估计与置信区间的题/答文件配对已存在，但未在本轮核验内容或接入。不据文件名宣称下一章内容已完整核验。
