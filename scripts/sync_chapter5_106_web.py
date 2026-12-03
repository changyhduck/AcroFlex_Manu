"""Sync the evidenced 5.106 VMware import chapter into the local manual site."""

from __future__ import annotations

import json
import re

import sync_chapter5_web as sync


DIRECTORY = sync.MANUAL / "106-import-vmware-vm"
BEGIN = "  // BEGIN generated chapter 5.106\n"
END = "  // END generated chapter 5.106\n"


def chapter() -> str:
    source = (DIRECTORY / "content.md").read_text(encoding="utf-8")
    frontmatter, markdown = source.split("---", 2)[1:]
    number = re.search(r'^number: "([^"]+)"$', frontmatter, re.M).group(1)
    title = re.search(r'^title: "([^"]+)"$', frontmatter, re.M).group(1)
    heading = re.search(r"^# (.*)$", markdown, re.M).group(1)
    if number != "5.106" or heading != f"{number}. {title}":
        raise ValueError("5.106 frontmatter and heading disagree")

    # Keep the two environments distinct without placing photo-production notes in reader copy.
    copy_edits = [
        (
            "本節的連線、來源清單與目的設定截圖取自 `192.168.95.130` 測試環境；匯入完成的工作與雲主機摘要取自另一套 `192.168.88.116` 環境。兩套環境的畫面值分別標示，不視為同一次執行的連續結果。",
            "以下連線與設定畫面取自 `192.168.95.130`，完成結果取自另一套 `192.168.88.116` 環境。操作時請依目前環境核對來源與目的設定。",
        ),
        (
            "前段來源清單來自另一套環境，顯示 4096 MB；成功環境的目的設定表單未拍到，不能據此推定記憶體差異原因。開機與 Guest OS 運作狀態亦尚未由此圖確認。",
            "前段來源清單範例顯示 4096 MB，成功環境的摘要顯示 2048 MB；兩者屬不同環境，匯入後應核對目的 VM 的實際記憶體設定。",
        ),
    ]
    for original, replacement in copy_edits:
        if markdown.count(original) != 1:
            raise ValueError(f"5.106 copy edit no longer matches: {original}")
        markdown = markdown.replace(original, replacement)

    body = sync.render(markdown, DIRECTORY)
    lead = "連線 VMware 來源，選擇虛擬機器並設定目的雲主機，再從背景工作與列表確認匯入結果。"
    keywords = "VMware VMWare ESXi 匯入 遷移 第三方雲主機 虛擬機器 2012SCSI 下載失敗 05305531 5.106"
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
            raise ValueError("5.106 marker pair is incomplete")
        before, remainder = script.split(BEGIN, 1)
        _, after = remainder.split(END, 1)
        script = before + after
    elif re.search(r'\bid:\s*["\']5\.106["\']', script):
        raise ValueError("5.106 already exists outside the generated section")
    if script.count(marker) != 1:
        raise ValueError("Could not locate chapter 6 boundary")
    sync.APP.write_text(script.replace(marker, BEGIN + entry + END + marker), encoding="utf-8")

    index = sync.ROOT / "index.html"
    page = index.read_text(encoding="utf-8")
    page, count = re.subn(
        r'assets/app\.js\?v=[^"\']+',
        "assets/app.js?v=5.106-20261203",
        page,
    )
    if count != 1:
        raise ValueError("Could not update the app.js cache key")
    index.write_text(page, encoding="utf-8")
    print("Synced chapter 5.106 into the local manual site")


if __name__ == "__main__":
    main()
