---
number: "5.5"
title: "上傳作業系統ISO檔案"
status: outline
---

# 5.5. 上傳作業系統ISO檔案

## 本節目的

整理「上傳作業系統ISO檔案」的用途、操作前檢查及完成後驗證方式。

## 讀者

AcroFlex 管理員與負責虛擬機器、桌面或基礎架構維運的人員。

## 內容綱要

- 透過AcroFlex系統內建的Samba服務上傳
- 可以透過VMS IP或超融合主機的IP連接Samba服務
- 規劃稿列出的預設登入帳號為 `manager`；密碼由管理員安全提供，手冊與截圖不記錄密碼。
- ISO檔案上傳到ISO目錄下，AcroFlex管理系統就可以直接取用

## 操作流程

1. 向管理員取得核准的 Samba 主機、分享名稱與登入資訊。
2. 在 Windows 檔案總管輸入 UNC 路徑（例如 `\\<VMS-IP>\manager` 或 `\\<AcroCube-IP>\manager`），並登入分享。
3. 將 ISO 複製到 `manager\ISO` 目錄，確認複製完成及檔案大小；有提供雜湊時一併核對。
4. 重新開啟 AcroFlex ISO 清單確認檔案可選，再於核准的測試 VM 掛載並檢查媒體可讀。

## 圖片規劃

- 流程概念示意圖（assets/images/5.5-iso-test-flow.jpg），不是產品介面截圖或測試結果證據。
- ISO 測試檔已上傳並完成大小／SHA-256 比對；檔案總管已拍到 Samba 分享的 `ISO` 目錄、完整檔名與檔案大小（assets/screenshots/5.5-02-samba-iso-directory-20261201.jpg），AcroFlex 建立表單的 CD-ROM 也可選取該 ISO（assets/screenshots/5.5-01-iso-in-create-form-20261201.jpg）。當次複製進度與 VM 掛載／讀取結果的實機畫面仍待補；截圖不得顯示密碼。

## 注意事項與限制

Samba 連線位置、分享名稱與帳號權限須以實際環境為準；不要把密碼寫入文件或截圖。

本節操作入口及送出後結果須在測試環境實際走完並核對後，才可標記為定稿。
