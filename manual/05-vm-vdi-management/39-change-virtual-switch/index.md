---
number: "5.39"
title: "修改已經存在網路卡連接的虛擬交換機"
status: outline
---

# 5.39. 修改已經存在網路卡連接的虛擬交換機

## 本節目的

整理「修改已經存在網路卡連接的虛擬交換機」的用途、操作前檢查及完成後驗證方式。

## 讀者

AcroFlex 管理員與負責虛擬機器、桌面或基礎架構維運的人員。

## 內容綱要

- 將已經存在的網路卡連接的虛擬交換機換成另一台虛擬交換機

## 操作流程

1. 核對 VM、網卡 MAC、目前 vSwitch 及目的 vSwitch 的 VLAN／路由／防火牆政策。
2. 在網卡清單選目標列「修改」，在虛擬交換器欄選定目的網路。
3. 依目的網路規劃核對 Guest OS 的位址、閘道與 DNS 設定，並準備替代管理連線後送出；實際連線影響須在變更後驗證。
4. 回清單核對新 vSwitch，並從 Guest OS 與網路監控點測試連通性。

## 圖片規劃

- Office 既有網卡的「修改網路卡」視窗展開虛擬交換器選單，顯示 vSwitch1_VLAN0、vSwitch2_VLAN0、vSwitch3_VLAN0；目前值為 vSwitch1_VLAN0。（assets/screenshots/5.39-01-existing-nic-vswitch-options-20261202.jpg）
- 在同一視窗選取 vSwitch2_VLAN0 後、尚未按「確認」的畫面；隨後按「取消」，既有網卡仍連接 vSwitch1_VLAN0。（assets/screenshots/5.39-02-vswitch2-selected-not-submitted-20261202.jpg）

## 注意事項與限制

更換 vSwitch 可能改變 VLAN、閘道或連線；先確認目的網路設定。

本節操作入口及送出後結果須在測試環境實際走完並核對後，才可標記為定稿。
