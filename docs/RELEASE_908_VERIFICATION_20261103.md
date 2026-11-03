# M1正式908题发布验收（2026-11-03）

用户实际回复提案SHA `817459f48b2102cde5bd2c45b8ff1c1761fc9effba3085148ddf83987c6e58d3` 后，沿用既有promote流程完成不可变继任发布。

真实release digest：`135e0f92106149e773412c5405441c83eb0d4f2291764e69db70bc5a5bd4168e`。正式908完整题、2640小问标签；新增模拟卷2的228题（含24道Joy勘误），原680题、provenance和来源part逐字段不变，旧release保留。未发布0，本批完整题待审0。数学王估计课后Q4缺题干、HLMSS2023只提供甲部等历史来源缺口继续排除。

## 验收

- 发布前60测试、独立发布完整性复核和备份恢复通过，见RELEASE_908_PREFLIGHT_20261103.md及RELEASE_908_INDEPENDENT_REVIEW_20261103.md。
- 正式query全量题目、答案、来源part与冻结快照一致；110候选包、114原PDF、1494图片身份不变。
- 全库151道Joy勘误教学字段正确：原题/MS另存，教学读取normalized题文及independent_solution。
- 正式查询抽查Canossa2022 Q11、SPC2022乙部Q9、乐思卷6 Q9，题干、来源、图片及Joy正确解答均可读取。
- 发布后备份`backups/m1-formal-908-20261103`，恢复`backups/restored/m1-formal-908-verify-20261103`，6720文件SHA及正式/候选查询一致。
- web-data共908正式、0候选；1496文件含1494图片全量SHA通过，151道Joy教学字段与正式库一致，默认formal，不含PDF。

## GitHub同步范围

仅推送既有私有仓库MiaoHuan237/joy-m1-ai-database的main。只显式提交工程、配置、文档及web-data题目、答案、图片；原PDF、data运行状态/候选包、批准链、releases、恢复包和凭证留本地。非强制同步后核对远端HEAD、完整Git树每个blob与manifest原字节，实际回读证据位于data/staging/release-908-20261103/github-sync-verification.json。不修改M2或新建远端。

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 query --search m1mock-panlloyds-ch06-000009
```
