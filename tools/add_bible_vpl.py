#!/usr/bin/env python3
"""Add one Bible edition from an eBible.org VPL file to data/ without rebuilding the rest.

Usage: python3 add_bible_vpl.py <site_dir> <file_vpl.txt> <ID> <name> <sub> <tradition> <licence>
VPL files: https://ebible.org/Scriptures/<id>_vpl.zip  (one verse per line: "GEN 1:1 text")
Re-adding an edition with the same ID replaces it.
"""
import collections, json, os, sys
site, path, tid, name, sub, tradition, licence = sys.argv[1:8]
idx_path = os.path.join(site, "data", "index.json")
idx = json.load(open(idx_path, encoding="utf-8"))
known = {b["code"] for b in idx["books"]}
books = collections.OrderedDict()
for line in open(path, encoding="utf-8-sig"):
    line = line.rstrip("\n")
    if not line.strip(): continue
    code, ref, text = line.split(" ", 2)
    c, v = ref.split(":"); c, v = int(c), int(v.rstrip("abcdefghijklmnopqrstuvwxyz"))
    ch = books.setdefault(code, [])
    while len(ch) < c: ch.append([])
    while len(ch[c - 1]) < v: ch[c - 1].append("")
    ch[c - 1][v - 1] = (ch[c - 1][v - 1] + " " + " ".join(text.split())).strip()
assert not [c for c in books if c not in known], [c for c in books if c not in known]
os.makedirs(os.path.join(site, "data", tid), exist_ok=True)
listing = []
for code, chapters in books.items():
    json.dump(chapters, open(os.path.join(site, "data", tid, code + ".json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    listing.append([code, len(chapters)])
entry = {"id": tid, "name": name, "sub": sub, "tradition": tradition, "licence": licence, "corpus": "bible", "lang": "en", "books": listing}
tr = [t for t in idx["translations"] if t["id"] != tid]
at = max(i for i, t in enumerate(tr) if t["corpus"] == "bible" and t["lang"] == "en") + 1   # after the other English Bibles
idx["translations"] = tr[:at] + [entry] + tr[at:]
json.dump(idx, open(idx_path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(tid, len(listing), "books", sum(len(c) for ch in books.values() for c in ch), "verses")
