"""Sync the 6.1 snapshot overview draft into the local manual website."""

from pathlib import Path
import json
import re

import sync_chapter5_web as web


ROOT = web.ROOT
DIRECTORY = ROOT / "manual" / "06-vm-vdi-backup" / "01-vm-snapshot-overview"
APP = ROOT / "assets" / "app.js"
BEGIN = "  // BEGIN generated chapter 6.1\n"
END = "  // END generated chapter 6.1\n"
PARENT_OLD = (
    '  { id: "6", number: "6.", title: "雲主機和雲桌面備份", level: 1, '
    'keywords: "備份 快照 雲主機 使用者磁碟 雲桌面 VM VDI", '
    'lead: "本章規劃雲主機與使用者磁碟的快照及復原流程。", '
    'body: `<div class="empty-state">內容準備中。</div>` },'
)
PARENT_NEW = (
    '  { id: "6", number: "6.", title: "雲主機和雲桌面備份", level: 1, '
    'keywords: "備份 快照 雲主機 使用者磁碟 雲桌面 VM VDI", '
    'lead: "說明雲主機與使用者磁碟的快照及復原流程。", '
    'body: `<h2>雲主機快照</h2><p>先認識雲主機快照的模式、管理入口與快照層欄位。</p>'
    '<ul><li><a href="#6.1">6.1 雲主機快照說明</a></li></ul>` },'
)


def replace_once(source: str, old: str, new: str) -> str:
    if source.count(old) != 1:
        raise ValueError(f"Expected one copy edit, found {source.count(old)}: {old[:60]}")
    return source.replace(old, new, 1)


def chapter() -> str:
    source = (DIRECTORY / "content.md").read_text(encoding="utf-8")
    frontmatter, markdown = source.split("---", 2)[1:]
    number = re.search(r'^number: "([^"]+)"$', frontmatter, re.M).group(1)
    title = re.search(r'^title: "([^"]+)"$', frontmatter, re.M).group(1)
    if number != "6.1" or f"# {number}. {title}" not in markdown:
        raise ValueError("Chapter identification differs from the draft")

    edits = [
        ("依第六章規劃稿，雲主機快照以", "雲主機快照以"),
        ("規劃的保存範圍", "模式對應的內容"),
        ("在 *雲主機名稱* 上拍攝快照層", "在 Windows10 上拍攝快照層"),
        (
            "規劃稿指出每個快照層可設定壽命，期限歸零後自動移除。"
            "現場畫面可確認「永久保留」與到期時間兩種列表顯示，但本次沒有等待快照到期，"
            "**自動移除的實際時點與處理結果仍待驗證**。",
            "列表可顯示「永久保留」或到期時間。設定期限前，請確認快照保留政策；"
            "到期後可能自動移除，操作時應預留所需的復原點。",
        ),
        (
            "](../../05-vm-vdi-management/22-set-snapshot-mode/content.md)",
            "](#5.22)",
        ),
        ("](../08-configure-snapshot-view/index.md)", "]"),
        ("](../02-create-vm-snapshot/index.md)", "](#6.2)"),
        ("](../03-vm-snapshot-list/index.md)", "](#6.3)"),
    ]
    for old, new in edits:
        markdown = replace_once(markdown, old, new)

    # Remove Markdown link brackets around unpublished chapter references.
    for label in (
        "6.8 設定快照檢視",
    ):
        markdown = replace_once(markdown, f"[{label}]", label)

    body = web.render(markdown, DIRECTORY)
    body = body.replace(
        '<figure class="figure-card manual-screenshot"><a href="manual/06-vm-vdi-backup/01-vm-snapshot-overview/assets/screenshots/6.1-01-snapshot-entry.jpg"',
        '<figure class="figure-card manual-screenshot compact-screenshot"><a href="manual/06-vm-vdi-backup/01-vm-snapshot-overview/assets/screenshots/6.1-01-snapshot-entry.jpg"',
        1,
    )
    if body.count("<figure ") != 3 or body.count("<table ") != 2:
        raise ValueError("Figure or table count differs from the draft")
    if any(term in body for term in ("規劃稿", "待確認", "仍待驗證", "實測範圍與待確認事項")):
        raise ValueError("Editorial note remains in reader-facing copy")
    if re.search(r'href="[^"]+\.md"', body):
        raise ValueError("A Markdown link remains in reader-facing copy")
    return (
        "  {\n"
        f'    id: "{number}", number: "{number}.", title: {json.dumps(title, ensure_ascii=False)}, level: 2,\n'
        '    keywords: "雲主機 快照 快照層 僅磁碟 完整系統 DiskOnly 保留期限 描述 復原 6.1",\n'
        '    lead: "辨識雲主機快照模式、摘要入口與快照層列表，確認保留期限及描述欄位。",\n'
        f"    body: {json.dumps(body, ensure_ascii=False)},\n"
        "  },\n"
    )


def main() -> None:
    app = APP.read_text(encoding="utf-8")
    if PARENT_OLD in app:
        app = replace_once(app, PARENT_OLD, PARENT_NEW)
    elif PARENT_NEW not in app and not (
        '<a href="#6.1">6.1 雲主機快照說明</a>' in app
        and '<a href="#6.2">6.2 拍攝雲主機快照</a>' in app
        and '<a href="#6.3">6.3 雲主機之已經拍攝之快照列表</a>' in app
    ):
        raise ValueError("Chapter 6 parent differs from expected website structure")
    block = BEGIN + chapter() + END
    if BEGIN in app or END in app:
        if app.count(BEGIN) != 1 or app.count(END) != 1:
            raise ValueError("Chapter 6.1 marker count differs")
        app = app[: app.index(BEGIN)] + block + app[app.index(END) + len(END) :]
    else:
        app = replace_once(app, PARENT_NEW + "\n", PARENT_NEW + "\n" + block)
    APP.write_text(app, encoding="utf-8")


if __name__ == "__main__":
    main()
