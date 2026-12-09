---
number: "1"
title: "AcroCube 超融合主機說明"
status: draft
source: index.md
---

# 1. AcroCube 超融合主機說明

AcroCube 是瑞紅科技（AcroRed）提供的超融合主機硬體。AcroFlex 系統可由一台或多台 AcroCube 主機組成。本章先比較三款主機的儲存架構，再依系列介紹硬體配置與安裝重點。

## 型號比較

| 型號 | 儲存架構 | 資料磁碟機 | SSD 快取 | I/O 特性 |
| --- | --- | --- | --- | --- |
| AHC-F3000 | All-Flash | 全部為 SSD | 無 | 適合需要高速 I/O 的應用。 |
| AHC-F2100 | HDD | 全部為 HDD | 無 | 由 HDD 提供資料存取。 |
| AHC-F2200 | Hybrid | 全部為 HDD | 使用 SSD 作為快取 | 以 SSD 快取加速 I/O。在快取能有效發揮作用的工作負載下，效能可接近 AHC-F3000。 |

AHC-F2100 與 AHC-F2200 都屬於 AHC-F2000 系列。兩款都使用 HDD 作為資料磁碟機，其中 AHC-F2200 另外配置 SSD 快取。比較 I/O 效能時，應一併考量實際工作負載與快取使用情況。

## 章節導覽

- [1.1 AHC-F3000 系列主機介紹](01-ahc-f3000/content.md)
- [1.2 AHC-F2000 系列主機介紹](02-ahc-f2000/content.md)
