---
number: "5.27"
title: "設定雲主機GPU數量"
status: outline
---

# 5.27. 設定雲主機GPU數量

## 本節目的

整理「設定雲主機GPU數量」的用途、操作前檢查及完成後驗證方式。

## 讀者

AcroFlex 管理員與負責虛擬機器、桌面或基礎架構維運的人員。

## 內容綱要

- 設定從AcroFlex超融合主機passthrough到該雲主機的GPU卡數量
- 0則是不passthrough任何GPU卡到該雲主機
- 若設定超過1，但是AcroFlex超融合主機沒有足夠的GPU卡，則該雲主機無法開機

## 操作流程

1. 確認目標 VM、預定執行主機及可用 GPU 資源。
2. 在「修改」→「桌面設定」設定「GPU 數量」；設為 0 表示不配置 GPU 直通。
3. 確認 GPU 裝置數量及相依執行主機後按「確認」。
4. 回摘要核對 GPU 數量，啟動 VM 並在 Guest OS 確認驅動及 GPU 裝置。

## 圖片規劃

- GPU 數量欄範例值為 0，表示未配置 GPU 直通；本次未改數量。（../03-cloud-host-summary/assets/screenshots/5.3-03-desktop-settings-media-security.jpg）

## 注意事項與限制

GPU 直通會占用實體卡；設定值不得超過目標 AcroCube 可用裝置。

本節操作入口及送出後結果須在測試環境實際走完並核對後，才可標記為定稿。
