---
number: "5"
title: "雲主機和雲桌面管理"
status: outline
---

# 第五章：雲主機和雲桌面管理

## 本章目的

整理 AcroFlex 雲主機、種子桌面與雲桌面的架構、建立、資源設定、儲存與網路管理、監控、電源與移轉流程，並規劃第三方 VM 匯入及實體伺服器遷移，供管理員依序閱讀與操作。

## 讀者

AcroFlex 系統管理員、虛擬化平台維運人員，以及負責雲桌面部署與服務的管理者。

## 內容綱要

### 架構與基本資料

- [5.1 AcroFlex超融合系統虛擬機器架構](01-vm-architecture/index.md)
- [5.2 雲主機列表說明](02-cloud-host-list/index.md)
- [5.3 雲主機摘要說明](03-cloud-host-summary/index.md)
- [5.4 建立新的雲主機](04-create-cloud-host/index.md)
- [5.5 上傳作業系統ISO檔案](05-upload-os-iso/index.md)
- [5.6 修改雲主機名稱](06-rename-cloud-host/index.md)
- [5.7 將雲主機分配給另一個使用者](07-assign-cloud-host-owner/index.md)
- [5.8 變更雲主機之作業系統範本](08-change-os-template/index.md)
- [5.9 修改雲主機描述](09-edit-cloud-host-description/index.md)

### CPU、記憶體、媒體與顯示設定

- [5.10 變更雲主機晶片組](10-change-chipset/index.md)
- [5.11 變更雲主機CPU核心數量](11-change-cpu-cores/index.md)
- [5.12 變更雲主機CPU類型](12-change-cpu-type/index.md)
- [5.13 變更雲主機CPU 優先順序](13-change-cpu-priority/index.md)
- [5.14 變更雲主機CPU 時脈（MHz）](14-limit-cpu-frequency/index.md)
- [5.15 變更雲主機記憶體（MB）](15-change-memory/index.md)
- [5.16 變更雲主機光碟機ISO檔](16-change-cd-iso/index.md)
- [5.17 移除雲主機光碟機ISO檔](17-eject-cd-iso/index.md)
- [5.18 設定雲主機光碟機匯流排](18-set-cd-bus/index.md)
- [5.19 設定雲主機USB重新導向](19-enable-usb-redirection/index.md)
- [5.20 設定雲主機USB重新導向的虛擬晶片](20-set-usb-controller/index.md)
- [5.21 設定雲主機虛擬音效](21-set-virtual-audio/index.md)
- [5.22 設定雲主機快照模式](22-set-snapshot-mode/index.md)
- [5.23 設定雲主機BIOS類型](23-set-bios-mode/index.md)
- [5.24 設定雲主機QXL虛擬顯示卡的顯示模式](24-set-qxl-display-mode/index.md)
- [5.25 啟用／停用雲主機自動暫停功能](25-configure-auto-suspend/index.md)
- [5.26 啟用/停用雲主機虛擬顯示卡](26-enable-virtual-display/index.md)
- [5.27 設定雲主機GPU數量](27-set-gpu-count/index.md)
- [5.28 設定雲主機連線模式](28-set-connection-mode/index.md)

### 磁碟與網路資源

- [5.29 增加新虛擬磁碟機到雲主機](29-add-virtual-disk/index.md)
- [5.30 移除雲主機上的虛擬磁碟機](30-remove-virtual-disk/index.md)
- [5.31 使用上傳的映像檔作為虛擬磁碟機](31-use-imported-disk-image/index.md)
- [5.32 擴充已經存在虛擬磁碟機的容量](32-expand-virtual-disk/index.md)
- [5.33 修改已經存在虛擬磁碟機的介面](33-change-disk-interface/index.md)
- [5.34 修改已經存在虛擬磁碟機的回寫方式](34-change-disk-cache/index.md)
- [5.35 將虛擬磁碟機移動到其他雲主機](35-move-virtual-disk/index.md)
- [5.36 新增一張網路卡到雲主機](36-add-network-adapter/index.md)
- [5.37 刪除雲主機的一張網路卡](37-remove-network-adapter/index.md)
- [5.38 修改已經存在網路卡的連線速度](38-set-network-speed/index.md)
- [5.39 修改已經存在網路卡連接的虛擬交換機](39-change-virtual-switch/content.md)
- [5.40 修改已經存在網路卡的MAC位址](40-change-mac-address/content.md)
- [5.41 將超融合主機上的USB裝置Passthrough到雲主機](41-passthrough-usb-device/content.md)
- [5.42 設定雲主機的執行群組](42-set-execution-group/content.md)
- [5.43 設定雲主機的執行超融合主機](43-set-execution-host/content.md)

### 清單、種子、複製及匯入匯出

- [5.44 匯出雲主機列表](44-export-cloud-host-list/content.md)
- [5.45 建立種子桌面](45-create-seed-desktop/content.md)
- [5.46 覆寫種子桌面](46-overwrite-seed-desktop/content.md)
- [5.47 複製雲主機](47-clone-cloud-host/content.md)
- [5.48 匯入雲主機](48-import-cloud-host/content.md)
- [5.49 匯出雲主機](49-export-cloud-host/content.md)
- [5.50 刪除雲主機](50-delete-cloud-host/content.md)

