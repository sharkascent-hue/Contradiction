"""Build a real, indexable page for every section and every question, debate and hard question.

Each page is a copy of index.html (the full app) with its own address, title, description,
canonical link and preview tags, plus the page's text written into the HTML so search engines
can read it without running JavaScript. When the app starts on one of these addresses it shows
that page (app.js reads the path when there is no #). Also writes sitemap.xml, robots.txt and
404.html (any other address still opens the right page in the app).

Run from the site folder after editing content/ or index.html (tools/bump.sh runs it):
    python3 tools/build_share.py .
"""
import json, os, sys, html, re, shutil, datetime

SITE = "https://www.contradictionai.com/"
root = sys.argv[1] if len(sys.argv) > 1 else "."
J = lambda *p: json.load(open(os.path.join(root, *p), encoding="utf-8"))
e = lambda s: html.escape(str(s), quote=True)
TODAY = datetime.date.today().isoformat()


def flat(x):
    """All the text in a content block, in order (lists of strings, nested lists, dicts)."""
    if isinstance(x, str):
        return [x]
    if isinstance(x, list):
        return [t for i in x for t in flat(i)]
    if isinstance(x, dict):
        return [t for v in x.values() for t in flat(v)]
    return []


def clean(s):
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"\[\[[^|\]]+\|([^\]]+)\]\]", r"\1", s)
    return s.strip()


# ---------- the pages ----------
pages = []   # (path without slashes, title, description, [(heading, [paragraphs])], type)

SECTIONS = [
    ("ask", "Ask the AI", "Ask anything about Christianity, Islam and Judaism and get a straight answer from the Bible, the Quran, the hadith and the Talmud, with every passage linked."),
    ("spar", "Debate bot", "In a debate right now? Paste what they said and get a short reply to say out loud, the comeback to expect, and a question to throw back. Orthodox, Catholic, Protestant, Sunni, Shia or Jewish."),
    ("ours", "Our recent debates", "Our live debates on TikTok, broken down point by point: what was argued, how we answered, the passages, and where we slipped."),
    ("arsenal", "Debate arsenal", "The objections Christians hear most in debates with Muslims and Jehovah's Witnesses, with a reply to say out loud, the comebacks to expect, and questions to put back. Every reference checked."),
    ("jw", "Jehovah's Witnesses", "What Jehovah's Witnesses teach in their own words, where the New World Translation differs from the Greek and Hebrew, the arguments they bring, and what to say back. Every verse linked."),
    ("debates", "Debates", "The arguments Christian, Muslim and Jewish apologists actually make, in every direction, tested against the texts, with the best reply and a verdict."),
    ("hard", "The hard questions", "Women, slaves and captives, apostasy, holy war, child marriage and harsh punishments: the texts critics quote from each faith, in full, with how believers read them."),
    ("quiz", "Quiz", "How well do you know Christianity, Islam and Judaism? Easy, intermediate or hard, 10, 20 or 30 questions, straight from the scriptures."),
    ("faiths", "Compare the faiths", "What Christianity, Islam and Judaism each believe about God, Jesus, scripture, salvation and the afterlife, side by side, in their own words."),
    ("books", "Read the texts", "Read the Bible in several editions, the Quran with translations and the Hebrew Bible, with the original Hebrew, Greek and Arabic."),
    ("lib", "Library", "The source texts beyond the scriptures: creeds and catechisms, the Church Fathers, Sunni and Shia hadith, Quran commentaries, the Mishnah and Talmud."),
    ("talk", "Learn about your faith", "Talk to a priest, an imam or a rabbi about your faith, your doubts and your questions, out loud or by typing."),
    ("trainer", "Debate trainer", "Argue your side against an AI opponent from another faith and get scored out of 10."),
    ("videos", "Watch recent debates", "The newest debate videos from Christian, Muslim and Jewish channels, with the AI's take on the claims."),
    ("debaters", "The debaters", "David Wood, Sam Shamoun, Mohammed Hijab, Shabir Ally, Tovia Singer and more: their channels and main arguments."),
    ("stories", "Same story, side by side", "Adam, Noah, Abraham, Moses, Mary and Jesus in the Bible and the Quran, with the differences."),
    ("prophecies", "Prophecies", "The prophecies each faith points to, the passages, and how the other faiths read them."),
    ("timeline", "Timeline", "When the scriptures were written and when the key events happened in Christianity, Islam and Judaism."),
    ("muhammad", "The life of Muhammad", "The life of Muhammad in order, from the Quran, the hadith and Ibn Ishaq's biography, with every source linked, the disputed events marked and the Muslim answers given."),
    ("parallel", "Compare editions", "One passage in every translation on the site, with the original Hebrew, Greek or Arabic."),
    ("topics", "Topics and tools", "Every topic on the site: stories, prophecies, the timeline, translations and more."),
    ("about", "Why Contradiction AI", "Why we built Contradiction AI: the same standard for every faith, the actual texts, and answers you can check."),
    ("contact", "Contact us", "Questions, corrections, ideas for debates or topics. We read everything. Email info@contradictionai.com."),
    ("sources", "Sources and copyright", "Where every text on the site comes from and the licence it carries."),
    ("privacy", "Privacy", "What Contradiction AI stores and sends, and what it never does."),
    ("terms", "Terms", "The terms of use for Contradiction AI."),
]
for path, title, desc in SECTIONS:
    pages.append((path, title, desc, [], "website"))

