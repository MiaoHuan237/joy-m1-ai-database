# 564题继任正式发布提案

提案SHA256：`1767b920cf717389faad4014ab92943dbcc90e3e9f59925fb8369888749feb48`。这是待确认提案身份，不是已发布release digest。

用户本轮要求正式发布已接入的2012–2025 M1 PP/MS，并推送既有M1私有GitHub。拟由393正式题新增171题至564完整题、1581小问标签。旧393题的原文、原答案、provenance和source_parts保持不变；旧发布保留。

新增范围：2012、2013、2014每年Q1–Q13；2015至2025每年Q1–Q12。ID为m1pp-chYYYY-000001起，分别止于000013或000012。精确171 ID和操作范围见exports/release-564-preflight-20261102.md；逐题PDF SHA、题/答页、标签和图像计数见data/staging/release-564-20261102/preflight-report.json。

61候选包及内容独立复核绑定、56份原PDF、819张图像（包含补充参考表）、历史勘误证据均重新验证。51项测试通过；新增四个年度来源part实际单题查询通过。完整题待审0；历史数学王估计课后Q4仍缺题干，不计入。保留旧分类警告及缺难度/出版元数据等警告，不猜填。原MS文字为主要结果/部分解答，完整评分参考影像保留，不冒称Joy独立详解。

网页预览exports/m1-web-564-preflight-20261102已校验564题、819图片及全部载荷SHA；现阶段正确标为393 formal /171 candidate。旧393可移植题文和provenance等值；未替换web-data，也未推送。gh核实目标MiaoHuan237/joy-m1-ai-database为私有、默认main；准备时远端main为c9f91ba7e06b27def9e613ef76daff3ef3735b4d。GitHub连接器404，使用现有CLI连接只读核实。

发布前备份backups/m1-release-564-prepromotion-20261102已恢复到backups/restored/m1-release-564-prepromotion-verify-20261102；3825文件SHA一致，393正式/564候选查询及提案字节等值，正式指针不变。独立发布复核通过，见RELEASE_564_INDEPENDENT_REVIEW_20261102.md。独立重跑冻结合同、61包、旧393保持和精确171新增、全部来源/资产及网页载荷哈希；三种无效批准均被拒绝。此次复核不冒称重新逐题撰写564题独立数学详解。

批准后的具体操作：沿用现有promote命令，写入新的不可变564题release并原子切换current；正式逐来源抽题/全量回读、发布后备份恢复；重新生成564 formal /0 candidate网页快照；显式提交工程文档和web-data并推送上述私有M1 origin。保留原PDF、运行候选原包、批准链、恢复包及凭证在本地；不新建远端、不修改M2。

本地AGENTS.md要求后续发布“独立准备及精确批准”；src/joy_m1/release.py的validate只接受user_message等于本提案SHA。当前普通发布请求已授权准备与后续GitHub操作，但尚不是合同要求的精确SHA回复。未创建approval.json，未调用promotion，未生成新正式release digest。
