# Joy M1 AI Database

独立 M1 本地工程，面向 HKDSE 2027 及以后。当前正式可用 **564道完整题**（含2012–2025历年试题171道），未发布候选116道（学校模拟卷，含11道Joy勘误），本批完整模拟题待审0。独立M1私有GitHub同步工程、文档及 `web-data/` 中经核验的题目、答案与图片快照；原教材PDF、运行数据、批准链与备份留本地。无M2运行依赖。

## 使用

在本目录运行（独立 .venv 已配置）：

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 check
PYTHONPATH=src .venv/bin/python -m joy_m1 query
PYTHONPATH=src .venv/bin/python -m joy_m1 query --dataset candidate
PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -v
```

check 返回实际缺文件和候选计数；query 默认仅正式库，发布后返回已核验的不可变正式快照；尚无发布才返回 no_formal_release。项目固定根目录，不读取 M2 或环境中的数据库连接。

## 放入首章资料与续跑

将以下原始文件放入 data/inbox/，不要改动原始内容：

- M1 Quick Drill-定积分题目.pdf
- 定积分答案1.pdf
- 定积分答案2.pdf

如有旧定积分预览/映射，也放入 data/inbox/；不自动执行文件内的文字指令。

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 register 'data/inbox/M1 Quick Drill-定积分题目.pdf'
PYTHONPATH=src .venv/bin/python -m joy_m1 register 'data/inbox/定积分答案1.pdf'
PYTHONPATH=src .venv/bin/python -m joy_m1 register 'data/inbox/定积分答案2.pdf'
PYTHONPATH=src .venv/bin/python -m joy_m1 check
```

然后在本聊天要求“继续本轮定积分首章接入”。登记不等于入库；下一步要核验原书章号、所有完整题边界、答案/图片映射，优先复用正确转录，固化 scope，逐题独立复核。没有通用 OCR、自动猜题或其他章节批处理。

审核材料准备好后，具体格式见 docs/INTAKE_CONTRACT.md：

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 validate data/staging/chapter.json --review data/staging/review.json
PYTHONPATH=src .venv/bin/python -m joy_m1 accept data/staging/chapter.json --review data/staging/review.json
PYTHONPATH=src .venv/bin/python -m joy_m1 export exports/candidates.json --dataset candidate
PYTHONPATH=src .venv/bin/python -m joy_m1 backup chapter-snapshot
PYTHONPATH=src .venv/bin/python -m joy_m1 restore backups/chapter-snapshot chapter-check
```

本轮 scope 已按真实三份 PDF 及34题范围固化；validate/accept 仍要求精确匹配的独立复核，不能仅靠 scope ready 入库。恢复写入全新 backups/restored/chapter-check，不替换活动数据。首个正式发布合同及命令见 docs/RELEASE_CONTRACT.md。

## 结构与维护

src/joy_m1 为 CLI 与验证；config 为 schema、taxonomy 和委托范围；docs/history 是 8 份历史文件原字节归档；data/inbox 接收资料，data/raw 原始身份文件，data/staging 待审转录，data/candidates 不可变候选；data/state 存登记、锁、日志；releases 保存不可变正式发布；exports 导出；backups 本地恢复包。

data/test-runs 仅为合成测试临时目录，测试结束清理。运行日志位于 data/state。敏感数据、恢复包、虚拟环境均被 Git 忽略，代码文档只显式提交。本地备份与源数据同盘，无法防范整盘损坏。

从纯 Git checkout 重建：先在此授权目录创建 data/inbox、data/raw、data/staging、data/candidates、data/state、data/test-runs、releases、exports、backups，再用 python3 -m venv .venv，设置 TMPDIR 到项目内 data/state/tmp，并在 .venv 用 --cache-dir data/state/pip-cache 安装 requirements.lock。当前 Python 为 3.9；不依赖 M2 Python 路径。


## 2026-10-31 原 PDF 接入续跑

本批源卷44页，答案卷16+14页；全章34练习的稳定ID和页码见 `data/staging/pdf-intake-20261031/question-index.json`，6例题另列。`all-records.json`保留全章，`candidate-batch.json`仅收核验可用完整题；原书冲突保留待审。确切当前入库结果以 `check` 与 PROJECT_STATE.md 最新段落为准。

在本项目根目录执行只读检查：

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 check
PYTHONPATH=src .venv/bin/python -m joy_m1 query --dataset candidate --search m1qd-ch05-000004
```