FAITHS = [("christianity", "Christianity", "About 2.4 billion people. One God as Father, Son and Holy Spirit, and Jesus as God made man, who died and rose again. Orthodox, Catholic and Protestant."),
          ("islam", "Islam", "About 1.9 billion people. One God, Allah, whose final revelation is the Quran, given to Muhammad, the last prophet. Sunni and Shia."),
          ("judaism", "Judaism", "One God and his covenant with Israel, the Torah and the Hebrew Bible read with the Talmud. Orthodox, Conservative and Reform.")]
for slug, name, desc in FAITHS:
    pages.append(("faith/" + slug, name + ": beliefs, scripture and answers", desc, [], "article"))

for f in ("questions.json", "disputes.json", "questions2.json"):
    for q in J("content", f)["questions"]:
        secs = [(s.get("h", ""), [clean(t) for t in flat(s.get("body", []))]) for s in q["sections"]]
        pages.append(("q/" + q["slug"], q["title"], q["short"], secs, "article"))

for a in J("content", "debates.json")["arguments"]:
    secs = [("The argument", [a.get("argument", "")]), ("The response", [a.get("response", "")]), ("Assessment", [a.get("assessment", "")])]
    pages.append(("d/" + a["id"], a["title"], (a.get("argument") or "")[:300], secs, "article"))

for t in J("content", "hard.json")["topics"]:
    secs = [({"christian": "Christianity", "muslim": "Islam", "jewish": "Judaism"}.get(k, k), [clean(x) for x in flat(v.get("answer", ""))] + ["Texts: " + ", ".join(r for r, _ in v.get("texts", []))])
            for k, v in t["faiths"].items()]
    pages.append(("hard/" + t["id"], t["title"], t["short"], secs, "article"))

try:
    ours = J("content", "ours.json")
    for d in ours["debates"]:
        secs = [("Summary", [d["summary"]])] + [(x["title"], ["Their argument: " + x["claim"], "Our answer: " + x["answer"]]) for x in d["exchanges"]]
        pages.append(("ours/" + d["id"], d["title"] + " · Our debate", d["summary"][:300], secs, "article"))
except FileNotFoundError:
    pass

try:
    ar = J("content", "arsenal.json")
    for i, (path, title, desc, secs, kind) in enumerate(pages):
        if path == "arsenal":
            secs = [(e["claim"], [e["say"]] + ["If they say: " + b["they"] + " Then: " + b["you"] for b in e["back"]] + ["Texts: " + ", ".join(e["refs"])]) for e in ar["defence"]] + \
                   [("Ask them: " + e["ask"], [e["why"]] + ["Texts: " + ", ".join(e["refs"])]) for e in ar["attack"]]
            pages[i] = (path, title, desc, secs, kind)
except FileNotFoundError:
    pass

