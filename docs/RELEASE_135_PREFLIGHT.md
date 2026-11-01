# 135题正式发布预检 — 待用户确认

拟新增89道完整题：Quick Drill定积分11、求导法应用7；数学王不定积分13练习+16例题，求导法应用18练习+24例题。与既有正式46合计135；不把小问或勘误副本重复算题。

提案SHA256：`c7d7fd5ddf01542a9548621b4e4dd36dcedc0a8b3b6e76729874e353ea09962b`。

前版release：`3a56262431c9bd53e9e69e4152a093e7f6624a461344ef9d48004cca02e8fd90`。真实正式指针未变，无本轮approval文件或真实新release digest。

真实冻结资料在data/staging/release-135-20261101：proposal、candidate-snapshot、preflight-report、engineering-review、backup-check。逐题ID/源题号/PDF页/答案SHA/图片/小问/标签在preflight-report.question_manifest；89新增ID清单另见exports/release-135-preflight-20261101.md。均留本地不入Git。

37工程测试通过，独立复核额外检查snapshot篡改、陈旧前版、源文件损坏、缺内嵌证据和外部路径，全部按预期拒绝。真实预检重新验证11候选包和独立复核绑定、10原PDF、73图片文件、32Joy勘误，旧46记录/provenance/source-part均保持一致。各source-part新增题抽查3道，共18道，题目/答案只读可取。

不修改继承标签：m1qd-ch05-000034仍有梯形法则分类不准确警告，提案明确披露；未知难度/出版信息未猜填。Joy勘误教学使用normalized题文和independent_solution，原答案保留源错。

备份backups/m1-pre-release-135-20261101，恢复backups/restored/m1-pre-release-135-verify-20261101，657文件SHA一致，正式46/候选135查询等值。工程以本地Git另存。

唯一待批准操作：确认上述精确提案，写入不可变135题后续版本并切换本地current；保留旧46版本，不上传真实数据到GitHub，不修改M2。批准后正式验收各来源样题及32勘误，重复promote幂等、备份恢复验收，再报告真实release digest。不能用本预检充当用户批准或已发布证明。
