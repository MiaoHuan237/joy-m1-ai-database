# 564題發布獨立預檢（2026-11-02）

提案 SHA256：`1767b920cf717389faad4014ab92943dbcc90e3e9f59925fb8369888749feb48`。

獨立執行 release.validate_contents 通過。現有393題記錄、provenance、source_parts全部保持原樣；新增恰為2012–2014各Q1–Q13、2015–2025各Q1–Q12，合計171題，總計564題、1581個小問標籤。

61個候選包逐一重新執行 _validate；batch/scope/review雜湊和不同轉錄者/復核者身份綁定通過。56份來源、819張凍結資產雜湊通過；2個補充表格引用的同份PP SHA、實際PDF頁碼及圖片SHA通過。

既有web_export會轉換全provenance圖片引用；補充表格可移植且保留來源綁定。獨立核對預覽821個文件雜湊、819張圖像、393 formal / 171 candidate、預設formal、無原PDF及本機絕對路徑。保留130處歷史相對staging路徑審計元資料；這些輔助檔案不隨web快照上傳，其路徑不是可用資源連結。必要圖像均使用assets路徑。發布後仍須重新匯出並驗證564 formal。

在記憶體直接呼叫正式發布使用的 release.validate：缺批准、一般發布請求、舊393提案SHA均被 Missing exact release confirmation 拒絕。測試不建立批准檔，不呼叫promotion，發布目錄所有檔案前後SHA相同。

目前唯一發布阻礙：尚未取得上述精確提案SHA的使用者確認。未發布、未推送GitHub。本次是發布完整性及既有獨立復核綁定檢查，不冒稱重新逐題完成564題數學詳解復核。PP/MS來源答案摘錄不是Joy完整獨立詳解。

機器證據位於 data/staging/release-564-20261102/independent-review.json。
