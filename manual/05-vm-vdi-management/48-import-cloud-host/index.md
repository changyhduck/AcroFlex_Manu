---
number: "5.48"
title: "匯入雲主機"
status: outline
---

# 5.48. 匯入雲主機

## 本節目的

整理「匯入雲主機」的用途、操作前準備與實際畫面流程。

## 讀者

AcroFlex 管理員與負責虛擬機器、桌面或基礎架構維運的人員。

## 內容綱要

- 從系統管理員提供的目前匯入共享路徑匯入雲主機
- 透過SAMBA將另一個AcroFlex系統匯出的雲主機上傳到AcroFlex系統上

## 操作流程

1. 從來源 AcroFlex 取得已完整匯出的 VM 檔案，確認版本、容量、授權與來源資料。
2. 依管理員提供的 Samba 路徑，將檔案放入目的系統目前設定的匯入目錄；先核對實際路徑，不假設固定共享名稱。
3. 在「雲主機操作」選「動作」→「匯入雲主機」。系統先檢查可匯入來源；若顯示沒有可匯入來源，先確認來源檔及部署路徑，不會進入匯入表單。
4. 有來源時，依畫面選取來源 VM 並核對匯入後名稱，再選目標 Volume、使用者；按使用者頁的「匯入」後，於最後的 MAC 處理視窗選擇選項並確認送出。
5. 追蹤匯入工作；完成後檢查摘要、磁碟、網卡 MAC 與 Guest OS，先在隔離網路測試。

## 圖片規劃

- 列表動作選單含「匯入雲主機」入口。（../44-export-cloud-host-list/assets/screenshots/5.44-01-cloud-host-actions-menu.jpg）
- 來源清單顯示 `ERP`，以及勾選後名稱欄可編輯的狀態。（assets/screenshots/5.48-03-source-available-20261202.jpg、assets/screenshots/5.48-04-source-selected-20261202.jpg）
- 目標 Volume、使用者與 MAC 處理方式。（assets/screenshots/5.48-05-volume-selection-20261202.jpg、assets/screenshots/5.48-06-owner-selection-20261202.jpg、assets/screenshots/5.48-07-mac-action-20261202.jpg）

## 注意事項與限制

匯入檔案來源、格式及容量先確認；避免匯入錯誤或不可信的 VM 映像。

本次已擷取來源與完整的送出前設定表單；未按最後的「確認」，沒有匯入後結果畫面。
