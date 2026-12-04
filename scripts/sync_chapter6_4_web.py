"""Sync section 6.4 into the local manual website."""

from pathlib import Path
import json
import re

import sync_chapter5_web as web


ROOT = web.ROOT
APP = ROOT / "assets" / "app.js"
DIRECTORY = ROOT / "manual" / "06-vm-vdi-backup" / "04-change-snapshot-lifetime"
BEGIN = "  // BEGIN generated chapter 6.4\n"
END = "  // END generated chapter 6.4\n"


def chapter() -> str:
    source = (DIRECTORY / "content.md").read_text(encoding="utf-8")
    frontmatter, markdown = source.split("---", 2)[1:]
    number = re.search(r'^number: "([^"]+)"$', frontmatter, re.M).group(1)
    title = re.search(r'^title: "([^"]+)"$', frontmatter, re.M).group(1)
    if number != "6.4" or f"# {number}. {title}" not in markdown:
        raise ValueError("6.4 draft identification differs")
    markdown = markdown.replace(
        "](../02-create-vm-snapshot/content.md)", "](#6.2)"
    ).replace(
        "](../03-vm-snapshot-list/content.md)", "](#6.3)"
    ).replace(
        "本次只實測延長一天，沒有測試縮短、到期自動清除或其他快照層的影響。",
        "設定較短期限前，應先確認仍需要的復原點；到期清除及其他快照層的影響，不能由此例判定。",
    ).replace(
        "本次沒有將此快照改為永久保留，也沒有測試從永久保留改回有限期限。",
        "此例的操作維持有限期限；永久保留與有限期限互相切換時，應在列表核對實際結果。",
    ).replace(
        "**只能確認這筆快照在此次延長操作的顯示結果**",
        "**此例呈現的是這筆快照延長期限後的列表結果**",
    )
    body = web.render(markdown, DIRECTORY)
    if body.count("<figure ") != 3 or body.count("<h2>") != 5:
        raise ValueError("6.4 figure or section count differs")
    if re.search(r'href="[^"]+\.md"|待確認|待補充|仍待驗證', body):
        raise ValueError("Editorial note or Markdown link remains")
    return (
        "  {\n"
        f'    id: "{number}", number: "{number}.", title: {json.dumps(title, ensure_ascii=False)}, level: 2,\n'
        '    keywords: "6.4 Windows10 雲主機 快照 快照層 修改壽命 保留期限 永久保留 小時 天 到期時間 修改快照",\n'
        '    lead: "以 Windows10 示範將既有快照的保留期限由 7 天延長至 8 天，並核對工作及到期時間。",\n'
        f'    body: {json.dumps(body, ensure_ascii=False)},\n'
        "  },\n"
    )


def main() -> None:
    app = APP.read_text(encoding="utf-8")
    block = BEGIN + chapter() + END
    if BEGIN in app and END in app:
        if app.count(BEGIN) != 1 or app.count(END) != 1:
            raise ValueError("6.4 markers are duplicated")
        app = app[:app.index(BEGIN)] + block + app[app.index(END) + len(END):]
    else:
        marker = "  // END generated chapters 6.2–6.3\n"
        if app.count(marker) != 1:
            raise ValueError("6.2–6.3 marker differs")
        app = app.replace(marker, marker + block, 1)
    old = '<li><a href="#6.3">6.3 雲主機之已經拍攝之快照列表</a></li>'
    new = old + '<li><a href="#6.4">6.4 對已經存在的雲主機快照修改壽命</a></li>'
    if new not in app:
        if app.count(old) != 1:
            raise ValueError("Chapter 6 parent links differ")
        app = app.replace(old, new, 1)
    app = app.replace(
        "認識雲主機快照模式，拍攝快照並核對快照層列表。",
        "認識雲主機快照模式，拍攝快照、核對列表並調整保留期限。",
        1,
    )
    APP.write_text(app, encoding="utf-8")


if __name__ == "__main__":
    main()
