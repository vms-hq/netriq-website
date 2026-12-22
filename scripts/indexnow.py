#!/usr/bin/env python3
"""
Tell IndexNow search engines (Bing and others) that pages changed.

Run it by hand once a change is live. It sends the URLs in sitemap.xml and
nothing else. Google doesn't use IndexNow, so submit the sitemap in Search
Console as well.

  python3 scripts/indexnow.py --dry-run   # print what would be sent
  python3 scripts/indexnow.py             # send it

The key is public by design: IndexNow reads /{KEY}.txt on the live site to
check that the sender controls it.
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

KEY = "6db311a51cc83e9750131bec1dad8b07"
HOST = "netriq.ai"

root = Path(__file__).resolve().parent.parent
urls = re.findall(r"<loc>(.*?)</loc>", (root / "sitemap.xml").read_text("utf-8"))
payload = {
    "host": HOST,
    "key": KEY,
    "keyLocation": f"https://{HOST}/{KEY}.txt",
    "urlList": urls,
}

if "--dry-run" in sys.argv:
    print(json.dumps(payload, indent=2))
    sys.exit(0)

req = urllib.request.Request(
    "https://api.indexnow.org/indexnow",
    data=json.dumps(payload).encode(),
    headers={"Content-Type": "application/json; charset=utf-8"},
)
with urllib.request.urlopen(req, timeout=30) as r:
    print(f"IndexNow answered {r.status} for {len(urls)} URLs")
