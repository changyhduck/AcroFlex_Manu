---
number: "5.109"
title: "匯入HyperV雲主機(虛擬機器)"
status: outline
source: ../第五章規劃.md
---

# 5.109. 匯入HyperV雲主機(虛擬機器)

## 本節目的

說明在 AcroFlex Client 連線 Hyper-V 來源、選取虛擬機器、設定目的雲主機，並依背景工作、列表與摘要判讀匯入結果。本次以來源 VM `2016VM` 為例，記錄首次失敗與重試成功的畫面。

## 讀者

AcroFlex 系統管理員與負責 Hyper-V 虛擬機器遷移的維運人員。

## 已核對的介面與欄位

- 入口：「雲主機管理 > 雲主機操作 > 動作 > 遷移第三方雲主機」。
- 連線設定：來源 `Hyper-V`、「IP 位址 / 主機名稱」、「連接埠」、「帳號」、「密碼」及「連線」。密碼不寫入文件。
- 來源清單：名稱、處理器（CPU）、記憶體、磁碟、網路卡、動作與不可匯入。本次顯示 `2016VM`、`newVM`、`test test4 test5`。
- 目的設定：名稱、使用者名稱、作業系統樣板、晶片組、CD-ROM 與匯流排、磁碟區、區塊大小、空間預分配、USB、音效、快照模式、韌體類型及描述。
- 畫面未提供 Hyper-V Generation、VHD／VHDX 格式、檢查點、虛擬交換器或逐顆磁碟映射欄位，不將這些項目寫成介面步驟。

## 操作順序

1. 開啟「遷移第三方雲主機」，選擇 `Hyper-V` 並填入來源連線資訊。
2. 按「連線」，確認「來源：Hyper-V / 已連線：是」，在來源清單核對 `2016VM` 的資源資料。
3. 按 `2016VM` 列的「匯入」，指定目的名稱、使用者、作業系統樣板與磁碟區，核對其他設定。本次目的使用者為 `mag`，樣板選為 `Microsoft Windows Server 2016`。
4. 按表單「匯入」後查看「任務」的最終狀態；失敗時到「記錄」查原因，成功時再核對目的雲主機列表及摘要。

## 圖片

- `assets/screenshots/5.107-01-hyperv-connection-filled-20261203.jpg`：Hyper-V 來源連線表單，密碼遮蔽。
- `assets/screenshots/5.107-02-hyperv-source-list-20261203.jpg`：已連線狀態與來源 VM 清單。
- `assets/screenshots/5.107-03-import-form-top-2016vm-20261203.jpg`：尚未選擇使用者時的完整目的表單，匯入按鈕停用。
- `assets/screenshots/5.107-04-import-form-ready-2016vm-20261203.jpg`：`2016VM` 送出前的完整目的表單。
- `assets/screenshots/5.107-06-import-task-processing-20261203.jpg`：`2016VM` 匯入工作進行中。
- `assets/screenshots/5.107-07-import-task-failed-20261203.jpg`：背景工作最終顯示失敗。
- `assets/screenshots/5.107-08-import-error-records-20261203.jpg`：下載失敗與遷移失敗記錄。
- `assets/screenshots/5.107-09-retry-task-processing-20261203.jpg`：第二次匯入工作處理中。
- `assets/screenshots/5.107-10-retry-task-success-20261203.jpg`：第二次匯入工作顯示成功、100%。
- `assets/screenshots/5.107-11-imported-2016vm-list-20261203.jpg`：目的雲主機列表出現 `2016VM`。
- `assets/screenshots/5.107-12-imported-2016vm-summary-top-20261203.jpg`：匯入後的設定與狀態。
- `assets/screenshots/5.107-13-imported-2016vm-summary-storage-network-20261203.jpg`：匯入後的磁碟與網路卡。
- `assets/screenshots/5.107-14-imported-2016vm-disk-right-columns-20261203.jpg`：磁碟表格右側的容量、狀態及區塊大小。

## 本次結果與待確認事項

2026-12-03 在 `192.168.88.116` 的 AcroFlex 測試環境，`2016VM` 首次匯入工作於 11:09:01 失敗；記錄顯示由 `AcroFlex-112` 執行時 `HyperV VM download fail`（`05305531`）。另一筆記錄混用 `HyperV migration fail` 與 `download VMware VM fail`，文字不一致，不能據此推定 VMware 是來源。第二次工作於 11:15:29 開始，11:18:22 顯示「成功」與 `100%`；目的列表出現 `2016VM`，摘要顯示擁有者 `mag`、1 個 CPU 核心、2048 MB 記憶體、一顆 50 GB 開機磁碟及一張網路卡。首次來源清單顯示 4096 MB，與目的摘要不同；第二次送出前的設定表單沒有擷取，不推定差異原因。來源 Guest OS、Hyper-V Generation、VHD／VHDX 格式及首次下載失敗的底層原因未由畫面確認；沒有客體開機畫面。

## 相關章節

5.47–5.49、5.52、5.108。
