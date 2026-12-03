---
number: "5.36"
title: "新增一張網路卡到雲主機"
status: outline
---

# 5.36. 新增一張網路卡到雲主機

## 本節目的

整理「新增一張網路卡到雲主機」的用途、操作前檢查及完成後驗證方式。

## 讀者

AcroFlex 管理員與負責虛擬機器、桌面或基礎架構維運的人員。

## 內容綱要

- 為雲主機新增一張網路卡

## 操作流程

1. 核對目標 VM、用途、VLAN／vSwitch 與網路安全需求；本次以關機中的 Office 為例，原有一張網卡。
2. 在「修改」→「網路卡設定」的「建立新網路卡」區選連線速度及虛擬交換器；本次選 1,000 Mb/s、vSwitch1_VLAN0，MAC 留空。
3. 按「+ 建立網路卡」後，訊息面板回報「網路卡已建立。」；清單與摘要新增第二張網卡，MAC 為 52:54:00:e1:2d:ba。
4. 雲主機開機後於 Guest OS 確認新介面、MAC、IP 與路由；本次尚未開機檢查。

## 圖片規劃

- 新增前 Office 摘要只有一張網卡。（assets/screenshots/5.36-01-office-one-nic-before-20261202.jpg）
- 建立表單選定速度及交換器，MAC 留空。（assets/screenshots/5.36-02-office-create-form-before-20261202.jpg）
- 成功訊息及表單內的兩張網卡。（assets/screenshots/5.36-03-office-created-two-nics-20261202.jpg）
- 摘要的兩張網卡。（assets/screenshots/5.36-04-office-two-nics-summary-20261202.jpg）

## 注意事項與限制

調整前記錄目前值並確認目標 VM；完成後核對設定及 VM 狀態。

已在平台完成新增與摘要核對；Guest OS 內的網路介面與連線未檢查，內容維持草稿。
