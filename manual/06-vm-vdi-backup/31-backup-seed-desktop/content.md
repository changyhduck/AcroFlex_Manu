---
number: "6.31"
title: "備份種子桌面"
status: draft
source: index.md
---

# 6.31. 備份種子桌面

本例在 `192.168.95.130` 將 `Office_Seed` 備份至 `//192.168.89.32/manubk`。操作前依 [6.30 備份管理-種子桌面](../30-seed-desktop-backup-management/content.md) 核對 NAS 可用容量及可寫入狀態，再查看種子摘要的 **產生的雲桌面** 和使用情況，安排操作時段。

![Office_Seed 的種子桌面摘要及來源磁碟](assets/screenshots/6.31-01-seed-source.jpg)

圖 6.31-1　從左側按 `Office_Seed` 可開啟摘要，先確認選到預定的種子桌面。

## 備份並核對成功紀錄

1. 回 **資料保全 → 備份 → 備份管理 → 種子**，在左側 `Office_Seed` 同列按 **選取**，再按 **備份 -->**。
2. 核對視窗顯示「要開始備份『Office_Seed』嗎？」後按 **備份**。
3. 到下方 **備份任務** 檢查「備份種子桌面」。本例 `2026/12/04 23:53:54` 開始，於 `23:54:17` 成功完成，進度 `100%`。
4. 回「種子」按 **重新整理**。右側 `Office_Seed` 的最後狀態為「成功」、備份時間 `2026/12/04 23:54:17`、大小 `1.5 MB`。記錄名稱、時間及狀態供 [6.32 還原](../32-restore-seed-desktop/content.md) 使用。

![備份種子桌面確認視窗顯示 Office_Seed](assets/screenshots/6.31-02-seed-backup-confirm.jpg)

圖 6.31-2　核對來源的完整名稱後再送出。

![背景工作顯示 Office_Seed 的備份種子桌面工作成功](assets/screenshots/6.31-03-seed-task-success.jpg)

圖 6.31-3　以工作類型「備份種子桌面」及 `Office_Seed` 找到本次結果。

![NAS 上 Office_Seed 的備份時間、狀態及檔案大小](assets/screenshots/6.31-04-seed-nas-result.jpg)

圖 6.31-4　右側新紀錄可用名稱與時間辨識，介面未列獨立版本編號。

## 判讀快照行為

種子桌面備份不會在來源新增一層快照。本次工作完成後，備份管理左側的 **還原點** 仍顯示 `-`，且操作前後沒有看到額外的快照任務。來源摘要沒有雲主機的快照層列表入口，因此本例以介面可見紀錄及 NAS 備份結果判讀，未逐層查核底層儲存資料。
