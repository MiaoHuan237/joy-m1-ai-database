# 564題正式發布驗證（2026-11-02）

用戶實際回覆提案SHA `1767b920cf717389faad4014ab92943dbcc90e3e9f59925fb8369888749feb48` 後，沿既有不可變promotion流程發布。正式564完整題、1581小問標籤；新增2012–2025 M1 PP/MS 171題，舊393題及其provenance逐字段不變，舊正式版本保留。

真實release digest：`c0536e46aee818a5da8c71157304bd640415d08670d9a2a735f4c03819434825`。

51項測試通過。全量正式記錄、來源分卷與候選凍結快照一致；61包、56原PDF、819圖片SHA再次驗證。40次逐來源/勘誤正式單題查詢通過，116條Joy勘誤回讀通過。額外回查m1pp-ch2025-000012正式題干與來源答案通過。MS摘錄維持來源部分解答身份，不冒稱獨立詳解。

完整題待審0、未發布0；歷史數學王估計課後Q4仍缺題干，未推斷入庫。舊分類警告1項保留。

發布後備份 `backups/m1-formal-564-20261102` 恢復至 `backups/restored/m1-formal-564-verify-20261102`；3836文件SHA一致，恢復後正式/候選查詢等值。此為同盤本地備份。

web-data為564 formal / 0 candidate，821載荷文件（含819圖）逐SHA驗證。只同步已授權的工程、文檔、題文/答案/Joy解析及圖片快照；原PDF、運行包、批准鏈、releases、備份與憑證不提交。不修改M2。

Git HTTPS連線失敗，改用已認證GitHub API傳送完全相同的Git blob/tree/commit物件；逐SHA核對，僅以非force方式快進既有私有倉庫main。最終遠端回讀證據保存在本地 `data/staging/release-564-20261102/github-sync-verification.json`。
