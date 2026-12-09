---
number: "3.15"
title: "移除運算主機"
status: outline
---

# 3.15. 移除運算主機

## 本節目的

說明如何將一台運算主機從 AcroFlex 叢集中移除，並核對剩餘主機與工作負載狀態。

## 前置條件

- 確認目標為運算主機，記錄主機名稱、管理 IP 與叢集通訊 IP。
- 依維護計畫處理該主機的虛擬機與相關工作，確認剩餘資源足以承接工作負載。
- 線上的運算主機須先切換至維護模式。程式也允許對離線主機顯示移除動作，離線時應先確認原因並依維護程序判斷是否移除。

## 操作綱要

1. 從 AcroFlex Client 左側開啟「基礎架構」，展開超融合主機雲樹，選取「運算主機」。
2. 核對主機清單、連線狀態與執行中的虛擬機數，點選目標主機名稱。
3. 在個別主機頁核對基本資訊，展開頁首「動作」，確認「移除主機」是否可選。
4. 若主機仍在線且處於一般模式，選取「動作」→「設成維護模式」並在對話框確認。等主機狀態顯示「可維護」後，再開啟「動作」。
5. 點選「移除主機」，核對確認對話框中的主機名稱，再按「移除主機」送出。
6. 看到成功訊息後，回到「運算主機」清單，確認該主機已從清單移除，並檢查剩餘主機及相關工作負載。

## 素材對照

- 圖 3.15-1，移除前主機清單與目標主機連結，見 `assets/screenshots/3.14-compute-host-list.jpg`。
- 圖 3.15-2，個別主機頁的「動作」選單，見 `assets/screenshots/3.14-remove-host-action-menu.jpg`。畫面中的主機正常連線，「移除主機」尚未開放。
- 圖 3.15-3 至 3.14-6，依序為維護模式確認、切換命令已送出、移除選項已啟用、最終移除確認對話框。
- 待擷取，移除完成後的主機清單與成功訊息。

## 程式碼依據

- 前端條件與確認流程見 `Project_Source_Code/AcroFlexAdmin/apps/web/src/features/san/nodeActionRules.ts` 與 `components/useSanNodeActions.ts`。
- 底層檢查與移除流程見 `Project_Source_Code/AcroFlex_Bottom/cluster_util.sh` 的 `cluster_computingNode_del_check` 與 `cluster_computingNode_del`。
