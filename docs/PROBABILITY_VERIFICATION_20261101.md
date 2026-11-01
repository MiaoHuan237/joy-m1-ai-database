# 进阶概率接入验收（2026-11-01）

范围：用户“继续上传进阶概率章节”。仅Quick Drill原题PDF22页及答案PDF12页、对应辅助MMD ZIP；未处理随机变量或估计章节。

原题SHA：81baecd0169d9eb97d4ef3c66d21f39f3f08a6f240ac15f0bb2f7851c5bd65fd。
答案SHA：0d4c5552fce773b5141bc5ed2fffef792d871243aa2666c416de3ab073b005e2。
原字节已归档data/raw，原inbox不变；source_id=m1qd，part=m1qd-ch06，chapter-local IDs 000001–000015。

15完整练习（训练7+甲部8，共95分），13候选（40小问标签）、2待审。候选累计148，包含既有正式135；本次13未正式发布。未入候选的2题为000001（训练1，互补事件写错）和000011（甲部4，Tips把下界写成等号），完整保存于staging/all-records，不继承此前18题勘误授权。没有缺原始文件。

3讲解例题6.1/6.2/6.3及笔记中的两个示例未纳入练习范围，已在question-index.exclusions记录，未当作已入库题数。数学王例题全纳授权不自动套用于Quick Drill。

独立来源复核实际浏览12张题目页及全部12张答案页，逐题数学重算、页映射/小问/分值核对；14项OCR转录修正，包括训练2(b)(i)整段补回。原书数学错误不改写。最终批次独立重构文本并核对八项合同，精确batch/scope SHA绑定通过。6份辅助答案文字标source_partial_solution，完整原页影像保留；其余7候选source_full_solution。均没有独立详解，难度/版次/年份未知，教材评分不冒称官方。

全部15题题干无必需图；答案12张原页PNG按SHA及PDF页绑定，含原图/提示/评分，共享页面可能含邻题，但题目边界及来源答案文字分别映射。训练1/2及甲部1按unit10先备概率知识记录prerequisite角色，不冒称这些题使用Bayes，Joy细分题型不猜填。旧taxonomy不改。

工程新增明确两文件白名单，先红后绿；38项测试通过。独立工程额外5项身份/来源/重复登记检查通过。最终预检0错误/0待复核，未知元数据警告保留。真实accept两次幂等，13/13候选逐题题干/答案/图片SHA回读，2待审不能选出，默认正式概率查询0。原135记录及provenance、11旧候选包SHA、正式135查询完全不变。

候选batch SHA：cbf1ebd41dba0c77e1ad916b03fcfd48d21237230d5423df83cc6a15614632f2。
候选包：data/candidates/cbf1ebd41dba0c77e1ad916b03fcfd48d21237230d5423df83cc6a15614632f2.json。
备份：backups/m1-probability-candidates-20261101。
恢复：backups/restored/m1-probability-verify-20261101。
756文件SHA一致，候选148和正式135查询分别等值。

本地逐题报告exports/probability-intake-review-20261101.md；候选导出exports/m1-probability-candidates-20261101.json；审计在data/staging/probability-intake-20261101。

只读使用：
```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 query --dataset candidate --search m1qd-ch06-
```

inbox已提供随机变量及点估计/置信区间的题目和甲乙部答案PDF、对应ZIP，文件层面齐全，但本轮未核验内容。后续须指定模块。M2未修改；资料、候选、备份留本地，未promotion。
