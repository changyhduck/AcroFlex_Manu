---
number: "8"
title: "其他設定"
status: outline
source: 第八章規劃.md
---

# 8. 其他設定

## 本章目的

規劃 AcroGateway 的建立、網路設定與生命週期管理，以及電子郵件通知、蜂鳴器、Syslog、SNMP、授權和用戶端版本的查看與設定。

## 讀者

AcroFlex 系統管理員，以及負責網路、告警、監控與授權的維運人員。

## 內容綱要

### AcroGateway

- [8.1 AcroGateway說明](01-acrogateway-overview/index.md)
- [8.2 AcroGateway列表說明](02-acrogateway-list/index.md)
- [8.3 新增一台AcroGateway(閘道)](03-create-acrogateway/index.md)
- [8.4 啟動一台AcroGateway](04-start-acrogateway/index.md)
- [8.5 修改閘道IP設定](05-edit-acrogateway-ip/index.md)
- [8.6 修改DHCP 設定](06-edit-acrogateway-dhcp/index.md)
- [8.7 修改轉送埠號設定](07-edit-acrogateway-port-forwarding/index.md)
- [8.8 修改AcroGateway的資源](08-edit-acrogateway-resources/index.md)
- [8.9 關閉一台AcroGateway](09-shut-down-acrogateway/index.md)
- [8.10 強制關閉一台AcroGateway](10-force-shut-down-acrogateway/index.md)
- [8.11 刪除一台AcroGateway](11-delete-acrogateway/index.md)

### 電子郵件通知

- [8.12 啟用電子郵件通知](12-enable-email-notifications/index.md)
- [8.13 停用電子郵件通知](13-disable-email-notifications/index.md)
- [8.14 清除電子郵件通知](14-clear-email-notification-settings/index.md)
- [8.15 發送測試電子郵件](15-send-test-email/index.md)
- [8.16 修改電子郵件通知](16-edit-email-notifications/index.md)

### 蜂鳴器與系統日誌

- [8.17 啟用/停用蜂鳴器](17-toggle-buzzer/index.md)
- [8.18 系統日誌(Syslog)列表說明](18-syslog-server-list/index.md)
- [8.19 新增系統日誌伺服器](19-add-syslog-server/index.md)
- [8.20 刪除系統日誌伺服器](20-delete-syslog-server/index.md)

### SNMP 與 SNMP Trap

- [8.21 設定SNMP](21-configure-snmp/index.md)
- [8.22 啟用SNMP Trap](22-enable-snmp-trap/index.md)
- [8.23 新增SNMP Trap](23-add-snmp-trap-target/index.md)
- [8.24 刪除SNMP Trap](24-delete-snmp-trap-target/index.md)

### 授權與用戶端版本

- [8.25 關於說明](25-about-acroflex-license/index.md)
- [8.26 升級授權](26-upgrade-license/index.md)
- [8.27 顯示AcroFlex 用戶端版本](27-show-acroflex-client-version/index.md)

## 操作流程

先讀 8.1–8.2 認識 AcroGateway 和列表。依 8.3 建立閘道，接著依 8.4 開機。確認主機已開機且服務就緒後，再依 8.5–8.7 設定 IP、DHCP 和轉送埠號。若需依 8.8 修改運算資源，先安排正常關機，修改後再開機查核。關機、強制關機及刪除見 8.9–8.11。

電子郵件通知見 8.12–8.16。蜂鳴器與 Syslog 見 8.17–8.20。SNMP 查詢與 Trap 通知見 8.21–8.24。授權與用戶端版本見 8.25–8.27。

## 注意事項與限制

- 8.5–8.7 的位址、遮罩、埠號及範圍是規劃稿指定的範例。實際環境應先核對交換機、位址配置與現有連線。
- 介面欄位、預設值、狀態與設定生效時點依各節的待確認事項實機核對。
- 通知、監控及授權畫面使用測試資料，憑證及授權金鑰的素材按各節規劃準備。
