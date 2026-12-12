import os, html, json, shutil, datetime
from content import SITE, GUIDES, PLAN, ROUNDUPS
URL = os.environ.get("SITE_URL", "").rstrip("/")
OUT = "out"
TODAY = datetime.date.today().isoformat()
e = html.escape

CSS = """@font-face{font-family:Bitter;src:url(fonts/bitter.woff2) format("woff2");font-weight:100 900;font-display:swap}
@font-face{font-family:"DM Sans";src:url(fonts/dmsans.woff2) format("woff2");font-weight:100 1000;font-display:swap}
:root{--ink:#10222b;--mut:#4d6169;--paper:#f3f6f5;--sheet:#fff;--mark:#ffe27a;--agree:#1b7f5c;--split:#a85f00;--skip:#a8372f;--rule:#cbd5d2;--f1:Bitter,Georgia,serif;--f2:"DM Sans",system-ui,sans-serif}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:17px/1.6 var(--f2);color:var(--ink);background:var(--paper)}
a{color:var(--ink);text-decoration-color:var(--agree);text-decoration-thickness:2px;text-underline-offset:3px}a:hover{background:var(--mark)}
:focus-visible{outline:3px solid var(--ink);outline-offset:2px}
.w{max-width:720px;margin:0 auto;padding:0 20px}.wide{max-width:1000px}
header{border-bottom:2px solid var(--ink);background:var(--paper)}header .w{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px 18px;padding-top:14px;padding-bottom:14px;max-width:1000px}
.logo{font:800 22px var(--f1);text-decoration:none;letter-spacing:-.02em}.logo:hover{background:none}.logo span{background:var(--mark);padding:0 5px;margin-left:2px}
nav a{margin-left:18px;font-weight:600;font-size:15px;text-decoration:none}nav a:hover{background:var(--mark)}
h1{font:800 clamp(30px,5vw,46px)/1.1 var(--f1);letter-spacing:-.025em;margin:40px 0 14px;text-wrap:balance}
h2{font:700 24px/1.25 var(--f1);letter-spacing:-.015em;margin:40px 0 8px}
p{margin:0 0 14px;max-width:68ch}.lead{font-size:19px;color:var(--mut);max-width:60ch}
.meta{color:var(--mut);font-size:14px}
.disc{border-left:4px solid var(--rule);padding:2px 0 2px 14px;font-size:14px;color:var(--mut);margin:22px 0}
.verdict{background:var(--mark);border:2px solid var(--ink);border-radius:2px;padding:16px 20px;margin:26px 0;box-shadow:6px 6px 0 var(--ink)}
.verdict b{font:800 15px var(--f1);display:block;margin-bottom:4px}
.hero{padding:30px 0 10px}.hero h1{margin-top:20px;max-width:16ch;font-size:clamp(36px,7vw,64px)}
.rows{list-style:none;margin:8px 0 0;padding:0;border-top:2px solid var(--ink)}
.rows li{border-bottom:1px solid var(--rule)}.rows a{display:grid;grid-template-columns:1fr auto;gap:2px 16px;padding:14px 4px;text-decoration:none}
.rows a:hover{background:var(--mark)}.rows strong{font:700 19px/1.3 var(--f1)}.rows em{font-style:normal;color:var(--mut);font-size:15px;grid-column:1}
.rows .tag{grid-column:2;grid-row:1;align-self:start;font-size:13px;font-weight:700;border:1.5px solid var(--ink);padding:1px 8px;border-radius:99px;white-space:nowrap}
.sec{font:700 14px var(--f2);margin:44px 0 0;color:var(--mut)}
.pick{margin-top:48px;border-top:2px solid var(--ink)}.pick h2{margin-top:18px}.pick .lab{display:inline-block;background:var(--ink);color:#fff;font-weight:700;font-size:13px;padding:2px 10px;border-radius:99px}
table{border-collapse:collapse;width:100%;font-size:15px;background:var(--sheet);border:1px solid var(--rule)}
td,th{border-bottom:1px solid var(--rule);padding:8px 12px;vertical-align:top;text-align:left}td:first-child{color:var(--mut);width:30%;font-weight:600}thead td,th{font-weight:700;background:#e7eeec}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:18px 0}.col{background:var(--sheet);border:1px solid var(--rule);border-top:5px solid var(--agree);padding:12px 16px}
.col.split{border-top-color:var(--split)}.col h3{font:800 15px var(--f1);margin:0 0 6px}.col.agree h3{color:var(--agree)}.col.split h3{color:var(--split)}.col p{font-size:15.5px;margin-bottom:8px}
.fit{display:grid;grid-template-columns:1fr 1fr;gap:16px;font-size:15.5px}.fit p{margin:0}.fit .skip{color:var(--skip)}
.btn{display:inline-block;background:var(--ink);color:#fff;padding:11px 18px;border-radius:2px;text-decoration:none;font-weight:700;margin:12px 10px 0 0;box-shadow:4px 4px 0 var(--agree)}
.btn:hover{background:var(--ink);color:var(--mark);transform:translate(-1px,-1px)}
details{border-top:1px solid var(--rule);padding:10px 0}summary{cursor:pointer;font-weight:700}
footer{border-top:2px solid var(--ink);margin-top:64px;padding:22px 0 40px;font-size:14px;color:var(--mut)}footer .w{max-width:1000px}
@media(max-width:640px){.cols,.fit{grid-template-columns:1fr}.rows a{grid-template-columns:1fr}.rows .tag{grid-column:1;grid-row:auto;justify-self:start;margin-top:4px}body{font-size:16.5px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}"""

