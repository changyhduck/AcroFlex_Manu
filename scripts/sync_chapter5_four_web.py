"""Sync the four evidenced cloud-desktop chapters into the local manual site."""

from __future__ import annotations

import json
import re

import sync_chapter5_web as sync


CHAPTERS = {
    "5.66": ("66-propagate-seed-to-desktops", "5.67", "更新雲桌面 複寫雲桌面 種子桌面 衍生桌面"),
    "5.74": ("74-graceful-shutdown-cloud-desktop", "5.76", "關機 正常關機 電源 Guest OS"),
    "5.75": ("75-force-poweroff-cloud-desktop", "5.76", "斷電 強制關閉 電源 資料風險"),
    "5.104": ("104-enable-disable-cloud-desktop", "5.105", "啟用 停用 安全性 原則 開機限制"),
}


def replace_once(source: str, old: str, new: str) -> str:
    if source.count(old) != 1:
        raise ValueError(f"Expected exactly one copy edit: {old[:55]}")
    return source.replace(old, new)


def reader_copy(number: str, markdown: str) -> str:
    if number == "5.66":
        markdown = replace_once(
            markdown,
            "本節說明在種子桌面更新後，如何檢查「更新雲桌面」入口並規劃將新版內容套用至衍生雲桌面。**建立或覆寫種子，不代表既有雲桌面已更新。**目前測試環境未能使更新命令啟用，因此以下送出與結果驗證步驟仍待實機確認。",
            "種子桌面更新後，可在其動作選單檢查「更新雲桌面」入口。**建立或覆寫種子，不代表既有雲桌面已更新。**若更新命令停用，不要把衍生桌面視為已套用新版內容。",
        )
        markdown = replace_once(
            markdown,
            "## 本次驗證限制\n\n- 2026 年 12 月 3 日在指定測試環境檢查 `Office_Seed` 時，已有一台衍生桌面，更新命令仍停用；未能取得更新確認視窗、批次工作與成功／失敗明細。\n- 入口啟用條件、更新時是否必須關機、版本比對方式、私有磁碟影響與失敗後重試／回復方式，均待取得可操作的實機流程後確認。\n- 圖 5.66-1 與圖 5.66-2 來自不同種子及操作時間，只用於說明選單狀態，不視為同一次更新的前後結果。\n",
            "",
        )
        markdown = markdown.replace("另一個實機畫面中的", "圖中的").replace("本次測試環境的", "範例中的")
    elif number == "5.74":
        markdown = replace_once(
            markdown,
            "本次為 2026 年 12 月 3 日的測試結果；後續依 5.75 在該測試桌面執行斷電，不能把斷電後的「關機」狀態當作正常關機結果。正常關機可能受客體系統或應用程式回應影響；如未完成，先查明狀態並依現場程序處理，不要自動改用斷電。客體系統正常結束與下次啟動後資料完整性，本次均未驗證。",
            "正常關機可能受客體系統或應用程式回應影響；若狀態未變為「關機」，先查明原因並依現場程序處理，不要自動改用斷電。需要檢查資料完整性時，應於下次啟動後另外驗證。",
        )
        markdown = markdown.replace("本次測試在關機命令回報成功後", "範例中關機命令回報成功後").replace("本次測試送出關機後", "範例中送出關機後")
    elif number == "5.75":
        markdown = replace_once(
            markdown,
            "本次測試已確認管理介面的關機狀態，未驗證客體系統檔案系統、應用服務及私有磁碟資料。正式作業須在下次啟動後完成這些檢查，並記錄異常與修復需求。若斷電命令回報成功但狀態仍是「開機」，先檢查背景工作與管理記錄，不要反覆送出命令。測試畫面中的桌面名稱與狀態僅代表當次環境。",
            "斷電後的管理介面「關機」狀態，不能證明客體系統檔案系統、應用服務及私有磁碟資料完整。下次啟動後應完成這些檢查，並記錄異常與修復需求。若斷電命令回報成功但狀態仍是「開機」，先檢查背景工作與管理記錄，不要反覆送出命令。",
        )
        markdown = markdown.replace("本次介面只顯示", "範例畫面只顯示").replace("本次測試在斷電命令回報成功後", "範例中斷電命令回報成功後").replace("本次測試的 `VD7962827627980`", "範例桌面 `VD7962827627980`")
    elif number == "5.104":
        markdown = replace_once(
            markdown,
            "本節說明雲桌面的「啟用」標記如何切換，並與「狀態」及「連線狀態」區分。**停用不是關機或斷電命令。**本次使用已關機的測試桌面驗證標記變化；對執行中桌面及既有使用者連線的影響尚待實測。",
            "雲桌面的「啟用」標記與電源「狀態」、使用者「連線狀態」分開顯示。**停用不是關機或斷電命令。**操作前先核對桌面目前的電源與連線狀態，並安排使用者通知。",
        )
        markdown = replace_once(markdown, "## 注意事項與待確認事項", "## 注意事項")
        markdown = replace_once(
            markdown,
            "- 已驗證關機桌面的開機入口在停用時不可操作、重新啟用後可操作；未驗證對已開機桌面、既有連線、使用者登入及背景工作的影響。\n",
            "- 對已開機桌面、既有連線、使用者登入及背景工作的影響，不能由關機桌面的畫面推定；在使用中桌面操作前，應先依現場程序確認影響。\n",
        )
        markdown = markdown.replace("本次測試按", "範例中按").replace("本次同樣直接送出", "範例中同樣直接送出")
        markdown = markdown.replace("本次測試桌面仍為", "範例桌面仍為").replace("本次訊息面板使用", "範例訊息面板使用")
    return markdown


