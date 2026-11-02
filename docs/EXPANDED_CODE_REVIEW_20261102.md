# 扩展接入与网页快照独立工程复核

日期：2026-11-02。复核者：独立代理 expanded_code_review（非实现作者）。

结论：本次检查未发现需要阻断的工程缺陷。新增来源、授权例题身份、网页快照导出满足所检查的候选/正式隔离约束。此报告不是题目数学内容复核、候选接收签名或正式发布批准。

## 范围与实测

- 开工核验 cwd、realpath、Git 根均为 `/Users/miaohuanjoy/Desktop/joy-m1-ai-database`。只在本项目执行；合成夹具位于 `data/test-runs/`，测试清理后不留真实库变更。
- 阅读 AGENTS.md、扩展接入计划、WEB_DATA.md、core.py 与 cli.py 差异、新 web_export.py 及两份新增测试；检查现有路径防护、候选重新验证、正式读取机制。
- 独立执行 `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -v`：45 项测试通过，2.272 秒。包含新增两组来源、QD 各授权章节例题、交叉来源拒绝、例题页范围缺失/错误章拒绝、幂等、恢复、Joy 勘误、导出图片身份及正式损坏不回退。
- 另行合成负例：已有快照目录出现额外 PDF 时导出拒绝；目标 questions.json 为硬链接时导出拒绝。两项均通过。硬链接负例首次使用当前 Python 不支持的 Path.hardlink_to，随后改用 os.link 重跑通过；这不是产品失败。
- 实际默认正式查询仍为 135 题，release digest 为 `497e6b0fb200883464037f54ef13b940286d9836a891320320650a87afcef31b`。
- 回读 `exports/m1-web-preview-270-20261102`：270 条完整题，135 条标记 formal，其余 candidate；默认筛选 formal；所有 manifest 文件 SHA 实际重算一致；无 PDF。
- 当前 Git 已跟踪文件路径检查未发现 data、releases、backups、exports、PDF、常见密钥/环境文件或数据库文件。未执行 git add、提交或推送。

## 关键检查结论

- 新 QD 随机变量维持 m1qd 身份，数学王定积分维持 m1mk；例题单独使用 `-ex-chNN`，白名单要求精确来源组及章节。例题答案来自同一题目 PDF 且落在绑定页范围，练习答案仍走独立来源答案角色检查。
- 导出先重新验证 candidate 与 formal；正式损坏不会回退；重复 ID 内容或 provenance 冲突直接拒绝。导出不改正式指针。
- Joy 勘误使用 normalized 题干与 independent_solution，保留 raw 题干及来源答案；独立解析为空时如实保留空值，未伪称来源答案为独立解析。
- 图片按内容 SHA 迁移为 assets 相对路径，同时检查图片签名字节及 SHA；残余 data/raw 引用拒绝。来源清单只取文件名、SHA、页数、角色，不输出原 PDF 或注册原路径。
- 输出限 exports 子目录；所有预期路径及已有内容先检查，异内容拒绝覆盖。路径层防符号/硬链接。现有快照幂等测试通过。

## 边界

最终新增内容尚未在本轮复核时接收，最终 web-data 快照亦尚未生成。本报告只覆盖上述源码及270题预览；最终快照仍需全量数量、图片 SHA、formal/candidate 标签和实际暂存文件清单验收。网页尚不存在，前端 Markdown 安全渲染及服务端私有仓库鉴权属于后续应用实现要求，不能由本次数据导出代为证明。未进行教材原页数学内容审校。

## 复核时 SHA256

| 文件 | SHA256 |
| --- | --- |
| src/joy_m1/core.py | a10ebd807ea70504306fe5a278fde568534a606cf0160031e090f1405f871897 |
| src/joy_m1/cli.py | 10aa844d156c3a6dde06aa0740c06b850aa3b8973473953b2d1e548a2c92c1ba |
| src/joy_m1/web_export.py | 067889400e842c4ddc6c78aca006f6d4726f0ee6e972fac13cb1d95fec0c4e21 |
| tests/test_expanded_intake.py | cf461a12fb6e56a6545748df635bce9ab962e55b80151c40fcb758a30838a009 |
| tests/test_web_export.py | ee3541e0879ebf551719588d7e8fa8ea5b407a351800d31fb8bfebeb45f545bd |

## 补充复核：待审误报解除（review_resolution）

独立检查新增 errata.validate_record 分支与 core.py 无绑定防护，未发现阻断缺陷。该分支要求历史状态为 review_needed，记录除 status 改为 reviewed 外逐字段相等，provenance 除新增 review_resolution 外逐字段相等；原记录及 provenance SHA、固定 kind、非空 reason/evidence 均须成立。它不能替换原题、源答、独立解析或附加 Joy 标签。

进入分支前仍调用 originals，验证历史候选包及完整记录字节 SHA、原包独立复核、来源/章节/范围不变及仅处理原 held 身份；分支返回仅结束局部记录差异检查，core 后续资产/答案/范围/独立复核检查继续执行。无 supplement 绑定的 review_resolution 被明确拒绝。该操作不授予正式发布权限。

实际独立重跑全套46项测试通过（2.265秒）。另在 data/test-runs 合成夹具独立执行7项负例，全部拒绝：移除 supplement、同时移除 supplement/previously_accepted 分区、改来源scope、改独立解析、改原provenance SHA、加joy_erratum标签、缺reason。未操作真实候选接收、正式库或Git。实际数学王Q10原页正确性由另外的内容复核负责，本补充仅验证工程约束。

更新后源码SHA256（取代上表对应文件旧值）：

| 文件 | SHA256 |
| --- | --- |
| src/joy_m1/core.py | 4f8e1d2c294aa8f64cdaac0b0fdfc0658c1d72f00108dc2248fa915dcd9fae80 |
| src/joy_m1/errata.py | a8390f634b120451ff3f0c4ec4535b224bf6240da31c37c4c6447862de6c8e1b |
| tests/test_errata.py | 170864edaef48bcbec6db6463b594b678e7afbd7320acd604896a2800627f09a |

## 补充复核：导出答案辅助裁图可移植替换

独立检查 web_export.py 的新增替换逻辑及对应测试，未发现当前已核实用途的阻断缺陷。转换仅在深拷贝后的 provenance.answers[].text 进行，匹配 LaTeX includegraphics 及本 Store 的 data/staging 路径前缀；不打开本机辅助文件，也不将该路径传给文件复制函数。替代链接仅来自同一 answer 已通过来源、页码及 SHA 绑定验证的 assets；正文其余文字保留，附 export_transcription_note，原候选文本不修改。其后仍检查图片内容SHA、签名及残余本机路径。

独立重跑47项测试全部通过（2.326秒）。额外两个合成负例通过：本机辅助图没有 answer.assets 时拒绝；辅助路径在 data/inbox 而非 staging 时残余本机路径检查拒绝。两者均未生成输出目录。未改真实资料或Git。

内容边界：程序能证明替代图片属于同一答案的已验证页范围，不能仅由资产字段自动证明图片包含完整原页或对应特定裁图公式。因此本次真实两张辅助公式图确属其绑定原答第8页的内容判断仍依赖独立内容复核；未来新答案使用该兼容规则也须核实页面完整性。这不是读取任意辅助文件的授权。

更新后SHA256（取代对应旧值）：

| 文件 | SHA256 |
| --- | --- |
| src/joy_m1/web_export.py | db649ca732e21027b65c15e109ad4884e5e32002681826f5dab88946dab615e1 |
| tests/test_web_export.py | 623f35a70d9e7be46b025860a423b1c32c467772dac16144a16d28900cc17c2b |
