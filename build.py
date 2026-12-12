import os, html, json, shutil, datetime
from content import SITE, GUIDES, PLAN, ROUNDUPS
URL = os.environ.get("SITE_URL", "").rstrip("/")
OUT = "out"
TODAY = datetime.date.today().isoformat()
e = html.escape

CSS = """@font-face{font-family:Bitter;src:url(fonts/bitter.woff2) format("woff2");font-weight:100 900;font-display:swap}
@font-face{font-family:"DM Sans";src:url(fonts/dmsans.woff2) format("woff2");font-weight:100 1000;font-display:swap}
:root{--ink:#0e1330;--mut:#505775;--paper:#f6f5ff;--sheet:#fff;--mark:#ffd60a;--agree:#0b9c75;--split:#e0561f;--skip:#c4233a;--rule:#d9d6f0;--blue:#2a3bff;--coral:#ff5a4d;--mint:#19c39a;--f1:Bitter,Georgia,serif;--f2:"DM Sans",system-ui,sans-serif}
main{padding-top:32px}*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:17px/1.6 var(--f2);color:var(--ink);background:var(--paper)}
a{color:var(--ink);text-decoration-color:var(--agree);text-decoration-thickness:2px;text-underline-offset:3px}a:hover{background:var(--mark)}
:focus-visible{outline:3px solid var(--ink);outline-offset:2px}
.w{max-width:720px;margin:0 auto;padding:0 20px}.wide{max-width:1000px}
header{border-bottom:3px solid var(--ink);background:var(--blue);color:#fff}header a{color:#fff}header .w{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px 18px;padding-top:14px;padding-bottom:14px;max-width:1000px}
.logo{font:800 22px var(--f1);text-decoration:none;letter-spacing:-.02em}.logo:hover{background:none;color:#fff}.logo span{background:var(--mark);color:var(--ink);padding:0 6px;margin-left:2px;transform:rotate(-2deg);display:inline-block}
nav a{margin-left:18px;font-weight:600;font-size:15px;text-decoration:none}nav a:hover{background:var(--mark);color:var(--ink)}
h1{font:800 clamp(30px,5vw,46px)/1.12 var(--f1);letter-spacing:-.025em;margin:40px 0 14px;text-wrap:balance;background:linear-gradient(transparent 70%,var(--mark) 70%);display:inline;box-decoration-break:clone;-webkit-box-decoration-break:clone}h1+p,h1+.lead{margin-top:18px}
h2{font:700 24px/1.25 var(--f1);letter-spacing:-.015em;margin:40px 0 8px}
p{margin:0 0 14px;max-width:68ch}.lead{font-size:19px;color:var(--mut);max-width:60ch}
.meta{color:var(--mut);font-size:14px}
.disc{border-left:4px solid var(--rule);padding:2px 0 2px 14px;font-size:14px;color:var(--mut);margin:22px 0}
.verdict{background:var(--mark);border:2px solid var(--ink);border-radius:2px;padding:16px 20px;margin:26px 0;box-shadow:6px 6px 0 var(--blue)}
.verdict b{font:800 15px var(--f1);display:block;margin-bottom:4px}
.herowrap{background:var(--blue);color:#fff;border-bottom:3px solid var(--ink);overflow:hidden}.hero{display:grid;grid-template-columns:1.6fr 1fr;gap:24px;align-items:center;padding:44px 20px 50px;max-width:1000px;margin:0 auto}.hero h1{margin:0 0 16px;font-size:clamp(36px,6.4vw,64px);background:none;display:block;color:#fff}.hero .lead{color:#dfe3ff;max-width:46ch;margin:0}.hero b.m{background:var(--mark);color:var(--ink);padding:0 8px;display:inline-block;transform:rotate(-1.5deg)}.heroart{position:relative}.heroart svg{width:100%;height:auto;display:block}.stickers{position:absolute;inset:0;pointer-events:none}.st{position:absolute;border:3px solid var(--ink);border-radius:16px;padding:12px 16px;font:800 20px/1.15 var(--f1);color:var(--ink);box-shadow:5px 5px 0 var(--ink)}.st small{display:block;font:600 13px var(--f2);margin-top:4px}.st{font-size:17px;padding:9px 13px}.st.a{background:var(--mint);left:-8%;top:-2%;transform:rotate(-5deg)}.st.s{background:var(--coral);right:-2%;bottom:2%;transform:rotate(4deg)}.pageart{background:var(--blue);border:3px solid var(--ink);border-radius:14px;box-shadow:6px 6px 0 var(--ink);padding:10px;margin:0 0 30px;overflow:hidden}.pageart svg{display:block;width:100%;max-height:190px}.pageart:not(.art){padding:0;background:var(--ink)}.pageart img{display:block;width:100%;height:clamp(150px,26vw,260px);object-fit:cover}.pageart.art{padding:10px}.strip{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin:34px 0 6px}.ph{margin:0;border:3px solid var(--ink);border-radius:12px;overflow:hidden;box-shadow:5px 5px 0 var(--ink);background:var(--ink)}.ph img{display:block;width:100%;height:190px;object-fit:cover}.ph.t1{transform:rotate(-1.6deg)}.ph.t2{transform:rotate(1.2deg)}.ph.t3{transform:rotate(-.8deg)}.credit{font-size:12.5px;margin-top:10px}
.rows{list-style:none;margin:8px 0 0;padding:0;border-top:3px solid var(--ink)}
.rows li{border-bottom:1px solid var(--rule)}.rows a{display:grid;grid-template-columns:1fr auto;gap:2px 16px;padding:14px 4px;text-decoration:none}
.rows a:hover{background:#fff3b0}.rows strong{font:700 19px/1.3 var(--f1)}.rows em{font-style:normal;color:var(--mut);font-size:15px;grid-column:1}
.rows .tag{grid-column:2;grid-row:1;align-self:start;font-size:13px;font-weight:800;border:2px solid var(--ink);padding:1px 10px;border-radius:99px;white-space:nowrap;background:var(--mark)}.rows .t-c{background:var(--coral);color:#fff}.rows .t-s{background:var(--blue);color:#fff}.rows .t-g{background:var(--mint)}
.sec{font:700 14px var(--f2);margin:44px 0 0;color:var(--mut)}
.pick{margin-top:52px;border-top:3px solid var(--blue)}.pick h2{margin-top:18px}.pick .lab{display:inline-block;background:var(--coral);color:#fff;border:2px solid var(--ink);font-weight:800;font-size:13px;padding:2px 12px;border-radius:99px;transform:rotate(-1deg)}
table{border-collapse:collapse;width:100%;font-size:15px;background:var(--sheet);border:1px solid var(--rule)}
td,th{border-bottom:1px solid var(--rule);padding:8px 12px;vertical-align:top;text-align:left}td:first-child{color:var(--mut);width:30%;font-weight:600}thead td,th{font-weight:800;background:#e6e8ff}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:18px 0}.col{background:var(--sheet);border:2px solid var(--ink);border-top:8px solid var(--agree);border-radius:6px;padding:12px 16px;box-shadow:4px 4px 0 var(--ink)}
.col.split{border-top-color:var(--split)}.col h3{font:800 15px var(--f1);margin:0 0 6px}.col.agree h3{color:var(--agree)}.col.split h3{color:var(--split)}.col p{font-size:15.5px;margin-bottom:8px}
.fit{display:grid;grid-template-columns:1fr 1fr;gap:16px;font-size:15.5px}.fit p{margin:0}.fit .skip{color:var(--skip)}
.btn{display:inline-block;background:var(--coral);color:#fff;border:2px solid var(--ink);padding:11px 20px;border-radius:99px;text-decoration:none;font-weight:800;margin:14px 10px 0 0;box-shadow:4px 4px 0 var(--ink);transition:transform .12s,box-shadow .12s}
.btn:hover{background:var(--coral);color:#fff;transform:translate(-2px,-2px);box-shadow:6px 6px 0 var(--ink)}
details{border-top:1px solid var(--rule);padding:10px 0}summary{cursor:pointer;font-weight:700}
footer{border-top:3px solid var(--ink);background:#e6e8ff;margin-top:64px;padding:22px 0 40px;font-size:14px;color:var(--mut)}footer .w{max-width:1000px}
@media(max-width:640px){.strip{grid-template-columns:1fr;gap:14px}.ph img{height:150px}.hero{grid-template-columns:1fr;padding:30px 20px 36px}.hero{gap:6px}.cols,.fit{grid-template-columns:1fr}.rows a{grid-template-columns:1fr}.rows .tag{grid-column:1;grid-row:auto;justify-self:start;margin-top:4px}body{font-size:16.5px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}"""

