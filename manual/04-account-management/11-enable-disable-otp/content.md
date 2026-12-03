---
number: "4.11"
title: "啟用／停用使用者 OTP"
status: draft
source: index.md
---

# 4.11. 啟用／停用使用者 OTP

## 用途與前置條件

此設定切換個別使用者的 OTP 狀態。本節以專用測試帳號示範啟用及停用；操作前先核對帳號名稱與目前設定值。若部署另有系統整體 OTP 開關，請依該環境的管理程序確認；本次只驗證個別帳號設定，未核實全域開關或登入驗證要求。

![操作前專用測試帳號摘要顯示 OTP 否](assets/screenshots/4.11-01-otp-off-before.jpg)

圖 4.11-1　操作前測試帳號摘要顯示 OTP 為「否」。這是帳號設定值，不是登入驗證結果。

## 啟用 OTP

1. 在目標帳號摘要按「動作」>「安全性／原則」>「啟用 OTP」。
2. 閱讀確認視窗，核對操作對象後按「啟用」。
3. 重新讀取摘要，確認 OTP 顯示「是」。

![安全性原則選單列出啟用與停用 OTP](assets/screenshots/4.11-02-security-menu.jpg)

圖 4.11-2　使用者摘要中的「安全性／原則」選單；啟用與停用 OTP 是個別命令。

![啟用 OTP 確認視窗](assets/screenshots/4.11-03-enable-confirmation.jpg)

圖 4.11-3　確認視窗詢問是否為已選使用者啟用 OTP。

![測試帳號摘要顯示 OTP 是](assets/screenshots/4.11-04-otp-on.jpg)

圖 4.11-4　啟用後 OTP 顯示「是」。此值是帳號設定，不是驗證成功紀錄。

## 停用 OTP

1. 在同一帳號選「停用 OTP」。
2. 閱讀確認視窗，核對帳號後按「停用」。
3. 重新讀取摘要，確認 OTP 顯示「否」。

![停用 OTP 確認視窗](assets/screenshots/4.11-05-disable-confirmation.jpg)

圖 4.11-5　停用前的確認提示。本次測試操作後，專用帳號 OTP 已恢復為「否」。

![測試帳號摘要顯示 OTP 否](assets/screenshots/4.11-06-otp-off-again.jpg)

圖 4.11-6　停用後 OTP 顯示「否」。

## 注意事項

- 本節沒有拍攝或記錄 QR Code、秘密金鑰或一次性驗證碼。
- 個別帳號的 OTP 狀態與系統整體 OTP 設定不同；登入要求仍須依實際部署設定及核准的登入測試驗證。
