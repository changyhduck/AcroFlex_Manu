---
number: "8.3"
title: "新增一台AcroGateway(閘道)"
status: draft
source: index.md
---

# 8.3. 新增一台AcroGateway(閘道)

新增閘道前，先確認哪一個虛擬交換器連往上游，哪一個連往要由閘道服務的雲主機或雲桌面。表單以 `Manual-GW-8` 示範填寫，交換器名稱是本測試環境的範例。

## 填寫建立新閘道表單

1. 在 **其它 → AcroGateway** 的列表頁，選 **動作 → 建立新閘道**。
2. 填寫名稱與描述，再分別選擇外部及內部交換器。

| 欄位 | 填寫方式 |
| --- | --- |
| **閘道名稱** | 必填。此表單允許 3–20 字元，範例為 `Manual-GW-8`。使用便於在列表辨識的名稱。 |
| **描述** | 補充管理用途，最多 80 字元。範例為 `第八章閘道示範`。 |
| **外部網路** | 選擇連往上游的虛擬交換器，作用類似 WAN。範例為 `vSwitch1_VLAN0`。 |
| **內部網路** | 選擇受服務的內部虛擬交換器，作用類似 LAN。範例為 `vSwitch3_VLAN0`。啟用 DHCP 後，閘道在這個內部網路配發位址。 |

![建立新閘道的表單顯示名稱、描述及外部與內部網路](assets/screenshots/8.3-01-create-gateway.jpg)

圖 8.3-1　輸入 `Manual-GW-8` 與描述，核對兩個交換器的用途後按 **確認**。

## 核對建立結果及後續設定

1. 完成填寫後按 **確認**。回列表核對新名稱與描述，再按名稱查看詳情，確認 **虛擬交換器** 分別對應預定的外部和內部網路。
2. 依 [8.4 開機](../04-start-acrogateway/content.md)。確認 **主機狀態** 為「開機」且 **服務狀態** 為「就緒」後，再依 [8.5 設定閘道 IP](../05-edit-acrogateway-ip/content.md)、[8.6 設定 DHCP](../06-edit-acrogateway-dhcp/content.md) 及 [8.7 設定轉送埠號](../07-edit-acrogateway-port-forwarding/content.md) 完成網路配置。
3. 在安排的維護時段核對要使用的服務。列表出現新閘道可用來核對建立結果，轉送與位址配發須另確認。

![Manual-GW-8 建立後出現在 AcroGateway 列表，初始為關機和未就緒](assets/screenshots/8.3-02-gateway-created.jpg)

圖 8.3-2　建立成功後，列表已出現 `Manual-GW-8`，初始為「關機」及「未就緒」。按閘道名稱可核對已選擇的虛擬交換器。
