---
number: "5.10"
title: "變更雲主機晶片組"
status: draft
source: index.md
---

# 5.10. 變更雲主機晶片組

## 目的與範圍

變更雲主機虛擬晶片組前，先核對 Guest OS 的開機方式、BIOS 與安全開機設定。這些選項彼此連動，可能改變既有 VM 的開機相容性。

## 功能與選項

目前登入的管理介面提供 `Q35` 與 `i440`。規劃稿建議新 OS 評估 Q35、舊 OS 評估 i440；實際選擇仍應依 Guest OS 安裝模式、驅動與目標版本核對。於未送出的修改表單切換 i440 並選「傳統」後，畫面顯示「安全」停用、GPU 數量固定為 0，且「啟用虛擬 GPU」已勾選；這只驗證表單連動，沒有驗證儲存或開機結果。

### 晶片組與韌體選項的連動

| 晶片組／模式 | 目前專案介面程式碼中的行為 | 變更前應檢查 |
| --- | --- | --- |
| Q35 | 表單會將 BIOS 設為 UEFI，並停用 Legacy；Secure Boot 可在 UEFI 下切換。 | Guest OS 是否以 UEFI 安裝；Secure Boot 狀態是否符合設計。 |
| i440 + UEFI | 可使用 UEFI；Secure Boot 控制項停用。 | Guest OS 的 UEFI 開機及安全需求。 |
| i440 + Legacy | 可使用 Legacy；Secure Boot 關閉。程式碼會將 GPU 數量設為 0，並啟用「虛擬 GPU」。 | Guest OS 是否以 Legacy 安裝；實體 GPU passthrough 與虛擬 GPU 需求。 |

此表以目前登入介面的暫選狀態和專案程式碼為依據，並非各版本或 Guest OS 的相容性保證。

## 前置檢查

- 確認目標 VM、Guest OS 開機模式、目前晶片組與 BIOS 值；若使用 GPU passthrough，記錄目前 GPU 數量。
- 完成備份與維護安排，確認變更前可回復設定；盤點 Guest OS 是否依賴目前虛擬硬體。

## 操作步驟

1. 開啟目標 VM 的「修改」→「桌面設定」，記錄目前晶片組、BIOS、安全開機及 GPU 數量。
2. 依 Guest OS 的安裝方式與核准設計，在「晶片組」欄選擇 Q35 或 i440。不要只按 OS 新舊選擇；先確認其韌體與虛擬硬體需求。
3. 檢查 BIOS 選項的變化：目前表單中 Q35 固定 UEFI，i440 可選 UEFI 或「傳統」，其「安全」欄停用；選「傳統」後 GPU 數量固定為 0。核對這些值符合目標 VM 的設計。
4. 在提交前檢查整份修改表單及任何連動欄位；若 BIOS、Secure Boot 或 GPU 值改變超出預期，先取消並確認原因。
5. 依核准程序提交，回摘要核對設定；在維護時段啟動 VM，確認 Guest OS、開機磁碟及必要裝置正常。

## 預期結果與驗證

- 摘要顯示預期晶片組與韌體狀態；Guest OS 可啟動，必要裝置及 GPU 配置符合設計。本節尚未執行此項端到端驗證。

## 注意事項

- 專案程式碼顯示：Q35 會正規化為 UEFI；i440 可使用 UEFI 或 Legacy，但會關閉 Secure Boot；Legacy 模式會將 GPU 數量設為 0，並啟用「虛擬 GPU」。切換前後都要比較整份表單，避免不預期的 GPU 或韌體變更。
- 截圖記錄目前登入介面的暫選狀態；Guest OS 相容性和送出結果尚未確認。

## 畫面說明

![桌面設定表單中的晶片組與BIOS欄位](../03-cloud-host-summary/assets/screenshots/5.3-03-desktop-settings-media-security.jpg)

圖 5.10-1　桌面設定中選取 Q35，BIOS 顯示 UEFI；「安全」未勾選，「傳統」選項停用。GPU 數量目前為 0，且「啟用虛擬 GPU」已勾選。本圖只呈現當時表單值，沒有變更或提交。

![晶片組下拉選單顯示 Q35 與 i440](assets/screenshots/5.10-02-chipset-options-20261201.jpg)

圖 5.10-2　目前登入介面的晶片組選單提供 Q35 與 i440；畫面僅展開選單，未送出。

![暫選 i440 與傳統開機後的相關欄位](assets/screenshots/5.10-03-i440-legacy-20261201.jpg)

圖 5.10-3　暫選 i440 與「傳統」後，「安全」與 GPU 數量欄停用，GPU 顯示 0，虛擬 GPU 已勾選。此表單已取消，未更改 VM。

## 實測範圍與待確認事項

已在未送出的表單展開晶片組選單，並暫選 i440／傳統檢查連動；隨後取消，摘要仍顯示 Q35、UEFI 與 GPU 0。未提交設定或在 Guest OS 驗證開機及 GPU 行為。
