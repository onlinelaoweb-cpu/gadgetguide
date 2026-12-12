import os, html, json, shutil, datetime
from content import SITE, GUIDES, PLAN, ROUNDUPS
URL = os.environ.get("SITE_URL", "").rstrip("/")
OUT = "out"
TODAY = datetime.date.today().isoformat()
e = html.escape

CSS = """:root{--ink:#1b1f24;--mut:#5b6572;--bg:#fafbfc;--card:#fff;--ac:#0b6e4f;--ln:#e3e7ec}
*{box-sizing:border-box}body{margin:0;font:17px/1.65 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:var(--bg)}
a{color:var(--ac)}header,footer{padding:16px 20px;border-bottom:1px solid var(--ln);background:var(--card)}footer{border-top:1px solid var(--ln);border-bottom:0;color:var(--mut);font-size:14px;margin-top:48px}
.w{max-width:760px;margin:0 auto;padding:0 20px}header .w{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px}
.logo{font-weight:700;text-decoration:none;color:var(--ink);font-size:20px}nav a{margin-left:16px;text-decoration:none;font-size:15px}
h1{font-size:30px;line-height:1.25;margin:32px 0 8px}h2{font-size:22px;margin:32px 0 6px}.lead{color:var(--mut);font-size:19px}
.disc{background:#eef7f2;border:1px solid #cfe6da;border-radius:8px;padding:10px 14px;font-size:14px;margin:20px 0}
.card{background:var(--card);border:1px solid var(--ln);border-radius:10px;padding:16px 18px;margin:12px 0}.card a{font-weight:600;text-decoration:none}
.btn{display:inline-block;background:var(--ac);color:#fff;padding:10px 16px;border-radius:8px;text-decoration:none;font-weight:600}table{border-collapse:collapse;width:100%;font-size:15px}td{border-bottom:1px solid var(--ln);padding:6px 8px;vertical-align:top}td:first-child{color:var(--mut);width:34%}.meta{color:var(--mut);font-size:14px}details{margin:8px 0}summary{cursor:pointer;font-weight:600}"""

def page(path, title, desc, body, jsonld=None, noindex=False):
    canon = f'<link rel="canonical" href="{URL}/{path}">' if URL else ""
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j)}</script>' for j in (jsonld or []))
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    h = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{canon}{robots}
<style>{CSS}</style>{ld}</head><body>
<header><div class="w"><a class="logo" href="index.html">{e(SITE['name'])}</a><nav><a href="guides.html">Guides</a><a href="about.html">About</a></nav></div></header>
<main class="w">{body}</main>
<footer><div class="w">As an Amazon Associate we earn from qualifying purchases. <a href="disclosure.html">Disclosure</a> · <a href="privacy.html">Privacy</a> · <a href="about.html">About</a></div></footer></body></html>"""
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
        out += f"""<h2>{i}. {e(p['name'])}: {e(p['label'])}</h2>
<table><tbody>{rows}</tbody></table><p class="meta">Specs from <a href="{su}" rel="nofollow noopener">{e(sn)}</a>.</p>
<p><strong>What reviewers agree on.</strong> {e(p['agree'])} <span class="meta">Sources: {links(p['agree_src'])}.</span></p>
<p><strong>Where they disagree.</strong> {e(p['split'])} <span class="meta">Sources: {links(p['split_src'])}.</span></p>
<p><strong>Good for:</strong> {e(p['for'])}</p><p><strong>Skip it if:</strong> {e(p['skip'])}</p>
<p><a class="btn" href="{amz(p['search'])}" rel="sponsored nofollow noopener" target="_blank">Check price on Amazon</a></p>"""
    body = f"""<h1>{e(r['title'])}</h1><p class="lead">{e(r['intro'])}</p><p class="meta">Last updated {TODAY}</p>{DISC}
<div class="card"><strong>Our verdict.</strong> {e(r['verdict'])}</div>{out}<h2>How we choose</h2><p>{e(r['how'])}</p>"""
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
<div class="card"><strong>Short answer.</strong> Buy the Redmi Watch 5 Lite for the bigger screen and longer claimed battery. Buy the CMF Watch Pro 2 for the round design. If you run with GPS, neither has a proven accuracy record in the reviews we found.</div>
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
    cards = f'<div class="card"><a href="redmi-watch-5-lite-vs-cmf-watch-pro-2.html">{e(ct)}</a><div class="meta">{e(cd)}</div></div>' + "".join(f'<div class="card"><a href="{r["slug"]}.html">{e(r["title"])}</a><div class="meta">{e(r["desc"])}</div></div>' for r in ROUNDUPS) + "".join(f'<div class="card"><a href="{g["slug"]}.html">{e(g["title"])}</a><div class="meta">{e(g["desc"])}</div></div>' for g in GUIDES)
    page("index.html", f"{SITE['name']}: {SITE['tag']}", SITE["tag"],
         f"<h1>{e(SITE['tag'])}</h1><p class=\"lead\">Plain-language guides for choosing smartwatches and earbuds in India. Each page gives a clear verdict and tells you who should skip the product.</p>{DISC}<h2>Start here</h2>{cards}")
    page("guides.html", "All guides", "Buying guides for smartwatches and earbuds in India.", f"<h1>All guides</h1>{cards}")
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
