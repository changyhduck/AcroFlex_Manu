"""Sync chapter 5.107 Hyper-V import into the local manual site."""

from __future__ import annotations

import json
import re

import sync_chapter5_web as sync


DIRECTORY = sync.MANUAL / "107-import-hyperv-vm"
BEGIN = "  // BEGIN generated chapter 5.107\n"
END = "  // END generated chapter 5.107\n"


def chapter() -> str:
    source = (DIRECTORY / "content.md").read_text(encoding="utf-8")
    frontmatter, markdown = source.split("---", 2)[1:]
    number = re.search(r'^number: "([^"]+)"$', frontmatter, re.M).group(1)
    title = re.search(r'^title: "([^"]+)"$', frontmatter, re.M).group(1)
    heading = re.search(r"^# (.*)$", markdown, re.M).group(1)
    if number != "5.107" or heading != f"{number}. {title}":
        raise ValueError("5.107 frontmatter and heading disagree")

    # Retain the operational limits while removing author-facing capture notes.
    copy_edits = [
        (
            "樣板選擇依 `2016VM` 名稱作為當時操作假設；來源清單沒有顯示客體作業系統版本，不能由本次畫面確認這項對應正確。",
            "本例選擇 `Microsoft Windows Server 2016` 樣板；來源清單沒有顯示客體作業系統版本，實際匯入時應先核對來源 VM 的作業系統。",
        ),
        (
            "第二次重試由使用者送出，沒有取得該次送出前的表單畫面，表中數值只對應第一次操作。",
            "下表是第一次操作的設定範例；重新匯入時，請依目前的來源 VM 核對目的設定。",
        ),
        ("| 欄位 | 本次送出前的畫面值 | 操作重點 |", "| 欄位 | 第一次操作的畫面值 | 操作重點 |"),
        (
            "第二次的來源連線資料與目的設定表單沒有擷取，不將第一次的表單值推定為第二次的送出值。",
            "",
        ),
        (
            "先前來源清單顯示 4096 MB，與目的摘要不同；由於沒有第二次重試的設定表單，無法判定差異形成的原因。成功任務與目的摘要也不能證明客體作業系統已開機。",
            "先前來源清單顯示 4096 MB，目的摘要顯示 2048 MB；匯入後請核對目的 VM 的實際記憶體配置。成功任務與目的摘要不能證明客體作業系統已開機。",
        ),
        (
            "畫面沒有 Hyper-V Generation、VHD／VHDX 格式、檢查點、來源虛擬交換器或逐顆磁碟映射欄位。本節不把這些項目寫成可在此表單直接設定。",
            "此表單沒有 Hyper-V Generation、VHD／VHDX 格式、檢查點、來源虛擬交換器或逐顆磁碟映射欄位；若需核對這些來源組態，請在 Hyper-V 環境中查看。",
        ),
    ]
    for original, replacement in copy_edits:
        if markdown.count(original) != 1:
            raise ValueError(f"5.107 copy edit no longer matches: {original}")
        markdown = markdown.replace(original, replacement)

    body = sync.render(markdown, DIRECTORY)
    lead = "連線 Hyper-V 來源、設定目的雲主機，並從背景工作、列表與摘要確認匯入結果。"
    keywords = "Hyper-V HyperV 匯入 遷移 第三方雲主機 虛擬機器 2016VM 下載失敗 05305531 5.107"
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
    entry = chapter()
    script = sync.APP.read_text(encoding="utf-8")
    marker = '  { id: "6", number: "6.",'
    if BEGIN in script or END in script:
        if script.count(BEGIN) != 1 or script.count(END) != 1:
            raise ValueError("5.107 marker pair is incomplete")
        before, remainder = script.split(BEGIN, 1)
        _, after = remainder.split(END, 1)
        script = before + after
    elif re.search(r'\bid:\s*["\']5\.107["\']', script):
        raise ValueError("5.107 already exists outside the generated section")
    if script.count(marker) != 1:
        raise ValueError("Could not locate chapter 6 boundary")
    sync.APP.write_text(script.replace(marker, BEGIN + entry + END + marker), encoding="utf-8")

    index = sync.ROOT / "index.html"
    page = index.read_text(encoding="utf-8")
    page, count = re.subn(
        r'assets/app\.js\?v=[^"\']+',
        "assets/app.js?v=5.107-20261203",
        page,
    )
    if count != 1:
        raise ValueError("Could not update the app.js cache key")
    index.write_text(page, encoding="utf-8")
    print("Synced chapter 5.107 into the local manual site")


if __name__ == "__main__":
    main()