### 電源、終端機與動態移轉

- [5.51 啟用/停用雲主機](51-enable-disable-cloud-host/content.md)
- [5.52 啟動雲主機](52-start-cloud-host/content.md)
- [5.53 連接雲主機畫面](53-connect-cloud-host-console/content.md)
- [5.54 關閉雲主機](54-graceful-shutdown/content.md)
- [5.55 將雲主機強制關閉(斷電)](55-force-poweroff/content.md)
- [5.56 將雲主機動態移轉到另一台超融合主機執行](56-live-migrate-cloud-host/content.md)

<!-- 5.57–5.110 links begin -->

### 雲主機監控

- [5.57 雲主機監控說明](57-cloud-host-monitoring/content.md)

### 種子桌面清單、設定與衍生作業

- [5.58 種子列表說明](58-seed-desktop-list/content.md)
- [5.59 種子桌面摘要說明](59-seed-desktop-summary/content.md)
- [5.60 修改種子桌面的光碟機ISO檔](60-change-seed-cd-iso/content.md)
- [5.61 修改種子桌面的連線模式](61-change-seed-connection-mode/content.md)
- [5.62 修改種子桌面的CPU優先權](62-change-seed-cpu-priority/index.md)
- [5.63 啟用/停用種子桌面的自動暫停功能](63-seed-auto-suspend/index.md)
- [5.64 生成雲桌面](64-create-cloud-desktop-from-seed/index.md)
- [5.65 重置雲桌面](65-reset-desktops-from-seed/index.md)
- [5.66 將種子桌面複製成雲主機](66-clone-seed-to-cloud-host/index.md)
- [5.67 複寫雲桌面](67-propagate-seed-to-desktops/index.md)
- [5.68 刪除種子桌面](68-delete-seed-desktop/index.md)

### 雲桌面清單、電源與基本資料

- [5.69 刪除雲桌面](69-delete-cloud-desktop/index.md)
- [5.70 將雲桌面複製成一台雲主機](70-clone-desktop-to-cloud-host/index.md)
- [5.71 雲桌面列表說明](71-cloud-desktop-list/index.md)
- [5.72 雲桌面摘要說明](72-cloud-desktop-summary/index.md)
- [5.73 雲桌面監控說明](73-cloud-desktop-monitoring/index.md)
- [5.74 啟動雲桌面](74-start-cloud-desktop/index.md)
- [5.75 連接雲桌面畫面](75-connect-cloud-desktop-console/content.md)
- [5.76 關閉雲桌面](76-graceful-shutdown-cloud-desktop/index.md)
- [5.77 將雲桌面強制關閉(斷電)](77-force-poweroff-cloud-desktop/index.md)
- [5.78 修改雲桌面名稱](78-rename-cloud-desktop/index.md)
- [5.79 將雲桌面分配給另一個使用者](79-reassign-cloud-desktop-owner/index.md)
- [5.80 變更雲桌面之作業系統範本](80-change-cloud-desktop-os-template/index.md)
- [5.81 修改雲桌面描述](81-edit-cloud-desktop-description/index.md)

### 雲桌面虛擬硬體與連線

- [5.82 變更雲桌面晶片組](82-change-desktop-chipset/index.md)
- [5.83 變更雲桌面CPU核心數量](83-change-desktop-cpu-cores/index.md)
- [5.84 變更雲桌面CPU類型](84-change-desktop-cpu-type/index.md)
- [5.85 變更雲桌面CPU 優先順序](85-change-desktop-cpu-priority/index.md)
- [5.86 變更雲桌面CPU 時脈（MHz）](86-limit-desktop-cpu-frequency/index.md)
- [5.87 變更雲桌面記憶體（MB）](87-change-desktop-memory/index.md)
- [5.88 變更雲桌面光碟機ISO檔](88-change-desktop-cd-iso/index.md)
- [5.89 移除雲桌面光碟機ISO檔](89-eject-desktop-cd-iso/index.md)
- [5.90 設定雲桌面光碟機匯流排](90-set-desktop-cd-bus/index.md)
- [5.91 設定雲桌面USB重新導向](91-set-desktop-usb-redirection/index.md)
- [5.92 設定雲桌面USB重新導向的虛擬晶片](92-set-desktop-usb-controller/index.md)
- [5.93 設定雲桌面虛擬音效](93-set-desktop-virtual-audio/index.md)
- [5.94 設定雲桌面快照模式](94-set-desktop-snapshot-mode/index.md)
- [5.95 設定雲桌面BIOS類型](95-set-desktop-bios-mode/index.md)
- [5.96 設定雲桌面QXL虛擬顯示卡的顯示模式](96-set-desktop-qxl-mode/index.md)
- [5.97 啟用/停用雲桌面自動暫停功能](97-desktop-auto-suspend/index.md)
- [5.98 啟用/停用雲桌面虛擬顯示卡](98-toggle-desktop-virtual-gpu/index.md)
- [5.99 設定雲桌面GPU數量](99-set-desktop-gpu-count/index.md)
- [5.100 設定雲桌面連線模式](100-set-desktop-connection-mode/index.md)

