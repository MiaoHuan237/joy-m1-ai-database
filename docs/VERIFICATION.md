# 验证记录 — 2026-10-30

## 实际输入与隔离

- 初始 pwd 与 pwd -P 均是授权根目录；git rev-parse 初始无 Git 根，ls 显示空目录；随后 git init -b main，Git 根回读为 M1。
- 未打开/修改 M2 文件，未继承其 origin、虚拟环境、数据库或批准记录。git remote -v 无输出。
- 旧项目只枚举指定根目录；8 文件原路径 SHA 与 M1 docs/history 副本逐一比较，8/8 一致。旧项目无原始 PDF、代码、真实数据或批准记录。

## 测试

运行：`PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -v`。

最终 19 项测试通过。覆盖：M2/项目外输出拒绝，父目录越界、符号链接及硬链接拒绝；来源原字节复制、重复登记无重复、同名换内容拒绝；完整 schema、logical source/part 必填字段、页码与 ID、答案和图片来源回查；缺 scope/缺复核/过期复核/同一转录复核人拒绝；候选重复接入幂等；正式查询不存在时不回退且不写文件；缺来源登记/来源或图片变更/复核改失败后禁止读取；输入只用经过验证的同一快照；备份恢复字节及候选记录一致；损坏包/路径穿越/覆盖恢复拒绝。

全部题目测试为明确 SYNTHETIC 合成输入，位于 data/test-runs 临时目录，自动清理。未向真实 data/candidates 写任何合成或真实题。

测试历史如实保留：首轮缺模块导致导入失败（data/state/test-red.log），不是每个测试都单独观察到行为 RED；独立复核后的三项回归先复现 2 FAIL + 1 ERROR（data/state/review-regressions-red.log），修复后整套转绿。完整 log 为 data/state/test-green.log。部分边界测试为后补，未宣称严格逐函数 TDD。

## 实际命令及备份

- check：registered_files=0，candidate_complete_questions=0，candidate_subquestions=0，scope=blocked_missing_sources，3 个原 PDF 缺失。
- query：formal/no_formal_release、records=[]。这不是正式空题库，而是明确没有 release。
- export exports/initial-formal-status.json：回读无正式库状态，未生成假题。
- backup initial-20261030：本地恢复包仅 3 个实际配置文件（当前无真实数据），不是题库备份或 release。
- restore backups/initial-20261030 initial-verify：恢复到 backups/restored/initial-verify；3 文件逐 SHA/字节回读一致，原状态未覆盖。含非空合成候选和图片/答案的恢复由自动测试独立覆盖。
- 工程代码/文档用本地 Git 保存，数据包与 Git 都不会 push。代码 Git bundle 单独存 backups/initial-code.bundle，并执行 git bundle verify；此包不包含教材、真实题或凭证。

## 独立复核与限制

另一个 agent 实际运行测试并构造独立复现实验；发现 3 项后主执行者修复，再次复验记录在 docs/INDEPENDENT_REVIEW.md。工程复核不是题目内容复核。没有真实原件可据以统计题目或审核答案；不得用历史“40题”替代核验。

路径防护面向单用户本地操作，不声称防止同时恶意篡改目录的另一个系统进程。复核 JSON 是审计记录而非签名认证。正式 release/promotion 未开发（无 promotion 命令），今后发布需另行审批实际 digest。


## 2026-10-31 原PDF接入完成验证

- pwd -P / Git根再次确认均为M1授权目录；git remote无配置。没有M2读写或依赖。
- 三PDF登记后再次重复登记，3项identity不变，inbox与raw逐字节相同，页数44/16/14。
- 新增scope完整身份分区测试，先RED后GREEN；新增答案末页/答案图片来源校验测试，先RED后GREEN。21项测试通过，最终主执行日志data/state/tests-pdf-final.log，独立代理亦运行21项通过。旧19项记录为初始化时点。
- 3题结构小样与全部可用题预检均执行；独立复核前真实预检明确R_REVIEW拒绝，没有先入库后补复核。完整范围34题，其中23可用、11held；稳定ID不因待审而重排。
- 独立代理逐页核对全部30答案页、入选题页、所有映射/小问/图片/转录校补；另实际核算关键导数、原函数、初值、数值与估计方向。两处主执行者误当OCR的英文语法修改被复核否决并撤回；原书原文保留。最终独立复核绑定23题batch与scope精确SHA，非主执行自签。
- 最终预检0错误、0待复核、24警告（未知版本/出版年及23题难度未知）。accept实际写入1个不可变候选包；重复执行路径及字节不变，无重复记录。query=23完整题/75小问标签（65叶子）；export回读与query一致。
- 原题图、答案图均通过原PDF身份、页码及图片SHA回查；formal仍no_formal_release，无回退、无promotion。
- 恢复包backups/m1-ch05-candidate-20261031共170文件，恢复到backups/restored/m1-ch05-verify-20261031，全部SHA一致，query记录/provenance/scope完全一致，formal仍无release。真实恢复证据data/state/pdf-backup-restore-verification.json。
- 测试日志及登记/结构/接收证据副本置于本批staging/audit，因此包含在恢复包。恢复完成后的最终验证报告由本文件记录。全34来源及待审记录也包含在恢复包。
