# 数学王两章候选接入核验 — 2026-11-01

本轮完成用户明确指定的数学王不定积分及其应用、求导法应用候选导入。唯一根目录、realpath与Git根均为 `/Users/miaohuanjoy/Desktop/joy-m1-ai-database`。无M2写入、远端或push；不执行正式发布。

| 原书模块 | 完整应试练习 | 已入候选 | 待审 | 排除讲解例题 | 候选层级小问标签 |
| --- | ---: | ---: | ---: | ---: | ---: |
| ch05 不定积分法及其应用 | 13 | 13 | 0 | 16 | 16 |
| ch04 求导法的应用 | 18 | 15 | 3 | 24 | 23 |
| 本轮合计 | 31 | 28 | 3 | 40 | 39 |

累计候选存储74题（原46+新增28），正式仍46题；累计待审21题（原18+新增3）。候选不是新增正式题，默认正式查询不会选到m1mk。39层级标签为37叶子标签，另11道候选无分问；完整题数为28。

## 来源、范围及转录

四原PDF和四辅助ZIP已按原字节SHA保存在data/raw，原位置保持；缺原始文件0。来源清单：data/staging/mathking-intake-20261101/source-manifest.json。独立logical source为m1mk，题目ID为m1mk-ch05-000001..000013、m1mk-ch04-000001..000018，不与Quick Drill的m1qd混用。

不定积分PDF题目24页、答案10页；应试练习在PDF21–24、印刷144–147。求导应用PDF题目53页、答案17页；练习在PDF47–53、印刷117–123。逐题跨页边界、来源答案范围、原MMD行范围记录于各章question-index.json。题干均完整保留中英内容，不拆完整题。

原PDF为扫描页；复用MMD后逐页核对，不重新整卷OCR。原MMD容器排版清理及非数学OCR字修复有记录；ch04 Q18漏转的dD/dt链式公式按PDF17补回。独立复核指出原答案若干边栏评分和提示漏转，按原页补录，并明确是原来源评分、非另加分。数学冲突不静默修改。所有31题均保存来源完整解答与原题分值；难度和独立详解仍空。题型细分类不猜填。

没有练习题干所需图片。答案导数正负表及补漏页共保存7张原页影像，其中6张绑定28题候选，另1张仅涉及待审；同页可能有别题，caption要求按题号回查。内容重心为对应题的文字/表格，整页影像供来源核验。章节内容重点的辅助图片不计练习图。

## 三道待审题

- m1mk-ch04-000009：题目PDF49英文限定k为正数，中文仅称常数；负解−35/36也满足所给导数条件，影响后续极小点。保留语言差异，待可信勘误，不擅定语言优先。
- m1mk-ch04-000010：题目及答案在不连续定义域x≠−1上声称整体递增；g(−2)=4>g(0)=−2构成反例。两个区间各自递增不能替代原命题。
- m1mk-ch04-000017：原答案最小值729与其自身g(0)=0矛盾；原题、答案、表格均保留待审。没有以更正答案冒充来源原文。

## 验证证据

先对每章2题作结构试检，再对全批连续处理。新增测试先失败于未授权来源，最小实现后29项unittest通过。代码只增加两组四PDF白名单与对应source_id/source_title映射，不改冻结schema、taxonomy、Quick Drill scopes或正式包。

独立代理mathking_source_review实际目视所有练习原页及27答案页，复核题意、边界、小问、数学、图片、答案、印刷页、阅读顺序；另只读复核最小代码改动。独立复核者未运行工程测试，测试由主执行运行。两章最终review由复核者亲自写入并精确绑定batch/scope；复核不等于用户逐题批准。

- ch05 batch SHA：414cf02969e4f6eb3b4feaa72ef0351d537a778959e83d9bc845aa83a5cd425b。
- ch04 batch SHA：ece38e20f430c10a9f2aaad398a5bac87598957980da3c836bbbc5956579d6b8。
- 两批均0错误、0待复核；14+16=30条警告为未知来源元数据和难度，不猜填。
- 真实accept重复执行不重复入库；新3待审ID候选查询均0；分章导出与batch记录及provenance完全等值。
- 两章各抽3题候选只读验收：ch05 Q1/Q8/Q12，ch04 Q6/Q14/Q18，原题、答案、来源、相关影像可回查。
- 原46正式查询与执行前JSON完全等值；两旧候选包SHA不变。正式release digest仍为3a56262431c9bd53e9e69e4152a093e7f6624a461344ef9d48004cca02e8fd90。
- 本地备份backups/m1-mathking-candidates-20261101；恢复backups/restored/m1-mathking-verify-20261101，401文件SHA一致，74候选与46正式查询分别等值。同盘备份，不是异地。

机器证据在data/staging/mathking-intake-20261101：各章final-independent-review、final-independent-audit、accept-readback、sample-readback、recovery-check、transcription-changes。分章候选导出位于exports/mathking-ch05-candidates-20261101.json与exports/mathking-ch04-candidates-20261101.json。

## 使用与续跑

项目根执行：

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 query --dataset candidate --search m1mk-
PYTHONPATH=src .venv/bin/python -m joy_m1 check --scope config/intake-scope-mathking-ch05.json
```

新资料继续放data/inbox并在聊天指定来源和章节。三道待审需可靠勘误依据后重新复核；新28题正式发布需另行准备具体批次及明确批准，本轮没有生成新release digest或覆盖current。
