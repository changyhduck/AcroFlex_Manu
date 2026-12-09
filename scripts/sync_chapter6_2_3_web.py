"""Sync the 6.2 and 6.3 snapshot drafts into the local manual website."""

from pathlib import Path
import json
import re

import sync_chapter5_web as web


ROOT = web.ROOT
APP = ROOT / "assets" / "app.js"
BASE = ROOT / "manual" / "06-vm-vdi-backup"
BEGIN = "  // BEGIN generated chapters 6.2–6.3\n"
END = "  // END generated chapters 6.2–6.3\n"
PARENT_LINK = '<li><a href="#6.1">6.1 雲主機快照說明</a></li>'
PARENT_LINKS = (
    '<li><a href="#6.1">6.1 雲主機快照說明</a></li>'
    '<li><a href="#6.2">6.2 拍攝雲主機快照</a></li>'
    '<li><a href="#6.3">6.3 雲主機之已經拍攝之快照列表</a></li>'
)


def reader_copy(number: str, markdown: str) -> str:
    if number == "6.2":
        markdown = markdown.replace(
            "畫面是送出後為說明欄位而重新開啟的相同設定，沒有再次送出快照。",
            "圖中顯示建立前應核對的欄位。",
        ).replace(
            "## 注意事項與實測範圍", "## 注意事項"
        ).replace(
            "畫面顯示到期時間，但本次沒有等待期限屆滿；自動移除的實際時點及結果仍待驗證。",
            "畫面顯示到期時間；管理員應在期限屆滿前確認是否仍需保留此還原點。",
        ).replace(
            "本次沒有測試「小時」、永久保留的新快照、執行中雲主機、完整系統模式、檢視或還原。不能把此例的結果直接套用到這些情境。",
            "此例使用關機狀態及僅磁碟模式；執行中雲主機、完整系統模式與其他保留方式，須依現場條件另行核對。",
        )
    else:
        markdown = markdown.replace(
            "本次只確認其存在，沒有執行勾選後的批次操作。",
            "執行勾選後的操作前，應先核對選取的目標與實際操作範圍。",
        ).replace(
            "此處僅辨識入口，沒有按下這些動作。",
            "執行前先核對所選的快照列。",
        ).replace(
            "本次未測試勾選框、修改、刪除、檢視、還原或「停止檢視」的執行結果；這些操作應依後續各節另外驗證。",
            "列表狀態不能證明修改、刪除、檢視、還原或「停止檢視」已執行成功；進行後續操作時應分別核對結果。",
        )
    links = {
        "01-vm-snapshot-overview": "6.1",
        "02-create-vm-snapshot": "6.2",
        "03-vm-snapshot-list": "6.3",
        "04-change-snapshot-lifetime": "6.4",
    }
    for folder, target in links.items():
        markdown = re.sub(
            rf"\]\(\.\./{folder}/(?:index|content)\.md\)",
            f"](#{target})", markdown,
        )
    # The remaining chapter links refer to planned sections without website pages.
    markdown = re.sub(r"\[([^]]+)\]\(\.\./[^)]+\.md\)", r"\1", markdown)
    return markdown


def chapter(number: str, folder: str, lead: str, keywords: str) -> str:
    directory = BASE / folder
    source = (directory / "content.md").read_text(encoding="utf-8")
    frontmatter, markdown = source.split("---", 2)[1:]
    actual_number = re.search(r'^number: "([^"]+)"$', frontmatter, re.M).group(1)
    title = re.search(r'^title: "([^"]+)"$', frontmatter, re.M).group(1)
    if actual_number != number or f"# {number}. {title}" not in markdown:
        raise ValueError(f"Chapter identification differs: {folder}")
    body = web.render(reader_copy(number, markdown), directory)
    if body.count("<figure ") != (3 if number == "6.2" else 2):
        raise ValueError(f"Figure count differs: {number}")
    if body.count("<table ") != (0 if number == "6.2" else 2):
        raise ValueError(f"Table count differs: {number}")
    if re.search(r'href="[^"]+\.md"|待確認|待補充|仍待驗證', body):
        raise ValueError(f"Editorial text or Markdown link remains: {number}")
    return (
        "  {\n"
        f'    id: "{number}", number: "{number}.", title: {json.dumps(title, ensure_ascii=False)}, level: 2,\n'
        f'    keywords: {json.dumps(keywords, ensure_ascii=False)},\n'
        f'    lead: {json.dumps(lead, ensure_ascii=False)},\n'
        f'    body: {json.dumps(body, ensure_ascii=False)},\n'
        "  },\n"
    )


def main() -> None:
    app = APP.read_text(encoding="utf-8")
    block = BEGIN + chapter(
        "6.2", "02-create-vm-snapshot",
        "以 Windows10 示範設定保留期限與描述、拍攝快照，並核對背景工作和新快照層。",
        "6.2 雲主機 Windows10 拍攝快照 快照層 永久保留 7 天 描述 快照任務 DiskOnly",
    ) + chapter(
        "6.3", "03-vm-snapshot-list",
        "閱讀 Windows10 快照層列表，依建立時間、保留資訊、狀態與描述辨識操作對象。",
        "6.3 雲主機 Windows10 快照層列表 建立時間 大小 保留期限 狀態 描述 修改 刪除 還原 掛載檢視",
    ) + END
    if BEGIN in app and END in app:
        app = app[:app.index(BEGIN)] + block + app[app.index(END) + len(END):]
    else:
        marker = "  // END generated chapter 6.1\n"
        if app.count(marker) != 1:
            raise ValueError("6.1 insertion marker differs")
        app = app.replace(marker, marker + block, 1)
    if PARENT_LINKS not in app:
        if app.count(PARENT_LINK) != 1:
            raise ValueError("Chapter 6 parent link differs")
        app = app.replace(PARENT_LINK, PARENT_LINKS, 1)
    app = app.replace(
        "先認識雲主機快照的模式、管理入口與快照層欄位。",
        "認識雲主機快照模式，拍攝快照並核對快照層列表。",
        1,
    )
    APP.write_text(app, encoding="utf-8")


if __name__ == "__main__":
    main()
