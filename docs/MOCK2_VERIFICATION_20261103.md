# 模拟卷2配对接入核验（2026-11-03）

后续更新：本报告记载的24道待审已全部经Joy勘误、独立复核后进入候选；当前本批待审0。以下保留接入时的历史状态，最新结果见[勘误核验报告](MOCK2_ERRATA_VERIFICATION_20261103.md)。

## 范围与处理

唯一项目根 `/Users/miaohuanjoy/Desktop/joy-m1-ai-database`；独立Git main。原PDF按原字节保存，未修改M2。本次只接收候选，不执行promotion，也不修改GitHub快照。

共检查60份PDF：20份与已登记文件SHA相同；2份WYK虽字节不同，但逐页渲染完全一致。22份作为既有来源别名记录，不重复生成题号。其余38份配成19组题卷/MS，包含SPC2022甲乙分卷，对应18套新模拟卷、228道完整题。没有未配对新文件。

204道完整题、596个小问标签通过真实独立复核并接收候选，24道待审保留原题、MS、图像和原因。候选存储884道（包含既有正式680道），未发布204道。正式仍680道。

## 分卷覆盖

|来源分卷|完整题|已接收候选|待审|
|---|---:|---:|---:|
|canossa2022|12|9|3|
|spc202201|8|7|1|
|spc202202|4|3|1|
|qc2017|13|12|1|
|waying2017|12|12|0|
|waying2018|12|12|0|
|shcc2019|13|11|2|
|shcc2020|12|10|2|
|siuming2020|12|12|0|
|evangel2020|12|11|1|
|sms-unidentified2020|12|12|0|
|singyin2020|12|12|0|
|unidentified-feb152022|12|11|1|
|panlloyds1|14|12|2|
|panlloyds2|14|12|2|
|panlloyds3|14|12|2|
|panlloyds4|14|12|2|
|panlloyds5|13|12|1|
|panlloyds6|13|10|3|

所有228题均有题干转录、原题页与原MS页对应。答案是来源结果及部分推导，完整原评卷页另行绑定；不冒称独立完整详解。图表单独裁图与整页图均按来源SHA及PDF实际页绑定，正态表按需作为supplementary_assets保留。缺学校身份的SMS及2022-02-15卷明确标未知。乐思2012是出版年，六套分别ch01–ch06；SPC甲乙保留Q1–8/Q9–12及独立来源分卷。

## 待审题及后续修订方向

以下原因来自冻结scope。可唯一确定的答案笔误后续制作仅解析勘误；涉及补条件、模型或事件定义者须明确最小修订并独立复核，不能用猜补使原题过检。用户本轮要求后期处理，本轮未制造新Joy修订。

- `m1mock-canossa-ch2022-000001`：原题及MS均写p、q为integers，但概率及均值强制p=0.2、q=0.05，原题无解。建议Joy最小勘误将integers改constants，保留原文及MS。

- `m1mock-canossa-ch2022-000009`：MS第9页9(b)(iii)分子印C(4,2)p²(1−p)²却数值为0.039727182；应乘其后6日均非bad的(1−p)^6，即指数8。最终0.0648正确，原中间式保留，Joy详解须修正。

- `m1mock-canossa-ch2022-000011`：MS PDF page 12, Q11(b)(i), writes h=(4.7−4.2)/(0−2) and then h=+0.25. The displayed quotient is −0.25: it is the slope −h, not h. The correct intermediate equality is −h=(4.7−4.2)/(0−2)=−0.25, or h=(4.7−4.2)/(2−0)=0.25. This is a source intermediate sign error; the final h=0.25 and subsequent maximum at t=4 remain correct. Preserve the original MS; hold for review, not an unsolvable question.

- `m1mock-spc-ch202201-000004`：Source MS Q4(a) drops the minus sign in P(Z<−1.5), while final probability 0.0668 is correct. Needs solution-only correction preserving original.

- `m1mock-spc-ch202202-000009`：MS Q9(a) equates probability to negative z value; final part mislabels (e)/0 point though calculates3. Solution-only correction needed.

- `m1mock-qc-ch2017-000011`：Original requires both a and b positive, but stationary minimum at t=30 forces a=1 and derivative -0.05 at t=10 forces b=0. Original MS also gives b=0, violating the stated positive condition. Retain raw original and source answer; hold pending explicit erratum.

- `m1mock-shcc-ch2019-000009`：MS correctly computes limit x=2 but its prose says population approaches 2000. Original x is suspended particulate in suitable units, not population in thousands. Preserve incorrect source prose; correct mathematical interpretation is amount approaches 2 units.

- `m1mock-shcc-ch2019-000010`：MS (c)(i) prints upper endpoint 87.4995, but mean83.3 plus 2.43*5.4/sqrt(10)=87.4495407457. Lower endpoint79.1505 is correct; upper endpoint is an arithmetic/typographic source error, not normal-table precision. Retain source87.4995; hold for independent review.

- `m1mock-shcc-ch2020-000010`：Source treats estimated diabetes proportion 1/9 as directly observed Bernoulli data in (b)(ii). Observed yes rate is q=76/180=0.4+0.2p; correct Wald standard error for p is sqrt(q(1-q)/180)/0.2, five times the yes-rate SE. Correct untruncated 90% interval approximately (-0.1917,0.4139), intersect [0,1] if required; historical 0.0625 lies inside, so source (b)(iii) claim is unsupported. Preserve original source interval/conclusion; hold for independent review.

