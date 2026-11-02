> 历史预检记录：本提案现已获用户精确SHA批准并完成发布。当前结果见[正式发布验收](RELEASE_393_VERIFICATION_20261102.md)。

# 393题正式发布已准备，等待精确提案批准

提案SHA256：`50a422298a66e250177ee856fb40b711ddaa013d5f5758fa29c4827919c04a52`。这是提案身份，不是已发布release digest。

当前正式135题、候选393题；拟新增258题，发布后393完整题、983个小问标签。旧135题的题文、原答、provenance和source_parts逐字段不变，不重编ID。

| 新增范围 | 数量 |
| --- | ---: |
| Quick Drill求导应用例题/示例 | 11 |
| Quick Drill定积分例题/示例 | 8 |
| Quick Drill进阶概率练习与例题 | 20 |
| Quick Drill随机变量练习与例题 | 54 |
| Quick Drill点估计/置信区间练习与例题 | 25 |
| 数学王定积分与应用练习/例题 | 40 |
| 数学王进阶概率练习/例题 | 24 |
| 数学王离散分布练习/例题 | 37 |
| 数学王正态分布练习/例题 | 23 |
| 数学王点估计/区间估计可用练习/例题 | 16 |
| 合计 | 258 |

精确258个新增ID及操作清单保存在本地exports/release-393-preflight-20261102.md；逐题来源PDF SHA、题/答页、标签和图片计数位于data/staging/release-393-20261102/preflight-report.json。47候选包与真实独立复核、28原PDF、488图、22份历史补充证据重新核验通过。116道既有Joy修订保留原文/源答，教学读取修订全文与独立解析；数学王Q10以核实无误接收，不假冒勘误。

实际完整题待审0。保留旧m1qd-ch05-000034分类警告，不改冻结字段；数学王ch10课后Q4缺题干，不计入本次393题。难度/出版资料缺失如实保留，教材评分不冒称官方评分。

47项测试通过；18个新增source-part各1题实际只读抽题通过。独立发布工程复核重新执行冻结合同、旧135不变、新258集合、历史held消解和Q10冻结解析；禁止live staging/candidate读取后仍能验证。普通发布请求、缺批准与旧SHA三种批准负例均拒绝，未创建真实approval.json，未调用promote。见RELEASE_393_INDEPENDENT_REVIEW_20261102.md。

发布前备份backups/m1-release-393-prepromotion-20261102已恢复到backups/restored/m1-release-393-prepromotion-verify-20261102；2355份文件SHA全相同，正式135与候选393完整查询相等，提案也恢复一致。旧正式指针保持不变。

用户回复上述具体SHA后，沿用现有successor_formal_release流程：保留旧release、写不可变新release并原子切换current；做正式抽题/全量回读和恢复验证；更新web-data为393正式、0未发布并同步既有M1私有GitHub。原PDF、运行/批准原包、凭证、备份不上传，不改M2，不新建远端。

本文件及独立复核都是准备记录，不替代精确用户批准。
