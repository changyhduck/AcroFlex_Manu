---
number: "4.1"
title: "使用者管理功能"
status: draft
source: index.md
---

# 4.1. 使用者管理功能

## 本節目的

本節介紹 AcroFlex Client 的使用者管理入口，說明本機使用者管理與 Active Directory（AD）相關功能的分工，並導引至本章各項使用者與目錄管理程序。

## 開啟使用者管理

1. 登入 AcroFlex Client 後，從左側主要導覽列選取「使用者管理」。
2. 確認畫面上方的工作區階層為「使用者管理／使用者列表」，內容區標題為「使用者列表」。
3. 在工作區左側辨識「使用者列表」、「AD 設定」與「AD帳號同步設定」三個入口，再依管理目標選擇。開啟頁面本身不會變更帳號或 AD 設定。

![AcroFlex Client 使用者管理頁面，左側顯示使用者列表、AD 設定與 AD帳號同步設定入口，右側顯示使用者列表](assets/screenshots/4.1-user-management-overview-20261130.jpg)

圖 4.1-1　使用者管理頁面。左側工作區提供「使用者列表」、「AD 設定」及「AD帳號同步設定」入口；右側顯示使用者列表與「動作」選單。列表內容與下方背景工作數字僅代表截圖當下的測試環境狀態。需辨識較小的欄位文字時，可[開啟原尺寸截圖](assets/screenshots/4.1-user-management-overview-20261130.jpg)。

## 使用者管理功能範圍

### 使用者列表

「使用者列表」用於檢視 AcroFlex 中可管理的使用者，以及帳號啟用、OTP、通訊加密、使用者私有磁碟、排程與該使用者可管理的雲主機／雲桌面數量等摘要資訊。欄位名稱及其用途請參閱[4.2 使用者列表說明](../02-user-list/index.md)。

選取使用者名稱可進入其資訊頁，查看摘要與使用者虛擬磁碟資料，詳見[4.3 使用者資訊說明](../03-user-details/index.md)。頁面標題旁的「動作」選單是帳號管理命令的入口；執行特定命令前，請先閱讀相應小節並核對操作對象。

本機使用者的建立、刪除、狀態及認證管理，分別參閱：

- [4.4 新增使用者](../04-add-user/index.md)及[4.5 刪除使用者](../05-delete-user/index.md)。
- [4.10 啟用／停用使用者](../10-enable-disable-user/index.md)、[4.11 啟用／停用使用者 OTP](../11-enable-disable-otp/index.md)及[4.12 啟用／停用通訊加密](../12-enable-disable-spice-encryption/index.md)。
- [4.13 重置密碼](../13-reset-user-password/index.md)及[4.14 重置雙因子認證](../14-reset-two-factor/index.md)。

### 使用者虛擬磁碟

使用者虛擬磁碟可在使用者資訊中檢視，也可依管理需求新增、刪除，或與雲桌面解除／建立綁定。各程序及前置條件分別參閱[4.6 增加使用者磁碟機](../06-add-user-disk/index.md)、[4.7 刪除使用者磁碟機](../07-delete-user-disk/index.md)、[4.8 解除使用者磁碟機綁定雲桌面](../08-unbind-user-disk/index.md)及[4.9 選擇雲桌面綁定使用者磁碟機](../09-bind-user-disk/index.md)。

### AD 設定與帳號同步

- 「AD 設定」用於設定 AcroFlex 與 AD 網域的連線；操作前須確認 DNS、網路及 AD 管理資料，程序詳見[4.15 設定 AD 連線](../15-configure-ad-connection/index.md)。
- 「AD帳號同步設定」用於列出 AD 組織單元（OU）及選擇同步範圍。檢視 OU 清單參閱[4.16 列出 AD 組織單元（OU）](../16-browse-ad-accounts-groups/index.md)；同步帳號與驗證來源參閱[4.17 同步 AD 上的帳號到 AcroFlex 系統](../17-sync-ad-users/index.md)。

AD 連線設定、瀏覽 OU 清單及同步帳號是不同階段。畫面可列出 OU，不代表帳號已同步到 AcroFlex；完成同步也不代表已設定雲主機或雲桌面的操作權限。

## 注意事項

- 本節為使用者管理功能導覽；新增、刪除、帳號狀態變更、認證設定及 AD 同步等操作，請依對應小節執行。
- 刪除、密碼重置、雙因子重置及 AD 同步可能影響使用者登入或資料存取。送出前須核對帳號、影響範圍及必要核准。
- 截圖中欄位值及背景工作數字僅反映擷取當時的測試環境，不代表其他系統的固定狀態。
- 不得將密碼、Token、OTP 驗證碼、秘密金鑰或可登入使用者帳號的 QR Code 記錄在手冊或截圖中。