def page(path, title, desc, body, jsonld=None, noindex=False, wide=False):
    canon = f'<link rel="canonical" href="{URL}/{path}">' if URL else ""
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j)}</script>' for j in (jsonld or []))
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    h = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{canon}{robots}
<style>{CSS}</style>{ld}</head><body>
<header><div class="w"><a class="logo" href="index.html">Gadget<span>Guide</span> India</a><nav><a href="guides.html">Guides</a><a href="about.html">About</a></nav></div></header>
<main class="w{" wide" if wide else ""}">{body}</main>
<footer><div class="w wide">As an Amazon Associate we earn from qualifying purchases. <a href="disclosure.html">Disclosure</a> · <a href="privacy.html">Privacy</a> · <a href="about.html">About</a></div></footer></body></html>"""
    os.makedirs(os.path.dirname(os.path.join(OUT, path)) or OUT, exist_ok=True)
    open(os.path.join(OUT, path), "w", encoding="utf-8").write(h)

DISC = '<p class="disc">Some links on this site are affiliate links. If you buy through them we may earn a commission at no extra cost to you. Our verdicts are written by us. <a href="disclosure.html">Read more</a>.</p>'

def guide_page(g):
    secs = "".join(f"<h2>{e(h)}</h2><p>{e(t)}</p>" for h, t in g["sections"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in g["faq"])
    body = f"""<h1>{e(g['title'])}</h1><p class="lead">{e(g['intro'])}</p><p class="meta">Last updated {TODAY}</p>{DISC}{secs}<h2>Questions</h2>{faq}"""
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
    body = f"""<h1>{e(r['title'])}</h1><p class="lead">{e(r['intro'])}</p><p class="meta">Last updated {TODAY}</p>{DISC}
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
    body = f"""<h1>{e(title)}</h1><p class="lead">Both are budget watches with GPS and calling. They differ in screen, shape and how much reviewers trust the GPS.</p><p class="meta">Last updated {TODAY}. Based on published reviews, not our own testing.</p>{DISC}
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
    shutil.copytree("fonts", f"{OUT}/fonts")
    def row(href, title, desc, tag): return f'<li><a href="{href}"><strong>{e(title)}</strong><span class="tag">{tag}</span><em>{e(desc)}</em></a></li>'
    picks = row("redmi-watch-5-lite-vs-cmf-watch-pro-2.html", ct, cd, "Compare") + "".join(row(f"{r['slug']}.html", r["title"], r["desc"], "Shortlist") for r in ROUNDUPS)
    guides = "".join(row(f"{g['slug']}.html", g["title"], g["desc"], "Guide") for g in GUIDES)
    page("index.html", f"{SITE['name']}: {SITE['tag']}", SITE["tag"],
         f"""<div class="hero"><h1>See where reviewers agree, and where they don't.</h1><p class="lead">Smartwatches and earbuds for India. We read the published reviews, show you the verdict first, and say who should skip each product.</p></div>
<p class="sec">Shortlists and comparisons</p><ul class="rows">{picks}</ul>
<p class="sec">Buying guides</p><ul class="rows">{guides}</ul>{DISC}""", wide=True)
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
