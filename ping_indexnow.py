#!/usr/bin/env python3
"""Submit sitemap URLs to IndexNow (Bing, DuckDuckGo, and other participating engines)."""
import json, os, sys, urllib.error, urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.abspath(__file__))
KEY = "019f5f6abc5ec731eb485021bd7ffcaa"
HOST = "maxlothorn-7.github.io"
KEY_LOCATION = f"https://maxlothorn-7.github.io/linux-laptops/{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"
SITEMAP = os.path.join(ROOT, "sitemap.xml")
NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}

def sitemap_urls(path=SITEMAP):
    tree = ET.parse(path)
    urls = []
    for loc in tree.findall(".//sm:loc", NS):
        if loc.text:
            urls.append(loc.text.strip())
    if not urls:
        for loc in tree.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc"):
            if loc.text:
                urls.append(loc.text.strip())
    return urls

def payload(urls):
    return {
        "host": HOST,
        "key": KEY,
        "keyLocation": KEY_LOCATION,
        "urlList": urls,
    }

def main(argv):
    dry = "--dry-run" in argv
    urls = sitemap_urls()
    if not urls:
        raise SystemExit("no URLs found in sitemap.xml")
    body = payload(urls)
    if dry:
        print(json.dumps(body, indent=2))
        print(f"{len(urls)} URL(s); dry run, not submitted")
        return
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            print(resp.status, resp.reason)
            extra = resp.read().decode("utf-8", "replace").strip()
            if extra:
                print(extra)
    except urllib.error.HTTPError as e:
        sys.stderr.write(f"IndexNow HTTP {e.code}: {e.read().decode('utf-8', 'replace')}\n")
        raise SystemExit(1)

if __name__ == "__main__":
    main(sys.argv[1:])
