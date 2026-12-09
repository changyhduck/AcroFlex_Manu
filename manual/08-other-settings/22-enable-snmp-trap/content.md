---
number: "8.22"
title: "啟用SNMP Trap"
status: draft
source: index.md
---

# 8.22. 啟用SNMP Trap

SNMP Trap 由 AcroFlex 在符合事件條件時主動傳送給監控端。可設定多個接收端，並依目標選擇接收的事件等級及協定。監控端定期向 AcroFlex 查詢資料的設定見 [8.21](../21-configure-snmp/content.md)。

## 啟用並核對回報目標

1. 開啟 **其它 → 通知 → SNMP**，向下找到 **SNMP Trap**。在 **SNMP Trap 啟用** 這一列勾選 **啟用**。
2. 核對清單中的回報目標。若尚無目標，按 **新增 Trap**，依 [8.23](../23-add-snmp-trap-target/content.md) 至少填妥一筆後才可確認。可在同一次編輯中完成啟用和新增。
3. 按 **SNMP Trap** 區塊底部的 **確認**。待畫面更新，重新查閱啟用狀態、引擎 ID 與各筆回報目標。
4. 在受控維護時段從監控端檢查符合所選等級的事件，核對來源、事件時間和接收結果。

![SNMP Trap 草稿勾選啟用但尚無目標，確認按鈕停用](assets/screenshots/8.22-01-trap-enable.jpg)

圖 8.22-1　勾選了 **啟用**，但目標列表為空，須先新增一筆有效目標才能按 **確認**。圖中的 **引擎 ID** 為測試環境顯示值。