INK="#0e1330"
def watch(x=0,y=0,k=1,strap="#ff5a4d",face="#fff3b8",ring="#19c39a",rot=0):
    return f"""<g transform="translate({x} {y}) rotate({rot} 100 135) scale({k})" stroke="{INK}" stroke-width="4" stroke-linejoin="round">
<rect x="62" y="0" width="76" height="62" rx="14" fill="{strap}"/><rect x="62" y="208" width="76" height="70" rx="14" fill="{strap}"/>
<rect x="170" y="96" width="12" height="32" rx="5" fill="{ring}"/>
<rect x="30" y="46" width="140" height="172" rx="38" fill="{INK}"/><rect x="42" y="58" width="116" height="148" rx="28" fill="{face}"/>
<text x="100" y="112" text-anchor="middle" font-family="Bitter,Georgia,serif" font-weight="800" font-size="34" fill="{INK}" stroke="none">10:09</text>
<circle cx="100" cy="158" r="22" fill="none" stroke="#fff" stroke-width="9"/><path d="M100 136 a22 22 0 1 1 -21 29" fill="none" stroke="{ring}" stroke-width="9" stroke-linecap="round"/>
<circle cx="100" cy="158" r="5" fill="{INK}" stroke="none"/></g>"""
def buds(x=0,y=0,k=1,body="#19c39a",rot=0):
    return f"""<g transform="translate({x} {y}) rotate({rot} 80 100) scale({k})" stroke="{INK}" stroke-width="4" stroke-linejoin="round">
<rect x="0" y="62" width="160" height="116" rx="40" fill="{body}"/><path d="M6 100 H154" stroke-width="3" fill="none"/>
<circle cx="80" cy="140" r="9" fill="#ffd60a"/>
<rect x="36" y="22" width="16" height="52" rx="8" fill="#fff"/><circle cx="44" cy="22" r="22" fill="#fff"/><circle cx="44" cy="22" r="8" fill="none"/>
<rect x="108" y="22" width="16" height="52" rx="8" fill="#fff"/><circle cx="116" cy="22" r="22" fill="#fff"/><circle cx="116" cy="22" r="8" fill="none"/></g>"""
def art_hero():
    return f"""<svg viewBox="0 -30 440 360" role="img" aria-label="Illustration of a smartwatch and a pair of earbuds in a charging case"><circle cx="230" cy="170" r="140" fill="#4a59ff"/><circle cx="360" cy="70" r="34" fill="#ffd60a" stroke="{INK}" stroke-width="4"/>{watch(20,20,1)}{buds(250,120,1.05,rot=6)}</svg>"""
