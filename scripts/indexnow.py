#!/usr/bin/env python3
"""Tell Bing and other IndexNow engines which pages changed.

indexnow.py changed <before> <after>   pages touched between two commits
indexnow.py all                        every indexable page plus old URLs that redirect
Add --dry-run to print the URLs without sending them.
"""
import json, re, subprocess, sys, urllib.request
from pathlib import Path

HOST = "solarexaminer.com"
BASE = f"https://{HOST}"
KEY = "cb3c09d319163a08fc4d881ed150036a"  # public by design; served from static/<KEY>.txt
ROOT = Path(__file__).resolve().parent.parent
REDIRECTS = ROOT / "static" / "_redirects"


def all_pages():
    files = (str(p.relative_to(ROOT)) for p in (ROOT / "content").rglob("*.md"))
    return {u for u in map(page_url, files) if u} | {BASE + "/"}


def old_urls():
    """Old page URLs that now 301, so engines drop them in favour of the new one."""
    out = []
    for line in REDIRECTS.read_text().splitlines():
        p = line.split()
        if len(p) == 3 and p[0].startswith("/posts/") and p[2] == "301" and "*" not in p[0] and p[0] != "/posts/slug":
            if not p[0].rsplit("/", 1)[-1].count("."):
                out.append(BASE + p[0].rstrip("/") + "/")
    return out


def page_url(path):
    """content/ file -> public URL, honouring a front matter url."""
    if not path.startswith("content/"):
        return None
    rel = path[len("content/"):]
    parts = rel.split("/")
    f = ROOT / path
    if parts[0] == "posts" and len(parts) > 2:  # leaf bundle: cover or index.md
        f, slug = ROOT / "content" / "posts" / parts[1] / "index.md", f"/posts/{parts[1]}/"
    elif rel.endswith("_index.md"):
        slug = "/" + rel[: -len("_index.md")]
    elif rel.endswith(".md"):
        slug = "/" + rel[:-3] + "/"
    else:
        return None
    if f.exists():
        head = f.read_text(encoding="utf-8").split("\n---", 1)[0]
        if re.search(r"^(draft|noindex):\s*true", head, re.M):
            return None
        m = re.search(r"^url:\s*[\"']?([^\"'\s]+)", head, re.M)
        if m:
            slug = m.group(1)
    return BASE + slug


def changed_urls(before, after):
    files = subprocess.run(["git", "diff", "--name-only", "--no-renames", before, after],
                           cwd=ROOT, check=True, capture_output=True, text=True).stdout.splitlines()
    urls = {u for u in map(page_url, files) if u}
    if urls:
        urls.add(BASE + "/")
    return sorted(urls)


def main():
    args = [a for a in sys.argv[1:] if a != "--dry-run"]
    dry = "--dry-run" in sys.argv
    if args[:1] == ["all"]:
        urls = sorted(all_pages() | set(old_urls()))
    elif args[:1] == ["changed"] and len(args) == 3:
        urls = changed_urls(*args[1:])
    else:
        sys.exit(__doc__)
    print(f"{len(urls)} URLs")
    print("\n".join(urls))
    if dry or not urls:
        return
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"{BASE}/{KEY}.txt", "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=60) as r:  # 4xx raises and fails the run
        print("IndexNow response:", r.status)  # 200 = accepted, 202 = key check pending


if __name__ == "__main__":
    main()
