# M1首个正式发布 Implementation Plan

> Native/Inline执行；采用executing-plans逐项实施。用户已确认前轮提案digest，沿用既有连续执行偏好，不重复工程启动许可。

**Goal:** 仅将获确认的46候选发布为首个不可变正式快照，默认查询可用。
**Architecture:** 增加release.py（提案/批准/内嵌候选检查、首发写入、正式读取）；core.py仅接入正式读取、promote与恢复包；cli.py增加promote。复用原_validate，不改变候选、题目、scope及来源。
**Tech Stack:** Python标准库与现有jsonschema/pypdf；不引入数据库、云或依赖。
**Spec:** exports/release-preflight-a62a541.md，已确认SHA 5afbb1919acddac48c6073b0d4f3104858c6bb0ddd59daad9a8f0b53c979d8a2。

## 范围与方案

正式包保留提案原字节、两候选包原字节、候选快照原字节及实际用户digest回复记录。包SHA为release digest，releases/<digest>.json；current.json只存相同SHA，首发创建、同包幂等，不允许覆盖已有其他版本/指针。相比新SQLite/复制M2，此方案复用最多且无数据转换。

授权记录保存用户实际消息（仅digest），明确这是对上一条所列建立最小流程、测试后发布的确认，不能伪造展开后的用户原话。此本地记录为可审计事实，不是密码签名。禁止把旧候选委托当作发布批准。

publish前校验提案SHA与授权、候选包及review/scopeSHA、完整ID与待审分区、来源/资产/configSHA、快照与候选精确相等。正式读取从内嵌候选重建数据并重新执行既有门槛，与快照比对；不依赖活动候选或回退。原件与冻结配置发生改变时拒绝而不是返回旧错误数据。

## 步骤与验证

- [x] tests/test_release.py：复用隔离的SYNTHETIC fixture；先红后绿。正式首发、只读查询/导出与幂等；未批准/错误digest/来源或snapshot篡改；已有正式指针不覆盖；正式包/图篡改拒绝；候选删除后正式仍可查；待审不读；正式备份恢复一致；直接写release和外部路径拒绝。
- [x] src/joy_m1/release.py + core.py/cli.py：实现上述最小接口；更新AGENTS.md历史禁令为本digest明确许可、后续另批。保存RELEASE_CONTRACT.md。
- [x] 全套unittest通过；独立代码复核并修复发现。
- [x] 固化真实授权记录，重验46题提案；运行promote，同步记录真实release digest。两章各3题正式query验收，18待审全部查不到，原46候选逐字节保持。
- [x] 正式备份恢复回读，默认query及export验收；更新状态与报告，本地commit/bundle，不触及其他来源或M2。

## 特别复核

半写入无有效current不得变成已发布；版本文件不可覆盖；用户批准范围不能由额外候选扩大；恢复仅在项目内新目录；缺批准/损坏正式文件不得回退候选。测试使用项目内data/test-runs，真实发布仅使用冻结的两章包。