try:
    mh = J("content", "muhammad.json")
    for i, (path, title, desc, secs, kind) in enumerate(pages):
        if path == "muhammad":
            secs = [(x["label"] + ": " + x["title"], [clean(t) for t in x["text"]] + (["How Muslims answer: " + clean(x["muslims"])] if x.get("muslims") else [])) for x in mh["events"]] + \
                   [(h, [clean(t)]) for h, t in mh["record"]] + [("About the sources", [clean(t) for t in mh["sources"]])]
            pages[i] = (path, title, desc, secs, "article")
except FileNotFoundError:
    pass

# ---------- the list pages: write each one's own content into the page, so search engines see different pages, not copies of the home page ----------
def set_secs(path, secs):
    for i, (p, t, d, sc, k) in enumerate(pages):
        if p == path and not sc:
            pages[i] = (p, t, d, [(h, [clean(x) for x in ps if x]) for h, ps in secs], k)


def fill(fn):
    try:
        fn()
    except Exception as ex:      # a missing or changed content file must not stop the build
        print("list page skipped:", ex)


def _jw():
    j = J("content", "jw.json"); ar = J("content", "arsenal.json"); cat = "Jehovah\u2019s Witnesses"
    set_secs("jw", [("What they teach: " + b["h"], b["points"]) for b in j["beliefs"]] +
             [(x["ref"] + " in the New World Translation", ["Their Bible: " + x["nwt"], "Most Bibles: " + x["most"], x["note"]]) for x in j["nwt"]] +
             [(x["claim"], [x["say"]]) for x in ar["defence"] if x["cat"] == cat] +
             [("Ask them: " + x["ask"], [x["why"]]) for x in ar["attack"] if x["cat"] == cat] +
             [("From their own Bible", [o[0] + ": " + o[1] for o in j["own"]])] +
             [("What their books said about " + x["year"], ["Their book said: " + x["quote"] + " (" + x["where"] + ")", x["now"]]) for x in j.get("dates", [])])


def _ours():
    o = J("content", "ours.json"); v = J("content", "ourvideos.json")
    set_secs("ours", [(d["title"], [d["date"] + " \u00b7 " + d["where"], d["summary"]]) for d in o["debates"]] +
             [("Latest videos", [re.sub(r"\s*#shorts?\b", "", x["title"], flags=re.I) for x in v["videos"][:30]])])


fill(_jw); fill(_ours)
fill(lambda: set_secs("debates", [(x["title"], [(x.get("argument") or "")[:260]]) for x in J("content", "debates.json")["arguments"]]))
fill(lambda: set_secs("hard", [(t["title"], [t["short"]]) for t in J("content", "hard.json")["topics"]]))
fill(lambda: set_secs("stories", [(x["title"], [x["summary"]]) for x in J("content", "stories.json")["stories"]]))
fill(lambda: set_secs("prophecies", [(x["title"], [x.get("claim", ""), x.get("what_the_text_says", "")]) for x in J("content", "prophecies.json")["prophecies"]]))
fill(lambda: set_secs("timeline", [("The events", [x["year_label"] + ": " + x["title"] + ". " + x["text"] for x in J("content", "timeline.json")["events"]])]))
fill(lambda: set_secs("faiths", [(t["name"], [t["summary"]]) for t in J("content", "beliefs.json")["traditions"]]))
for _slug, _faith in (("christianity", "christian"), ("islam", "muslim"), ("judaism", "jewish")):
    fill(lambda: set_secs("faith/" + _slug, [(t["name"], [t["summary"]] + [p for sec in t["sections"] for p in sec.get("points", [])][:12]) for t in J("content", "beliefs.json")["traditions"] if t["faith"] == _faith]))
