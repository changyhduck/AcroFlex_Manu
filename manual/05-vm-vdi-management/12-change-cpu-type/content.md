---
number: "5.12"
title: "變更雲主機CPU類型"
status: draft
source: index.md
---

# 5.12. 變更雲主機CPU類型

## 目的與範圍

選擇虛擬或實體 CPU 呈現方式，兼顧 Guest OS 相容性、效能需求及主機移轉條件。

## CPU 類型與相容性

本專案後端程式碼將「虛擬」CPU (`fv`) 對應至 libvirt `host-model`，將「實體」CPU (`hv`) 對應至 `host-passthrough`。兩者的差別是提供給 Guest OS 的 CPU 特徵模型，不應直接解讀成已量測的效能差距。

QEMU 文件指出，host-passthrough 會盡可能把來源主機 CPU 特徵直接呈現給 Guest OS；若目標主機在硬體、QEMU、微碼或設定上不同，動態移轉可能不安全。`host-model` 會使用 hypervisor 選出的主機 CPU 模型，也不能取代對目的主機相容性的檢查。參考：[QEMU CPU model configuration](https://www.qemu.org/docs/master/system/qemu-cpu-models.html)（查閱日期：2026-12-01）及 [libvirt domain XML format](https://www.libvirt.org/formatdomain.html)（查閱日期：2026-12-01）。

## 前置檢查

- 評估 VM 是否需要跨主機移轉，並確認各節點 CPU 世代與相容性。

## 操作步驟

1. 在「修改」→「桌面設定」記錄目前 CPU 類型、VM 執行位置及預定移轉目標。
2. 依工作負載及管理政策選擇「虛擬」或「實體」。目前專案後端分別對應 `host-model` 與 `host-passthrough`；產品版本須再核對。
3. 若選「實體」，先確認每個可能執行該 VM 的主機 CPU、QEMU、微碼與相關設定是否相容；若跨代主機或異質節點未經驗證，不要假設動態移轉可用。
4. 檢查整份修改表單後提交，回摘要核對 CPU 類型；再於維護時段驗證 Guest OS 與應用程式。
5. 若此 VM 需要動態移轉，應在核准的測試 VM 上驗證預定的來源／目的主機組合及回復流程。

## 預期結果與驗證

- 摘要顯示目標 CPU 類型；Guest OS 開機及應用程式測試成功。

## 注意事項

- 「虛擬」／`host-model` 不保證任意異質主機間可移轉；「實體」／`host-passthrough` 對主機 CPU 與軟體環境更敏感。先比對目標節點，並以測試結果確認移轉相容性。
- 規劃稿所述的效能差異未由本節截圖、程式碼或基準測試量化；不要以 CPU 類型名稱推定特定效能提升。

## 畫面說明

![桌面設定表單的 CPU 類型與 CPU 優先順序欄位](../03-cloud-host-summary/assets/screenshots/5.3-02-cloud-host-edit-form-desktop.jpg)

圖 5.12-1　CPU 類型欄在桌面設定的 CPU／記憶體區；畫面範例選擇虛擬 CPU，未切換。

![CPU 類型選單顯示虛擬與實體](assets/screenshots/5.12-02-cpu-type-options-20261201.jpg)

圖 5.12-2　目前登入介面的 CPU 類型選單提供「虛擬」與「實體」；只展開選單，未送出。

## 實測範圍與待確認事項

已展開 CPU 類型選單並確認兩個可選值；專案後端程式碼顯示 `fv` 對應 `host-model`、`hv` 對應 `host-passthrough`。未送出 CPU 類型變更、執行效能基準測試或做跨主機移轉。
