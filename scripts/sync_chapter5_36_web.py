"""Update chapter 5.36 from its Markdown source without rebuilding other chapters."""

import re

import sync_chapter5_web as sync


def main() -> None:
    directory = next(sync.MANUAL.glob("36-*"))
    entry = sync.chapter(directory)
    script = sync.APP.read_text(encoding="utf-8")
    pattern = re.compile(r'(?ms)^  \{\n    id: "5\.36",.*?^  \},\n')
    updated, count = pattern.subn(lambda _: entry, script)
    if count != 1:
        raise ValueError(f"Expected one 5.36 website entry, found {count}")
    sync.APP.write_text(updated, encoding="utf-8")
    print("Synced chapter 5.36 into assets/app.js")


if __name__ == "__main__":
    main()