PHOTOS = {
 "watch": ("assets/watch-grey.webp", "A smartwatch with a colourful app screen lying on a grey surface", "50% 55%"),
 "watch2": ("assets/watch-sunset.webp", "A smartwatch on a wrist at sunset showing a time of 18:30", "50% 45%"),
 "buds": ("assets/earbuds-blue.webp", "Wireless earbuds in an open charging case on top of a phone, on a blue background", "60% 55%"),
}
def photo(kind, cls="pageart"):
    src, alt, pos = PHOTOS[kind]
    return f'<div class="{cls}"><img src="{src}" alt="{alt}" width="1000" height="260" style="object-position:{pos}" loading="eager" decoding="async"></div>'
def speaker(x,y,s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="20" width="150" height="110" rx="34" fill="#0e1330"/>'
            '<circle cx="75" cy="75" r="36" fill="#2a3bff" stroke="#ffd60a" stroke-width="5"/><circle cx="75" cy="75" r="14" fill="#0e1330"/>'
            '<rect x="56" y="104" width="38" height="6" rx="3" fill="#ff5a4d"/><path d="M104 20 q22 -34 46 -8" fill="none" stroke="#19c39a" stroke-width="6" stroke-linecap="round"/></g>')
def panel(kind):
    if kind=="speaker":
        inner=f'<svg viewBox="0 0 520 190" role="img" aria-label="Illustration of two small Bluetooth speakers"><circle cx="260" cy="95" r="92" fill="#4a59ff"/>{speaker(130,20,.95)}{speaker(250,48,.75)}</svg>'
        return f'<div class="pageart art">{inner}</div>'
    if kind in PHOTOS: return photo(kind)
    inner=f'<svg viewBox="0 0 520 190" role="img" aria-label="Illustration of a smartwatch and earbuds"><circle cx="260" cy="95" r="92" fill="#4a59ff"/>{watch(150,-18,.74)}{buds(290,30,.85,rot=6)}</svg>'
    return f'<div class="pageart art">{inner}</div>'