def entry(number: str, directory_name: str, keywords: str) -> str:
    directory = sync.MANUAL / directory_name
    source = (directory / "content.md").read_text(encoding="utf-8")
    frontmatter, markdown = source.split("---", 2)[1:]
    title = re.search(r'^title: "([^"]+)"$', frontmatter, re.M).group(1)
    if re.search(r'^number: "([^"]+)"$', frontmatter, re.M).group(1) != number:
        raise ValueError(f"Number mismatch: {number}")
    if re.search(r"^# (.*)$", markdown, re.M).group(1) != f"{number}. {title}":
        raise ValueError(f"Heading mismatch: {number}")
    body = sync.render(reader_copy(number, markdown), directory)
    leads = {
        "5.66": "檢查種子桌面的更新入口，核對衍生桌面與更新結果。",
        "5.74": "向雲桌面送出正常關機要求，並確認電源狀態確實改變。",
        "5.75": "在正常關機未完成時評估風險，強制關閉雲桌面並驗證結果。",
        "5.104": "切換雲桌面的啟用狀態，並與電源及連線狀態分別判讀。",
    }
    return (
        "  {\n"
        f"    id: {json.dumps(number, ensure_ascii=False)}, number: {json.dumps(number + '.', ensure_ascii=False)}, "
        f"title: {json.dumps(title, ensure_ascii=False)}, level: 2,\n"
        f"    keywords: {json.dumps(keywords + ' ' + number, ensure_ascii=False)},\n"
        f"    lead: {json.dumps(leads[number], ensure_ascii=False)},\n"
        f"    body: {json.dumps(body, ensure_ascii=False)},\n"
        "  },\n"
    )


def main() -> None:
    script = sync.APP.read_text(encoding="utf-8")
    for number in CHAPTERS:
        begin = f"  // BEGIN generated chapter {number}\n"
        end = f"  // END generated chapter {number}\n"
        if begin in script or end in script:
            if script.count(begin) != 1 or script.count(end) != 1:
                raise ValueError(f"Incomplete marker pair: {number}")
            before, remainder = script.split(begin, 1)
            _, after = remainder.split(end, 1)
            script = before + after
        elif re.search(rf'\bid:\s*"{re.escape(number)}"', script):
            raise ValueError(f"Chapter already exists outside generated block: {number}")
    for number, (directory, next_id, keywords) in CHAPTERS.items():
        begin = f"  // BEGIN generated chapter {number}\n"
        end = f"  // END generated chapter {number}\n"
        pattern = rf'(?=  \{{\n    id: "{re.escape(next_id)}")'
        script, count = re.subn(pattern, lambda _: begin + entry(number, directory, keywords) + end, script, count=1)
        if count != 1:
            raise ValueError(f"Missing insertion point: {number}")
    sync.APP.write_text(script, encoding="utf-8")
    page = sync.ROOT / "index.html"
    html = page.read_text(encoding="utf-8")
    html, count = re.subn(r'assets/app\.js\?v=[^"\']+', "assets/app.js?v=5.104-20261203", html)
    if count != 1:
        raise ValueError("Could not update app.js cache key")
    page.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()
