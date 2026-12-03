---
number: "5.20"
title: "設定雲主機USB重新導向的虛擬晶片"
status: draft
source: index.md
---

# 5.20. 設定雲主機USB重新導向的虛擬晶片

## 目的與範圍

選擇遠端 USB 重新導向時呈現給 Guest OS 的虛擬 USB 控制器。

## 功能與選項

USB 控制器選項決定 VM 中模擬的 USB 控制器型號。選擇時須核對 Guest OS 驅動、遠端連線軟體及實際裝置；下表整理目前介面程式碼列出的選項與通用檢查方向。

### 控制器選項與作業系統檢查

目前管理介面程式碼列出 USB 3.0、USB 2.0、USB 1.0 三組控制器名稱。下表按控制器家族整理產品選項，並以 QEMU 文件說明通用 USB 裝置行為；它不是 AcroFlex 或 Guest OS 的認證相容矩陣。選用時先核對 Guest OS 是否有相符驅動，再於測試 VM 實際連接所需裝置。

| 介面顯示的選項 | 家族與通用用途 | Guest OS 檢查 |
| --- | --- | --- |
| USB 3.0 (Nec)、USB 3.0 (Qemu) | XHCI 控制器。QEMU 文件說明 XHCI 可連接 USB 1.1、2.0 及 3.0 裝置。 | 先確認 Guest OS 有 XHCI 驅動。QEMU 指出約 2010 年後發行的 OS 通常支援 XHCI，但仍須依實際版本驗證。 |
| USB 2.0 (Piix4_Ehci)、USB 2.0 (EHCI)、USB 2.0 (Ich9_Ehci1) | EHCI 控制器，供 USB 2.0 裝置使用。UHCI／OHCI 可作為 USB 1.1 裝置的伴隨控制器；產品模式 1／2 的實際組合需依表單確認。 | 核對 Guest OS 的 EHCI 驅動；若需 USB 1.1 裝置，確認第二控制器及其驅動也相容。 |
| USB 1.0 (Piix3_Uhci)、USB 1.0 (Piix4_Uhci)、USB 1.0 (Pci_OHCI)、USB 1.0 (Ich9_Uhci1／2／3)、USB 1.0 (Vt82xx_Uhci) | UHCI／OHCI 控制器。QEMU 文件將此家族用於 USB 1.1 裝置；「USB 1.0」是介面顯示名稱。 | 適用於 Guest OS 與周邊都支援該 USB 1.1 控制器的情境；不要把它當成 USB 2.0／3.0 控制器。 |
| 不適用（僅模式 2） | 不配置第二個 USB 控制器。 | 若需要第二控制器，改選與 Guest OS 及周邊相容的型號。 |

參考：[QEMU USB emulation 文件](https://www.qemu.org/docs/master/system/devices/usb.html)（查閱日期：2026-11-30）。

## 前置檢查

- 記錄原始 USB 模式並確認有替代登入方式，避免 USB 控制器改變影響維運裝置。

## 操作步驟

1. 先確認 Guest OS 版本、用戶端連線方式及需重新導向的裝置。
2. 在「修改」→「桌面設定」查看「USB 模式 1」及「USB 模式 2」欄位，展開清單並記錄目前部署提供的控制器名稱；模式 2 可選「不適用」。
3. 依產品支援矩陣選擇控制器；若不確定，先在測試 VM 驗證驅動及裝置相容性。
4. 提交後重新連線，在 Guest OS 檢查裝置辨識與穩定性。

## 預期結果與驗證

- 摘要顯示預期 USB 模式；重新導向裝置於 Guest OS 正常辨識。

## 注意事項

- Windows10 範例表單顯示 USB 模式 1 為 USB 3.0 (Nec)，模式 2 為「不適用」。本次已展開兩個下拉選單確認表列名稱；各型號是否適用於目標 Guest OS 仍須測試。
- QEMU 文件只說明上游控制器的通用行為，不保證 AcroFlex 每個版本都提供表列選項，也不代表任一 Guest OS 已通過相容性測試。

## 畫面說明

![USB 模式 1 與 USB 模式 2 欄位](../03-cloud-host-summary/assets/screenshots/5.3-03-desktop-settings-media-security.jpg)

圖 5.20-1　USB 控制器設定欄位。範例顯示 USB 3.0 (Nec) 及不適用；不是所有 OS 的通用建議。

![USB 模式 1 展開顯示所有控制器選項](assets/screenshots/5.20-02-usb-mode1-options-20261201.jpg)

圖 5.20-2　USB 模式 1 的完整下拉清單，含 USB 3.0、2.0 與 1.0 控制器；只展開選單，未提交。

![USB 模式 2 展開顯示不適用與所有控制器選項](assets/screenshots/5.20-03-usb-mode2-options-20261201.jpg)

圖 5.20-3　USB 模式 2 比模式 1 多「不適用」選項；未選取其他控制器或進行裝置測試。

## 實測範圍與待確認事項

已在目前登入介面展開兩個選單，確認表列控制器及模式 2 的「不適用」；未提交其他型號或以不同控制器測試 Guest OS。QEMU 文件僅提供家族行為參考，作業系統相容性仍待驗證。
