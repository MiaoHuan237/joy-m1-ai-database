# 网页读取数据

用户2026-11-02明确授权把全题库内容与关联图片上传既有M1私有GitHub。仓库的`web-data/`是经过验证的可移植快照，不是本地运行状态库或正式发布批准。原PDF、凭证、恢复包不在快照内。

在M1项目根目录生成新快照：

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 web-export exports/m1-web-YYYYMMDD
```

输出目录不可覆盖不同内容。命令先验证本地全部候选及正式发布证据，再导出全部已验证题目；不接收待审记录、不修改正式指针。同一版本可幂等执行。检查导出后再显式同步到Git管理的`web-data/`，不要把`data/`、`exports/`整体加入Git。

- `manifest.json`：完整题/小问数量、正式/未发布数量、正式release digest、所有载荷文件SHA256。
- `questions.json`：完整records、provenance、source_parts。每题`publication_status`为`formal`或`candidate`，默认筛选formal；候选浏览必须由应用明确启用。
- `sources.json`：原PDF文件名、SHA、页数及角色，不含本机绝对路径或PDF本体。
- `assets/`：按内容SHA命名的PNG/JPEG。JSON中的图片路径均相对于web-data根目录，可移植回读。

教学展示用`teaching_question_text`和`teaching_solution`。Joy勘误题显示修订版与独立解析；原文在`question_text_raw`，原来源答案在`provenance[id].answers`。独立解为空就如实标记未提供，不把原来源答案重新标为独立解。原来源答案可能含已知错误，不能覆盖Joy修订答案。

图片`asset_type=other`可能是包含解答/邻题的整页核验图，不能直接展示在学生题面。题图使用明确的diagram等绑定；题目包含的Markdown仍作为不可信数据，页面渲染时禁用原始HTML和脚本并限制链接协议。完整题和小问分别计数。

未来网页版从服务端或受控构建阶段鉴权读取私有仓库，校验manifest文件SHA，再按ID查询及解析相对图片路径。不得把GitHub令牌嵌入前端JavaScript，也不要为了浏览器fetch而把仓库改为公开。当前任务只提供可读取数据，不部署网站或新云服务。

`provenance.review_resolution`表示原待审疑点经原页复核证实无误、原内容未修改；它不是Joy勘误。历史`held_reason`作为审计证据保留，不能据此重新排除已验证记录。是否可供正式使用仍由`publication_status`决定。

少数旧辅助转录用本机LaTeX图片路径表示答案公式。网页快照将这类链接替换为已核验、已绑定的完整原答案页图，并写入`export_transcription_note`；不会盲目上传未绑定的辅助图，不改本地冻结原答。题目所需图仍保留独立diagram绑定。
