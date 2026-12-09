---
name: acroflex-manual-word
description: 將 AcroFlex 使用手冊網站的指定章節或全冊輸出成可編輯 Word 文件，沿用手冊封面、章節階層、可更新目錄、分節頁碼、表格與清晰圖片。適用於 Word 試排及修稿後重新輸出。
---

# AcroFlex 使用手冊 Word

- 以最新根目錄網站的章節資料與實際正文為準，依使用者要求選擇主章範圍。納入 `renderContent()` 內的供電規劃及 RAID 欄位表等正文補充。依目前網頁的章節清單排除已隱藏的小節與編輯佔位文字。
- 依核可封面及手冊 PDF 版面規格輸出 A4 直式。封面使用最新標誌版。目錄頁的頁首左側為「AcroFlex 使用手冊」，右側為「目錄」，頁尾置中顯示「瑞紅科技股份有限公司」。封面與目錄均不計入正文頁碼。
- 正文以 Word 分節區分各主章。頁首左側顯示手冊名稱，右側顯示當前主章。頁尾頁碼置中，公司名稱靠右。第一個正文頁從 1 開始，後續各章接續編號。
- 使用 Word 原生標題、表格、目錄欄位與頁碼欄位。根據原始 HTML 保留步驟、注意事項、圖說及參考連結。嵌入原始位圖，等比例排版並讓圖說跟隨圖片。向量素材需轉換時以印刷解析度呈現。

## 產生與驗證

從專案根目錄執行 `scripts/make_manual.py`。使用 Codex 工作區提供的 Python 和 Node.js，並將 Node.js 執行檔路徑傳給 `--node`。例如 `python .agents/skills/acroflex-manual-word/scripts/make_manual.py --chapters 1-2 --node <Node執行檔> --out output/word/AcroFlex_第1-2章.docx`。使用 `--chapters all` 輸出全冊。

Windows 已安裝 Word 時，可用 `scripts/update_word_toc.ps1 -Document <DOCX路徑> -ReviewPdf <查核PDF路徑>` 更新原生目錄、重新分頁並儲存。檢查目錄頁碼與跳轉、各分節頁首及頁尾、圖說換頁和圖片尺寸。修改正文後在 Word 更新整份目錄。將驗證圖及 PDF 留作查核用途，交付 DOCX。
