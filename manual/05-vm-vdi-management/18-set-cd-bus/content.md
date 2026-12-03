---
number: "5.18"
title: "設定雲主機光碟機匯流排"
status: draft
source: index.md
---

# 5.18. 設定雲主機光碟機匯流排

## 目的與範圍

設定虛擬光碟機使用的匯流排，確保安裝媒體能被 Guest OS 辨識。

## 功能說明

光碟機資料匯流排可依表單選項設定為 IDE 或 SATA。變更前確認 Guest OS 的驅動與開機順序，尤其是以光碟機進行安裝或救援時。

## 前置檢查

- 記錄目前匯流排；若從安裝媒體啟動，先確認韌體及 Guest OS 支援新控制器。

## 操作步驟

1. 確認目標 VM 和目前光碟機媒體。
2. 在「修改」→「桌面設定」找到「光碟機匯流排」，依版本選擇 IDE 或 SATA。
3. 確認 Guest OS 的驅動與開機需求相容，再按「確認」。
4. 回摘要核對欄位，並在 Guest OS 測試光碟機讀取。

## 預期結果與驗證

- 摘要顯示選定匯流排，Guest OS 可讀取掛載的 ISO。

## 注意事項

- 目前登入介面的選單提供 SATA 與 IDE；切換後是否影響 Guest OS 的光碟辨識與開機仍須實測。

## 畫面說明

![光碟機匯流排欄顯示 SATA](../03-cloud-host-summary/assets/screenshots/5.3-03-desktop-settings-media-security.jpg)

圖 5.18-1　光碟機匯流排欄範例顯示 SATA；沒有切換匯流排。

![光碟機匯流排選單顯示 SATA 與 IDE](assets/screenshots/5.18-02-bus-options-20261201.jpg)

圖 5.18-2　目前登入介面的匯流排選單提供 SATA 與 IDE；此圖僅展開選單，未提交變更。

## 實測範圍與待確認事項

已展開選單並確認 SATA／IDE 兩個值，未提交或在 Guest OS 測試光碟機。
