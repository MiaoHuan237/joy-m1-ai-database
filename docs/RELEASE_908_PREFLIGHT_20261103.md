# M1 908题正式发布预检与待批准操作（2026-11-03）

提案SHA256：`817459f48b2102cde5bd2c45b8ff1c1761fc9effba3085148ddf83987c6e58d3`。这是待批准提案的摘要，不是正式release digest。

当前正式680题，拟新增模拟卷2全部228题（含24道Joy勘误），发布后908完整题、2640小问标签；完整题待审0。原680题及provenance/source-parts不变。

## 已完成准备

- 110候选包、114份原PDF、1494张图像、配置与补充历史证据SHA核验通过。
- 60项测试通过；独立发布完整性复核通过，未把本次完整性核验冒称908题重新数学复算。
- 网页预览908题、1494图片及1496文件哈希通过，680 formal / 228 candidate；24新勘误教学字段通过。
- 发布前备份`backups/m1-release-908-prepromotion-20261103`，恢复`backups/restored/m1-release-908-prepromotion-verify-20261103`，6705文件验证，正式/候选查询及提案字节一致。
- 已核实独立私有仓库MiaoHuan237/joy-m1-ai-database、默认main及push权限。远端main为4c82e6d5e1d604daef00b9b583bf45b3047bdbc4，是当前本地祖先；推送前重新核验，不强推。GitHub连接器返回404，使用已有gh授权只读检查。

## 精确新增题目ID

### m1mock-canossa-ch2022（12题）

m1mock-canossa-ch2022-000002, m1mock-canossa-ch2022-000003, m1mock-canossa-ch2022-000004, m1mock-canossa-ch2022-000005, m1mock-canossa-ch2022-000006, m1mock-canossa-ch2022-000007, m1mock-canossa-ch2022-000008, m1mock-canossa-ch2022-000010, m1mock-canossa-ch2022-000012, m1mock-canossa-ch2022-000001, m1mock-canossa-ch2022-000009, m1mock-canossa-ch2022-000011

### m1mock-evangel-ch2020（12题）

m1mock-evangel-ch2020-000001, m1mock-evangel-ch2020-000002, m1mock-evangel-ch2020-000003, m1mock-evangel-ch2020-000004, m1mock-evangel-ch2020-000005, m1mock-evangel-ch2020-000006, m1mock-evangel-ch2020-000007, m1mock-evangel-ch2020-000008, m1mock-evangel-ch2020-000009, m1mock-evangel-ch2020-000011, m1mock-evangel-ch2020-000012, m1mock-evangel-ch2020-000010

### m1mock-panlloyds-ch01（14题）

m1mock-panlloyds-ch01-000011, m1mock-panlloyds-ch01-000014, m1mock-panlloyds-ch01-000001, m1mock-panlloyds-ch01-000002, m1mock-panlloyds-ch01-000003, m1mock-panlloyds-ch01-000004, m1mock-panlloyds-ch01-000005, m1mock-panlloyds-ch01-000006, m1mock-panlloyds-ch01-000007, m1mock-panlloyds-ch01-000008, m1mock-panlloyds-ch01-000009, m1mock-panlloyds-ch01-000010, m1mock-panlloyds-ch01-000012, m1mock-panlloyds-ch01-000013

### m1mock-panlloyds-ch02（14题）

m1mock-panlloyds-ch02-000005, m1mock-panlloyds-ch02-000014, m1mock-panlloyds-ch02-000001, m1mock-panlloyds-ch02-000002, m1mock-panlloyds-ch02-000003, m1mock-panlloyds-ch02-000004, m1mock-panlloyds-ch02-000006, m1mock-panlloyds-ch02-000007, m1mock-panlloyds-ch02-000008, m1mock-panlloyds-ch02-000009, m1mock-panlloyds-ch02-000010, m1mock-panlloyds-ch02-000011, m1mock-panlloyds-ch02-000012, m1mock-panlloyds-ch02-000013

### m1mock-panlloyds-ch03（14题）

m1mock-panlloyds-ch03-000001, m1mock-panlloyds-ch03-000002, m1mock-panlloyds-ch03-000003, m1mock-panlloyds-ch03-000004, m1mock-panlloyds-ch03-000005, m1mock-panlloyds-ch03-000007, m1mock-panlloyds-ch03-000008, m1mock-panlloyds-ch03-000009, m1mock-panlloyds-ch03-000010, m1mock-panlloyds-ch03-000012, m1mock-panlloyds-ch03-000013, m1mock-panlloyds-ch03-000014, m1mock-panlloyds-ch03-000006, m1mock-panlloyds-ch03-000011

