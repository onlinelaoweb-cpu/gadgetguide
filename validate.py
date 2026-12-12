import os, re, sys
bad = 0; files = [f for f in os.listdir("out") if f.endswith(".html")]
for f in files:
    s = open("out/"+f, encoding="utf-8").read()
    for l in re.findall(r'href="([^"#:]+\.html)"', s):
        if not os.path.exists("out/"+l): print(f, "broken link", l); bad += 1
    if len(re.findall(r"<h1>", s)) != 1: print(f, "h1 count"); bad += 1
    if re.search(r"₹\s?\d|Rs\.?\s?\d", s): print(f, "hand-typed price"); bad += 1
print("files", len(files), "problems", bad); sys.exit(1 if bad else 0)
