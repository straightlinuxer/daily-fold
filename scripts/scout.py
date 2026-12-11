#!/usr/bin/env python3
"""Daily Fold scout: sweep RSS wires + Hacker News, dedupe, emit candidates.

Stdlib only. Output: data/candidates.json (newest first) and data/seen.json
(hash memory so the same headline is never offered twice).
Usage: python3 scripts/scout.py [--limit N]
"""

import hashlib, json, sys, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HDR = {
    "User-Agent": "Mozilla/5.0 (daily-fold scout; +https://github.com/straightlinuxer/daily-fold)"
}

FEEDS = {  # source -> (url, category)
    "BBC World": ("https://feeds.bbci.co.uk/news/world/rss.xml", "World"),
    "Guardian World": ("https://www.theguardian.com/world/rss", "World"),
    "Guardian Tech": ("https://www.theguardian.com/technology/rss", "Tech"),
    "Ars Technica": ("https://feeds.arstechnica.com/arstechnica/index", "Tech"),
    "TechCrunch": ("https://techcrunch.com/feed/", "AI"),
    "NASA Breaking": ("https://www.nasa.gov/rss/dyn/breaking_news.rss", "Science"),
}


def fetch(url):
    req = urllib.request.Request(url, headers=HDR)
    return urllib.request.urlopen(req, timeout=20).read()


def norm(title):
    return " ".join("".join(c if c.isalnum() else " " for c in title.lower()).split())


def parse_feed(raw):
    """Yield (title, link, published) from RSS 2.0 or Atom."""
    root = ET.fromstring(raw)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    items = root.findall(".//item")
    if items:
        for it in items:
            yield (
                (it.findtext("title") or "").strip(),
                (it.findtext("link") or "").strip(),
                (it.findtext("pubDate") or "").strip(),
            )
    else:
        for e in root.findall(".//a:entry", ns):
            link = e.find("a:link", ns)
            yield (
                (e.findtext("a:title", default="", namespaces=ns) or "").strip(),
                (link.get("href") if link is not None else ""),
                (e.findtext("a:updated", default="", namespaces=ns) or "").strip(),
            )


def hn_top(limit=15):
    url = "https://hn.algolia.com/api/v1/search_by_date?" + urllib.parse.urlencode(
        {"tags": "story", "hitsPerPage": limit, "numericFilters": "points>80"}
    )
    data = json.loads(fetch(url))
    for h in data.get("hits", []):
        if h.get("url") and h.get("title"):
            yield (
                h["title"].strip(),
                h["url"],
                datetime.fromtimestamp(h["created_at_i"], timezone.utc).isoformat(),
            )


def main():
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else 5
    seen_path = ROOT / "data/seen.json"
    seen = set(json.loads(seen_path.read_text())) if seen_path.exists() else set()
    posts_path = ROOT / "data/posts.json"
    if posts_path.exists():
        for p in json.loads(posts_path.read_text()):
            seen.add(hashlib.sha256(norm(p["title"]).encode()).hexdigest())

    fresh = []
    for source, (url, cat) in FEEDS.items():
        try:
            for title, link, pub in list(parse_feed(fetch(url)))[:limit]:
                if not title or not link:
                    continue
                h = hashlib.sha256(norm(title).encode()).hexdigest()
                if h in seen:
                    continue
                seen.add(h)
                fresh.append(
                    {
                        "title": title,
                        "url": link,
                        "source": source,
                        "category": cat,
                        "published": pub,
                    }
                )
        except Exception as e:  # one dead feed must not kill the scout
            print(f"  ! {source} failed: {e}", file=sys.stderr)
    try:
        for title, link, pub in hn_top():
            h = hashlib.sha256(norm(title).encode()).hexdigest()
            if h in seen:
                continue
            seen.add(h)
            fresh.append(
                {
                    "title": title,
                    "url": link,
                    "source": "Hacker News",
                    "category": "Tech",
                    "published": pub,
                }
            )
    except Exception as e:
        print(f"  ! Hacker News failed: {e}", file=sys.stderr)

    out = ROOT / "data/candidates.json"
    out.write_text(json.dumps(fresh, indent=2, ensure_ascii=False))
    seen_path.write_text(json.dumps(sorted(seen), indent=1))
    print(f"Scout complete: {len(fresh)} new candidates -> {out}")
    for c in fresh:
        print(f"  [{c['category']:7}] {c['source']:15} {c['title']}")


if __name__ == "__main__":
    main()
