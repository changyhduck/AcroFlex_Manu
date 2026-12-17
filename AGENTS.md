# AcroFlex 使用手冊

## 閱讀器與發行

- 獨立手冊和 NewAcroFlexAdmin 文件中心共用 `assets/reader-core.js`。全手冊搜尋、章內搜尋、反白、上下筆定位與章節導覽的共用邏輯都在這裡維護。保留 `index.html` 直接從本機檔案開啟的能力。
- 章節資料和動態補充內容在 `assets/app.js` 維護。建立索引和匯出 manifest 前先套用補充內容，避免搜尋和畫面各用一份資料。
- 新增閱讀功能時更新核心的 `readerVersion`、`capabilities`、文件中心的介面與 `scripts/manual-reader-contract.json`。在前端的 `scripts/tests/manualParity.spec.ts` 加入同名測試，讓兩個入口都執行。
- 變更手冊後執行 `python3 scripts/build_publish.py`，連同更新後的 `Publish/` 一起提交。勿直接編輯發行檔。第 9 章在發行版導覽列隱藏，仍須可透過搜尋和連結開啟。
- 在相鄰的 `NewAcroFlexAdmin/` 執行 `npm run test:document-preview` 和 `npm run test:manual-parity`。文件中心和獨立手冊須從同一次建置的 `dist` 一起部署。
