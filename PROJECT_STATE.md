# 当前状态 — 数学王统计三章候选接入完成（2026-11-01）

数学王进阶概率24题（14例+10练习）、离散分布37题（28例+9练习）、正态分布23题（15例+8练习）全部接入候选；另完成Quick Drill进阶概率原待审2题。本轮新增86题，32项Joy本地修订含模型说明及1项用户选择的Joy改编。原题/来源答案保留，已接入范围当前内容待审0。

候选累计234完整题、577个小问标签，其中正式135题，尚未正式发布99题。正式135及旧148候选不变，本轮没有promotion；旧分类警告1项保持原样。数学王以后新章节的全部例题与练习同样纳入范围。

39测试、独立交叉复核、13包幂等接收、86条回读和17题只读抽查通过；133图像SHA核验通过。备份backups/m1-mathking-statistics-20261101，恢复1224文件SHA及正式/候选查询一致。工程同步独立M1私有GitHub的范围仅工程/配置/文档；真实题库、教材、导出和备份留本地，不修改M2。

详情docs/MATHKING_STATISTICS_VERIFICATION_20261101.md；当前不存在待确认的本批题意选择。以后的正式发布仍需针对真实提案批准。inbox数学王估计章节尚缺答案；其他未处理章节仅核对文件名，不自动接入。

---

以下为历史状态，旧待审分区不等于当前待审队列。

# 当前状态 — 进阶概率候选接入完成（2026-11-01）

进阶概率15完整练习已核对：13候选、2源答案笔误待审（m1qd-ch06-000001、000011）。3讲解例题及笔记示例单列未纳入练习范围。原PDF2份/辅助ZIP2份齐全，12原答案页图像可回查；6份答案文字为部分转录，完整原页保留。

正式可用135题不变；候选存储累计148（含正式135），新增13尚未正式发布。全项目当前内容待审2；另有旧135版内的分类警告1项保留。

38测试及独立工程/内容复核通过；13/13回读、2待审排除、旧135/旧包不变及幂等通过。备份backups/m1-probability-candidates-20261101，恢复756文件SHA和查询一致。详情docs/PROBABILITY_VERIFICATION_20261101.md。

本轮不自动勘误新源错或正式发布；后续勘误/发布按具体范围明确执行。随机变量、点估计与置信区间资料已在inbox，尚未处理。数据不入Git，不修改M2。

---

以下为历史状态。

# 当前正式状态 — 135题发布完成（2026-11-01）

正式可用135道完整题，318个小问标签；本轮新增89题，旧46题与来源信息不变。内容待审0，继承分类警告1项（m1qd-ch05-000034的梯形法则分类不准确）。候选存储同为135，不与正式重复相加。

用户明确回复提案SHA c7d7fd5ddf01542a9548621b4e4dd36dcedc0a8b3b6e76729874e353ea09962b 后完成正式发布。
真实release digest：497e6b0fb200883464037f54ef13b940286d9836a891320320650a87afcef31b。

37测试通过，重复promotion幂等；六source-part各3题共18题正式搜索验收、32勘误全文回读、10PDF/73图SHA核验通过。旧版release保留。默认query现在返回正式135题。

发布后备份backups/m1-formal-135-20261101；恢复backups/restored/m1-formal-135-verify-20261101，663文件SHA一致，正式/候选查询等值。正式导出exports/m1-formal-135-20261101.json。详细报告docs/RELEASE_135_VERIFICATION.md。

教材、题库、批准与release仍留本地，不上传GitHub；不修改M2。新资料放data/inbox并明确模块。当前没有待批准发布操作。

---

以下为历史状态，已完成此前待批准步骤。

# 当前状态 — 135题正式发布已准备，等待精确提案批准（2026-11-01）

用户要求继续发布剩余89题。发布预检和最小后续版本流程已完成：拟135题=旧46不变+新增89；目前正式仍46、候选135、内容待审0，尚未切换正式指针。

提案SHA256：c7d7fd5ddf01542a9548621b4e4dd36dcedc0a8b3b6e76729874e353ea09962b（不是已发布release digest）。本地提案data/staging/release-135-20261101/proposal.json；89新增ID和批准操作见exports/release-135-preflight-20261101.md。

37测试、5项独立额外检查及真实提案预检通过。11包、10PDF、73图、32勘误，135完整题/318小问标签。旧46及来源信息逐项相等。保留ch05-000034分类警告1项，不改其题文或旧字段。

发布前备份backups/m1-pre-release-135-20261101，恢复657文件SHA及正式46/候选135查询一致。新流程保留不可变旧版，精确批准且当前前版匹配后才原子切换；缺批准不得执行。GitHub仅工程、配置和文档。

