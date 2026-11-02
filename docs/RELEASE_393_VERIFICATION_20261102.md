# 393题正式发布核验（2026-11-02）

正式可用393道完整题、983个小问标签。本次新增258题，旧135题及provenance/source_parts保持不变；未发布候选0，完整题待审0。旧135与46正式版本保留。

用户实际回复提案SHA：`50a422298a66e250177ee856fb40b711ddaa013d5f5758fa29c4827919c04a52`。实际批准原文位于data/staging/release-393-20261102/approval.json，operation=successor_formal_release，未从候选委托推断批准。

真实release digest：`6fbefaf00a0460d3a7167f38f5fe5bb909613c191ed6b6fc9b75f238ccbf33c4`。

沿用现有promote完成不可变版本写入、原子current切换，重复promote幂等。完整正式records/provenance/source_parts与冻结393快照一致；旧135内容不变、旧release文件身份不变；47候选包、28原PDF、488图SHA重新回读一致。

24个source-part各抽1题，另抽最后确认的两道随机变量修订题，共26次正式单ID查询通过，题目和答案可读。116道Joy修订全量回读确认normalized题干、完整独立解析、原题与来源答案分开保存。数学王Q10仍为排误正常题。缺题干的数学王估计课后Q4没有记录，不计入393；旧m1qd-ch05-000034分类警告1项按提案保留。

发布后47项工程测试通过。正式导出exports/m1-formal-393-20261102.json。备份backups/m1-formal-393-20261102恢复至backups/restored/m1-formal-393-verify-20261102；2364份文件SHA核验，恢复后的正式393及候选存储393与活动完整查询一致（两者不是相加）。

网页快照exports/m1-web-formal-393-20261102已同步本地web-data，393题全标formal，unpublished_candidate_questions=0；仅发布标签改变，所有题目/答案/provenance及488图片内容不变。按已批准操作同步既有M1私有GitHub，远端提交和manifest实际回读记录保存于data/staging/release-393-20261102/github-sync-verification.json。原PDF、运行/批准原包、凭证、恢复包仍不入Git；未改M2、全局配置或定时任务。

默认只读命令：

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 query
PYTHONPATH=src .venv/bin/python -m joy_m1 query --search m1qd-ch07-000041
```

本批无待批准操作。后续新增来源仍须单独入库核验；新的正式发布仍需具体提案批准。
