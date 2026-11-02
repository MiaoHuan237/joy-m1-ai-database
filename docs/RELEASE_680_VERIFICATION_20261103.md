# M1正式680题发布验收（2026-11-03）

用户实际回复提案SHA `7f4b9c6607353b17695c073df3354816474b03e1cdbd75949842cfb09dfe177d` 后，沿用promote完成不可变后续发布。

真实release digest：`774cd3bd775d424415d5a8380c473bb35aa5a71b6db5381d78acbcc1007c80d4`。正式680完整题、1949小问标签；新增学校模拟卷116题，原564题及provenance/source-part逐字段不变，旧release文件保留。未发布0，本批完整题待审0。HLMSS2023仅提供甲部8题，乙部缺失；数学王估计课后Q4仍缺题干，不计为已提供完整题。

## 验收

- 发布前57测试、独立发布审查及完整备份恢复通过，报告见RELEASE_680_PREFLIGHT_20261103.md与RELEASE_680_INDEPENDENT_REVIEW_20261103.md。
- 正式query全量记录/答案/来源part与冻结候选快照完全一致；77个候选包、76份原PDF及1085个图片身份保持不变。
- 全库127道Joy勘误（本批11道）回读正确：原题、原MS另存，教学读取normalized题文与independent_solution。
- 默认正式查询抽查WYK2022 Q1、DBS2022 Q11、Carmel2022 Q12：题目、来源、图片与正确解答可读取。
- 发布后备份 `backups/m1-formal-680-20261103`，恢复 `backups/restored/m1-formal-680-verify-20261103`；4904份文件SHA及正式/候选查询一致。
- 已生成680正式、0候选的web-data快照；1087文件含1085图片，全部清单SHA通过，127道Joy教学字段与正式数据一致。默认formal，原PDF不打包。

## GitHub同步范围

目标仅既有私有仓库MiaoHuan237/joy-m1-ai-database的main；只显式提交工程、配置、文档及web-data中题目、答案和图片。原PDF、data运行状态/候选原包、批准原包、releases、恢复包和凭证留本地。禁止强制覆盖远端；同步后核对远端HEAD、完整Git树所有blob以及web-data/manifest.json原字节。实际回读证据保存在data/staging/release-680-20261103/github-sync-verification.json。不修改M2或新建远端。

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 query --search m1mock-carmel-ch2022-000012
```
