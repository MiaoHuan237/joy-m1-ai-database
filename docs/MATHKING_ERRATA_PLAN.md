# 数学王待审题勘误接入计划

用户授权对刚报告的数学王14待审题勘误后入库。本轮仍只进入候选，不发布、不改M2。Native/Inline连续执行。使用writing-plans与TDD：先锁定合同，再合成测试红绿、内容独立复核、真实回读及恢复。

设计：保留原ID、question_text_raw、来源答案、原图片和原待审记录。question_text_normalized保存明确标注的Joy勘误题文，provenance.independent_solution保存新的完整勘误解答；provenance.erratum记录问题、依据及原record/provenance SHA。不是出版社或HKEAA勘误；不把新解答冒充原答案。原题无需改动者也提供完整可用题文。旧103候选和正式46保持字节/查询不变。

最小工程：src/joy_m1/core.py允许明确supplement_of范围将“本批候选、原包已接收、仍待审”三组穷尽原全章ID。补充包绑定原候选包及all-records路径/SHA，原包必须非补充且真实验证通过；原已接收组必须与原包记录完全一致，新记录只能取原待审。新记录只可变status/tags/normalized；原provenance仅新增erratum及替换independent_solution。全部修订需新review精确绑定。旧scope/schema/release不改。

测试tests/test_errata.py：合成完整两题一候选一待审；补充接收后两题且幂等，源题答案保留；拒绝漏原包/原记录、SHA改变、重复已接受ID、伪造既有分区、缺勘误/解答、原题答案篡改；恢复等值。运行全套回归。

内容：数学王ch05例4/7/8/9/13/14、ch04例10/12/15/19/22、ch04课后9/10/17。对可直接推导者完整重写Joy解答。条件歧义Q9及例14已发具体选择问题，依赖其回复部分不先入库；独立复核者核对原来源及新数学推导。新scope/批次/勘误清单保存在data/staging/mathking-errata-20261101，原材料不可变。

交付：新候选、剩余待审、完整读回抽检、旧103/正式46等值、本地恢复SHA一致；更新状态/规则文档并显式本地commit及code bundle。待审历史记录保留，通过新scope明确resolved，不抹除历史。
