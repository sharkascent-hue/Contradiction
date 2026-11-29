// Sam Shamoun's articles on answeringislam.blog, read live and only when a question needs them.
// Nothing from the blog is stored on the site: the AI gets the title, link and the relevant part of
// the article, puts the argument in its own words and links to the article.
const SITEMAP = "https://answeringislam.blog/sitemap-posts.xml";
let index = null, indexAt = 0;
const UA = { "User-Agent": "ContradictionAI/1.0 (comparative religion site; reads single articles on demand)" };

async function loadIndex() {
  if (index && Date.now() - indexAt < 864e5) return index;
  const xml = await (await fetch(SITEMAP, { headers: UA })).text();
  index = [...xml.matchAll(/<loc>(https:\/\/answeringislam\.blog\/([a-z0-9-]+)\/)<\/loc>(?:<lastmod>([^<]+)<\/lastmod>)?/g)]
    .map(m => ({ url: m[1], words: m[2].split("-"), date: (m[3] || "").slice(0, 10) }));
  indexAt = Date.now();
  return index;
}
const STOP = new Set("a an the of in on is are was were do does did to and or what why how who where when i me my about say says with for from it its that this be by as at vs not".split(" "));
const stem = w => w.replace(/(ings|ing|ies|es|s)$/, "");
const unhtml = s => s.replace(/<(script|style)[\s\S]*?<\/\1>/g, " ").replace(/<br\s*\/?>|<\/p>|<\/li>|<\/h\d>|<\/blockquote>/g, "\n").replace(/<[^>]+>/g, " ")
  .replace(/&nbsp;|&#xa0;/g, " ").replace(/&amp;/g, "&").replace(/&quot;/g, '"').replace(/&#x27;|&#39;|&#x2019;/g, "'").replace(/&#x201[cd];/g, '"').replace(/&lt;/g, "<").replace(/&gt;/g, ">")
  .replace(/&#x([0-9a-f]+);/gi, (m, h) => String.fromCodePoint(parseInt(h, 16))).replace(/[ \t]+/g, " ").replace(/\n\s*\n+/g, "\n\n").trim();

async function readArticle(url, terms) {
  const r = await fetch(url, { headers: UA });
  if (!r.ok) return null;
  const h = await r.text();
  const meta = name => ((h.match(new RegExp('<meta (?:name|property)="' + name + '" content="([^"]*)"')) || [])[1] || "");
  const author = meta("twitter:data1");
  if (!/shamoun/i.test(author)) return null;                         // only Sam Shamoun's own articles
  const a = h.indexOf("<article"), b = h.lastIndexOf("</article>");
  const text = unhtml(a >= 0 && b > a ? h.slice(a, b) : h);
  // the most relevant stretch of the article, about 2,500 characters
  const low = text.toLowerCase(), hits = terms.map(t => low.indexOf(t)).filter(i => i >= 0);
  const at = hits.length ? Math.max(0, Math.min(...hits) - 400) : 0;
  return { title: unhtml(meta("og:title")), url, author, text: (at ? "…" : "") + text.slice(at, at + 2500) + (text.length > at + 2500 ? "…" : "") };
}

export async function searchShamoun(query, limit = 3) {
  const terms = [...new Set(String(query).toLowerCase().replace(/[^a-z0-9 ]+/g, " ").split(/\s+/).filter(w => w.length > 1 && !STOP.has(w)))].slice(0, 8);
  if (!terms.length) return [];
  const st = terms.map(stem);
  const ranked = (await loadIndex()).map(p => {
    const ws = p.words.map(stem);
    const n = st.filter(t => ws.some(w => w === t || (t.length > 3 && w.startsWith(t)))).length;
    return [n + (n === st.length ? 2 : 0) + (p.date > "2020" ? 0.2 : 0), p];
  }).filter(([n]) => n >= Math.min(2, st.length)).sort((a, b) => b[0] - a[0]).slice(0, 8).map(r => r[1]);
  const out = [];
  for (const p of ranked) {                                           // one article at a time, stop once we have enough
    const art = await readArticle(p.url, terms).catch(() => null);
    if (art) out.push(art);
    if (out.length >= limit) break;
  }
  return out;
}
