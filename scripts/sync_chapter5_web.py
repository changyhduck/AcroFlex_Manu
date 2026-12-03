"""Sync chapter 5.10–5.28 Markdown into the existing manual website."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
MANUAL = ROOT / "manual" / "05-vm-vdi-management"
APP = ROOT / "assets" / "app.js"
BEGIN = "  // BEGIN generated chapter 5.10–5.28\n"
END = "  // END generated chapter 5.10–5.28\n"
TOKEN = re.compile(r"(`[^`]+`|\[[^]]+\]\([^)]+\)|\*\*[^*]+\*\*)")
IMAGE = re.compile(r"^!\[([^]]*)\]\(([^)]+)\)$")
LIST = re.compile(r"^(\d+)\. (.*)$")

# Reader-facing copy edits. Keep the Markdown draft's evidence record intact.
WEB_COPY = {
    "5.10": [
        ("規劃稿建議新 OS 評估 Q35、舊 OS 評估 i440；實際選擇仍應依 Guest OS 安裝模式、驅動與目標版本核對。", "選擇晶片組時，應依 Guest OS 安裝模式、驅動與目標版本核對。"),
        ("目前專案介面程式碼中的行為", "目前表單中的連動"),
        ("程式碼會將 GPU 數量設為 0", "表單會將 GPU 數量設為 0"),
        ("此表以目前登入介面的暫選狀態和專案程式碼為依據，並非各版本或 Guest OS 的相容性保證。", "表單選項可能因產品版本而不同；變更前應核對目前畫面與 Guest OS 的開機需求。"),
        ("本節尚未執行此項端到端驗證。", ""),
        ("專案程式碼顯示：Q35 會正規化為 UEFI", "目前表單中，Q35 會固定使用 UEFI"),
        ("截圖記錄目前登入介面的暫選狀態；Guest OS 相容性和送出結果尚未確認。", "截圖呈現暫選狀態；變更後仍須核對摘要，並測試 Guest OS 開機與裝置。"),
    ],
    "5.11": [
        ("規劃稿提出 vCPU 核心數不應高於 AcroCube 主機 CPU 核心總數。此上限尚未從本次產品畫面或後端行為確認；設定時應以當前表單允許值及部署資源政策為準。", "表單允許 1 或偶數核心，上限為 16。此欄位上限不代表執行主機的可用容量；設定時仍須核對主機資源與部署政策。"),
        ("規劃稿指出 vCPU 不得高於超融合主機的 CPU 核心總數；本次只讀取表單顯示的「1 或偶數、上限 16」，沒有從後端規則或產品操作驗證主機核心總數限制。", "表單顯示「1 或偶數、上限 16」。"),
    ],
    "5.12": [
        ("本專案後端程式碼將", "目前版本將"),
        ("目前專案後端分別對應", "兩者分別對應"),
        ("規劃稿所述的效能差異未由本節截圖、程式碼或基準測試量化；不要以 CPU 類型名稱推定特定效能提升。", "不要以 CPU 類型名稱推定特定效能提升；應以相同工作負載的測試結果比較。"),
    ],
    "5.13": [
        ("本專案介面提供五個選項", "目前介面提供五個選項"),
        ("管理介面程式碼的執行中／暫停 VM 精簡修改表單也包含此欄；其他欄位會依 VM 狀態而不同，操作前核對目前畫面。", "執行中／暫停 VM 的精簡修改表單也可能提供此欄；其他欄位會依 VM 狀態而不同，操作前核對目前畫面。"),
    ],
    "5.14": [
        ("目前管理介面程式碼以 MHz 輸入", "目前版本的欄位以 MHz 輸入"),
    ],
    "5.15": [
        ("；本次未驗證產品的具體排程與超額配置規則。", "；實際排程及超額配置仍須依部署政策核對。"),
        ("管理介面程式碼將輸入值限制為至少 256 MB", "目前版本的表單將輸入值限制為至少 256 MB"),
    ],
    "5.16": [
        ("管理介面程式碼的執行中／暫停 VM 精簡修改表單也包含光碟機欄；實際可用功能以目標 VM 畫面為準。", "執行中／暫停 VM 可檢查精簡修改表單中的光碟機欄；實際可用功能以目標 VM 畫面為準。"),
        ("本次畫面顯示無媒體、SATA", "範例畫面顯示無媒體、SATA"),
    ],
    "5.17": [
        ("管理介面程式碼的執行中／暫停 VM 精簡修改表單也包含光碟機欄；實際可用功能以目標 VM 畫面為準。", "執行中／暫停 VM 可檢查精簡修改表單中的光碟機欄；實際可用功能以目標 VM 畫面為準。"),
    ],
    "5.19": [
        ("規劃稿提及 RDP 與 SPICE 連線情境；實際支援的裝置、用戶端與連線協定仍須在目標部署測試。", "RDP 與 SPICE 連線對 USB 重新導向的支援可能不同；應以目標用戶端和裝置實際測試。"),
    ],
    "5.20": [
        ("下表整理目前介面程式碼列出的選項與通用檢查方向。", "下表整理目前介面的選項與通用檢查方向。"),
        ("目前管理介面程式碼列出 USB 3.0、USB 2.0、USB 1.0 三組控制器名稱。", "目前介面提供 USB 3.0、USB 2.0、USB 1.0 三組控制器名稱。"),
        ("本次已展開兩個下拉選單確認表列名稱；", "選單提供表列名稱；"),
    ],
    "5.21": [
        ("；本次已展開選單確認各名稱。", "；選單也提供 ich6、ich9 與 ac97。"),
    ],
    "5.22": [
        ("管理介面程式碼會停用兩種快照模式欄位", "目前版本可能停用快照模式欄位"),
    ],
    "5.23": [
        ("目前登入介面的暫選狀態與本專案管理介面程式碼顯示下列連動。", "目前介面顯示下列晶片組與 BIOS 選項連動。"),
        ("程式碼將 GPU 數量設為 0", "表單將 GPU 數量設為 0"),
        ("目前程式碼不允許在 i440 啟用此項", "目前表單不允許在 i440 啟用此項"),
    ],
    "5.24": [
        ("規劃稿以 Linux Console、DOS 為文字模式範例，以 Windows、X Window 為圖形模式範例；", "Linux Console、DOS 可作為文字模式的檢查情境，Windows、X Window 可作為圖形模式的檢查情境；"),
    ],
    "5.25": [
        ("規劃稿描述使用者透過 RDP 或 SPICE 連線時維持運作，閒置超過五分鐘後暫停；目前表單只顯示核取方塊，沒有可見的時間與觸發條件，因此五分鐘門檻及喚醒行為須以部署測試確認。", "表單只顯示核取方塊，沒有可見的閒置時間與觸發條件。啟用前應由管理員確認此部署的觸發條件、工作負載影響與喚醒方式。"),
        ("本次表單只呈現自動暫停核取方塊，沒有顯示閒置分鐘數或觸發條件。管理介面程式碼的執行中／暫停 VM 精簡修改表單也包含此核取方塊。第五章規劃所述「超過 5 分鐘」尚未由目前畫面或程式碼確認；啟用前請向系統管理者確認此部署的實際門檻、工作負載影響及喚醒方式。", "目前表單沒有顯示閒置分鐘數或觸發條件；執行中／暫停 VM 的精簡修改表單也可能提供此核取方塊。啟用前請向系統管理者確認實際門檻、工作負載影響及喚醒方式。"),
    ],
    "5.28": [
        ("此表單已取消，尚未測試連線。", "圖中為暫選狀態；設定後仍須測試連線。"),
    ],
}


def reader_copy(number: str, markdown: str) -> str:
    for original, replacement in WEB_COPY.get(number, []):
        if original not in markdown:
            raise ValueError(f"Copy edit no longer matches {number}: {original}")
        markdown = markdown.replace(original, replacement)
    return markdown


def inline(source: str, directory: Path) -> str:
    result: list[str] = []
    at = 0
    for match in TOKEN.finditer(source):
        result.append(html.escape(source[at : match.start()]))
        value = match.group()
        if value.startswith("`"):
            result.append(f"<code>{html.escape(value[1:-1])}</code>")
        elif value.startswith("**"):
            result.append(f"<strong>{html.escape(value[2:-2])}</strong>")
        else:
            label, target = re.match(r"\[([^]]+)\]\(([^)]+)\)", value).groups()
            if target.startswith(("https://", "http://")):
                href = target
                extra = ' target="_blank" rel="noopener noreferrer"'
            elif target.endswith(".md"):
                target_path = (directory / target).resolve()
                number = re.match(r"^(\d+\.\d+)", target_path.parent.name)
                if not number:
                    raise ValueError(f"Unmapped Markdown link: {target}")
                href, extra = f"#{number.group(1)}", ""
            else:
                href, extra = target, ""
            result.append(
                f'<a href="{html.escape(href, quote=True)}"{extra}>'
                f"{html.escape(label)}</a>"
            )
        at = match.end()
    result.append(html.escape(source[at:]))
    return "".join(result)


def image_url(directory: Path, relative: str) -> str:
    target = (directory / relative).resolve()
    if not target.is_relative_to(ROOT) or not target.is_file():
        raise ValueError(f"Missing or invalid image: {target}")
    return quote(target.relative_to(ROOT).as_posix(), safe="/")


def cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def render(markdown: str, directory: Path) -> str:
    lines = markdown.splitlines()
    output: list[str] = []
    at = 0
    while at < len(lines):
        line = lines[at].strip()
        if not line:
            at += 1
            continue
        if line.startswith("## 實測範圍與待確認事項"):
            break  # Internal editorial record; the reader facing limits remain above.
        if line.startswith("# "):
            at += 1  # renderContent creates the chapter h1.
            continue
        if line.startswith("### ") or line.startswith("## "):
            level = 3 if line.startswith("### ") else 2
            output.append(f"<h{level}>{inline(line[level + 1 :], directory)}</h{level}>")
            at += 1
            continue
        picture = IMAGE.fullmatch(line)
        if picture:
            alt, relative = picture.groups()
            url = image_url(directory, relative)
            caption_at = at + 1
            while caption_at < len(lines) and not lines[caption_at].strip():
                caption_at += 1
            if caption_at >= len(lines) or not lines[caption_at].startswith("圖 "):
                raise ValueError(f"Image has no caption: {relative}")
            caption = inline(lines[caption_at].strip(), directory)
            safe_alt = html.escape(alt, quote=True)
            output.append(
                f'<figure class="figure-card manual-screenshot"><a href="{url}" '
                f'target="_blank" rel="noopener" aria-label="以原尺寸開啟：{safe_alt}">'
                f'<img src="{url}" alt="{safe_alt}" loading="lazy"></a>'
                f"<figcaption>{caption}</figcaption></figure>"
            )
            at = caption_at + 1
            continue
        if line.startswith("| "):
            headers = cells(line)
            if at + 1 >= len(lines) or not re.fullmatch(r"\|[\s|:\-]+\|", lines[at + 1].strip()):
                raise ValueError(f"Table has no separator: {line}")
            heads = "".join(f'<th scope="col">{inline(cell, directory)}</th>' for cell in headers)
            rows: list[str] = []
            at += 2
            while at < len(lines) and lines[at].strip().startswith("| "):
                row = cells(lines[at])
                if len(row) != len(headers):
                    raise ValueError(f"Table width differs: {lines[at]}")
                body = "".join(
                    f'<th scope="row">{inline(cell, directory)}</th>' if col == 0
                    else f"<td>{inline(cell, directory)}</td>"
                    for col, cell in enumerate(row)
                )
                rows.append(f"<tr>{body}</tr>")
                at += 1
            output.append(
                '<div class="table-scroll"><table class="feature-table"><thead><tr>'
                + heads + "</tr></thead><tbody>" + "".join(rows)
                + "</tbody></table></div>"
            )
            continue
        if line.startswith("- ") or LIST.match(line):
            ordered = not line.startswith("- ")
            tag = "ol" if ordered else "ul"
            items: list[str] = []
            start = int(LIST.match(line).group(1)) if ordered else 1
            while at < len(lines):
                item = lines[at].strip()
                numbered = LIST.match(item)
                if ordered and numbered:
                    value = numbered.group(2)
                elif not ordered and item.startswith("- "):
                    value = item[2:]
                else:
                    break
                items.append(f"<li>{inline(value, directory)}</li>")
                at += 1
            attr = f' start="{start}"' if ordered and start != 1 else ""
            output.append(f"<{tag}{attr}>" + "".join(items) + f"</{tag}>")
            continue
        para = [line]
        at += 1
        while at < len(lines) and lines[at].strip() and not re.match(
            r"^(?:#|\||- |\d+\. |!\[)", lines[at].strip()
        ):
            para.append(lines[at].strip())
            at += 1
        output.append(f"<p>{inline(' '.join(para), directory)}</p>")
    return "\n".join(output)


def chapter(directory: Path) -> str:
    source = (directory / "content.md").read_text(encoding="utf-8")
    frontmatter, markdown = source.split("---", 2)[1:]
    number = re.search(r'^number: "([^"]+)"$', frontmatter, re.M).group(1)
    title = re.search(r'^title: "([^"]+)"$', frontmatter, re.M).group(1)
    expected = directory.name.split("-", 1)[0]
    if number != f"5.{int(expected)}":
        raise ValueError(f"Directory and number disagree: {directory}")
    heading = re.search(r"^# (.*)$", markdown, re.M).group(1)
    if heading != f"{number}. {title}":
        raise ValueError(f"Frontmatter and heading disagree: {directory}")
    markdown = reader_copy(number, markdown)
    purpose = re.search(r"## 目的與範圍\s+([^\n]+)", markdown).group(1).strip()
    body = render(markdown, directory)
    keywords = f"{title} 雲主機 桌面設定 VM {number}"
    return (
        "  {\n"
        f"    id: {json.dumps(number, ensure_ascii=False)}, number: {json.dumps(number + '.', ensure_ascii=False)}, "
        f"title: {json.dumps(title, ensure_ascii=False)}, level: 2,\n"
        f"    keywords: {json.dumps(keywords, ensure_ascii=False)},\n"
        f"    lead: {json.dumps(purpose, ensure_ascii=False)},\n"
        f"    body: {json.dumps(body, ensure_ascii=False)},\n"
        "  },\n"
    )


def main() -> None:
    directories = sorted(
        (item for item in MANUAL.iterdir() if item.is_dir() and re.match(r"^(1\d|2[0-8])-", item.name)),
        key=lambda item: int(item.name.split("-", 1)[0]),
    )
    if len(directories) != 19:
        raise ValueError(f"Expected 19 chapter directories, found {len(directories)}")
    entries = "".join(chapter(directory) for directory in directories)
    script = APP.read_text(encoding="utf-8")
    if BEGIN in script:
        before, remainder = script.split(BEGIN, 1)
        _, after = remainder.split(END, 1)
        script = before + after
    marker = '  { id: "6", number: "6.",'
    if script.count(marker) != 1:
        raise ValueError("Could not locate chapter 6 boundary")
    APP.write_text(script.replace(marker, BEGIN + entries + END + marker), encoding="utf-8")
    print(f"Synced {len(directories)} chapters into {APP.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