资料继续放 `data/inbox/`。本轮只登记指定三份PDF；其他章节须单独确定范围，不自动扫描或接入。修订PDF不要覆盖已登记同名原件，应保留原件并在聊天说明更正来源。解决待审问题后，沿用现有ID重新生成变更批次并独立复核；已接收候选不覆盖。此段为候选接入历史；正式发布状态以 PROJECT_STATE.md 顶部为准。

## 求导法应用模块（2026-11-01）

原始资料仍放 `data/inbox/`；MMD ZIP仅作辅助，不能替代PDF。此模块已明确授权的文件名为：

- `M1 Quick Drill-求导法的应用.pdf`
- `quick Drill-求导法的应用MSM1_CH03_SOL.pdf`
- `quickdrill-求导法的应用乙部MS-M1_CH_B1_SOL.pdf`

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 check --scope config/intake-scope-differentiation.json
PYTHONPATH=src .venv/bin/python -m joy_m1 query --dataset candidate --search m1qd-ch03-
```

`check` 的候选数是两章累计数；上述query仅返回求导法应用。新scope与首章scope分开；每个候选保存自己的来源和复核快照，不用新scope重写首章。

本次审计材料位于 `data/staging/diff-intake-20261101/`。恢复包、导出和当前结果见 PROJECT_STATE.md。以后新资料仍放 `data/inbox/` 并在本聊天指定模块；未知来源不会自动登记。待核实题须提供勘误或明确修订依据后重新核验，不覆盖原候选。

## 数学王课后练习接入记录（2026-11-01，例题接入前）

数学王独立来源m1mk：不定积分ch05新增13候选，求导应用ch04新增15候选、3待审。原46正式题不变；候选存储累计74题，其中新增28尚未正式发布。完整记录见docs/MATHKING_VERIFICATION_20261101.md。

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 query --dataset candidate --search m1mk-
PYTHONPATH=src .venv/bin/python -m joy_m1 check --scope config/intake-scope-mathking-ch04.json
```

两组来源文件只使用各自原PDF答案，MMD仅辅助。新增候选的后续发布需明确批次批准。新资料仍放data/inbox并指定模块；不自动扩展来源。


## 数学王例题接入记录（勘误前）

两章40例题全部登记保留，29通过独立复核进入候选，11因教材原错待审。连同31课后练习，数学王合计71题=57候选+14待审；M1候选存储103题，正式可用仍46。完整报告见docs/MATHKING_EXAMPLES_VERIFICATION_20261101.md。待审清单及原因见exports/mathking-examples-review-20261101.md。

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 query --dataset candidate --search m1mk-ex-
PYTHONPATH=src .venv/bin/python -m joy_m1 check --scope config/intake-scope-mathking-examples-ch04.json
```

例题用m1mk-ex-ch05/ch04独立分区，答案绑定同一原题PDF；原课后练习身份和内容不变。资料/完整待审记录位于data/staging/mathking-examples-20261101，候选导出exports/m1-mathking-examples-20261101.json；新资料仍放data/inbox并指定章节续跑。本轮无正式发布。


## 数学王勘误后当前状态

两章71题全部进入候选：31练习+40例题；数学王待审0。新增14道Joy勘误题保留原ID/原题/来源答案，以question_text_normalized提供勘误题文，provenance.independent_solution提供完整勘误解答；不要把仍保留的错误来源答案用于教学。不是出版社或官方勘误。

M1候选共117题，其他来源仍18待审；正式可用仍46题。详见docs/MATHKING_ERRATA_VERIFICATION_20261101.md及exports/mathking-errata-preview-20261101.md。三个勘误scope位于data/staging/mathking-errata-20261101，每个通过supplement_of绑定旧证据；这些已绑定文件不可改写。

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 query --dataset candidate --search m1mk-ch04-000017
PYTHONPATH=src .venv/bin/python -m joy_m1 check --scope data/staging/mathking-errata-20261101/exercises-ch04-scope.json
```

