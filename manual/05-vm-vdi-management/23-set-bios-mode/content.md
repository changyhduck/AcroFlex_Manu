---
number: "5.23"
title: "設定雲主機BIOS類型"
status: draft
source: index.md
---

# 5.23. 設定雲主機BIOS類型

## 目的與範圍

配置雲主機開機韌體模式，並確認晶片組與 Guest OS 開機格式相容。

## 功能與選項

此欄位可配置 Legacy 或 UEFI 開機模式，並在適用的晶片組與韌體設定下使用 Secure Boot。變更已安裝 OS 的開機模式可能使系統無法啟動，應先核對目前安裝方式與回復方案。

### BIOS 選項與晶片組

目前登入介面的暫選狀態與本專案管理介面程式碼顯示下列連動。請先確認目標 Guest OS 的安裝模式；表單反應不代表已驗證送出後的開機結果。

| 表單狀態 | 晶片組與控制項 | 送出前核對 |
| --- | --- | --- |
| Q35 + UEFI | Q35 會固定 UEFI、停用 Legacy；Secure Boot 可切換。 | 作業系統以 UEFI 安裝，Secure Boot 狀態符合需求。 |
| i440 + UEFI | UEFI 可用，Secure Boot 控制項停用。 | 作業系統支援 UEFI；接受無法啟用 Secure Boot。 |
| i440 + Legacy | Legacy 可用，Secure Boot 關閉；程式碼將 GPU 數量設為 0，並啟用「虛擬 GPU」。 | 作業系統以 Legacy 安裝；確認 GPU passthrough 與顯示路徑變更可接受。 |

## 前置檢查

- 變更前記錄 BIOS 與開機磁碟分割格式；安排測試或維護時段，避免韌體變更後無法開機。

## 操作步驟

1. 先確認 VM 晶片組、作業系統安裝方式與目前 BIOS 類型。
2. 在「修改」→「桌面設定」查看 BIOS 選項；Q35 只允許 UEFI，i440 才可選 UEFI 或「傳統」(Legacy)。
3. 若使用 i440 + UEFI，確認「安全」(Secure Boot) 核取方塊是否停用；目前程式碼不允許在 i440 啟用此項。若切至 Legacy，檢查 GPU 數量與「啟用虛擬 GPU」是否改變。
4. 確認 Guest OS 的分割與開機方式、GPU 及顯示需求都相符後，再檢查整份修改表單並依核准流程提交。
5. 回摘要確認 BIOS 欄位，於維護時段啟動 Guest OS，並驗證裝置與顯示路徑。

## 預期結果與驗證

- 摘要呈現預期 BIOS 模式，Guest OS 可由原開機磁碟啟動。

## 注意事項

- 目前登入介面中，Q35 固定 UEFI 並停用「傳統」；暫選 i440 後可選 UEFI 或「傳統」，但「安全」核取方塊停用。切到「傳統」後 GPU 數量固定為 0，且「啟用虛擬 GPU」已勾選。這是未送出表單的行為，仍須以實際產品版本和 Guest OS 驗證。
- 韌體模式必須符合 Guest OS 的安裝格式；變更前確認現有開機模式、GPU 需求及回復方式。

## 畫面說明

![BIOS 類型選項與安全開機核取方塊](../03-cloud-host-summary/assets/screenshots/5.3-03-desktop-settings-media-security.jpg)

圖 5.23-1　BIOS 欄位顯示 UEFI 已選取、「安全」未勾選及「傳統」停用；畫面範例使用 Q35。此圖說明當時的設定狀態，不代表安全開機已啟用。

![暫選 i440 與傳統模式後的 BIOS 和 GPU 欄位](../10-change-chipset/assets/screenshots/5.10-03-i440-legacy-20261201.jpg)

圖 5.23-2　暫選 i440／傳統後，「安全」停用、GPU 數量固定為 0；表單已取消，未切換 VM 的韌體。

## 實測範圍與待確認事項

已在未送出的表單暫選 i440／傳統，觀察 UEFI、Legacy、Secure 及 GPU 欄位連動後取消；摘要仍顯示原本的 Q35／UEFI。未提交或啟動 VM 驗證。
