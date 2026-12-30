# -*- coding: utf-8 -*-
"""Static checks on out/northlight: one H1 per page, img alt/size, broken links and anchors."""
import os, re, sys
from html.parser import HTMLParser

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out", "northlight")
BLACKLIST = [r"!"]  # patterns that must not appear in the visible text


class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.hrefs = []; s.srcs = []; s.ids = set(); s.h1 = 0; s.text = []; s.skip = 0; s.imgs = []
    def handle_starttag(s, t, a):
        a = dict(a)
        if t in ("script", "style"): s.skip += 1
        if "id" in a: s.ids.add(a["id"])
        if t == "a" and "href" in a: s.hrefs.append(a["href"])
        if t in ("img", "script") and a.get("src"): s.srcs.append(a["src"])
        if t == "link" and a.get("href"): s.srcs.append(a["href"])
        if t == "img": s.imgs.append(a)
        if t == "h1": s.h1 += 1
    def handle_endtag(s, t):
        if t in ("script", "style"): s.skip -= 1
    def handle_data(s, d):
        if not s.skip and d.strip(): s.text.append(d.strip())


ok = True
pages = {}
for dp, _, fs in os.walk(ROOT):
    for f in fs:
        if f.endswith(".html"):
            p = P(); p.feed(open(os.path.join(dp, f), encoding="utf-8").read())
            pages[os.path.relpath(os.path.join(dp, f), ROOT)] = p
for path, p in sorted(pages.items()):
    base = os.path.dirname(path)
    if p.h1 != 1: print(path, "H1 count:", p.h1); ok = False
    for im in p.imgs:
        if not im.get("alt") or not im.get("width"): print(path, "img alt/width missing", im); ok = False
    for h in p.hrefs + p.srcs:
        if h.startswith(("http", "mailto:", "tel:")): print(path, "external link:", h); continue
        f, _, frag = h.partition("#")
        tgt = os.path.normpath(os.path.join(base, f)) if f else path
        if not os.path.exists(os.path.join(ROOT, tgt)): print(path, "BROKEN:", h); ok = False
        elif frag and tgt in pages and frag not in pages[tgt].ids: print(path, "MISSING ANCHOR:", h); ok = False
# blacklist over visible text, attributes and every shipped text file
blob = ""
for dp, _, fs in os.walk(ROOT):
    for f in fs:
        if f.endswith((".html", ".css", ".js", ".svg", ".txt", ".xml")) and not f.startswith("LICENSE"):
            blob += open(os.path.join(dp, f), encoding="utf-8").read().lower() + "\n"
text = "\n".join(" ".join(p.text) for p in pages.values()).lower()
for w in BLACKLIST:
    hay = text if w == "!" else blob
    n = len(re.findall(re.escape(w) if w == "!" else w, hay))
    if n: print("TILTOTT:", repr(w), n); ok = False
print("oldalak:", len(pages))
print("MINDEN RENDBEN" if ok else "VAN HIBA")