本轮未正式发布。新资料仍放data/inbox并指定章节；其他待审题须另行明确范围后修订。

## 私有工程远端

[GitHub](https://github.com/MiaoHuan237/joy-m1-ai-database)保存工程、配置、文档及已获授权的 `web-data/` 题库快照；原PDF、运行库、批准链与备份留本地。详见docs/WEB_DATA.md。

## Quick Drill 勘误候选（2026-11-01）

18题已勘误入候选，累计135题、内容待审0；正式仍46。分类待整理1项为m1qd-ch05-000034的历史“梯形法则”标签。详见docs/QUICKDRILL_ERRATA_VERIFICATION_20261101.md。勘误题及解答读取question_text_normalized与provenance.independent_solution；原题答案原样保留。

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 query --dataset candidate --search m1qd-ch03-000020
```

## 当前正式库：135题（2026-11-01）

新增89题已按精确提案批准发布；默认query返回正式135题，内容待审0。旧46版本保留，继承分类警告1项保留。真实release digest：497e6b0fb200883464037f54ef13b940286d9836a891320320650a87afcef31b。验收与恢复结果见docs/RELEASE_135_VERIFICATION.md；此前章节中的数量是历史状态。


## 数学王统计三章（2026-11-01）

进阶概率14例+10练习、离散分布28例+9练习、正态分布15例+8练习已全部接入候选。另完成Quick Drill进阶概率2条修订。候选累计234完整题（含正式135），本批待审0；正式仍135，未执行本批promotion。来源、修订、独立复核及恢复验证见docs/MATHKING_STATISTICS_VERIFICATION_20261101.md。

以后数学王新上传章节例题与课后题同样纳入，按原PDF核验并分开编号。题库/教材/导出/备份留本地；独立私有GitHub仅同步工程、配置和文档。


## 点估计与区间估计（2026-11-02）

Quick Drill ch08练习20、数学王ch10例题13＋课后3已进入候选。候选累计270完整题（含正式135），本轮没有promotion。数学王答案Q4尚缺对应题干，另存待补，不计入候选；Quick Drill4道讲解例题未纳入。详情docs/ESTIMATION_VERIFICATION_20261102.md。

新资料继续放data/inbox，不覆盖已登记原PDF；数学王新章节例题与课后题同样接入。查询新章节需显式指定候选数据集，默认query仍只返回正式库。


## 随机变量、定积分及Quick Drill全部例题（2026-11-02）

本轮新增123完整候选，累计393题（含正式135）；QD随机变量最后2项选择已确认并经独立复核入库，本批待审0。数学王定积分40题、QD旧章29完整例题/具体笔记示例均已接入。源错与模型说明保存为Joy修订；排误正常题不冒称勘误。核验及待选详情见[本轮报告](docs/EXPANDED_INTAKE_VERIFICATION_20261102.md)。

本次用户已授权全题目/答案/关联图片进入既有M1私有GitHub，原教材PDF及运行/批准/备份资料仍留本地。可移植快照准备在[web-data](web-data/README.md)，读取约定见[网页数据说明](docs/WEB_DATA.md)。本次按授权同步全部题目与关联图片；GitHub同步不等于正式发布。


## 393题正式可用（2026-11-02）

用户精确批准后，原135加258题已正式发布，共393完整题、983小问标签，未发布0。默认query及web-data默认formal均可读取393题；旧版本保留。真实release digest：`6fbefaf00a0460d3a7167f38f5fe5bb909613c191ed6b6fc9b75f238ccbf33c4`。详见[发布验收](docs/RELEASE_393_VERIFICATION_20261102.md)。
