---
number: "8.13"
title: "停用電子郵件通知"
status: draft
source: index.md
---

# 8.13. 停用電子郵件通知

維護期間如需暫停 AcroFlex 自動寄送的告警通知，可停用電子郵件通知。SMTP、寄件者及收件者設定會保留，供維護結束後重新啟用。

## 停用並核對設定

1. 在 **其它 → 通知 → 以電子郵件** 確認「目前狀態」為「啟用」。如果仍需接收告警，先確認維護期間的替代通知方式。
2. 選 **動作 → 停用**。當功能為啟用時，這個動作會直接送出狀態變更。
3. 回摘要確認「目前狀態」為「停用」，並對照「SMTP 伺服器／連接埠」、「寄件者帳號 / 名稱」、「收件者」及安全設定是否仍為原值。

![電子郵件動作選單顯示啟用、停用、清除、發送測試和修改](assets/screenshots/8.13-01-email-actions.jpg)

圖 8.13-1　從 **動作** 選 **停用** 可暫停自動告警郵件。**清除** 會移除設定，其操作見 [8.14](../14-clear-email-notification-settings/content.md)。

維護結束時，按 [8.12](../12-enable-email-notifications/content.md) 恢復啟用。若期間更換了 SMTP 或收件者，可先用 [8.16](../16-edit-email-notifications/content.md) 更新設定，再按 [8.15](../15-send-test-email/content.md) 驗證寄送。

圖中為已停用環境的選單，本次擷取未切換啟用狀態。
