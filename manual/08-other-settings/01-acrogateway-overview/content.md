---
number: "8.1"
title: "AcroGateway說明"
status: draft
source: index.md
---

# 8.1. AcroGateway說明

AcroGateway 是在 AcroFlex 上執行的虛擬機器，提供防火牆與 IP 分享功能。它以外部及內部的虛擬交換器連接兩側網路。管理員可在 AcroFlex Client 管理閘道電源、網路與服務設定。

## 外部網路與內部網路

| 介面 | 用途 |
| --- | --- |
| **外部設定** | 連接上游網路，作用類似 IP 分享器的 WAN。設定包括外部 IP、遮罩、上游閘道和 DNS。 |
| **內部設定** | 連接雲主機或雲桌面的內部網路，作用類似 LAN。設定內部 IP 及遮罩後，可依部署需求在這個網路使用 AcroGateway 的 DHCP。 |

在 AcroFlex Client 選 **其它 → AcroGateway**，按閘道名稱開啟詳情。以 [8.3 建立的 `Manual-GW-8`](../03-create-acrogateway/content.md) 為例，外部交換器為 `vSwitch1_VLAN0`，內部為 `vSwitch3_VLAN0`。**主機狀態** 表示虛擬機的電源狀態。確認主機開機且 **服務狀態** 為「就緒」後，才能修改閘道的網路設定。

![Manual-GW-8 詳情顯示服務未就緒、主機關機及外部交換器](assets/screenshots/8.1-01-gateway-overview.jpg)

圖 8.1-1　新建立的 `Manual-GW-8` 已可查看詳情。此時主機為「關機」、服務「未就緒」。圖中顯示外部交換器，向下捲動可查內部交換器。

## 安全連線如何使用 AcroGateway

受 AcroFlex 安全連線管理的對外 RDP 連線，需先由使用者通過網頁或 AcroViewer 認證。依第八章規劃，AcroFlex 會管理這條連線所需的防火牆規則，並以登入時的來源 IP 限定該用戶端。流量由外部服務位址與埠號進入，再轉送到對應的內部雲主機或雲桌面。是否適用此機制，須核對目標位址、轉送配置與部署的安全連線條件。

從 [8.2 AcroGateway列表說明](../02-acrogateway-list/content.md) 選取閘道，按 [8.3](../03-create-acrogateway/content.md) 的步驟建立，再依 [8.4 開機](../04-start-acrogateway/content.md)。確認服務就緒後，依 [8.5 閘道 IP](../05-edit-acrogateway-ip/content.md)、[8.6 DHCP](../06-edit-acrogateway-dhcp/content.md) 與 [8.7 轉送埠號](../07-edit-acrogateway-port-forwarding/content.md) 完成所需設定。外部 RDP 的認證和實際防火牆規則行為未以此畫面驗證。
