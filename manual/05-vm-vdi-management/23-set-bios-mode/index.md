---
number: "5.23"
title: "設定雲主機BIOS類型"
status: outline
---

# 5.23. 設定雲主機BIOS類型

## 本節目的

整理「設定雲主機BIOS類型」的用途、操作前檢查及完成後驗證方式。

## 讀者

AcroFlex 管理員與負責虛擬機器、桌面或基礎架構維運的人員。

## 內容綱要

- 可以設定Legacy, UEFI, UEFI+Security Boot種狀態，不過也要配合晶片組

## 操作流程

1. 先確認 VM 晶片組、作業系統安裝方式與目前 BIOS 類型。
2. 在「修改」→「桌面設定」選擇 UEFI 或傳統模式；如使用 UEFI，依需求設定「安全」核取方塊。
3. 核對目前晶片組是否允許該選項，再按「確認」。
4. 回摘要確認 BIOS 欄位，啟動 Guest OS 並確認能正常開機。

## 圖片規劃

- BIOS 欄位顯示 UEFI 開機、「安全」及停用的「傳統」選項；這是本次 Q35 VM 範例。（../03-cloud-host-summary/assets/screenshots/5.3-03-desktop-settings-media-security.jpg）

## 注意事項與限制

Q35 會固定使用 UEFI 並停用 Legacy；i440 可用 UEFI／Legacy，但停用 Secure；Legacy 會清除 GPU 數量並啟用虛擬 GPU（管理介面程式碼規則）。變更前核對 Guest OS 開機格式與 GPU 需求，且以實際產品版本再確認。

本節操作入口及送出後結果須在測試環境實際走完並核對後，才可標記為定稿。
