"""Build Publish/ and its document-center manifest with a local Chromium browser."""
import argparse
import hashlib
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PUBLISH = ROOT / "Publish"
MANIFEST = "manual-manifest.json"


class ManualAssets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "img" or (tag == "a" and attrs.get("href", "").startswith("manual/")):
            url = urlsplit(attrs.get("src" if tag == "img" else "href", ""))
            path = Path(unquote(url.path))
            if url.scheme or url.netloc or path.is_absolute() or ".." in path.parts or not path.parts:
                raise ValueError(f"Invalid release asset: {url.geturl()}")
            self.paths.add(path)


def release_index():
    # Chapter 9 is available by search and deep link in the release edition.
    source = (ROOT / "index.html").read_bytes()
    tag = re.compile(rb'<nav\b[^>]*\bid="chapter-nav"[^>]*>')
    value, count = tag.subn(lambda m: m[0][:-1] + b' data-hidden-chapters="9">', source)
    if count != 1:
        raise ValueError("Expected one chapter navigation element in index.html")
    # Invalidate each cached reader asset whenever its actual release bytes change.
    for filename in ("assets/reader-core.js", "assets/app.js", "assets/styles.css"):
        fingerprint = hashlib.sha256((ROOT / filename).read_bytes()).hexdigest()[:12]
        asset = filename.encode()
        value, count = re.subn(re.escape(asset) + rb'(?:\?[^"]*)?"', asset + b'?v=' + fingerprint.encode() + b'"', value)
        if count != 1:
            raise ValueError(f"Expected one reference to {filename} in index.html")
    return value


def render(index, browser, scratch):
    # Render with the actual website code, including its runtime chapter supplements.
    shutil.copytree(ROOT / "assets", scratch / "assets")
    (scratch / "export.js").write_bytes((ROOT / "scripts/export_manifest.js").read_bytes())
    runner = scratch / "index.html"
    runner.write_bytes(index.replace(b"</body>", b'<script src="export.js"></script></body>'))
    result = subprocess.run([
        browser, "--headless", "--disable-gpu", "--disable-background-networking",
        "--blink-settings=imagesEnabled=false", f"--user-data-dir={scratch / 'profile'}",
        "--dump-dom", runner.as_uri(),
    ], capture_output=True, encoding="utf-8", timeout=120, check=True)
    match = re.search(r'<pre id="export-result">([\s\S]*?)</pre>', result.stdout)
    if not match:
        raise ValueError("Manual rendering failed: " + result.stdout[-500:])
    return json.loads(html.unescape(match[1]))


def build(browser, scratch, manifest_only):
    index = release_index()
    reader = render(index, browser, scratch)
    chapters = reader["chapters"]
    ids = {item["id"] for item in chapters}
    parents = {item["id"] for item in chapters if item["level"] == 1}
    if not parents or len(ids) != len(chapters):
        raise ValueError("Empty or duplicate chapter IDs")
    assets = ManualAssets()
    for item in chapters:
        if item["level"] not in (1, 2) or (item["level"] == 2 and item["parentId"] not in parents):
            raise ValueError(f"Invalid chapter hierarchy: {item['id']}")
        assets.feed(item["bodyHtml"])

    stage = scratch / "release"
    stage.mkdir()
    (stage / "index.html").write_bytes(index)
    shutil.copytree(scratch / "assets", stage / "assets")
    for path in assets.paths:
        (stage / path).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / path, stage / path)

    # Preserve previously published assets even when no current chapter references them.
    paths = {p.relative_to(stage) for p in stage.rglob("*") if p.is_file()}
    paths.update(p.relative_to(PUBLISH) for p in PUBLISH.rglob("*") if p.is_file() and p.name != MANIFEST)
    digest = hashlib.sha256()
    for path in sorted(paths, key=Path.as_posix):
        source = stage / path if (stage / path).is_file() else PUBLISH / path
        digest.update(path.as_posix().encode() + b"\0" + source.read_bytes() + b"\0")
    manifest = dict(schemaVersion=1, source="AcroFlex_Manu/Publish",
                    sourceSha256=digest.hexdigest(), **reader)
    (stage / MANIFEST).write_bytes((json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode())
    if manifest_only:
        for path in paths:
            source, target = stage / path, PUBLISH / path
            if source.is_file() and (not target.is_file() or source.read_bytes() != target.read_bytes()):
                raise ValueError(f"Release would change {path}; run without --manifest-only to publish site changes")
    # Install changed files only, and the manifest last.
    for path in [*sorted(paths), Path(MANIFEST)]:
        source, target = stage / path, PUBLISH / path
        if source.is_file() and (not target.is_file() or target.read_bytes() != source.read_bytes()):
            target.parent.mkdir(parents=True, exist_ok=True)
            source.replace(target)
    print(f"Published {len(chapters)} chapters to {PUBLISH}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--browser", help="Path to a Chromium, Chrome or Edge executable")
    parser.add_argument("--manifest-only", action="store_true",
                        help="Require all existing site files to match before writing the manifest")
    args = parser.parse_args()
    browser = args.browser or next((shutil.which(name) for name in
        ("chromium", "chromium-browser", "google-chrome", "microsoft-edge") if shutil.which(name)), None)
    if not browser:
        parser.error("Provide a Chromium-based browser executable with --browser")
    with tempfile.TemporaryDirectory(dir=ROOT, prefix=".manual-release-") as directory:
        build(browser, Path(directory), args.manifest_only)
