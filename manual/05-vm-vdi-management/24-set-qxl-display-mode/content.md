---
number: "5.24"
title: "設定雲主機QXL虛擬顯示卡的顯示模式"
status: draft
source: index.md
---

# 5.24. 設定雲主機QXL虛擬顯示卡的顯示模式

## 目的與範圍

設定 QXL 虛擬顯示裝置呈現圖形或文字模式，以符合遠端主控台的使用情境。

## 功能說明

QXL 顯示模式可依工作負載選擇文字或圖形用途。規劃稿以 Linux Console、DOS 為文字模式範例，以 Windows、X Window 為圖形模式範例；實際清晰度與顯示效果須由目標 Guest OS 驗證。

## 前置檢查

- 記錄現有顯示設定；如停用虛擬顯示卡，另依 5.26 確認 RDP 連線可用。

## 操作步驟

1. 確認 VM 使用 QXL 虛擬顯示且 Guest OS 與遠端連線方式支援該模式。
2. 在「修改」→「桌面設定」找到「QXL 模式」，選圖形或文字。
3. 檢查虛擬 GPU 狀態及連線模式後按「確認」。
4. 重新連線測試畫面解析度、字體可讀性及圖形顯示。

## 預期結果與驗證

- 摘要／表單顯示選定 QXL 模式，遠端畫面符合預期。

## 注意事項

- 文字模式可用於 Linux Console 或 DOS；圖形模式可用於 Windows 或 X Window。在未送出的表單將 GPU 數量暫選為 1 並取消勾選「啟用虛擬 GPU」後，QXL 模式欄位停用。實際畫面品質仍須依 Guest OS 與用戶端驗證。

## 畫面說明

![QXL 模式的圖形與文字選項](../03-cloud-host-summary/assets/screenshots/5.3-03-desktop-settings-media-security.jpg)

圖 5.24-1　QXL 模式包含圖形與文字選項；畫面目前選取圖形模式。

![停用虛擬 GPU 後 QXL 模式不可編輯](../26-enable-virtual-display/assets/screenshots/5.26-02-gpu-rdp-linkage-20261201.jpg)

圖 5.24-2　暫選 GPU 1 並取消虛擬 GPU 後，QXL 模式停用；同時連線模式固定為 AcroRDP。這些暫選值未送出。

## 實測範圍與待確認事項

已觀察圖形／文字選項，並在未送出的表單確認停用虛擬 GPU 時 QXL 模式不可編輯；隨後取消。未提交或連線測試顯示效果。