### m1mock-panlloyds-ch04（14题）

m1mock-panlloyds-ch04-000001, m1mock-panlloyds-ch04-000002, m1mock-panlloyds-ch04-000003, m1mock-panlloyds-ch04-000004, m1mock-panlloyds-ch04-000005, m1mock-panlloyds-ch04-000006, m1mock-panlloyds-ch04-000007, m1mock-panlloyds-ch04-000008, m1mock-panlloyds-ch04-000009, m1mock-panlloyds-ch04-000011, m1mock-panlloyds-ch04-000012, m1mock-panlloyds-ch04-000013, m1mock-panlloyds-ch04-000010, m1mock-panlloyds-ch04-000014

### m1mock-panlloyds-ch05（13题）

m1mock-panlloyds-ch05-000001, m1mock-panlloyds-ch05-000002, m1mock-panlloyds-ch05-000003, m1mock-panlloyds-ch05-000004, m1mock-panlloyds-ch05-000005, m1mock-panlloyds-ch05-000006, m1mock-panlloyds-ch05-000007, m1mock-panlloyds-ch05-000008, m1mock-panlloyds-ch05-000009, m1mock-panlloyds-ch05-000010, m1mock-panlloyds-ch05-000012, m1mock-panlloyds-ch05-000013, m1mock-panlloyds-ch05-000011

### m1mock-panlloyds-ch06（13题）

m1mock-panlloyds-ch06-000006, m1mock-panlloyds-ch06-000009, m1mock-panlloyds-ch06-000012, m1mock-panlloyds-ch06-000001, m1mock-panlloyds-ch06-000002, m1mock-panlloyds-ch06-000003, m1mock-panlloyds-ch06-000004, m1mock-panlloyds-ch06-000005, m1mock-panlloyds-ch06-000007, m1mock-panlloyds-ch06-000008, m1mock-panlloyds-ch06-000010, m1mock-panlloyds-ch06-000011, m1mock-panlloyds-ch06-000013

### m1mock-qc-ch2017（13题）

m1mock-qc-ch2017-000011, m1mock-qc-ch2017-000001, m1mock-qc-ch2017-000002, m1mock-qc-ch2017-000003, m1mock-qc-ch2017-000004, m1mock-qc-ch2017-000005, m1mock-qc-ch2017-000006, m1mock-qc-ch2017-000007, m1mock-qc-ch2017-000008, m1mock-qc-ch2017-000009, m1mock-qc-ch2017-000010, m1mock-qc-ch2017-000012, m1mock-qc-ch2017-000013

### m1mock-shcc-ch2019（13题）

m1mock-shcc-ch2019-000009, m1mock-shcc-ch2019-000010, m1mock-shcc-ch2019-000001, m1mock-shcc-ch2019-000002, m1mock-shcc-ch2019-000003, m1mock-shcc-ch2019-000004, m1mock-shcc-ch2019-000005, m1mock-shcc-ch2019-000006, m1mock-shcc-ch2019-000007, m1mock-shcc-ch2019-000008, m1mock-shcc-ch2019-000011, m1mock-shcc-ch2019-000012, m1mock-shcc-ch2019-000013

### m1mock-shcc-ch2020（12题）

m1mock-shcc-ch2020-000010, m1mock-shcc-ch2020-000011, m1mock-shcc-ch2020-000001, m1mock-shcc-ch2020-000002, m1mock-shcc-ch2020-000003, m1mock-shcc-ch2020-000004, m1mock-shcc-ch2020-000005, m1mock-shcc-ch2020-000006, m1mock-shcc-ch2020-000007, m1mock-shcc-ch2020-000008, m1mock-shcc-ch2020-000009, m1mock-shcc-ch2020-000012

### m1mock-singyin-ch2020（12题）

m1mock-singyin-ch2020-000001, m1mock-singyin-ch2020-000002, m1mock-singyin-ch2020-000003, m1mock-singyin-ch2020-000004, m1mock-singyin-ch2020-000005, m1mock-singyin-ch2020-000006, m1mock-singyin-ch2020-000007, m1mock-singyin-ch2020-000008, m1mock-singyin-ch2020-000009, m1mock-singyin-ch2020-000010, m1mock-singyin-ch2020-000011, m1mock-singyin-ch2020-000012

### m1mock-siuming-ch2020（12题）

