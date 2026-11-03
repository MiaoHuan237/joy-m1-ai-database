# 908题发布独立预检（2026-11-03）

提案 SHA256：`817459f48b2102cde5bd2c45b8ff1c1761fc9effba3085148ddf83987c6e58d3`（不是release digest）。

独立运行release.validate_contents；通过110候选包、114来源文件、1494图像、配置与历史证据绑定。全部候选包再次_validate通过，复核者与转录者身份不同。已阅读24题历史独立数学复核报告并核对最终补充包绑定；本次不冒称重新复算全部908题。

现有680题records、provenance及source_parts逐项不变。新增ID独立按19组manifest的first_number与question_count生成，与提案228题完全一致，包含SPC甲乙独立分卷及乐思六套。目标908完整题、2640小问标签，本批待审0。

24题Joy勘误原题、原题号、MS及资产保留；normalized题干与Joy独立解答有效。网页预览1496文件SHA通过，680 formal / 228 candidate，默认formal、不含PDF；24题教学字段与候选完全相同。正式发布后应重新导出908 formal。

内存负面检查：缺批准、一般发布请求、错误SHA均被Missing exact release confirmation拒绝。未写批准文件、未promotion或push。发布目录全部文件前后SHA一致，正式指针仍指向680题版。

历史来源缺口及分类警告保留；本报告仅核验发布完整性及既有独立复核绑定，不是正式批准。最终发布仍须用户确认上述精确SHA。

机器证据：`data/staging/release-908-20261103/independent-review.json`。主执行者的测试、备份及远端检查不冒称为本复核执行。