- `m1mock-shcc-ch2020-000011`：Q11(a)(ii) handwritten source solution, PDF/printed page14, writes H″=[2(t−2)²+1]e^(t²−4t+5) after H=10e^(t²−4t+5), H′=20(t−2)e^(t²−4t+5). The second derivative omits an overall factor20: correct H″=20[2(t−2)²+1]e^(t²−4t+5). Convexity and over-estimate conclusion remain correct. Preserve original answer/page; solution-only Joy correction required.

- `m1mock-evangel-ch2020-000010`：10(c)(ii)原文all inferior carpets produced by same machine未明确是否至少一张；MS排除零劣品情形得0.7160。需保留原题及答案，建议明确至少1张或用户确认零张情形，不能默改事件。

- `m1mock-unidentified-feb15-ch2022-000009`：Q9(b) says80% of booked customers, whereas MS computes80% probability that every showing customer is served; material interpretation requires Joy wording choice.

- `m1mock-panlloyds-ch01-000011`：Q11(c)模型在爆發後一個月才適用，但源答由0起積分；總康復數缺初始條件或時間原點釐清，不宜當無疑義完整題。

- `m1mock-panlloyds-ch01-000014`：Q14(b)原文要求概率為0.95，離散Poisson CDF不能精確等於；源答按至少0.95。保留原文，待澄清/勘誤。

- `m1mock-panlloyds-ch02-000005`：Q5只給整體誤判率4%，源答另假定兩類各4%；原題條件不足。

- `m1mock-panlloyds-ch02-000014`：Q14(a)任意點未明示均勻隨機分佈，面積比概率須補此假設；原文保留。

- `m1mock-panlloyds-ch03-000006`：Q6(a)源答印0.112，精確應0.1125；源答(b)分母亦使用0.1125。

- `m1mock-panlloyds-ch03-000011`：Q11(e)(ii)從開售t=0計，t=8.047屬第9星期，源答稱第8星期；需釐清序數/取整。

- `m1mock-panlloyds-ch04-000010`：Q10總金屬體積不變不等於未熔圓錐體積不變；源答假設r²h=81與由底向上熔化的未熔部分描述不相容，須明確模型修訂。

- `m1mock-panlloyds-ch04-000014`：Q14(d)(ii)從一批抽2包未明示有放回/獨立或大批近似；源答將兩次獨立，批次數量缺失，精確有限批次答案不能唯一確定。

- `m1mock-panlloyds-ch05-000011`：Q11題文「旅客的人數增長於t=b時為最低」有量與率混用：由a,b>0可知G′>0，G在t=b>0不可能最低。源答實際令G″(b)=0並用G(1)=800，即前句應明確為「旅客人數增長的變率於t=b時最低」。保留原題/源答，建議最小文字勘誤後獨立復核。

- `m1mock-panlloyds-ch06-000006`：源答PDF3/印刷36中間寫E(X)=10.83，與原題10.26及其下一行計算10.26不一致；最小勘誤僅修中間常數。另K最小值.04依賴K為X取值事件的通常有限樣本空間解讀，原句只稱另一事件。

- `m1mock-panlloyds-ch06-000009`：Q9(b)原文給E(X̄)=4.5而未給觀察樣本均值，來源MS直接以4.5為區間中心，混淆期望與觀察值；數值置信區間欠資料。原文保留，不猜補樣本均值。

- `m1mock-panlloyds-ch06-000012`：Q12原文「男客戶與女客戶索償次數之比為1:3」與MS使用每位男/女客戶索償概率之比1:3存在實質語意差別。按總索償次數比例男應1/4；按MS個人條件率比例男7/46。保留兩者、待確認比例定義。

## 验证与证据

- 作者与复核人分离；全题边界、小问、数学、原页/MS、图像及来源SHA核验。学校A由学校B复核，Singyin由扫描组复核，其他学校B及乐思由主代理复核；主代理所作三份分卷由学校A复核。
- 60项工程测试通过，包括目录白名单、链接拒绝、原字节登记幂等、SPC乙部题号与来源分卷。乐思另有主复核人60项数值重算证据。
- 全部204道候选与冻结batch逐字段回读；24待审ID不得出现在候选及正式查询中；19包实际重复accept均返回同包且字节不变；362张唯一题页/MS关联图片哈希通过。
- 原始清单、SHA和配对：`data/staging/mock2-20261103/{inventory,duplicates,source-manifest,manifest}.json`。
- 分卷题号与证据：每个draft_folder下的`question-index.json`、`all-records.json`、`scope.json`、`batch.json`及独立复核报告；正式接收包由`acceptance.json`定位。
- 回读与恢复结果：`data/staging/mock2-20261103/verification.json`、`recovery-verification.json`。

历史模拟卷有比例置信区间题，现有canonical bucket沿用旧结构并保留原题标签；不据此宣称属于2027以后课程。课程年度与教学筛选应另行核对。

## 使用与续跑

在M1项目根执行：

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 query --dataset candidate --search m1mock-panlloyds-ch06-000001
```

默认不加`--dataset candidate`只读680题正式库。相同批次续跑使用`PYTHONPATH=src .venv/bin/python data/staging/mock2-20261103/accept-ready.py`；已接收包保持不可变。新资料放`data/inbox/`，按新的明确来源范围核验，不自动扫描其他个人目录。

备份目标`backups/m1-mock2-20261103`，恢复验证目录`backups/restored/m1-mock2-20261103-check`。实际备份并恢复6561个文件，恢复后候选884及正式680的记录、provenance逐字段完全一致，结果见recovery-verification.json。原PDF、候选原包、备份、批准链不进入Git。后续正式发布仍需准备具体提案并取得精确批准。
