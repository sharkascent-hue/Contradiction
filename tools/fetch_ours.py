#!/usr/bin/env python3
"""Refresh content/ourvideos.json from our own YouTube channel's public feed (no key needed).

Usage: python3 fetch_ours.py <site_dir>
New uploads go to the top. Videos already in the file stay, so the list keeps growing past the 15 newest
that the feed returns. The file is only rewritten when something changed.
"""
import json, os, sys, time, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone

CHANNEL_ID = "UCSaFPlWxvMSaYd-N5apBXlw"   # youtube.com/@contradictionai
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
path = os.path.join(sys.argv[1], "content", "ourvideos.json")
old = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {"videos": []}

root = None
if os.environ.get("OURS_FEED_FILE"):           # for testing: read a saved copy of the feed
    root = ET.parse(os.environ["OURS_FEED_FILE"]).getroot()
for attempt in range(0 if root is not None else 5):   # the feed sometimes answers 503: try again a few times
    try:
        req = urllib.request.Request("https://www.youtube.com/feeds/videos.xml?channel_id=" + CHANNEL_ID, headers={"User-Agent": "Mozilla/5.0"})
        root = ET.fromstring(urllib.request.urlopen(req, timeout=30).read()); break
    except Exception as e:
        print("retry", attempt + 1, e, file=sys.stderr); time.sleep(8 + 6 * attempt)
if root is None:
    sys.exit(0)                                # leave the file as it is; the next run will try again

fresh = {}
for e in root.findall("a:entry", NS):
    vid = e.findtext("yt:videoId", "", NS)
    link = e.find("a:link", NS).get("href") if e.find("a:link", NS) is not None else ""
    if vid:
        fresh[vid] = {"id": vid, "title": e.findtext("a:title", "", NS).strip(), "at": e.findtext("a:published", "", NS), "short": "/shorts/" in link}

videos, seen = [], set()
for v in list(fresh.values()) + old["videos"]:   # newest from the feed first, then what we already had
    if v["id"] in seen: continue
    seen.add(v["id"]); videos.append(dict(v, **fresh.get(v["id"], {})))
dated = sorted([v for v in videos if v.get("at")], key=lambda v: v["at"], reverse=True)
videos = dated + [v for v in videos if not v.get("at")]
if videos != old["videos"]:
    out = {"updated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "channel": "https://www.youtube.com/@contradictionai", "videos": videos}
    json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("updated:", len(videos), "videos,", len([v for v in videos if v["id"] not in {o["id"] for o in old["videos"]}]), "new")
else:
    print("no change")