m1mock-siuming-ch2020-000001, m1mock-siuming-ch2020-000002, m1mock-siuming-ch2020-000003, m1mock-siuming-ch2020-000004, m1mock-siuming-ch2020-000005, m1mock-siuming-ch2020-000006, m1mock-siuming-ch2020-000007, m1mock-siuming-ch2020-000008, m1mock-siuming-ch2020-000009, m1mock-siuming-ch2020-000010, m1mock-siuming-ch2020-000011, m1mock-siuming-ch2020-000012

### m1mock-sms-unidentified-ch2020（12题）

m1mock-sms-unidentified-ch2020-000001, m1mock-sms-unidentified-ch2020-000002, m1mock-sms-unidentified-ch2020-000003, m1mock-sms-unidentified-ch2020-000004, m1mock-sms-unidentified-ch2020-000005, m1mock-sms-unidentified-ch2020-000006, m1mock-sms-unidentified-ch2020-000007, m1mock-sms-unidentified-ch2020-000008, m1mock-sms-unidentified-ch2020-000009, m1mock-sms-unidentified-ch2020-000010, m1mock-sms-unidentified-ch2020-000011, m1mock-sms-unidentified-ch2020-000012

### m1mock-spc-ch202201（8题）

m1mock-spc-ch202201-000004, m1mock-spc-ch202201-000001, m1mock-spc-ch202201-000002, m1mock-spc-ch202201-000003, m1mock-spc-ch202201-000005, m1mock-spc-ch202201-000006, m1mock-spc-ch202201-000007, m1mock-spc-ch202201-000008

### m1mock-spc-ch202202（4题）

m1mock-spc-ch202202-000010, m1mock-spc-ch202202-000011, m1mock-spc-ch202202-000012, m1mock-spc-ch202202-000009

### m1mock-unidentified-feb15-ch2022（12题）

m1mock-unidentified-feb15-ch2022-000009, m1mock-unidentified-feb15-ch2022-000001, m1mock-unidentified-feb15-ch2022-000002, m1mock-unidentified-feb15-ch2022-000003, m1mock-unidentified-feb15-ch2022-000004, m1mock-unidentified-feb15-ch2022-000005, m1mock-unidentified-feb15-ch2022-000006, m1mock-unidentified-feb15-ch2022-000007, m1mock-unidentified-feb15-ch2022-000008, m1mock-unidentified-feb15-ch2022-000010, m1mock-unidentified-feb15-ch2022-000011, m1mock-unidentified-feb15-ch2022-000012

### m1mock-waying-ch2017（12题）

m1mock-waying-ch2017-000001, m1mock-waying-ch2017-000002, m1mock-waying-ch2017-000003, m1mock-waying-ch2017-000004, m1mock-waying-ch2017-000005, m1mock-waying-ch2017-000006, m1mock-waying-ch2017-000007, m1mock-waying-ch2017-000008, m1mock-waying-ch2017-000009, m1mock-waying-ch2017-000010, m1mock-waying-ch2017-000011, m1mock-waying-ch2017-000012

### m1mock-waying-ch2018（12题）

m1mock-waying-ch2018-000001, m1mock-waying-ch2018-000002, m1mock-waying-ch2018-000003, m1mock-waying-ch2018-000004, m1mock-waying-ch2018-000005, m1mock-waying-ch2018-000006, m1mock-waying-ch2018-000007, m1mock-waying-ch2018-000008, m1mock-waying-ch2018-000009, m1mock-waying-ch2018-000010, m1mock-waying-ch2018-000011, m1mock-waying-ch2018-000012

## 保留的限制

- 全库151道Joy勘误保留原题/MS；教学读取normalized题文与independent_solution，不把原MS错误当作正确解。
- 既有m1qd-ch05-000034分类警告保留；部分历史比例置信区间题的分类不能用于宣称2027课程范围。难度/部分出版元数据缺失如实保留。
- 数学王估计课后Q4缺题干、HLMSS2023仅甲部等历史缺口继续排除，不生成不存在的题。
- 题库中部分来源答案是摘要/部分解答，完整原MS页另行绑定；不能一概称为Joy独立详解。

## 待批准操作

保留旧release，生成不可变908题继任版本并切换current；正式只读抽题和全量回读、备份恢复后，重新导出908 formal / 0 candidate的web-data。显式提交工程文档与题目、答案、图片可移植快照，推送既有独立M1私有GitHub并远端回读验证。
不改M2、不上传原PDF、凭证、data运行包/批准链或恢复包、不新建远端。
尚无approval.json、未promotion、未改web-data、未push。项目AGENTS.md与release.py要求用户回复本次精确提案SHA，之前批次SHA不通用。

请回复：`817459f48b2102cde5bd2c45b8ff1c1761fc9effba3085148ddf83987c6e58d3`
