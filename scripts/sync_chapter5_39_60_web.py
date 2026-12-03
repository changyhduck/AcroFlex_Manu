"""Render chapter 5.39–5.60 from content.md into the existing manual site."""

from __future__ import annotations

import json
import re
import unicodedata

import sync_chapter5_web as sync


BEGIN = "  // BEGIN generated chapter 5.39–5.60\n"
END = "  // END generated chapter 5.39–5.60\n"

# Reader-facing wording only. Source content.md remains the evidence record.
WEB_COPY: dict[str, list[tuple[str, str]]] = {
    "5.39": [
        ("管理介面程式碼的執行中／暫停 VM 精簡表單隱藏既有網卡「修改」按鈕。",
         "執行中／暫停 VM 的精簡表單沒有既有網卡「修改」按鈕。"),
    ],
    "5.40": [
        ("管理介面程式碼的執行中／暫停 VM 精簡表單隱藏既有網卡「修改」按鈕。",
         "執行中／暫停 VM 的精簡表單沒有既有網卡「修改」按鈕。"),
    ],
    "5.41": [
        ("AcroCube 上的 USB 裝置可依產品支援條件直通給 VM，規劃稿以 KeyPro 硬體鎖為例。",
         "AcroCube 上的 USB 裝置可依產品支援條件直通給 VM；KeyPro 硬體鎖是其中一種情境。"),
        ("依第五章規劃稿，一般 USB 直通裝置需與 VM 位於同一 AcroCube；",
         "一般 USB 直通裝置需與 VM 位於同一 AcroCube；"),
        ("本次畫面列出 QEMU USB Tablet（廠商 ID 0627、裝置 ID 0001，主機位置 2,3），綁定欄為否；並非使用者的硬體鎖，本次未按綁定。規劃稿指出一般直通裝置需與 VM 所在主機一致；瑞紅科技官方雲計算說明另表示 KeyPro 支援動態移轉與容錯移轉時無需重新插拔。",
         "範例畫面列出 QEMU USB Tablet（廠商 ID 0627、裝置 ID 0001，主機位置 2,3），綁定欄為否；這不是硬體鎖，圖中也未執行綁定。一般直通裝置需與 VM 所在主機一致；瑞紅科技官方雲計算說明另表示 KeyPro 支援動態移轉與容錯移轉時無需重新插拔。"),
        ("（[官方雲計算說明](https://www.acrored.com/cloud_computing.html)，查閱日期：2026-12-01）",
         "（[官方雲計算說明](https://www.acrored.com/cloud_computing.html)）"),
    ],
    "5.44": [
        ("介面程式碼以 `OrgVds.xml` 或 `UserVds.xml` 匯出 XML，並在沒有資料時提示無資料可匯出。",
         "依列表類型，匯出檔名為 `OrgVds.xml` 或 `UserVds.xml`；沒有資料時，介面會提示無資料可匯出。"),
        ("本次僅擷取到「匯出列表」選單入口，沒有執行下載。現有管理介面程式碼將組織雲主機列表匯出為 `OrgVds.xml`，使用者雲主機列表匯出為 `UserVds.xml`；匯出格式與可用列表範圍仍須依實際部署畫面核對。",
         "圖中顯示「匯出列表」選單入口，未呈現下載結果。組織雲主機列表的匯出檔名為 `OrgVds.xml`，使用者雲主機列表為 `UserVds.xml`；匯出格式與可用範圍以目前部署介面為準。"),
    ],
    "5.46": [
        ("目前管理介面程式碼顯示確認會直接送出覆寫動作。",
         "按「確認」會送出覆寫動作。"),
    ],
    "5.47": [
        ("依目前管理介面程式碼無法開始複製。",
         "無法開始複製。"),
        ("目前管理介面程式碼依來源 VM 名稱及各使用者帳號建立副本名稱，未提供手動設定新名稱或資源配置的欄位。",
         "目前表單依來源 VM 名稱及各使用者帳號建立副本名稱，沒有手動設定新名稱或資源配置的欄位。"),
    ],
    "5.51": [
        ("目前管理介面程式碼顯示，選取後會直接送出變更，沒有額外確認視窗；",
         "選取後會直接送出變更，沒有額外確認視窗；"),
        ("依目前管理介面程式碼，「開機」動作會停用；",
         "「開機」動作會停用；"),
        ("設定變更結果尚未在產品環境實測。", ""),
    ],
}


def reader_copy(number: str, markdown: str) -> str:
    for original, replacement in WEB_COPY.get(number, []):
        if markdown.count(original) != 1:
            raise ValueError(f"Copy edit no longer matches {number}: {original}")
        markdown = markdown.replace(original, replacement)
    return markdown


def chapter(directory) -> str:
    source = (directory / "content.md").read_text(encoding="utf-8")
    frontmatter, markdown = source.split("---", 2)[1:]
    number = re.search(r'^number: "([^"]+)"$', frontmatter, re.M).group(1)
    title = re.search(r'^title: "([^"]+)"$', frontmatter, re.M).group(1)
    expected = directory.name.split("-", 1)[0]
    if number != f"5.{int(expected)}":
        raise ValueError(f"Directory and number disagree: {directory}")
    heading = re.search(r"^# (.*)$", markdown, re.M).group(1)
    if not heading.startswith(f"{number}. "):
        raise ValueError(f"Frontmatter and heading disagree: {directory}")
    heading_title = heading[len(number) + 2:]
    normalize = lambda value: re.sub(r"\s+", "", unicodedata.normalize("NFKC", value))
    if normalize(title) != normalize(heading_title):
        raise ValueError(f"Frontmatter and heading disagree: {directory}")
    title = heading_title  # Reader-facing spacing and punctuation from the chapter heading.
    markdown = reader_copy(number, markdown)
    lead_match = re.search(r"^## [^\n]+\n+([^\n]+)", markdown, re.M)
    if not lead_match:
        raise ValueError(f"No lead paragraph: {directory}")
    lead = lead_match.group(1).strip()
    lead = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", lead).replace("`", "").replace("**", "")
    lead = lead.split("。", 1)[0].rstrip("；") + "。"
    body = sync.render(markdown, directory)
    keywords = f"{title} 雲主機 雲桌面 種子桌面 VM VDI {number}"
    return (
        "  {\n"
        f"    id: {json.dumps(number, ensure_ascii=False)}, number: {json.dumps(number + '.', ensure_ascii=False)}, "
        f"title: {json.dumps(title, ensure_ascii=False)}, level: 2,\n"
        f"    keywords: {json.dumps(keywords, ensure_ascii=False)},\n"
        f"    lead: {json.dumps(lead, ensure_ascii=False)},\n"
        f"    body: {json.dumps(body, ensure_ascii=False)},\n"
        "  },\n"
    )


def main() -> None:
    directories = sorted(
        (d for d in sync.MANUAL.iterdir() if d.is_dir() and re.match(r"^(?:3[9]|[45]\d|60)-", d.name)),
        key=lambda d: int(d.name.split("-", 1)[0]),
    )
    if [int(d.name.split("-", 1)[0]) for d in directories] != list(range(39, 61)):
        raise ValueError("Expected all directories 5.39–5.60")
    entries = "".join(chapter(d) for d in directories)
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
