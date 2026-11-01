# 數學王統計三章工程獨立復核

日期：2026-11-01。復核者：`mk_discrete` 子代理；工程實作者：主執行代理。本報告只評估工程變更，不構成題目內容復核、候選批准或正式發布批准。

結論：未發現本次變更引入的阻斷問題。可以繼續原有候選準備及獨立內容復核流程。

## 範圍與固定版本

- `src/joy_m1/core.py` SHA-256：`f5ed4a86c5a3f7d883a1bebfa5414f9e1633626ad0a1386fd0966f663fa5458b`
- `tests/test_mathking_statistics.py` SHA-256：`6c650f53588cc33b5ea840f2d91f5d642c442fbda59d022c66079c3ae5aca95d`
- 檢視上述核心檔案的 Git 差異、新測試完整內容，以及既有驗證、候選接收、路徑邊界和正式發布核准流程。未修改實作或測試。

## 已核對事項

1. `SOURCE_SETS` 恰好新增數學王三組來源配對；每組問題與來源答案角色仍由既有 `FILE_ROLES` 規則指定，邏輯來源為 `m1mk`，未合併 Quick Drill 身份。
2. 例題白名單僅新增三個精確的「來源配對、章序」組合。例題仍要求 `worked_example` scope、`m1mk-ex` 身份、完整例題頁範圍，以及答案來自同一問題 PDF；課後練習仍要求配對的來源答案 PDF。
3. 原有 M1 根目錄、符號連結和硬連結拒絕、subject 固定 M1、來源 SHA、課程 taxonomy、題號連續性和獨立 reviewer 檢查未被放寬。沒有新增外部 M2 路徑、遠端來源或正式庫回退。
4. 候選 scope 仍要求 `release_authorized` 為 false；`accept` 不寫正式版本。`promote` 仍進入原有獨立發布模組，精確提案 SHA 與使用者確認檢查未變更。新測試在獨立合成測試 store 內驗證候選變動不改正式查詢結果。
5. 新測試覆蓋三章的例題與課後練習，共六種來源/類型組合；檢查跨章答案污染、例題頁範圍缺失、冪等接收、備份恢復，以及正式查詢保持不變。

## 獨立執行驗證

執行：

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:tests .venv/bin/python -m unittest discover -s tests -v
```

結果：39 tests，1.413 秒，全部通過。測試 fixtures 使用本專案 `data/test-runs` 內的 TemporaryDirectory；測試發布與恢復只作用於合成 store，沒有對實際正式庫執行發布。

此結果不驗證真實教材的題數、轉錄、數學正確性或來源映像綁定；這些仍須由獨立內容復核另行確認。若上述兩檔 SHA 改變，本報告不自動覆蓋新版本。
