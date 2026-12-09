---
number: "5.88"
title: "變更雲桌面光碟機ISO檔"
status: draft
source: index.md
---

# 5.88. 變更雲桌面光碟機ISO檔

## 功能說明

雲桌面的「光碟機」欄位可指定已放入系統的 ISO 映像。範例桌面原值為「無」；目前選單包含 Windows 10 安裝 ISO 與 VirtIO 驅動 ISO。可選清單取決於環境中可用的媒體。

## 操作步驟

1. 確認所需 ISO 已可在系統選單中選取，並核對目標雲桌面與使用者會話；上傳方式見 5.5。
2. 開啟目標桌面的「修改」→「桌面設定」，在「CD ROM / USB / 音效」區展開「光碟機」。
3. 選取正確的 ISO 檔名，核對旁邊的「光碟機匯流排」及其他表單欄位，再按「確認」。
4. 重新開啟表單核對所選媒體；桌面啟動後，在 Guest OS 確認光碟機可讀取預期 ISO。

## 畫面說明

![雲桌面光碟機選單顯示無、Windows ISO 與 VirtIO ISO](assets/screenshots/5.86-03-iso-options-20261202.jpg)

圖 5.88-1　原值為「無」，目前可選 `Win10_22H2_Chinese_Traditional_x64v1.iso` 與 `virtio-win-0.1.285.iso`。

![未送出的雲桌面表單選取 Windows 10 ISO](assets/screenshots/5.86-04-windows-iso-preview-20261202.jpg)

圖 5.88-2　表單暫選 Windows 10 ISO 的畫面；未按「確認」，因此不能據此認定已掛載至桌面。

## 注意事項

選單有 ISO 不等於 Guest OS 已讀取該媒體。安裝或維護作業完成後，可依 5.89 將光碟機改回「無」，並再次核對結果。

## 實測範圍與待確認事項

已核對選單與暫選畫面，後續恢復「無」並取消表單；未提交掛載或測試 Guest OS 讀取。
