"""Sync the completed 7.1–7.3 drafts into the local manual website."""

from pathlib import Path
import json
import re

import sync_chapter5_web as web


ROOT = web.ROOT
MANUAL = ROOT / "manual" / "07-power-outage-protection"
BEGIN = "  // BEGIN generated chapters 7.1–7.3\n"
END = "  // END generated chapters 7.1–7.3\n"
CHAPTERS = {
    "7.1": (
        "01-power-outage-protection-overview",
        "停電防護 UPS USHA SNMP 市電 封存 復電 AcroCube 雲主機 雲桌面",
        "了解 UPS 停電通知、工作負載封存及復電後的檢查順序。",
    ),
    "7.2": (
        "02-configure-ups",
        "設定 UPS 不斷電系統 IP SNMP USHA 延遲時間 自動恢復 192.168.92.178",
        "設定不斷電系統 IP，核對延遲與自動恢復選項，確認設定已保存。",
    ),
    "7.3": (
        "03-check-power-outage-protection",
        "檢查 停電防護 UPS 電池狀態 剩餘電量 已供電時間 主機雲 192.168.92.178",
        "從停電防護與主機雲頁面核對 UPS 設定及當下狀態。",
    ),
}

COPY_EDITS = {
    "7.1": [
        ("本節說明規劃稿記載的處置順序與復電後檢查項目", "本節說明停電處置順序與復電後檢查項目"),
        ("規劃稿指定使用飛瑞 UPS 與 USHA 卡", "本節所述配置使用飛瑞 UPS 與 USHA 卡"),
        ("以下順序依第七章規劃稿整理；本次沒有進行實際斷電測試。", "以下為停電防護的處置順序。本例僅核對設定，未執行實際斷電測試。"),
        ("規劃稿描述系統繼續執行", "系統繼續執行"),
        ("畫面可確認已儲存的設定，不能單憑此圖推定停電封存與關機流程已在本次操作中執行。", "此摘要可確認已儲存的設定；停電封存與關機結果須另外驗證。"),
    ],
    "7.2": [
        ("本次依使用者要求不做實際停電測試。", "本例沒有執行實際停電測試。"),
    ],
    "7.3": [
        ("卡片寬度較窄，IP 與狀態文字在畫面中分行顯示。", ""),
    ],
}

LINKS = {
    "../02-configure-ups/content.md": "#7.2",
    "../03-check-power-outage-protection/content.md": "#7.3",
}


def chapter(number: str, directory_name: str, keywords: str, lead: str) -> str:
    directory = MANUAL / directory_name
    source = (directory / "content.md").read_text(encoding="utf-8")
    frontmatter, markdown = source.split("---", 2)[1:]
    source_number = re.search(r'^number: "([^"]+)"$', frontmatter, re.M).group(1)
    title = re.search(r'^title: "([^"]+)"$', frontmatter, re.M).group(1)
    if source_number != number or f"# {number}. {title}" not in markdown:
        raise ValueError(f"Chapter identification differs from source: {number}")

    for original, replacement in COPY_EDITS.get(number, []):
        if markdown.count(original) != 1:
            raise ValueError(f"Copy edit no longer matches {number}: {original}")
        markdown = markdown.replace(original, replacement, 1)
    for original, replacement in LINKS.items():
        markdown = markdown.replace(f"]({original})", f"]({replacement})")

    body = web.render(markdown, directory)
    body = body.replace(
        'class="figure-card manual-screenshot"',
        'class="figure-card manual-screenshot compact-screenshot"',
    )
    if body.count("<h2>") != len(re.findall(r"^## ", markdown, re.M)):
        raise ValueError(f"A section heading was lost in {number}")
    if body.count("<figure ") != len(re.findall(r"^!\[", markdown, re.M)):
        raise ValueError(f"An image was lost in {number}")
    if body.count("<table ") != len(re.findall(r"^\|[^\n]+\|\n\|[\s|:\-]+\|", markdown, re.M)):
        raise ValueError(f"A table was lost in {number}")
    if re.search(r'href="[^"]+\.md"', body):
        raise ValueError(f"A Markdown link remains in {number}")
    if any(marker in body for marker in ("規劃稿", "依使用者要求", "待確認", "待補充")):
        raise ValueError(f"Editorial note remains in {number}")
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
    app = web.APP.read_text(encoding="utf-8")
    if BEGIN in app:
        before, remainder = app.split(BEGIN, 1)
        _, after = remainder.split(END, 1)
        app = before + after
    if any(f'id: "{number}"' in app for number in CHAPTERS):
        raise ValueError("A chapter 7.1–7.3 entry exists outside the generated block")

    parent6_new = (
        '  { id: "6", number: "6.", title: "雲主機和雲桌面備份", level: 1, '
        'keywords: "備份 快照 雲主機 使用者磁碟 雲桌面 VM VDI", '
        'lead: "本章規劃雲主機與使用者磁碟的快照及復原流程。", '
        'body: `<div class="empty-state">內容準備中。</div>` },'
    )
    if parent6_new not in app:
        raise ValueError("Chapter 6 overview is missing its snapshot-only text")

    parent7_old = (
        '  { id: "7", number: "7.", title: "停電防護系統", level: 1, '
        'keywords: "停電 防護 UPS 電源", '
        'lead: "本章說明停電防護系統的設定與運作方式。", '
        'body: `<div class="empty-state">內容準備中。</div>` },'
    )
    parent7_new = (
        '  { id: "7", number: "7.", title: "停電防護系統", level: 1, '
        'keywords: "停電 防護 UPS USHA SNMP 電源", '
        'lead: "說明停電防護的處置順序、UPS 設定與狀態核對。", '
        'body: `<h2>停電防護</h2><p>了解停電與復電時的處置，設定 UPS 位址，'
        '並在管理介面核對已儲存的設定與 UPS 狀態。</p>'
        '<ul><li><a href="#7.1">7.1 停電防護說明</a></li>'
        '<li><a href="#7.2">7.2 設定 UPS</a></li>'
        '<li><a href="#7.3">7.3 檢查停電防護狀態</a></li></ul>` },'
    )
    if parent7_old in app:
        app = app.replace(parent7_old, parent7_new, 1)
    elif parent7_new not in app:
        raise ValueError("Could not update chapter 7 overview")

    boundary = '  { id: "8", number: "8.",'
    if app.count(boundary) != 1:
        raise ValueError("Could not locate chapter 7 to 8 boundary")
    generated = "".join(chapter(number, *details) for number, details in CHAPTERS.items())
    app = app.replace(boundary, BEGIN + generated + END + boundary, 1)
    web.APP.write_text(app, encoding="utf-8")

    index = ROOT / "index.html"
    html = index.read_text(encoding="utf-8")
    html = re.sub(r'assets/styles\.css\?v=[^"\']+', 'assets/styles.css?v=7.1-7.3-20261204', html)
    html = re.sub(r'assets/app\.js\?v=[^"\']+', 'assets/app.js?v=7.1-7.3-20261204', html)
    index.write_text(html, encoding="utf-8")
    print("Synced chapters 7.1–7.3 into the local manual site")


if __name__ == "__main__":
    main()
