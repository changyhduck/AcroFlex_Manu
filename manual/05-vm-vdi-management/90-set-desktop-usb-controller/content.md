---
number: "5.90"
title: "設定雲桌面USB重新導向的虛擬晶片"
status: draft
source: index.md
---

# 5.90. 設定雲桌面USB重新導向的虛擬晶片

## 功能與選項

「USB 模式 1」與「USB 模式 2」指定提供給雲桌面 Guest OS 的虛擬 USB 控制器。模式 1 必須選擇一種型號；模式 2 另有「不適用」，可不配置第二個控制器。兩個欄位與「USB 重新導向數量」分開設定，數量操作見 5.89。

目前雲桌面表單列出以下控制器。介面以「USB 1.0」標示部分 UHCI／OHCI 控制器；選用時應依 Guest OS 驅動、遠端用戶端與實際裝置確認相容性。

| 介面顯示的類別 | 模式 1 與模式 2 可選型號 | 控制器家族 |
| --- | --- | --- |
| USB 3.0 | `USB 3.0 (Nec)`、`USB 3.0 (Qemu)` | XHCI；確認 Guest OS 有相應驅動。 |
| USB 2.0 | `USB 2.0 (Piix4_Ehci)`、`USB 2.0 (EHCI)`、`USB 2.0 (Ich9_Ehci1)` | EHCI；確認 Guest OS 有相應驅動。 |
| USB 1.0 | `USB 1.0 (Piix3_Uhci)`、`USB 1.0 (Piix4_Uhci)`、`USB 1.0 (Pci_OHCI)`、`USB 1.0 (Ich9_Uhci1)`、`USB 1.0 (Ich9_Uhci2)`、`USB 1.0 (Ich9_Uhci3)`、`USB 1.0 (Vt82xx_Uhci)` | UHCI／OHCI；介面以「USB 1.0」標示此組型號。 |
| 不適用 | 僅「USB 模式 2」提供。 | 不配置第二個控制器。 |

## 操作步驟

1. 在「雲桌面操作」開啟目標桌面摘要，核對名稱、擁有者、來源種子及目前的 USB 模式，再按「修改」。
2. 在「桌面設定」頁籤的「CD ROM / USB / 音效」區，展開「USB 模式 1」並選擇 Guest OS 可使用的控制器。
3. 若需要第二個控制器，在「USB 模式 2」選擇型號；否則保留「不適用」。一併核對「USB 重新導向數量」。
4. 按「確認」儲存，返回摘要查看「USB 模式 1／2」欄位；不變更時按「取消」。

## 畫面說明

![雲桌面修改表單中的 USB 模式 1 與模式 2 欄位](assets/screenshots/5.90-01-usb-mode-fields-20261202.jpg)

圖 5.90-1　範例雲桌面的「USB 模式 1」為 `USB 3.0 (Nec)`，「USB 模式 2」為「不適用」；左側另有重新導向數量欄位。

![雲桌面 USB 模式 1 的完整控制器選單](assets/screenshots/5.90-02-usb-mode1-options-20261202.jpg)

圖 5.90-2　「USB 模式 1」展開後，完整列出 USB 3.0、USB 2.0 與 USB 1.0 控制器；目前選取 `USB 3.0 (Nec)`。

![雲桌面 USB 模式 2 的完整控制器選單](assets/screenshots/5.90-03-usb-mode2-options-20261202.jpg)

圖 5.90-3　「USB 模式 2」在相同控制器選項之外，多了「不適用」；本例維持「不適用」。兩張選單圖均未送出設定變更。

控制器型號須與 Guest OS 驅動及要使用的裝置相容。雲主機的對應控制器說明見 5.20；本節的截圖與選項來自雲桌面修改表單。
