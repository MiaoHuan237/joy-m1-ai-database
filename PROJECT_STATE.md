# Project State — 更新 2026-10-31（下文保留初始化记录）

## 当前结论

独立 M1 本地工程已建设，目标 2027 及以后；没有正式 M1 题库，没有真实候选。首章材料未取得，不能核验完整题总量、小问、答案覆盖或图片数。

根目录及真实路径均为 `/Users/miaohuanjoy/Desktop/joy-m1-ai-database`。初始目录为空、不属于任何 Git 仓库，本轮初始化独立 `.git`、main 分支。无远端，不复用 M2 的 Git、数据库、Python 路径或发布链。没有读取或修改 M2 内容。

## 旧成果实际盘点

仅在用户指定旧路径递归枚举，发现 8 个普通文件，无符号链接；代码、tests、data 目录没有文件，没有 SQLite、真实 question records 或批准记录。

- 采用：ingestion contract v1.1、question schema v0.3.0、logical source m1qd 与 chapter-local ID 规范；旧 taxonomy 的稳定 ID 经 EDB 学习单元表回查后保留。
- 归档：旧 README/PROJECT_STATE、三份 docs、m1qd/source.json、m1qd-ch08 登记及对应侦察报告，共 8 文件。原路径、SHA、归档路径见 docs/reuse-manifest.json。
- 历史唯一具体章是点估计与置信区间；其原 PDF 不在旧项目，也没有可用绝对原件路径。不激活该登记、不处理其他章。
- 没有定积分旧预览、映射、转录或“40题”证据文件。未把历史报告的 PASS、估计题数或授权当作当前事实。
- 不复制旧 .git、凭证、无关文件；不搬走或修改旧项目。不需要参考或复制 M2 代码。

## 首章真实覆盖

| 项目 | 实际结果 |
|---|---|
| 可访问的指定原始 PDF | 0 / 3 |
| 缺文件 | M1 Quick Drill-定积分题目.pdf；定积分答案1.pdf；定积分答案2.pdf |
| 可访问的既有定积分预览、映射 | 0；具体文件数量未知 |
| 已核验完整题 / 小问 | 0 / 0；章内实际总量未知 |
| 已建立来源答案映射 | 0；覆盖率未知 |
| 已建立图片绑定 | 0；实际图片数未知 |
| 真实候选写入 | 0 |
| 已分割待审题目记录 | 0；未取得资料的首章整体待核实 |
| 正式 release / promotion | 无 / 未执行 |

委托候选 scope 已记录但 blocked_missing_sources；未创建批准 digest、release digest 或用户批准语句。

## 工程与限制

提供本地 CLI 的资料登记、原字节 SHA 存储、schema 与跨字段预检、独立复核绑定门槛、不可变候选、显式候选查询/导出、默认正式查询无回退、备份/恢复。JSON 为当前独立状态库，不新增空 SQLite 冒称正式数据库。

正式 release 读取协议尚未建立；存在未批准的 releases/current.json 时会拒绝。没有发布、网页、通用 OCR、其他课程处理、远端、云服务或定时任务。

合成数据仅在 tests 和 data/test-runs 临时目录，包含明确 SYNTHETIC 内容；不进入真实候选。独立工程复核见 docs/INDEPENDENT_REVIEW.md，验证结果见 docs/VERIFICATION.md。不是对真实教材内容的独立复核。

## 续跑的必要输入

将三份原始 PDF 和可用旧定积分预览/映射放进 data/inbox，按 README 登记后继续本聊天。需核验原书章号和全章边界后固化真实范围；不能把 EDB unit 8 或历史 ch08 当作定积分书本章号。

年度已由用户明确为 2027 及以后。EDB 单元表及 2027 甲部题型调整已核查；HKEAA 2027 PDF 直接抓取遇 403，完整年度框架及后续年度仍须复核，详见 docs/CURRICULUM.md。该缺口不阻碍安全工程初始化。

## 本轮本地备份

配置恢复包 backups/initial-20261030，3 个配置文件逐 SHA 回读成功；恢复演练目录 backups/restored/initial-verify。由于真实资料尚未取得，包内没有真实教材或候选。工程另存本地 Git 和 backups/initial-code.bundle，verify 成功。两者均在同盘，未上传外部。

## 2026-10-31 续接更新（当前状态）

已收到三份 .mmd.zip 转录包，非 PDF。原字节归档 3 包、提取 3 个 MMD 和 6 张图片；形成 34 个临时待审练习段（12+11+11）及 34 个暂拟答案关联，全部留在 data/staging/mmd-intake-20261031，未赋正式题目或章节 ID。图片 5 张为笔记图，1 张由练习引用。三份原 PDF 仍缺，完整题/页码/转录真实性未核实，候选仍为 0，scope 未启用。详情见 docs/MMD_INTAKE_20261031.md。旧表中“待审0”是初始化时点，不代表当前34个待审转录段。

## 用户来源决定 — 2026-10-31

用户已明确：三个 MMD 包仅作为辅助转录，仍按原始 PDF 核验。不调整为 MMD 唯一来源合同，不以文本行范围替代 PDF 来源验证。保留现有34个待审分段及复核问题，等待三份原始 PDF；候选入口继续关闭。取得原件后复用已有转录，对照核验，不重复整卷 OCR。