def strip():
    items = [("watch2","t1"),("buds","t2"),("watch","t3")]
    out = ""
    for k,c in items:
        src, alt, pos = PHOTOS[k]
        out += f'<figure class="ph {c}"><img src="{src}" alt="{alt}" width="600" height="420" style="object-position:{pos}" loading="lazy" decoding="async"></figure>'
    return f'<div class="strip">{out}</div>'

def page(path, title, desc, body, jsonld=None, noindex=False, wide=False, hero=""):
    canon = f'<link rel="canonical" href="{URL}/{path}">' if URL else ""
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j)}</script>' for j in (jsonld or []))
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    h = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{canon}{robots}
<style>{CSS}</style>{ld}</head><body>
<header><div class="w"><a class="logo" href="index.html">Gadget<span>Guide</span> India</a><nav><a href="guides.html">Guides</a><a href="about.html">About</a></nav></div></header>{hero}
<main class="w{" wide" if wide else ""}">{body}</main>
<footer><div class="w wide">As an Amazon Associate we earn from qualifying purchases. <a href="disclosure.html">Disclosure</a> · <a href="privacy.html">Privacy</a> · <a href="about.html">About</a><p class="credit">Photos from Unsplash by Simon Daoudi, Clement Lauwaert and Georgiy Lyamin.</p></div></footer></body></html>"""
    os.makedirs(os.path.dirname(os.path.join(OUT, path)) or OUT, exist_ok=True)
    open(os.path.join(OUT, path), "w", encoding="utf-8").write(h)

DISC = '<p class="disc">Some links on this site are affiliate links. If you buy through them we may earn a commission at no extra cost to you. Our verdicts are written by us. <a href="disclosure.html">Read more</a>.</p>'

def guide_page(g):
    secs = "".join(f"<h2>{e(h)}</h2><p>{e(t)}</p>" for h, t in g["sections"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in g["faq"])
    body = f"""{panel("watch" if "watch" in g["slug"] else ("buds" if "neckband" in g["slug"] else "both"))}<h1>{e(g['title'])}</h1><p class="lead">{e(g['intro'])}</p><p class="meta">Last updated {TODAY}</p>{DISC}{secs}<h2>Questions</h2>{faq}"""
    ld = [{"@context":"https://schema.org","@type":"Article","headline":g["title"],"description":g["desc"],"dateModified":TODAY},
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in g["faq"]]}]
    page(f"{g['slug']}.html", g["title"], g["desc"], body, ld)


def amz(q):
    t = f"&tag={SITE['amazon_tag']}" if SITE["amazon_tag"] else ""
    import urllib.parse
    return "https://www.amazon.in/s?k=" + urllib.parse.quote_plus(q) + t

def links(src):
    return ", ".join(f'<a href="{u}" rel="nofollow noopener">{e(n)}</a>' for n, u in src)

def roundup_page(r):
    out = ""
    for i, p in enumerate(r["picks"], 1):
        rows = "".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td></tr>" for a, b in p["specs"])
        sn, su = p["spec_src"]
        out += f"""<section class="pick"><h2>{i}. {e(p['name'])}</h2><span class="lab">{e(p['label'])}</span>
