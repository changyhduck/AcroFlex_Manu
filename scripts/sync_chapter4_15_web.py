"""Sync chapter 4.15 from its Markdown source into the local manual site."""

from pathlib import Path
import json
import re

import sync_chapter5_web as web


DIRECTORY = web.ROOT / "manual/04-account-management/15-configure-ad-connection"
BEGIN = "  // BEGIN generated chapter 4.15\n"
END = "  // END generated chapter 4.15\n"


def chapter() -> str:
    source = (DIRECTORY / "content.md").read_text(encoding="utf-8")
    frontmatter, markdown = source.split("---", 2)[1:]
    number = re.search(r'^number: "([^"]+)"$', frontmatter, re.M).group(1)
    title = re.search(r'^title: "([^"]+)"$', frontmatter, re.M).group(1)
    if number != "4.15" or f"# {number}. {title}" not in markdown:
        raise ValueError("Chapter 4.15 identification does not match its source")

    # The final source section records the author's capture limits. Keep the
    # operational caution in the reader copy and omit the editorial checklist.
    heading = "## 注意事項與本次擷取範圍"
    if markdown.count(heading) != 1:
        raise ValueError("Could not identify the chapter's editorial section")
    markdown = markdown.split(heading, 1)[0]
    markdown += (
        "## 注意事項\n\n"
        "- 加入 AD 後，AD 帳號由 AD 伺服器認證，本機帳號認證功能會停用。"
        "提交前確認管理員可用的登入方式與復原安排。\n"
        "- DNS 位址相符仍須配合 AD 設定頁的狀態、錯誤訊息及目錄讀取結果判斷連線是否成功。\n"
    )
    lead = re.search(r"## 用途與目前狀態\s+([^\n]+)", markdown).group(1)
    lead = lead.split("。", 1)[0] + "。"
    body = web.render(markdown, DIRECTORY)
    return (
        "  {\n"
        f"    id: {json.dumps(number, ensure_ascii=False)}, number: {json.dumps(number + '.', ensure_ascii=False)}, "
        f"title: {json.dumps(title, ensure_ascii=False)}, level: 2,\n"
        f"    keywords: {json.dumps('AD Active Directory DNS 網域 綁定帳號 認證 連線 4.15', ensure_ascii=False)},\n"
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
    marker = "  // BEGIN generated chapters 4.16-4.17\n" if "  // BEGIN generated chapters 4.16-4.17\n" in app else '  { id: "5", number: "5.",'
    if app.count(marker) != 1 or 'id: "4.15"' in app:
        raise ValueError("Could not locate the chapter 4 to 5 boundary")
    app = app.replace(marker, BEGIN + chapter() + END + marker)

    parent_tail = r'<li><a href=\"#4.13\">4.13 重置密碼</a>、<a href=\"#4.14\">4.14 重置雙因子認證</a>。</li></ul>'
    parent_new = parent_tail.replace(
        "</ul>", r'<li><a href=\"#4.15\">4.15 設定 AD 連線</a>。</li></ul>'
    )
    if parent_tail in app:
        app = app.replace(parent_tail, parent_new, 1)
    elif parent_new not in app and r'<a href=\"#4.15\">4.15 設定 AD 連線</a>' not in app:
        raise ValueError("Could not update the chapter 4 navigation")

    cross_old = "程序詳見4.15 設定 AD 連線。"
    cross_new = r'程序詳見<a href=\"#4.15\">4.15 設定 AD 連線</a>。'
    if cross_old in app:
        app = app.replace(cross_old, cross_new, 1)
    elif cross_new not in app:
        raise ValueError("Could not update the chapter 4.1 cross-reference")

    web.APP.write_text(app, encoding="utf-8")

    index = web.ROOT / "index.html"
    html = index.read_text(encoding="utf-8")
    html = re.sub(r"assets/app\.js\?v=[^\"']+", "assets/app.js?v=4.16-4.17-ad-20261203", html)
    index.write_text(html, encoding="utf-8")
    print("Synced chapter 4.15 into the local manual site")


if __name__ == "__main__":
    main()
