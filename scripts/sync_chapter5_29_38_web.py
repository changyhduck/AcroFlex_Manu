"""Sync chapter 5.29–5.38 Markdown into the existing manual website."""

from __future__ import annotations

import re

import sync_chapter5_web as sync


BEGIN = "  // BEGIN generated chapter 5.29–5.38\n"
END = "  // END generated chapter 5.29–5.38\n"

# Exact, reader-facing edits. The source content.md files retain their evidence notes.
sync.WEB_COPY.update(
    {
        "5.29": [
            (
                "管理介面程式碼列出 SATA、SCSI、VirtIO、IDE 匯流排；區塊大小選項為 16K 至 4M；預先配置可選無、僅中繼資料、完整配置或完整配置並寫零。容量欄依所選位置顯示可用容量上限，送出前確認新磁碟容量大於 0 且不超過可用空間；本次未驗證超限時的後端處理。這些是目前程式碼中的表單選項，部署版本仍應在操作前核對。本次畫面顯示尚未選位置、容量 0 GB、VirtIO、128K、預先配置無，並提示沒有可匯入磁碟；沒有建立磁碟。",
                "目前表單提供 SATA、SCSI、VirtIO、IDE 匯流排；區塊大小範圍為 16K 至 4M；空間預先配置可選無、僅中繼資料、完整或完整清零。容量欄依所選位置限制可用容量；送出前確認容量大於 0 且不超過可用空間。選項與限制請以目前部署畫面為準。範例畫面尚未選位置、容量為 0 GB，因此建立按鈕停用。",
            ),
        ],
        "5.30": [
            (
                "本次在產品頁開啟資料磁碟 hde 的刪除確認視窗，文字為「要刪除『hde』嗎？」；已按「取消」，未送出刪除。前端程式在確認後會呼叫該 VM 的磁碟刪除 API。僅憑確認畫面無法判定後端映像會保留或永久刪除，正式操作前須依環境管理規範確認資料去向。刪除會中斷資料存取，切勿以開機磁碟進行測試。",
                "確認視窗會顯示目標磁碟名稱，例如「要刪除『hde』嗎？」。選擇「確認刪除」會送出刪除要求；此畫面無法判定後端映像是否保留。操作前須依環境管理規範確認資料去向，備份資料並避免選到開機磁碟。範例畫面在確認視窗選擇了「取消」。",
            ),
        ],
        "5.31": [
            (
                "規劃稿指出映像存放於管理員提供的 `manager/image` 位置，且可能已含資料；",
                "本次部署的映像存放於管理員提供的 `manager/image` 位置，且可能已含資料；",
            ),
            (
                "本次 Chrome 畫面已列出",
                "範例畫面列出",
            ),
        ],
        "5.32": [
            (
                "管理介面程式碼會把容量欄位的最小值設為該磁碟目前容量，表單不允許縮小。",
                "目前表單的容量下限為磁碟現有容量，不允許在此縮小。",
            ),
        ],
        "5.33": [
            (
                "目前程式碼列出的選項",
                "設定選項",
            ),
            (
                "本次產品下拉可見 SATA、SCSI、VirtIO、IDE，未見規劃稿提及的 SAS。",
                "目前產品下拉提供 SATA、SCSI、VirtIO、IDE，沒有 SAS。",
            ),
            (
                "第五章規劃稿列 IDE、SATA、SAS、SCSI、VirtIO；本次產品下拉實際可見 SATA、SCSI、VirtIO、IDE，沒有 SAS。",
                "目前下拉提供 SATA、SCSI、VirtIO、IDE，沒有 SAS。",
            ),
            (
                "目前管理介面程式碼列出的 SCSI 設定如下；本次產品截圖只確認兩欄可見且目前為自動，其他選項與位址範圍尚未在產品頁展開驗證。",
                "選用 SCSI 時，表單會顯示型號與位址單元，初始值均為「自動」。下表列出目前版本的設定範圍；實際可選項目仍以部署介面為準。",
            ),
            (
                "以上選項範圍來自目前管理介面程式碼，仍須依登入產品版本確認。",
                "設定範圍可能隨產品版本變動，操作時應核對目前選單。",
            ),
        ],
        "5.34": [
            (
                "本次 Office 雲主機的 hda 開機磁碟目前選為「無」。",
                "範例中的 Office 雲主機 hda 開機磁碟目前選為「無」。",
            ),
        ],
        "5.35": [
            (
                "本次畫面預選「資料磁碟」，即使來源是開機磁碟也不可沿用預選值；",
                "範例畫面預選「資料磁碟」，即使來源是開機磁碟也不可沿用預選值；",
            ),
            (
                "前端流程分兩步：選目的 VM，再選目的端開機／資料磁碟類型，最後按「確認移動」。本次以來源開機磁碟 hda 檢視表單，目的 VM 預選 Office，第二步的類型卻預選「資料磁碟」；這些預選只是畫面當時的值，不代表正確目標。程式會向來源 VM 的磁碟變更 API 傳送來源磁碟、目的 VM 與目標磁碟類型；單靠介面程式碼無法確認後端的資料搬移方式與失敗復原行為。操作前先備份並安排維護窗口，完成後檢查來源及目的端。",
                "移動流程分兩步：選目的 VM，再選目的端的開機／資料磁碟類型。範例以來源開機磁碟 hda 開啟表單，目的 VM 預選 Office，第二步卻預選「資料磁碟」；預選值不代表正確目標。介面沒有說明後端資料搬移及失敗時的復原方式；操作前先備份、安排維護窗口並核對兩端磁碟，完成後檢查來源及目的端。",
            ),
        ],
        "5.37": [
            (
                "本次在關機中的 Office 雲主機實測，",
                "在關機中的 Office 雲主機，",
            ),
            (
                "管理介面程式碼的執行中／暫停 VM 精簡修改表單仍顯示刪除按鈕；",
                "執行中／暫停 VM 的精簡修改表單也可能顯示刪除按鈕；",
            ),
        ],
        "5.38": [
            (
                "本次在 Chrome 的既有網卡「修改網路卡」視窗確認，",
                "既有網卡的「修改網路卡」視窗中，",
            ),
            (
                "管理介面程式碼的執行中／暫停 VM 精簡表單隱藏既有網卡「修改」按鈕。",
                "執行中／暫停 VM 的精簡表單沒有既有網卡「修改」按鈕。",
            ),
            (
                "管理介面程式碼提供 100、1,000、10,000 Mb/s 選項；",
                "目前選單提供 100、1,000、10,000 Mb/s；",
            ),
        ],
    }
)


def main() -> None:
    directories = sorted(
        (item for item in sync.MANUAL.iterdir() if item.is_dir() and re.match(r"^(2[9]|3[0-8])-", item.name)),
        key=lambda item: int(item.name.split("-", 1)[0]),
    )
    if len(directories) != 10:
        raise ValueError(f"Expected 10 chapter directories, found {len(directories)}")
    entries = "".join(sync.chapter(directory) for directory in directories)
    script = sync.APP.read_text(encoding="utf-8")
    if BEGIN in script:
        before, remainder = script.split(BEGIN, 1)
        _, after = remainder.split(END, 1)
        script = before + after
    marker = '  { id: "6", number: "6.",'
    if script.count(marker) != 1:
        raise ValueError("Could not locate chapter 6 boundary")
    sync.APP.write_text(script.replace(marker, BEGIN + entries + END + marker), encoding="utf-8")
    print(f"Synced {len(directories)} chapters into {sync.APP.relative_to(sync.ROOT)}")


if __name__ == "__main__":
    main()