<table style="margin-top:14px"><tbody>{rows}</tbody></table><p class="meta" style="margin-top:6px">Specs from <a href="{su}" rel="nofollow noopener">{e(sn)}</a>.</p>
<div class="cols"><div class="col agree"><h3>Reviewers agree</h3><p>{e(p['agree'])}</p><p class="meta">Sources: {links(p['agree_src'])}</p></div>
<div class="col split"><h3>Reviewers split</h3><p>{e(p['split'])}</p><p class="meta">Sources: {links(p['split_src'])}</p></div></div>
<div class="fit"><p><strong>Good for.</strong> {e(p['for'])}</p><p class="skip"><strong>Skip it if.</strong> {e(p['skip'])}</p></div>
<a class="btn" href="{amz(p['search'])}" rel="sponsored nofollow noopener" target="_blank">Check price on Amazon</a></p></section>"""
    body = f"""{panel("speaker" if "speaker" in r["slug"] else ("watch" if ("watch" in r["slug"] or "band" in r["slug"]) else "buds"))}<h1>{e(r['title'])}</h1><p class="lead">{e(r['intro'])}</p><p class="meta">Last updated {TODAY}</p>{DISC}
<div class="verdict"><b>Our verdict</b>{e(r['verdict'])}</div>{out}<h2>How we choose</h2><p>{e(r['how'])}</p>"""
    page(f"{r['slug']}.html", r["title"], r["desc"], body, [{"@context":"https://schema.org","@type":"Article","headline":r["title"],"description":r["desc"],"dateModified":TODAY}])

def compare_page():
    r = next(x for x in ROUNDUPS if x["slug"] == "best-smartwatches-under-5000")
    a, b = r["picks"][0], r["picks"][1]
    title = f"{a['name']} vs {b['name']}: which should you buy?"
    desc = "A side-by-side look at two budget smartwatches in India, based on published reviews and spec sheets."
    rows = [("Display", "1.96 inch AMOLED, 410 by 502", "1.32 inch AMOLED, 466 by 466, 620 nits peak"),
            ("Shape", "Rectangular", "Round"),
            ("Battery claim", "Up to 18 days (maker). A buyer reported 7 to 8 days with always-on display", "Up to 11 days (maker)"),
            ("GPS", "Built-in, five systems. No independent accuracy test found", "Built-in, but reviewers disagree on accuracy"),
            ("Water rating", "5 ATM", "IP68"),
            ("Calling", "Bluetooth calling with dual-microphone noise reduction", "Bluetooth calling, reported to work well for hands-free calls"),
            ("Weight", "29.2 g without strap", "Not stated in the sources we used")]
    tb = "".join(f"<tr><td>{e(x)}</td><td>{e(y)}</td><td>{e(z)}</td></tr>" for x, y, z in rows)
    body = f"""{panel("watch")}<h1>{e(title)}</h1><p class="lead">Both are budget watches with GPS and calling. They differ in screen, shape and how much reviewers trust the GPS.</p><p class="meta">Last updated {TODAY}. Based on published reviews, not our own testing.</p>{DISC}
