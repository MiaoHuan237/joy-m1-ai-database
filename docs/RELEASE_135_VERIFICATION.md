# M1 135题正式发布验收

用户实际回复：c7d7fd5ddf01542a9548621b4e4dd36dcedc0a8b3b6e76729874e353ea09962b。批准记录原话保存在data/staging/release-135-20261101/approval.json，operation=successor_formal_release；不把候选委托或预检当作批准。

真实release digest：`497e6b0fb200883464037f54ef13b940286d9836a891320320650a87afcef31b`。
前版：`3a56262431c9bd53e9e69e4152a093e7f6624a461344ef9d48004cca02e8fd90`，原字节保留。

本次新增89，正式共135道完整题、318小问标签。Quick Drill定积分34、求导应用30；数学王不定积分13练习+16例题、求导应用18练习+24例题。内容待审0。分类警告1项ch05-000034保留并已在批准提案披露，不声称该标签正确。

发布前重跑37测试全部通过；核对独立工程复核的代码/测试/计划SHA与当前文件完全相同；提案SHA及旧正式查询与冻结预检一致。按现有promote执行并重复一次返回同一release，无重复版本。

实际发布后默认正式query读取135题，records/provenance/source_parts与批准快照逐项相等；旧46题及provenance完全不变，11候选包原字节不变。六source-part各抽3题，共18题用正式search回读题目和来源答案；32Joy勘误题均可取normalized题文、independent_solution完整修正解答、原题及原来源答案。10原PDF及73图片文件SHA均一致。

原题答案含源错的部分保留作溯源，不当作修正解答；使用Joy勘误时读取question_text_normalized及provenance.independent_solution。教师教学评分不称官方评分。

验收材料：data/staging/release-135-20261101/promotion-result.json、formal-acceptance.json、formal-recovery.json。
正式导出：exports/m1-formal-135-20261101.json。
备份：backups/m1-formal-135-20261101。
恢复：backups/restored/m1-formal-135-verify-20261101。
663文件逐SHA一致，恢复后的正式135与候选135查询分别等值。

只读使用：
```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 query --search m1qd-ch03-000020
```

本次未改M2、未上传教材/题库/批准/release到GitHub。工程及报告作本地明确Git提交，真实数据备份留本地。