---

以下为历史状态。

# 当前状态 — Quick Drill 18题勘误候选完成（2026-11-01）

M1候选累计135道完整题（Quick Drill64、数学王71，含已发布46），内容待审0。此次新增18道Joy勘误候选（定积分11、求导法应用7），原题/原答案/原ID/来源图片保留。正式可用46未变，本轮未promotion、不修改M2。

33工程测试、独立工程及内容复核通过；18/18回读、幂等和旧117记录不变验证通过。备份backups/m1-quickdrill-errata-20261101，恢复649文件SHA一致，候选135及正式46查询等值。

分类待整理1项：m1qd-ch05-000034继承“梯形法则”分类不准确，已在审计明确警告，非内容待审。读取勘误题用question_text_normalized及provenance.independent_solution，不能把原来源答案当作勘误答案。

用户已授权MiaoHuan237/joy-m1-ai-database私有GitHub工程仓库，仅上传工程/配置/文档；真实题库、教材、发布包、导出及备份留本地。详见docs/GITHUB.md及docs/QUICKDRILL_ERRATA_VERIFICATION_20261101.md。

inbox当前10PDF+10ZIP均属于已处理资料，没有新章节文件。新资料放data/inbox并指定模块；后续正式发布另需明确批准。

---

以下为历史状态，不代表当前待审数。

# 当前状态 — 数学王14题勘误入候选完成（2026-11-01）

**数学王两章全部71题已进入候选：31课后练习+40例题，本来源当前待审0。** 本轮14历史待审题均保留原ID/原题/原答案，新增明确Joy勘误题文与完整修正解答并通过独立复核。不是出版社或官方勘误。

M1候选存储累计117道（含已发布46道）；其他Quick Drill仍有18道待审，本轮未处理。正式可用仍46，未发布。旧103候选及正式数据不变，不修改M2。

勘误题使用question_text_normalized及provenance.independent_solution；question_text_raw/answers仍保留原来源内容及已知源错，不得混当修正答案。用户已明确Q9采用k>0、例14采用有效实数时间范围。原scope的held字段保留作历史证据，当前14已由三个补充包解决，不重复算待审。

32测试通过，工程及14题内容独立复核通过；14/14真实只读验收及重复accept幂等通过。备份backups/m1-mathking-errata-20261101，恢复625文件SHA及候选117/正式46查询等值。完整记录docs/MATHKING_ERRATA_VERIFICATION_20261101.md，勘误清单exports/mathking-errata-preview-20261101.md。当前无未决勘误选择；正式发布需另行明确批准。

---

## 以下为此前状态，待审和候选数量仅代表相应历史时点

# 当前状态 — 数学王全部例题接入完成（2026-11-01）

**数学王两章71道完整题均已登记保存：31课后练习+40例题；57道候选、14道待审。** 本轮40例题全部核对，新增29候选、11待审，未遗漏排除例题；待审全题及原解完整保留，不伪装可用候选。

M1候选存储累计103题（含已正式发布46题）；累计待审32题，正式可用仍46。原74候选及正式题内容不变，未新增正式发布，不修改M2。

例题独立source-part m1mk-ex-ch05/ch04，原练习ID不变。不定积分例题10候选/6待审；求导应用例题19候选/5待审。全部40例有原题/来源解答/页映射/分值；60张原解答页影像绑定SHA，非60道图题。难度及独立详解空。教材原错保持待审，标签和评分差异明确注记。

30项工程测试通过；两章实际独立内容复核及独立工程复核完成；9道例题抽取回读通过。备份backups/m1-mathking-examples-20261101，恢复601文件SHA一致，候选103/正式46查询等值。详情docs/MATHKING_EXAMPLES_VERIFICATION_20261101.md，逐题待审原因exports/mathking-examples-review-20261101.md。

本轮无待批准工程操作。待审需要可靠勘误；正式发布须另行具体批准。新资料放data/inbox并指定模块，不自动开始其他章。

---

## 以下为此前状态，数字仅代表相应历史时点

# 当前状态 — 数学王两章候选接入完成（2026-11-01）

**本轮新增28道候选：数学王不定积分13题、求导应用15题；新增3道待审。正式可用仍46题。** 候选存储累计74题，待审累计21题；未新增正式发布，原46题及两旧候选包内容保持不变。

新来源m1mk：ch05练习13题、讲解例题16排除；ch04练习18题、例题24排除。ch04 Q9中英条件冲突、Q10定义域递增命题、Q17最小值错误保持待审。4原PDF/4辅助ZIP均已归档，缺文件0；28候选均有来源答案和分值，6答案原页影像可回查，无题干必需图。难度、独立详解和细分题型不猜填。

