---
number: "6.34"
title: "備份使用者磁碟"
status: draft
source: index.md
---

# 6.34. 備份使用者磁碟

本例在 `192.168.95.130` 將 `user03` 的私有磁碟備份到 [6.25 的 NAS](../25-configure-nas-backup-storage/content.md) `//192.168.89.32/manubk`。先確認備份空間可寫入且容量足夠，並核對目標使用者及磁碟的使用情況。

## 記錄磁碟與既有快照

1. 到 **使用者管理 → 使用者列表 → user03 → 使用者私有磁碟**，核對磁碟大小、識別資訊與 **綁定的雲桌面**。若仍有使用者或服務在寫入，先確認資料一致性及維護安排。
2. 按 **快照**，核對標題中的 `user03-profile`。依 [6.12 快照列表](../12-user-disk-snapshot-list/content.md) 記錄現有快照的時間和描述，供操作後比對。

![user03 私有磁碟在備份前的三層快照](assets/screenshots/6.34-01-profile-before.jpg)

圖 6.34-1　備份前有三層快照，含先前 `Day_Backup` 及兩筆手動快照。

## 送出並查核兩側結果

1. 回 [6.33 的使用者磁碟備份管理](../33-user-disk-backup-management/content.md)，在左側 `user03` 同列按 **選取**。按 **備份 -->**，核對確認視窗中的 `user03` 後按 **備份**。
2. 在 **備份任務** 找到「備份使用者資料」。本例 `2026/12/04 23:54:22` 開始，於 `23:54:57` 成功，進度 `100%`。
3. 回備份管理按 **重新整理**，右側 `user03` 顯示「成功」、備份時間 `2026/12/04 23:54:56`、大小 `1.5 MB`。記下帳號與備份時間，供 [6.35 還原](../35-restore-user-disk/content.md) 定位。
4. 回 `user03-profile` 的 **快照層列表**，比對備份前清單。本例新增 `2026/12/04 23:54:22`、大小 `20.5 KB` 的 `Auto : Backup` 快照，狀態「正常」，保留方式為「永久保留」。

![備份確認視窗顯示 user03](assets/screenshots/6.34-02-profile-backup-confirm.jpg)

圖 6.34-2　確認操作對象為 `user03` 的私有磁碟。

![背景工作顯示本次備份使用者資料成功](assets/screenshots/6.34-03-profile-task-success.jpg)

圖 6.34-3　用「備份使用者資料」及開始時間找到本次工作，先前的排程工作會以不同類型呈現。

![NAS 上 user03 的備份摘要更新為成功](assets/screenshots/6.34-04-profile-nas-result.jpg)

圖 6.34-4　以右側的備份時間辨識已完成紀錄。此處顯示備份摘要，沒有另列版本識別碼。

![user03 的快照層列表新增 Auto Backup](assets/screenshots/6.34-05-profile-after.jpg)

圖 6.34-5　本次新增一層 `Auto : Backup`。備份完成與來源新增快照須分開核對。
