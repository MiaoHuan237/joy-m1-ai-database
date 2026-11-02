# 680题发布独立预检（2026-11-03）

提案 SHA256：`7f4b9c6607353b17695c073df3354816474b03e1cdbd75949842cfb09dfe177d`（不是 release digest）。

本复核独立运行 release.validate_contents，通过全部77候选包、76来源文件、1085图像、配置及历史补充证据绑定核验；逐包再次执行 _validate，复核者与转录者身份不同，现有独立复核与实际batch/scope字节绑定有效。未重新逐题进行680题数学复算；已阅读11题既有独立内容复核报告，检查其最终包绑定。

现有564题records、provenance与source_parts逐项不变。新增ID与十组模拟卷清单精确一致：HLMSS2023仅甲部Q1–Q8，其余九组各Q1–Q12，合计116题。拟合计680完整题、1949小问标签，当前待审0。11道模拟题Joy勘误的raw原题、原题号、原MS及图片完整保留，教学字段指向normalized题干与Joy独立详解。

独立核对网页预览1087文件SHA、564 formal / 116 candidate、默认formal、不含PDF；11题勘误的教学题干与解析精确对应候选。正式发布后仍须重新导出为680 formal并验收。

在内存调用正式验证函数：缺批准、一般发布请求、错误SHA均被 Missing exact release confirmation 拒绝。未建立批准文件，未执行promote或push；发布目录所有文件前后SHA一致，当前正式仍564题。

保留提案披露的既有分类警告与来源限制；数学王估计课后Q4缺题干继续排除。唯一尚需用户完成的发布步骤是确认上述精确提案SHA；本预检不是批准或正式发布。

机器证据：`data/staging/release-680-20261103/independent-review.json`。主执行者的测试、备份与远端检查不冒称为本独立复核执行。

另核对6个模拟勘误补充包的独立内容报告及复算JSON SHA，与review记载完全一致。
