# 求导法应用验证记录 — 2026-11-01

## 事实与范围

cwd、realpath、git根都为M1指定根。独立main，无remote。没有读取或修改M2，没有创建worktree、远端、发布或定时任务。新增代码只为已明确授权的第二组3PDF提供scope隔离；未扩展为通用导入器。

原PDF45+15+8页，共68页已渲染；主执行检查题目完整边界，独立复核逐页看23答案页并复算30题，最后再次核对全部练习题页和23候选答案。复用MMD，未重复整卷OCR。全部来源原位置保持，6份原包/PDF与归档SHA一致；来源身份见staging/source-manifest.json。

30完整练习的来源与答案覆盖30/30，6例题排除；23真实候选，7待核实；缺PDF为0。1题干方格纸+3答案图有明确原件页码与SHA，其中候选2答案图，乙部2的方格纸/拟合图留待审。笔记5图不计入练习。

## 工程与内容验证

- `PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -v`：22项全部通过，日志data/state/diff-final-tests.log。新跨章测试先失败后通过，原21项也通过。
- 测试覆盖项目外/M2路径、符号及硬链接、默认查询无回退、同ID不覆盖、复核/来源/图片篡改、重复接受、备份恢复，以及两章共存、错scope与跨源答案拒绝。
- 结构试点含训练1、甲12、乙2（跨页图）；全30条schema无错误。无独立review时预检明确阻止接受；最终真实review绑定后0错误、0review-needed、24非阻断元数据警告。
- 独立复核找到T9误并下一节标题、T3分母漏转、T11导数式错位、B4主解遗漏及方程编号错位；均回原PDF修复后重新绑定SHA。7处原书冲突未静默修复，整题保持staging。
- batch SHA：592217eda1df3bb1a8661f591f9d515063197bd909379d061000f8119e942d7b。
- scope SHA：d56cef23e3869bd66585c8cc3a3267418205eecfa5a06efefacf6568c389c910。
- 接受同一批次两次后仍只有2候选包、46完整题。首章包SHA与原23ID均不变。新23题含63层级/58叶子标签；全章88层级/80叶子标签及1无小问题，完整题计数独立。
- 模块和累计导出JSON回读等值；默认query仍返回no_formal_release。记录data/staging/diff-intake-20261101/audit/accept-readback.json。

## 恢复与交付

备份backups/m1-ch03-ch05-candidates-20261101，恢复至backups/restored/m1-ch03-ch05-verify-20261101。287文件逐SHA一致，恢复后46题/138层级标签、原文、来源、答案和图片provenance与活动数据完全相等。恢复不会覆盖活动库。恢复演练结果data/state/diff-backup-verification-20261101.json；代码/文档另由本地Git及bundle保存。备份位于同盘，无外部传输。

没有promotion，也没有release digest或用户逐批批准语句。7待审原因见exports/differentiation-review-20261101.md；新资料放data/inbox，按用户明确模块继续。
