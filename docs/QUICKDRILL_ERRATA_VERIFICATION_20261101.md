# Quick Drill 18待审题Joy勘误接入 — 2026-11-01

18题均完成独立内容复核并进入候选：定积分11、求导法应用7。M1候选累计135（Quick Drill64、数学王71，含已发布46）；内容待审0。正式可用46未变，未执行promotion，没有M2写入。

保留原ID、原题、来源答案、图片及来源SHA。Joy题文读取question_text_normalized；完整修正解答读取provenance.independent_solution。原始question_text_raw/answers仍含源错误，不当作修正答案。本地勘误不是出版社勘误或官方评分。

## 批次与题目ID

- ch05：11题；batch SHA `6b3c521378120a762fa5b9aa3f06e56da8072ecfb8b12d769d6d9bb30f125dd3`（不是release digest）。
- IDs：m1qd-ch05-000008, m1qd-ch05-000010, m1qd-ch05-000011, m1qd-ch05-000014, m1qd-ch05-000017, m1qd-ch05-000020, m1qd-ch05-000025, m1qd-ch05-000027, m1qd-ch05-000028, m1qd-ch05-000030, m1qd-ch05-000034
- 候选包：data/candidates/6b3c521378120a762fa5b9aa3f06e56da8072ecfb8b12d769d6d9bb30f125dd3.json

- ch03：7题；batch SHA `b7a46e451464138589088c6f55249d83d15394c9d1b1b56199ef08cdf88357bd`（不是release digest）。
- IDs：m1qd-ch03-000019, m1qd-ch03-000020, m1qd-ch03-000022, m1qd-ch03-000025, m1qd-ch03-000026, m1qd-ch03-000027, m1qd-ch03-000030
- 候选包：data/candidates/b7a46e451464138589088c6f55249d83d15394c9d1b1b56199ef08cdf88357bd.json

## 修订和限制

三项用户明确选择：ch03-20保留公式并改无量纲指标/相对浓度；ch03-22限0≤t≤12且E(0)=0；ch05-34改厂内污染物存量、S(0)=0、0≤t≤2，并明确S′(2)=0以使端点条件充分。其余纠正符号、近似数、导数端点、换元微分、自然对数及单调性对象；ch03-25明确对数的正域和直线延拓，ch05-27人口模型只用至首次灭绝。完整题文和推导保存在本地exports/quickdrill-errata-preview-20261101.md。

**分类待整理1项：m1qd-ch05-000034继承canonical_chapter_id=m1-ca-09-trapezoidal-rule，但题目不使用梯形法则。** 本轮保留不可改的历史字段，在review.warnings和content-audit.taxonomy_warning记录；不称标签完全核准。该项是分类问题，非题目内容待审。

## 验证

33工程测试通过；独立工程复核另做8种Quick Drill篡改拒绝检查。新回归测试先因不允许m1qd勘误而失败，再最小扩展来源白名单后通过。旧包/全题文件SHA绑定及原文保护机制保留。

解答建议者与最终内容复核者不同。最终复核者实际浏览19张原题页及27张答案页，核对18题全部小问、数学、页码、图片和来源，签署精确batch/scope SHA绑定的八项review。两批预检0错误、0待复核；缺难度/出版信息等警告保留。

18/18逐题真实候选回读通过；全部新题在默认正式查询均不出现。重复accept返回同一包，无重复记录。此前117候选记录/provenance及旧包字节完全不变，正式46查询完全等值。

备份 `backups/m1-quickdrill-errata-20261101`；恢复 `backups/restored/m1-quickdrill-errata-verify-20261101`。649文件SHA一致，候选135与正式46查询等值。工程另以Git及本地bundle保存。

## GitHub及后续

用户授权私有仓库 https://github.com/MiaoHuan237/joy-m1-ai-database ，仅上传工程、配置和文档。已检查原56条历史文件路径、93个历史blob，无教材/题库/备份路径或凭证模式命中；提交后再次核对远端树和HEAD。GitHub不是题库备份，真实教材与题库留本地。上传实际校验留data/staging/quickdrill-errata-20261101/github-verification.json。

data/inbox当前10PDF+10辅助ZIP均对应已处理的四组资料，没有新章节题目/答案文件。新增资料放data/inbox并明确来源和章节后续跑。没有待决定的勘误选项，正式发布仍需单独明确批准。

只读查询本轮一题：

```sh
PYTHONPATH=src .venv/bin/python -m joy_m1 query --dataset candidate --search m1qd-ch03-000020
```
