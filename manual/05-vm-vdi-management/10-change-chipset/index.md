---
number: "5.10"
title: "變更雲主機晶片組"
status: outline
---

# 5.10. 變更雲主機晶片組

## 本節目的

整理「變更雲主機晶片組」的用途、操作前檢查及完成後驗證方式。

## 讀者

AcroFlex 管理員與負責虛擬機器、桌面或基礎架構維運的人員。

## 內容綱要

- 專案管理介面程式碼列出 Q35、i440；選項會連動 BIOS／Secure Boot，Legacy 亦會將 GPU 數量設為 0。
- 程式碼中 Q35 固定為 UEFI；i440 可選 UEFI 或 Legacy。Legacy 會啟用虛擬 GPU 欄位，提交前需檢查整份表單。
- 規劃稿依 OS 新舊提供晶片組建議，但實際相容性應依 Guest OS 的安裝模式與產品版本確認。

## 操作流程

1. 在「修改」→「桌面設定」記錄目前晶片組、BIOS、安全開機與 GPU 數量。
2. 依 Guest OS 的開機模式及核准設計選擇 Q35 或 i440，不要只按 OS 新舊判定。
3. 核對 BIOS、Secure Boot 及 GPU 數量是否因晶片組連動而改變；確認符合目標設計後再提交。
4. 回摘要核對設定，並在維護時段驗證 Guest OS 開機與必要裝置。

## 圖片規劃

- 修改表單顯示 Q35、UEFI 與停用的「傳統」選項；未切換或提交。（../03-cloud-host-summary/assets/screenshots/5.3-03-desktop-settings-media-security.jpg）

## 注意事項與限制

專案程式碼顯示切換晶片組／BIOS 可能連動清除 Secure Boot 或 GPU 數量；實際目標產品版本仍待確認。提交前比較整份表單，並核對 Guest OS 的開機需求。

本節操作入口及送出後結果須在測試環境實際走完並核對後，才可標記為定稿。
