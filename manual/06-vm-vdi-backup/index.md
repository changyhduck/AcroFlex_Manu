---
number: "6"
title: "快照、備份和還原"
status: outline
source: 第六章規劃.md
---

# 6. 快照、備份和還原

## 本章目的

規劃雲主機與使用者磁碟快照、排程快照、備份儲存連線、雲主機／種子桌面／使用者磁碟備份及排程備份的管理與還原流程。

## 讀者

AcroFlex 管理員，以及負責雲主機、雲桌面與使用者磁碟資料保護的維運人員。

## 內容綱要

- [6.1 雲主機快照說明](01-vm-snapshot-overview/index.md)
- [6.2 拍攝雲主機快照](02-create-vm-snapshot/index.md)
- [6.3 雲主機之已經拍攝之快照列表](03-vm-snapshot-list/index.md)
- [6.4 對已經存在的雲主機快照修改壽命](04-change-snapshot-lifetime/index.md)
- [6.5 修改雲主機快照描述](05-change-snapshot-description/index.md)
- [6.6 刪除雲主機快照](06-delete-vm-snapshot/index.md)
- [6.7 雲主機快照檢視](07-view-vm-snapshot/index.md)
- [6.8 設定快照檢視](08-configure-snapshot-view/index.md)
- [6.9 還原雲主機快照](09-restore-vm-snapshot/index.md)
- [6.10 使用者磁碟快照說明](10-user-disk-snapshot-overview/index.md)
- [6.11 拍攝使用者磁碟快照](11-create-user-disk-snapshot/index.md)
- [6.12 使用者磁碟之已經拍攝之快照列表](12-user-disk-snapshot-list/index.md)
- [6.13 對已經存在的使用者磁碟快照修改壽命](13-change-user-disk-snapshot-lifetime/index.md)
- [6.14 修改使用者磁碟快照描述](14-change-user-disk-snapshot-description/index.md)
- [6.15 刪除使用者磁碟快照](15-delete-user-disk-snapshot/index.md)
- [6.16 還原使用者磁碟快照](16-restore-user-disk-snapshot/index.md)
- [6.17 排程快照列表](17-scheduled-snapshot-list/index.md)
- [6.18 新增排程快照](18-create-scheduled-snapshot/index.md)
- [6.19 修改排程快照規則](19-edit-scheduled-snapshot-rule/index.md)
- [6.20 修改排程快照項目](20-edit-scheduled-snapshot-items/index.md)
- [6.21 啟用/停用排程快照](21-toggle-scheduled-snapshot/index.md)
- [6.22 刪除排程快照](22-delete-scheduled-snapshot/index.md)
- [6.23 雲主機備份說明](23-vm-backup-overview/index.md)
- [6.24 設定備份連線-iSCSI備份儲存器](24-configure-iscsi-backup-storage/index.md)
- [6.25 設定備份連線-NAS備份儲存器](25-configure-nas-backup-storage/index.md)
- [6.26 設定備份連線-USB外接硬碟](26-configure-usb-backup-disk/index.md)
- [6.27 備份管理-雲主機](27-vm-backup-management/index.md)
- [6.28 手動備份雲主機](28-manual-vm-backup/index.md)
- [6.29 還原雲主機](29-restore-vm-backup/index.md)
- [6.30 備份管理-種子桌面](30-seed-desktop-backup-management/index.md)
- [6.31 備份種子桌面](31-backup-seed-desktop/index.md)
- [6.32 還原種子桌面](32-restore-seed-desktop/index.md)
- [6.33 備份管理-使用者磁碟](33-user-disk-backup-management/index.md)
- [6.34 備份使用者磁碟](34-backup-user-disk/index.md)
- [6.35 還原使用者磁碟](35-restore-user-disk/index.md)
- [6.36 新增排程備份](36-create-scheduled-backup/index.md)
- [6.37 修改排程備份規則](37-edit-scheduled-backup-rule/index.md)
- [6.38 修改排程備份項目](38-edit-scheduled-backup-items/index.md)
- [6.39 啟用/停用排程備份](39-toggle-scheduled-backup/index.md)
- [6.40 刪除排程備份](40-delete-scheduled-backup/index.md)

## 操作流程

先讀 6.1 的雲主機快照概念，再依 6.2 建立並設定壽命與描述，於 6.3 核對快照列表。既有快照的修改與刪除見 6.4–6.6，檢視與還原見 6.7–6.9。使用者磁碟快照由 6.10 起說明，建立與列表見 6.11–6.12，修改、刪除與還原見 6.13–6.16。排程快照見 6.17–6.22；雲主機備份與目的地見 6.23–6.26；雲主機、種子桌面及使用者磁碟的備份管理、備份與還原見 6.27–6.35；排程備份見 6.36–6.40。

## 注意事項與限制

- 6.1–6.9 以雲主機快照為對象，6.10–6.16 以使用者磁碟快照為對象；兩者的快照範圍與還原影響須分別說明。
- 6.17–6.22 處理排程快照，6.23–6.40 處理備份連線、備份對象及排程備份；各類目標的保護範圍與還原影響應分別核對。
- 各節仍須依實際介面核對入口、欄位、預設值、背景工作與結果，才可撰寫正式內容。
