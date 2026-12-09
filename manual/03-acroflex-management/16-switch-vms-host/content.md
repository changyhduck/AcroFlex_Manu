---
number: "3.16"
title: "切換 VMS 執行主機"
status: draft
source: index.md
---

# 3.16. 切換 VMS 執行主機

將配對內的 VMS 角色轉移到另一台混合主機。本次在配對 1 將 VMS 從 AcroFlex-131 轉移到 AcroFlex-132。

## 操作前確認

安排維護時段，確認配對內兩台混合主機均為「正常」、「就緒」，核對目前的 Master、Slave 與預期接手的主機。送出前確認工作負載與同步狀態，本次兩台主機的執行中虛擬機及未同步物件皆為 0。

## 1. 開啟操作選單

從「基礎架構」→「混合主機」開啟「配對 1」。確認 AcroFlex-131 為 Master、AcroFlex-132 為 Slave。展開配對頁首的「動作」，點選「轉移 VMS」。

![配對 1 的動作選單顯示「轉移 VMS」。](assets/screenshots/3.15-vms-action.jpg)

圖 3.16-1　配對 1 的動作選單顯示「轉移 VMS」。

## 2. 核對並送出

確認對話框指向 Pair #1，並確認配對內另一台主機就是預期的接手主機，再點選「執行」。

![確認將 Pair #1 的 VMS 轉移到另一台節點。](assets/screenshots/3.15-vms-confirm.jpg)

圖 3.16-2　確認將 Pair #1 的 VMS 轉移到另一台節點。

## 3. 查看命令狀態

訊息面板顯示「VMS 轉移命令已送出。」後，留在配對頁觀察主機角色與狀態。切換途中可能出現「準備中」，請等狀態更新。

![訊息面板顯示 VMS 轉移命令已送出。](assets/screenshots/3.15-vms-command.jpg)

圖 3.16-3　訊息面板顯示 VMS 轉移命令已送出。

## 4. 驗證結果

在配對清單核對 AcroFlex-132 已成為 Master，AcroFlex-131 已成為 Slave，且兩台都回到「正常」、「就緒」。左側主機樹的 VMS 標示應移至接手主機。若維護計畫要求，也應驗證相關服務與工作負載。

![配對清單顯示 AcroFlex-132 為 Master、AcroFlex-131 為 Slave。](assets/screenshots/3.15-vms-result.jpg)

圖 3.16-4　配對清單顯示 AcroFlex-132 為 Master、AcroFlex-131 為 Slave。

## 結果不符時

若狀態未更新或出現錯誤，記錄操作時間、目標主機與訊息內容，查看叢集狀態及相關記錄，再依維護程序排查。避免在結果不明時重複送出。