29项测试通过；两批独立内容复核通过，预检0错误/0待复核。真实幂等入库、各章3题抽取、分章导出、旧正式库不变验证通过。备份backups/m1-mathking-candidates-20261101；恢复401文件SHA一致，候选74及正式46查询等值。

详情见docs/MATHKING_VERIFICATION_20261101.md。新资料放data/inbox；本轮仅候选导入，正式发布需要另行明确批准。三待审需可信勘误，不覆盖旧记录。

---

## 以下为此前正式发布及接入阶段记录

# 当前正式状态 — 2026-11-01

**正式可用46道完整题（两章各23），待核实18道（首章11、求导法应用7）。例题不纳入。** 用户确认提案digest后完成最小首发流程；原两候选包及题目内容未变。

正式release digest：`3a56262431c9bd53e9e69e4152a093e7f6624a461344ef9d48004cca02e8fd90`。默认query读取正式快照，不回退候选。28项测试通过；独立代码复核无阻断；两章各3题正式抽题验收通过，18待审全部排除。4图和6原始PDF可回查。正式恢复297文件SHA及查询等值。

完整验证见docs/RELEASE_VERIFICATION_20261101.md，发布合同见docs/RELEASE_CONTRACT.md。备份backups/m1-first-formal-20261101；正式导出exports/m1-first-formal-20261101.json。

下一章数学王不定积分题目PDF、答案PDF及辅助ZIP已在data/inbox，文件层面齐全；内容覆盖尚未核验，未开始接入。新资料仍放data/inbox并明确模块后续跑。本轮完成，无待批准工程操作；待核实题仍需可靠勘误依据。

---

## 以下为历史准备及接入记录（不代表当前正式状态）

# 发布准备状态 — 基于 a62a541

46候选预检通过，原两章内容与已验证备份字节一致；18待核实继续挂起。当前正式可用0题：现有CLI没有promotion/release，正式reader合同尚未建立；尚未批准或执行正式发布。两章各3题候选只读演练通过，不冒称正式验收。

具体46题ID、来源/答案/图片/标签校验及待批准操作见exports/release-preflight-a62a541.md，机器材料位于data/staging/release-preflight-a62a541/。提案digest为5afbb1919acddac48c6073b0d4f3104858c6bb0ddd59daad9a8f0b53c979d8a2（提案身份，非已发布release）。

本轮检查期间inbox新增数学王两模块资料：不定积分题目24页/答案10页，求导法应用题目53页/答案17页，各有题目和答案MMD ZIP。原始文件均在inbox，未登记或入库；仅确认文件齐全与PDF可读，内容覆盖尚未核对。与已有Quick Drill来源严格区分。

---

# Project State — 当前状态 2026-11-01（求导法应用接入完成）

实际项目根、realpath与Git根均为 `/Users/miaohuanjoy/Desktop/joy-m1-ai-database`；独立main，无远端，无M2读写或运行依赖。目标2027及以后；沿用已核对课程分类，年度适用限制见docs/CURRICULUM.md。

- 求导法应用原始3PDF和3辅助ZIP全部取得，原字节SHA一致。题目45页、答案15+8页；原件留在inbox，归档在data/raw。原书第3章，含乙部I；30完整练习（训练12、甲部12、乙部6），6例题排除。ID m1qd-ch03-000001..000030。
- **本模块23题已入候选，7题待核实；两章累计46候选、18待核实。没有正式发布或promotion。** 本模块全章88层级标签/80叶子标签，另1道无小问题；候选63标签/58叶子标签。累计候选138层级标签；不把标签数当完整题数。
- 30/30题有原题及来源答案映射、分值。难度与独立详解空。1张题干方格纸和3张答案图已绑定PDF与SHA；其中候选使用2张答案图，其余题干方格纸及1张答案图随乙部2保留待核实。5张笔记图排除练习计数。
- 来源冲突7题：甲7/8/10、乙1/2/3/6；保留原文。MMD的漏分、OCR公式错位和漏解按PDF补回。教材评分不称官方评分。复核者实际逐题核验，不是主执行自检，也不是用户逐批批准。
- 新增明确模块来源白名单和--scope选项；首章scope、ID与候选字节不变。22项工程测试通过；当前真实批次0错误/0待复核，24警告为未知版本/年份和难度，不猜填。
- 真实重复accept、累计与分章只读查询、导出回读通过。原3PDF/3ZIP再次核验与inbox原字节相同。默认正式查询仍为no_formal_release。
- 本地备份 `backups/m1-ch03-ch05-candidates-20261101`；恢复 `backups/restored/m1-ch03-ch05-verify-20261101`，287文件SHA全部相同，46题/138标签及完整provenance等值。同盘备份，不是异地备份。

