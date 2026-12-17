"""Verify every reference in content/arsenal.json exists in the site's own texts."""
import json, os, re, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
idx = json.load(open(f"{R}/data/index.json"))
NAME = {b["name"].lower(): b["code"] for b in idx["books"]}
NAME["psalm"] = NAME.get("psalms", "PSA"); NAME["song of songs"] = "SOL"
HAD = {"bukhari": "hadith-bukhari", "muslim": "hadith-muslim", "abu dawud": "hadith-abudawud", "tirmidhi": "hadith-tirmidhi"}
_c = {}
def load(p):
    if p not in _c: _c[p] = json.load(open(p)) if os.path.exists(p) else None
    return _c[p]
def hadith(col, n):
    d = f"{R}/lib/{HAD[col]}"; nums = load(f"{d}/nums.json") or {}
    for k, (f, i) in nums.items():
        if k == n or k.split(".")[0].split(" ")[0] == n:
            return load(f"{d}/{f}.json")["items"][i]["e"]
def check(ref):
    m = re.match(r"(Quran) (\d+):(\d+)$", ref)
    if m:
        s = load(f"{R}/data/PICK/Q{m[2]}.json"); v = int(m[3])
        return s and v <= len(s[0]) and s[0][v-1]
    m = re.match(r"(Sahih al-Bukhari|Sahih Muslim|Sunan Abi Dawud|Jami' at-Tirmidhi) (\d+)$", ref)
    if m: return hadith({"Sahih al-Bukhari": "bukhari", "Sahih Muslim": "muslim", "Sunan Abi Dawud": "abu dawud", "Jami' at-Tirmidhi": "tirmidhi"}[m[1]], m[2])
    m = re.match(r"(.+?) (\d+):(\d+)$", ref)
    if m:
        code = NAME.get(m[1].lower())
        if not code: return None
        b = load(f"{R}/data/WEB/{code}.json"); c, v = int(m[2]), int(m[3])
        return b and c <= len(b) and v <= len(b[c-1]) and b[c-1][v-1]
a = json.load(open(f"{R}/content/arsenal.json")); bad = 0
show = sys.argv[1:]
for e in a["defence"] + a["attack"]:
    for r in e["refs"]:
        t = check(r)
        if not t: bad += 1; print("MISSING", e["id"], r)
        elif r in show or "all" in show: print(r, "::", str(t)[:300])
print("bad:", bad)