<div class="verdict"><b>Short answer</b> Buy the Redmi Watch 5 Lite for the bigger screen and longer claimed battery. Buy the CMF Watch Pro 2 for the round design. If you run with GPS, neither has a proven accuracy record in the reviews we found.</div>
<h2>Side by side</h2><table><thead><tr><td></td><td><strong>{e(a['name'])}</strong></td><td><strong>{e(b['name'])}</strong></td></tr></thead><tbody>{tb}</tbody></table>
<h2>Choose {e(a['name'])} if</h2><p>{e(a['for'])}</p><h2>Choose {e(b['name'])} if</h2><p>{e(b['for'])}</p>
<h2>Skip either if</h2><p><strong>{e(a['name'])}:</strong> {e(a['skip'])}</p><p><strong>{e(b['name'])}:</strong> {e(b['skip'])}</p>
<p>Full sources for every claim are on the <a href="{r['slug']}.html">shortlist page</a>.</p>
<p><a class="btn" href="{amz(a['search'])}" rel="sponsored nofollow noopener" target="_blank">Check {e(a['name'])} on Amazon</a> &nbsp; <a class="btn" href="{amz(b['search'])}" rel="sponsored nofollow noopener" target="_blank">Check {e(b['name'])} on Amazon</a></p>"""
    page("redmi-watch-5-lite-vs-cmf-watch-pro-2.html", title, desc, body, [{"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,"dateModified":TODAY}])
    return title, desc

def main():
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
    for g in GUIDES: guide_page(g)
    for r in ROUNDUPS: roundup_page(r)
    ct, cd = compare_page()
    shutil.copytree("fonts", f"{OUT}/fonts"); shutil.copytree("assets", f"{OUT}/assets")
    def row(href, title, desc, tag): return f'<li><a href="{href}"><strong>{e(title)}</strong><span class="tag t-{tag[0].lower()}">{tag}</span><em>{e(desc)}</em></a></li>'
    picks = row("redmi-watch-5-lite-vs-cmf-watch-pro-2.html", ct, cd, "Compare") + "".join(row(f"{r['slug']}.html", r["title"], r["desc"], "Shortlist") for r in ROUNDUPS)
    guides = "".join(row(f"{g['slug']}.html", g["title"], g["desc"], "Guide") for g in GUIDES)
    hero = f"""<div class="herowrap"><div class="hero"><div><h1>See where reviewers agree, and <b class="m">where they don't.</b></h1><p class="lead">Smartwatches and earbuds for India. We read the published reviews, show you the verdict first, and say who should skip each product.</p></div><div class="heroart">{art_hero()}<div class="stickers" aria-hidden="true"><div class="st a">Reviewers agree<small>safe to trust</small></div><div class="st s">Reviewers split<small>read before you buy</small></div></div></div></div></div>"""
    page("index.html", f"{SITE['name']}: {SITE['tag']}", SITE["tag"],
         f"""{strip()}<p class="sec">Shortlists and comparisons</p><ul class="rows">{picks}</ul>
<p class="sec">Buying guides</p><ul class="rows">{guides}</ul>{DISC}""", wide=True, hero=hero)
    page("guides.html", "All guides", "Buying guides for smartwatches and earbuds in India.", f'<h1>All pages</h1><p class="sec">Shortlists and comparisons</p><ul class="rows">{picks}</ul><p class="sec">Buying guides</p><ul class="rows">{guides}</ul>')
    page("about.html", "About", "Who runs this site and how we write our guides.",
         "<h1>About</h1><p>We write buying guides for smartwatches and earbuds in India. Every page opens with a verdict, says who should skip the product, and links to the sources we used.</p><p>We do not type prices by hand. To see the current price, use the button on the Amazon page.</p><p>We earn a commission on some purchases made through our links. This never changes our verdict.</p>")
    page("disclosure.html", "Affiliate disclosure", "How this site earns money.",
         "<h1>Affiliate disclosure</h1><p>As an Amazon Associate we earn from qualifying purchases. Links to Amazon are affiliate links. Buying through them costs you nothing extra.</p><p>Videos on this site are shown with the official YouTube embedded player. They belong to their creators.</p>")
    page("privacy.html", "Privacy", "Privacy policy.",
         "<h1>Privacy</h1><p>This site uses cookies for analytics and, once approved, for advertising. Third-party vendors including Google may use cookies to serve ads. You can opt out of personalised ads in Google's Ads Settings.</p><p>By using this site you also agree to the <a href=\"https://www.youtube.com/t/terms\">YouTube Terms of Service</a> for embedded videos.</p>")
    page("404.html", "Page not found", "Page not found.", "<h1>Page not found</h1><p><a href=\"index.html\">Go to the home page</a></p>", noindex=True)
    urls = [f for f in os.listdir(OUT) if f.endswith(".html") and f != "404.html"]
    if URL:
        open(f"{OUT}/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{URL}/{'' if u=='index.html' else u}</loc><lastmod>{TODAY}</lastmod></url>" for u in sorted(urls)) + "</urlset>")
    open(f"{OUT}/robots.txt","w").write("User-agent: *\nAllow: /\nDisallow: /src/\n" + (f"Sitemap: {URL}/sitemap.xml\n" if URL else ""))
    print("built", len(urls), "pages;", len(PLAN), "planned pages not published")
main()