fill(lambda: set_secs("debaters", [(c["name"], [c.get("note", "")]) for c in J("content", "channels.json")["channels"]]))
fill(lambda: set_secs("books", [(t["name"], [t["sub"] + ". " + t["tradition"] + "."]) for t in J("data", "index.json")["translations"]]))
fill(lambda: set_secs("sources", [(t["name"], [t["licence"]]) for t in J("data", "index.json")["translations"]] + [("Library", [w["t"] + (", " + w["a"] if w.get("a") else "") + ". " + w.get("l", "") for w in J("lib", "index.json")])]))
fill(lambda: set_secs("lib", [(c, [w["t"] + (", " + w["a"] if w.get("a") else "") for w in J("lib", "index.json") if w["c"] == c]) for c in dict.fromkeys(w["c"] for w in J("lib", "index.json"))]))
fill(lambda: set_secs("topics", [(t["title"], [t.get("summary", "")]) for t in J("content", "guide.json")["topics"]]))
fill(lambda: set_secs("quiz", [(q["title"], [q.get("blurb", "")]) for q in J("content", "quiz.json")["quizzes"]]))
fill(lambda: set_secs("videos", [("Newest videos", [x["channel"] + ": " + x["title"] for x in J("content", "videos.json")["videos"][:60]])]))
fill(lambda: set_secs("parallel", [("Editions on this site", [t["name"] + " (" + t["sub"] + ")" for t in J("data", "index.json")["translations"]])]))

# ---------- write them ----------
tpl = open(os.path.join(root, "index.html"), encoding="utf-8").read()
tpl = re.sub(r"\s*<!--page:start-->.*?<!--page:end-->", "", tpl, flags=re.S)       # remove the home page's own block before copying


def head_for(path, title, desc, kind):
    url = SITE + (path + "/" if path else "")
    full = title if path == "" else title + " · Contradiction AI"
    return (f'<!--page:start--><title>{e(full)}</title>\n<meta name="description" content="{e(desc[:300])}">\n'
            f'<link rel="canonical" href="{url}">\n<meta property="og:title" content="{e(title)}">\n'
            f'<meta property="og:description" content="{e(desc[:300])}">\n<meta property="og:url" content="{url}">\n'
            f'<meta property="og:type" content="{kind}"><!--page:end-->')


def body_for(title, desc, secs, links=None):
    out = [f'<!--page:start--><div class="prerender"><h1>{e(title)}</h1><p>{e(desc)}</p>']
    for h, paras in secs:
        if h:
            out.append(f"<h2>{e(h)}</h2>")
        out += [f"<p>{e(p)}</p>" for p in paras if p]
    if links:
        out.append("<ul>" + "".join(f'<li><a href="/{p}/">{e(t)}</a></li>' for p, t in links) + "</ul>")
    out.append("</div><!--page:end-->")
    return "".join(out)


def make(path, title, desc, secs, kind, links=None, base=True):
    h = tpl
    h = re.sub(r"<title>.*?</title>\s*", "", h, count=1, flags=re.S)
    h = re.sub(r'<meta name="description"[^>]*>\s*', "", h, count=1)
    h = re.sub(r'<meta property="og:(title|description|type)"[^>]*>\s*', "", h)
    h = h.replace('<meta name="robots" content="noindex">', '<meta name="robots" content="index, follow">')
    h = h.replace("<head>\n", "<head>\n" + ('<base href="/">\n' if base else "") + head_for(path, title, desc, kind) + "\n", 1)
    h = h.replace('<div class="boot"><span class="mark spin"></span></div>', '<div class="boot"><span class="mark spin"></span></div>' + body_for(title, desc, secs, links), 1)
    return h


for d in ("q", "d", "hard", "ours", "faith"):
    shutil.rmtree(os.path.join(root, d), ignore_errors=True)
for path, title, desc, secs, kind in pages:
    out = os.path.join(root, path)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(make(path, title, desc, secs, kind))

# the home page: same file, with its own tags and a list of every section for crawlers
home_links = [(p, t) for p, t, _ in SECTIONS] + [("faith/" + s, n) for s, n, _ in FAITHS]
home = make("", "Contradiction AI · Christianity, Islam and Judaism, tested on the texts",
            "Ask anything about Christianity, Islam and Judaism. See what each faith believes, where they disagree, and the actual passages in the Bible, Quran, hadith and Talmud.",
            [], "website", home_links, base=False)
open(os.path.join(root, "index.html"), "w", encoding="utf-8").write(home)
# any other address: open the app there (404 status, so it is not indexed)
open(os.path.join(root, "404.html"), "w", encoding="utf-8").write(
    make("", "Page not found · Contradiction AI", "This page could not be found.", [], "website").replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex">'))

urls = [""] + [p for p, *_ in pages]
open(os.path.join(root, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{SITE}{u + '/' if u else ''}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(root, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
print(len(pages), "pages")
