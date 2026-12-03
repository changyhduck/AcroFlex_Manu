"""Sync chapters 4.16 and 4.17 into the local AcroFlex manual site."""

from pathlib import Path
import json
import re

import sync_chapter5_web as web


ROOT = web.ROOT
CHAPTERS = {
    "4.16": (
        ROOT / "manual/04-account-management/16-browse-ad-accounts-groups",
        "AD 組織單元 OU 清單 路徑 過濾 NEW_OU",
    ),
    "4.17": (
        ROOT / "manual/04-account-management/17-sync-ad-users",
        "AD 組織單元 OU 立即同步 匯入 帳號 使用者 NEW_OU",
    ),
}
BEGIN = "  // BEGIN generated chapters 4.16-4.17\n"
END = "  // END generated chapters 4.16-4.17\n"


def chapter(number: str, directory: Path, keywords: str) -> str:
    source = (directory / "content.md").read_text(encoding="utf-8")
    frontmatter, markdown = source.split("---", 2)[1:]
    source_number = re.search(r'^number: "([^"]+)"$', frontmatter, re.M).group(1)
    title = re.search(r'^title: "([^"]+)"$', frontmatter, re.M).group(1)
    if source_number != number or f"# {number}. {title}" not in markdown:
        raise ValueError(f"Chapter {number} identification does not match its source")

    if number == "4.17":
        # The final source section records how the screenshots were captured.
        # Keep the operational limits in reader-facing language.
        heading = "## 注意事項與本次擷取範圍"
        if markdown.count(heading) != 1:
            raise ValueError("Could not identify chapter 4.17 capture notes")
        markdown = markdown.split(heading, 1)[0]
        markdown += (
            "## 注意事項\n\n"
            "- 執行「立即同步」後，應以訊息面板及使用者列表核對結果；新增帳號的登入認證與授權仍須分別確認。\n"
            "- 本例另收到「設定 AD OU 同步清單：成功」訊息；該訊息沒有提供定期排程資訊。若需設定自動同步，請參閱 4.18 並核對設定結果。\n"
        )

    lead_match = re.search(r"^## [^\n]+\n\n([^\n]+)", markdown, re.M)
    if not lead_match:
        raise ValueError(f"Could not determine chapter {number} lead")
    lead = lead_match.group(1).split("。", 1)[0] + "。"
    body = web.render(markdown, directory)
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
    marker = '  { id: "5", number: "5.",'
    if app.count(marker) != 1 or any(f'id: "{number}"' in app for number in CHAPTERS):
        raise ValueError("Could not locate the chapter 4 to 5 boundary")
    generated = "".join(chapter(number, *details) for number, details in CHAPTERS.items())
    app = app.replace(marker, BEGIN + generated + END + marker, 1)

    parent_old = r'<li><a href=\"#4.15\">4.15 設定 AD 連線</a>。</li></ul>'
    parent_new = parent_old.replace(
        "</ul>",
        r'<li><a href=\"#4.16\">4.16 列出 AD 組織單元（OU）</a>、'
        r'<a href=\"#4.17\">4.17 同步 AD 帳號</a>。</li></ul>',
    )
    if parent_old in app:
        app = app.replace(parent_old, parent_new, 1)
    elif parent_new not in app:
        raise ValueError("Could not update the chapter 4 overview")

    cross_old = (
        "檢視 OU 清單參閱4.16 列出 AD 組織單元（OU）；"
        "同步帳號與驗證來源參閱4.17 同步 AD 上的帳號到 AcroFlex 系統。"
    )
    cross_new = (
        r'檢視 OU 清單參閱<a href=\"#4.16\">4.16 列出 AD 組織單元（OU）</a>；'
        r'同步帳號與驗證來源參閱<a href=\"#4.17\">4.17 同步 AD 上的帳號到 AcroFlex 系統</a>。'
    )
    if cross_old in app:
        app = app.replace(cross_old, cross_new, 1)
    elif cross_new not in app:
        raise ValueError("Could not update the chapter 4.1 cross-references")

    web.APP.write_text(app, encoding="utf-8")
    index = ROOT / "index.html"
    html = index.read_text(encoding="utf-8")
    html = re.sub(r"assets/app\.js\?v=[^\"']+", "assets/app.js?v=4.16-4.17-ad-20261203", html)
    index.write_text(html, encoding="utf-8")
    print("Synced chapters 4.16–4.17 into the local manual site")


if __name__ == "__main__":
    main()