## 本轮结果与后续

- 可读清单及7题原因：exports/differentiation-review-20261101.md；模块导出：exports/m1-ch03-candidates-20261101.json；累计导出：exports/m1-all-candidates-20261101.json。
- 审计目录：data/staging/diff-intake-20261101/，含source-manifest、question-index、all-records、candidate-batch、transcription-changes、final-independent-review、final-independent-audit、audit/accept-readback。
- 候选批次SHA：592217eda1df3bb1a8661f591f9d515063197bd909379d061000f8119e942d7b（非release digest）。
- 验证记录：docs/DIFF_VERIFICATION_20261101.md；来源复核：docs/DIFF_SOURCE_REVIEW_20261101.md。
- 只读检查：`PYTHONPATH=src .venv/bin/python -m joy_m1 check --scope config/intake-scope-differentiation.json`，候选计数为累计；仅本章用`query --dataset candidate --search m1qd-ch03-`。
- 新资料仍放data/inbox并在本聊天指定模块；不自动开始其他章。7待核实题需要可信勘误或明确修订依据，沿原ID重新复核；不覆盖既有候选、不套用旧review。当前无需工程启动决定；本轮到此停止，不正式发布。

---

## 以下为历史阶段记录（保留，不代表当前累计状态）

# Project State — 当前状态 2026-10-31（原PDF接入完成）

本项目根目录与Git根均为 `/Users/miaohuanjoy/Desktop/joy-m1-ai-database`，独立main，无远端；本轮未打开或修改M2。目标年度2027及以后，年度依据限制仍见docs/CURRICULUM.md。

- 原始PDF全部取得：题目44页、答案1为16页、答案2为14页。3/3原字节SHA与inbox一致，原位置不变，缺原PDF为0。
- 原书第5章“Applications of Integration / 積分法的應用”，附乙部II；34道完整练习（训练12、甲部11、乙部11），另6例题不计练习。稳定ID m1qd-ch05-000001..000034；历史点估计ch08未复用。
- **23道真实候选已写入，11道待审；正式题库不存在，未promotion。** 全章125小问标签，候选75标签（含父级）；对应全章103个末级标签+1道无小问练习，候选65个末级小问。标签数不冒称完整题数。
- 34/34题已建立来源答案页范围；23候选的来源解答经过独立复核及必要漏转补录。11待审源错误保留原文，不静默修正。难度和独立详解均空，34题分值均从原题页回查。教材评分不称官方评分。
- 1张题干图绑定题目PDF第10页；1张答案示意图通过答案2第2页原页PNG绑定。5张笔记图留在辅助包，不计练习图。
- MMD仅辅助转录；原3包、3MMD、6图片和34旧分段均保留，未整卷重做OCR。复用旧项目8份材料、合同v1.1、schema v0.3.0、m1qd及稳定分类ID；旧项目无可复用真实数据库/批准链。
- 21项工程测试通过；真实批次23题独立复核与绑定验证通过；重复accept不重复、源/题图/答案图回查及导出回读通过。
- 本地备份 `backups/m1-ch05-candidate-20261031`，恢复演练 `backups/restored/m1-ch05-verify-20261031`，170文件逐SHA一致，恢复后的23题/75标签及provenance与活动候选完全相同。备份同盘，无外部上传。

## 本轮审计与后续

- 完整边界：data/staging/pdf-intake-20261031/question-index.json。
- 全34题转录：同目录all-records.json；本批candidate-batch.json；逐项修改transcription-changes.json；独立复核final-independent-review.json；实际接收回读audit/accept-readback.json。
- 可读清单及11题待审原因：exports/first-chapter-review-20261031.md。候选JSON：exports/m1-ch05-candidates-20261031.json。
- 独立复核报告：docs/PDF_SOURCE_REVIEW_20261031.md。复核者与转录者不同，实际核对PDF、数学及最终字节；不是用户逐批批准，也不是发布批准。
- 候选批次SHA：0827a83aa816cd191ced72aee15996fbabd5dd216ffdfeb5303464dcb764b6c6（候选身份，非release digest）。
- 本轮已完成可用首章；不需新启动许可。以后资料放data/inbox，继续此聊天。待审11题须有可信勘误或明确修订依据，沿用既有ID重新复核；不能覆盖候选或用旧review批准新字节。不自动开始其他章节。
- 只读检查：`PYTHONPATH=src .venv/bin/python -m joy_m1 check`；默认query仍返回no_formal_release，显式`query --dataset candidate`才读取候选。

---

## 以下为历史阶段记录（保留，不代表当前缺文件或候选状态）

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
