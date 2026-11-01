# 正式发布与使用验收 — 2026-11-01

基于 a62a541，用户实际回复提案digest `5afbb1919acddac48c6073b0d4f3104858c6bb0ddd59daad9a8f0b53c979d8a2`，作为对前一条明确待批准操作的确认。原话及解释分开保存在release-approval.json；旧候选委托及原数学复核未改写为发布批准。

正式release digest：`3a56262431c9bd53e9e69e4152a093e7f6624a461344ef9d48004cca02e8fd90`。

- 正式46完整题：ch05积分应用23、ch03求导法应用23；138层级小问标签（123叶子标签）。18待核实（11+7）继续排除；两章例题各6不纳入。
- 46题ID完整清单沿用exports/release-preflight-a62a541.md及冻结提案。所有题目、来源答案、分值、图片绑定和标签与冻结快照完全一致；两候选包SHA保持不变，首章内容未修改。
- 6原始PDF及4候选图片均可回查且SHA一致。难度、独立详解及细分题型缺失仍保留，不冒称已完成。预检0错误/0待复核，48元数据警告仍如实保留。
- 真实正式只读抽题：ch05-000004/000024/000033；ch03-000005/000021/000028（均带m1qd前缀）。题干、完整记录、来源答案、来源均读取成功；所有4图片原字节读取及哈希验证通过；18待审ID查询全部为0。
- 28项unittest通过，包括拒绝损坏来源/快照/配置/候选/正式包、不可覆盖、路径边界、幂等及正式恢复。独立代理/root/release_review只读复核发布代码，未发现阻断；测试由主执行运行，不将其称作复核者运行。
- 重跑promote得到相同digest；默认正式export回读等值。
- 备份backups/m1-first-formal-20261101；恢复backups/restored/m1-first-formal-verify-20261101。297文件逐SHA一致，正式查询完全等值。同盘本地备份，非异地。
- data/inbox含数学王不定积分题目24页、答案10页及两辅助MMD ZIP；文件可读、ZIP CRC通过。下一章文件层面齐全，题目答案内容覆盖未审核，未接入。另有数学王求导法应用53页/答案17页和辅助包，亦未接入；不混用Quick Drill来源。
- 无M2写入、无远端、无push、无定时任务。后续新发布需明确新范围与批准。

机器证据：data/staging/release-preflight-a62a541/下formal-acceptance.json、formal-recovery-check.json、release-code-review.json；正式导出exports/m1-first-formal-20261101.json。

只读命令（项目根执行）：

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 query --search m1qd-ch03-000005
```
