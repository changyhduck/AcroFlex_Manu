# AcroFlex 使用手冊

## 閱讀器分工

- 獨立手冊和 NewAcroFlexAdmin 文件中心共用 `assets/reader-core.js`。全手冊搜尋、章內搜尋、反白、上下筆定位與章節導覽的共用邏輯都在這裡維護。保留 `index.html` 直接從本機檔案開啟的能力。
- 章節資料和動態補充內容在 `assets/app.js` 維護。建立索引和匯出 manifest 前先套用補充內容，避免搜尋和畫面各用一份資料。
- 禁止只在 `assets/app.js` 實作閱讀器互動功能。獨立手冊可在這裡綁定畫面事件、呼叫共用核心並呈現結果。搜尋、定位、切換章節等行為規則一律放在 `assets/reader-core.js`。
- 新增閱讀功能時更新核心的 `readerVersion`、`capabilities`、文件中心的介面與 `scripts/manual-reader-contract.json`。在前端的 `scripts/tests/manualParity.spec.ts` 加入同名測試，讓兩個入口都執行。

## 發行與雙入口驗證

- 變更手冊後執行 `python3 scripts/build_publish.py`，連同更新後的 `Publish/` 一起提交。勿直接編輯發行檔。第 9 章在發行版導覽列隱藏，仍須可透過搜尋和連結開啟。
- 修改既有行為或修正錯誤時，即使功能清單不變，也須在 `scripts/tests/manualParity.spec.ts` 確認已有測試涵蓋這次變更，缺少時補上。用相同操作驗證獨立手冊與文件中心的結果。
- 在相鄰的 `NewAcroFlexAdmin/` 執行 `npm run test:document-preview` 和 `npm run test:manual-parity`。文件中心和獨立手冊須從同一次建置的 `dist` 一起部署。

## 缺少前端專案時

1. 若位於 AcroWorkspace 且前端子模組尚未初始化，在 Workspace 根目錄執行 `git submodule update --init -- NewAcroFlexAdmin`。不要覆蓋已有的前端工作目錄。
2. 若只有手冊倉庫或無法取得前端，先完成手冊建置與獨立手冊驗證。交接時列出手冊版本或 commit、行為變更、重現步驟、預期結果、待修改的前端介面與契約，以及尚未執行的測試。
3. 明確標示「文件中心尚未驗證」。由具備兩個專案的維護者使用同一版 `Publish/` 完成前端調整及上述兩組測試。通過前不可宣稱兩邊已同步或單獨部署手冊。

## 更新 Workspace 子模組指標

1. 取得提交與推送授權後，先在各有變更的子專案提交並推送，確認遠端可取得已驗證的 commit。
2. 在 AcroWorkspace 根目錄核對各子模組的 `HEAD` 與本次交付的 commit。執行 `git add -- AcroFlex_Manu`，只有前端也有本次交付的變更時才執行 `git add -- NewAcroFlexAdmin`。
3. 用 `git diff --cached --submodule=short` 核對指標。執行 `git commit -m "chore(workspace): update manual reader revisions" -- AcroFlex_Manu`，若前端也有更新，將 `NewAcroFlexAdmin` 加在命令末尾。保留其他專案及既有暫存內容。
4. 推送 Workspace，確認遠端記錄的指標與已驗證的 commit 一致。若沒有 Workspace 或推送權限，交接時列出待更新的子模組與目標 commit。