### 雲桌面執行位置與轉換匯入

- [5.101 將超融合主機上的USB裝置Passthrough到雲桌面](101-passthrough-host-usb-to-desktop/index.md)
- [5.102 設定雲桌面的執行群組](102-set-desktop-execution-group/index.md)
- [5.103 設定雲桌面的執行超融合主機](103-set-desktop-execution-host/index.md)
- [5.104 將雲桌面複製成雲主機](104-clone-cloud-desktop-to-host/index.md)
- [5.105 重置雲桌面](105-reset-single-cloud-desktop/index.md)
- [5.106 啟用/停用雲桌面](106-enable-disable-cloud-desktop/index.md)
- [5.107 匯出雲桌面列表](107-export-cloud-desktop-list/index.md)
- [5.108 匯入VMWare雲主機(虛擬機器)](108-import-vmware-vm/index.md)
- [5.109 匯入HyperV雲主機(虛擬機器)](109-import-hyperv-vm/index.md)
- [5.110 遷移實體伺服器](110-migrate-physical-server/index.md)

<!-- 5.57–5.110 links end -->

## 操作流程

1. 先閱讀 5.1–5.3 的架構、列表與摘要概覽，認識後續操作所用的術語與欄位。
2. 新建 VM 時依 5.4–5.28 設定 OS、CPU／記憶體、開機媒體、USB／音效／顯示及連線方式。
3. 依 5.29–5.43 管理虛擬磁碟、網卡、USB 直通與執行位置。
4. 依 5.44–5.49 管理清單、種子、複製及匯入匯出；先確認資料來源與目的地。
5. 依 5.50–5.56 執行刪除、啟停、終端機連接或移轉；確認備份、服務影響及維護窗口，並檢查工作結果。
6. 依 5.57 查看雲主機監控；5.58–5.68 先辨識種子，再規劃生成、重置、複寫及刪除與衍生桌面的關聯。
7. 依 5.69–5.107 管理雲桌面的清單、摘要、監控、電源、終端機連接、基本資料、虛擬硬體與執行位置；每項設定都須核對是否由種子繼承。
8. 依 5.108–5.110 規劃 VMware、Hyper-V 與實體伺服器遷移；先查明支援版本、工具、來源資料一致性、目的配置及回復方案，再進入測試與切換。

## 注意事項與限制

- 5.39–5.52 與 5.54–5.61 已有各節 `content.md` 與對應的實際產品畫面。5.42 在建立群組後已補拍「混合」與 `computing` 選單及各群組可選主機；5.48 已補拍 `ERP` 匯入來源及 Volume、使用者、MAC 設定畫面，停在正式送出前；5.60 在 ISO 上傳後已補拍兩個可選媒體與表單暫選畫面。各節圖說依畫面明確標示當下可見的項目。
- 已由 Chrome 擷取列表、摘要、建立及修改表單、磁碟與 SCSI 欄位、網卡、主機 USB、資源群組、雲主機動作、電源及啟用／停用選單；圖片存放於相應子節的 `assets/screenshots/`。
- 5.54–5.57 已補執行中雲主機的正常關機確認、斷電確認、移轉目標選單及監控表格畫面。移轉、斷電與刪除圖均停留在送出前的確認階段。
- 目前版本的磁碟匯流排下拉可見 SATA、SCSI、VirtIO、IDE，未看到規劃稿提到的 SAS。SCSI 型號與位址單元在選擇 SCSI 後出現；變更介面前需確認 Guest OS 驅動。
- 開機 VM 的「動作」選單提供「移轉」；本環境目標清單列出兩台候選主機及當下 CPU、記憶體資訊。第三方 VM／實體伺服器遷移為其他流程。
- Samba 帳密不寫入手冊或截圖；連線資訊須由管理員核准提供。本次沒有需要建立或還原備份，因此未操作備份系統。
- 5.1–5.61 已建立操作說明來源；5.53 與 5.75 的終端機操作已收錄正文及截圖。其餘小節的編寫狀態以各節檔案為準。5.1–5.3 為概覽，操作細節放在後續小節。
- 5.65／5.105 的重置雲桌面、5.70／5.104 的複製雲桌面為重複主題，綱要暫以種子端／單台桌面端入口區分；正式撰寫前須實機確認是否同一命令及資料範圍。5.78 依原規劃內文將標題統一為「修改雲桌面名稱」，原規劃的「修改桌面機名稱」待審閱。
- 5.108 已由產品畫面確認 VMware 連線、來源選擇、匯入設定及背景工作流程，並取得 `2012SCSI` 成功匯入後的列表與摘要。5.109 已確認 Hyper-V 連線、`2016VM` 來源選擇與匯入流程，並取得重試成功後的工作、列表及摘要；來源記憶體與目的摘要數值不同。兩節均未取得 Guest OS 開機結果，支援版本及來源資料一致性仍須依實際遷移需求核對。5.110 的操作入口與執行結果仍以該節資料為準。
