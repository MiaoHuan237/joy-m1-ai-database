# 点估计与区间估计接入核验（2026-11-02）

本轮新增36道完整候选，未进行正式promotion。候选累计270完整题、673个小问标签，其中正式135题，另外135题尚未正式发布。旧234候选记录/provenance、所有旧包SHA及正式135完整查询与本轮前一致。

| 来源 | 范围 | 已入候选 | Joy修订 |
|---|---|---:|---:|
| Quick Drill ch08 | 训练4＋甲部8＋乙部8 | 20 | 3 |
| 数学王 ch10例题 | 全部例题1–13 | 13 | 8 |
| 数学王 ch10课后题 | 提供的完整题1–3 | 3 | 1 |

本批有完整题干的36题已全部通过复核，无完整题继续挂起。数学王答案PDF另有课后Q4，而提供的题目PDF止于Q3；Q4原答案单独保存在data/staging/estimation-20261102/mk/orphan-answer.json，尚缺对应题干，不生成假题或候选记录，不能称为整章资料毫无缺口。Quick Drill的8.1、8.2及乙部例1、例2共4道讲解例题沿用既有排除范围；全部例题授权针对数学王。

## 原件及身份

本轮登记5份原PDF：Quick Drill题卷32页、甲部答案7页、乙部答案10页；数学王题卷26页、课后答案3页。均按原字节复制到data/raw并记录SHA，原inbox文件不变。5份MMD ZIP仅作辅助；题/答表格、原页边界、印刷页及小问已实际核图。source-manifest.json、draft.json、question-index及all-records均在本轮staging对应qd/mk目录。

ID范围：m1qd-ch08-000001至000020；m1mk-ex-ch10-000001至000013；m1mk-ch10-000001至000003。数学王缺题干Q4不计入题库数量。必要来源页图与原PDF关联，全量回读核验60个不同图像文件SHA；整页来源图可能含邻题/答案，标other，仅供来源核验，不直接插入学生卷。

## 修订与复核

保留所有原题、原来源答案与原ID。12道Joy修订分别保存完整question_text_normalized及provenance.independent_solution，不冒称出版社或官方勘误，也不把原来源错误答案当成修订答案。修订包括算术/排印修正及明确的模型说明，并非12题原书计算均错误。

用户明确选择：数学王例10(b)统一样本量144；Quick Drill乙5(c)统一61.79%。具体答复保存在user-content-choices.json，不作为正式发布批准。Quick Drill训练2保持原题/源解，说明宽度结论使用题设已知σ和同一公式，不额外保证删除巴士后的样本覆盖率。

作者estimation_mk处理数学王，独立代理estimation_code_review核其16题；作者estimation_qd处理Quick Drill，独立代理estimation_mk核其20题。来源答案4处OCR遗漏/错排已按原PDF补正后重新固定批次。内容复核实际浏览全部26＋3及32＋7＋10页原件，独立重算主要数值和最小整数边界，区分常态表舍入约定。没有将作者自检冒充独立复核。

6个本轮候选包（3基础＋3补充）分别通过精确batch/scope SHA复核及现有validate/accept；均重复执行验证幂等，无重复入库。完整题、来源答案、原图、修订解析逐项回读；三source-part共9题只读查询验收通过，未发布题没有进入正式查询。

工程40项测试及独立12项额外合成负例通过，涵盖来源/课程隔离、例题范围、幂等及恢复；真实内容由独立内容复核验证，不由合成测试代替。工程复核见ESTIMATION_CODE_REVIEW_20261102.md。难度及缺失出版信息保留为空；教材分值不冒称官方评分。旧正式版m1qd-ch05-000034分类警告保持原样。

## 恢复及续跑

恢复包backups/m1-estimation-20261102；演练目录backups/restored/m1-estimation-verify-20261102。1484份文件SHA全部一致，恢复后正式135和候选270的完整查询与活动数据相等。工程以本地Git及backups/m1-estimation-code-20261102.bundle保留；均为本机同盘备份。候选导出exports/m1-estimation-candidates-20261102.json。

在本项目根目录只读检查：

    PYTHONPATH=src .venv/bin/python -m joy_m1 check
    PYTHONPATH=src .venv/bin/python -m joy_m1 query --dataset candidate --search m1qd-ch08-

默认query仍只查正式135题。后续正式发布需针对实际提案明确批准，本轮未生成新的release或批准digest。当前需要补充的资料是数学王课后Q4题干；请另放对应原书页到data/inbox，保留已登记原PDF。未接入其他章节，未改M2；本轮工程本地提交，不自动推送GitHub。
