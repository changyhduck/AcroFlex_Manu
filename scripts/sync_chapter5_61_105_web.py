"""Publish evidenced chapter 5.61–5.105 drafts to the local manual site."""

from pathlib import Path
import re

import sync_chapter5_web as sync
from sync_chapter5_39_60_web import chapter


BEGIN = "  // BEGIN generated chapter 5.61–5.105\n"
END = "  // END generated chapter 5.61–5.105\n"


def main() -> None:
    directories = sorted(
        (
            directory for directory in sync.MANUAL.iterdir()
            if directory.is_dir()
            and re.match(r"^(?:6[1-9]|[7-9]\d|[89]\d|10[0-5])-", directory.name)
            and (directory / "content.md").exists()
        ),
        key=lambda directory: int(directory.name.split("-", 1)[0]),
    )
    entries = "".join(chapter(directory) for directory in directories)
    script = sync.APP.read_text(encoding="utf-8")
    if BEGIN in script:
        before, remainder = script.split(BEGIN, 1)
        _, after = remainder.split(END, 1)
        script = before + after
    marker = '  { id: "6", number: "6.",'
    if script.count(marker) != 1:
        raise ValueError("Could not locate chapter 6 boundary")
    sync.APP.write_text(script.replace(marker, BEGIN + entries + END + marker), encoding="utf-8")
    index = sync.ROOT / "index.html"
    html = index.read_text(encoding="utf-8")
    html = re.sub(r"assets/app\.js\?v=[^\"']+", "assets/app.js?v=5.81-5.88-20261202", html)
    index.write_text(html, encoding="utf-8")
    print(f"Published {len(directories)} sections through 5.105")


if __name__ == "__main__":
    main()
