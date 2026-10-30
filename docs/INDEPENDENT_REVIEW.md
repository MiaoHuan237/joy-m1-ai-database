# 独立工程复核 — 2026-10-30

范围：当前 src/joy_m1、tests、设计与接入合同；仅工程行为，不是教材内容复核或逐批批准。三份实际定积分原件缺失，当前 scope 关闭；没有检验或批准真实题目。未访问 M2，未修改实现。cwd、realpath、Git 根均为授权 M1 根目录。

基线验证：`PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -v`，15 项通过。静态路径与链接拒绝、无正式库不回退、登记幂等、同 ID 不覆盖、备份恢复字节一致已有覆盖。以下额外实验均复用 tests/test_core.py 的合成 fixture，并由 TemporaryDirectory 在 data/test-runs 下创建及清理。

## 发现（修复前）

1. **P1：候选读取未要求来源登记闭包。** core.py query 的 `_sources()` 只校验仍在 registry 中的条目，未检查候选 question/answer SHA 必须仍在登记里。复现：`b,r,_=t.fixture(); t.store.accept(b,r); (t.root/'data/state/registry.json').unlink(); t.store.query('candidate')`。实际返回 1 题；即使题目与答案来源登记全部缺失，仍可查询/导出/备份。应将包内 scope 来源和实际登记身份、角色及来源字节逐一核对，缺失应拒绝；补删除登记及删除单个来源条目的回归。
2. **P2：已存复核失败状态仍被读取。** query 仅核对 review 内两个 SHA，没有重验 reviewer 独立性、findings、checks。复现：accept 后读取候选 JSON，将 `review.checks.math=False`、`review.findings=['WRONG ANSWER']`，写回同一路径；query 仍返回 1 题。审计结论变为失败后不应继续提供通过门槛的候选；补复核失败/同转录者/缺检查项读取回归。
3. **P2：accept 在验证后重新读取可变输入，可能写出未经验证内容。** core.py accept 在 validate 后重新读取 batch/review/scope，锁只能协调本工具而不能阻止编辑器保存 staging。确定性复现：封装实例 validate，调用原 validate 后修改 batch question_text_raw 再返回原通过报告；accept 成功写候选，之后 query 才报 `Candidate review binding changed`。应在一次操作中捕获同一组原字节快照并验证/写入该快照，或写入前再次比较精确身份并拒绝；补验证后输入改变时不产生候选文件的回归。

以上是可复现的持久化/读取门槛缺陷，不涉及伪造签名系统要求，不把 JSON 字段当作真实独立性证明。当前未写真实候选，因此这些缺陷尚未影响真实题库。修复与新增测试完成后需重新运行全套测试，并在此追加复核结论；不能把本文件视为已完成修复的 PASS。

## 修复后独立复验

同日重新读取实现并独立运行全套测试，最新 **19 项全部通过**（包含新增 logical source / part 完整性回归）。上述三个发现均已修复：

- 候选读取重新执行完整来源与 scope 校验；删除整个登记文件的回归通过，额外删除单个答案登记实验也被拒绝。
- 候选读取重新执行全部复核字段门槛；失败 findings/checks 回归通过，额外将 reviewer 改为 transcriber、删除 math 检查项的实验也均被拒绝。
- accept 只捕获一次 batch/scope/review 原字节并验证、保存同一快照。额外在 `_validate` 完成后同时将三个输入文件改为空对象，落盘仍是原来已验证的快照，候选读取结果与原 fixture 一致；未写入变更后的未复核内容。

复验未发现上述范围内其他需要阻止本轮工程交付的重要问题。此结论仅针对工程实现与合成回归，不表示真实原件齐全、内容通过复核、scope 可启用或允许发布。当前材料缺失与无正式题库状态保持不变。复验未改实现，实验临时目录已清理。
