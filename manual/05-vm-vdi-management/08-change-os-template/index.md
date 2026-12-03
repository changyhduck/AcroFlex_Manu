---
number: "5.8"
title: "變更雲主機之作業系統範本"
status: outline
---

# 5.8. 變更雲主機之作業系統範本

## 本節目的

整理「變更雲主機之作業系統範本」的用途、操作前檢查及完成後驗證方式。

## 讀者

AcroFlex 管理員與負責虛擬機器、桌面或基礎架構維運的人員。

## 內容綱要

- 選取與 Guest OS 相符的範本；規劃稿提到 `default`／`Unknow`。本次清單搜尋 `Default` 無結果，搜尋 `Unknown` 有「未知」及多種 OS 專屬項目；選項效果尚未確認。

## 操作流程

1. 核對目標雲主機名稱、Guest OS 版本／架構、目前範本及維護安排。
2. 在「修改」→「桌面設定」查看「作業系統範本」目前值；現有截圖顯示 `Microsoft Windows 10`。
3. 點「更改樣板」查看並搜尋實際清單，按 OS 名稱及版本核對；目前值 `Microsoft Windows 10` 已在清單中確認。
4. 若無明確相符項目，停止並向平台管理員確認支援範圍、影響及回復方式；不要只依規劃稿選 `Default`／`Unknown`。
5. 提交前檢查整份修改表單，之後核對摘要與 Guest OS 啟動及必要裝置。

## 圖片規劃

- 範本清單搜尋 `Microsoft Windows 10`，同名項目已選取。（assets/screenshots/5.8-01-current-template-picker-20261201.jpg）
- 搜尋 `Default` 沒有符合項目。（assets/screenshots/5.8-02-default-search-20261201.jpg）
- 搜尋 `Unknown` 的上段與下段。（assets/screenshots/5.8-03-unknown-search-20261201.jpg；assets/screenshots/5.8-04-unknown-search-lower-20261201.jpg）

## 注意事項與限制

範本清單已開啟；本次 `Default` 搜尋無結果，`Unknown` 搜尋出現「未知」及多種 OS 項目。各選項用途、提交後行為及 Guest OS 相容性仍待確認。提交前檢查整份修改表單，避免連帶送出其他欄位變更。

本節操作入口及送出後結果須在測試環境實際走完並核對後，才可標記為定稿。
