#!/usr/bin/env python3
"""One-time move from Squarespace: turns the saved code blocks in _quelle/ into
plain pages with local images, fonts and shared header. Run once; afterwards
edit the generated pages directly and use build.sh."""
import re, os, subprocess, urllib.parse, json

ROOT = os.path.dirname(os.path.abspath(__file__))
Q = os.path.join(ROOT, "_quelle")
IMGDIR = os.path.join(ROOT, "assets", "img")
CDN = "https://images.squarespace-cdn.com/content/v1/67ae7387c433be6a3ed23b00/"
EXT = {"image/jpeg": "jpg", "image/png": "png", "image/webp": "webp", "image/x-icon": "ico",
       "image/vnd.microsoft.icon": "ico", "image/gif": "gif"}
cache = {}


def slug(path):
    name = urllib.parse.unquote(urllib.parse.unquote(path.rsplit("/", 1)[-1])).replace("+", " ")
    name = re.sub(r"\.(jpe?g|png|webp|ico)$", "", name, flags=re.I)
    s = re.sub(r"[^a-z0-9]+", "-", name.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue")
               .replace("̈", "")).strip("-")
    return s[:60] or "bild"


def fetch(url, sub, name):
    key = (url, sub)
    if key in cache:
        return cache[key]
    os.makedirs(os.path.join(IMGDIR, sub), exist_ok=True)
    tmp = os.path.join(IMGDIR, sub, name + ".tmp")
    ct = subprocess.run(["curl", "-sL", "-o", tmp, "-w", "%{content_type}", url],
                        capture_output=True, text=True, check=True).stdout.split(";")[0].strip()
    ext = EXT.get(ct, "jpg")
    final = os.path.join(IMGDIR, sub, f"{name}.{ext}")
    os.replace(tmp, final)
    rel = "/assets/img/" + (sub + "/" if sub else "") + f"{name}.{ext}"
    cache[key] = rel
    print("  ", rel, os.path.getsize(final) // 1024, "KB")
    return rel


def localize(t):
    def rep(m):
        path, fmt = m.group(1), m.group(2) or "1500w"
        if fmt == "original":
            fmt = "2500w"
        return fetch(CDN + path + "?format=" + fmt, "", slug(path))
    return re.sub(re.escape(CDN) + r'([0-9a-zA-Z_./%+-]+?)(?:\?format=([0-9a-z]+))?(?=["\'\s)])', rep, t)


def read(n):
    return open(os.path.join(Q, n), encoding="utf-8").read()


# ---------- shared frame ----------
IG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.2c3.2 0 3.6 0 4.8.1 3.3.1 4.8 1.7 4.9 4.9.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 3.2-1.7 4.8-4.9 4.9-1.3.1-1.6.1-4.8.1s-3.6 0-4.8-.1c-3.3-.1-4.8-1.7-4.9-4.9C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.8C2.4 3.9 3.9 2.4 7.2 2.3 8.4 2.2 8.8 2.2 12 2.2zM12 0C8.7 0 8.3 0 7.1.1 2.7.3.3 2.7.1 7.1 0 8.3 0 8.7 0 12s0 3.7.1 4.9c.2 4.4 2.6 6.8 7 7 1.2.1 1.6.1 4.9.1s3.7 0 4.9-.1c4.4-.2 6.8-2.6 7-7 .1-1.2.1-1.6.1-4.9s0-3.7-.1-4.9c-.2-4.4-2.6-6.8-7-7C15.7 0 15.3 0 12 0zm0 5.8a6.2 6.2 0 1 0 0 12.4 6.2 6.2 0 0 0 0-12.4zM12 16a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm6.4-11.8a1.4 1.4 0 1 0 0 2.9 1.4 1.4 0 0 0 0-2.9z"/></svg>'
YT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2 31 31 0 0 0 0 12a31 31 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1A31 31 0 0 0 24 12a31 31 0 0 0-.5-5.8zM9.6 15.6V8.4l6.3 3.6-6.3 3.6z"/></svg>'


def page(title, desc, body, active="", path="/", head_extra=""):
    def nav(href, label):
        cur = ' aria-current="page"' if href == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    url = "https://christianheidenbauer.com" + path
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="Christian Heidenbauer">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://christianheidenbauer.com/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/favicon.png" type="image/png">
<link rel="preload" href="/assets/fonts/poppins-300-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/fonts.css">
<link rel="stylesheet" href="/assets/site.css">{head_extra}
</head>
<body>
<header class="site-head">
  <a class="site-title" href="/">CHRISTIAN HEIDENBAUER</a>
  <button class="burger" type="button" aria-label="Menu" aria-expanded="false"><span></span><span></span></button>
  <nav class="site-nav" aria-label="Main">
    <div class="links">{nav("/", "home")}{nav("/calendar", "journal")}{nav("/contact", "contact")}</div>
    <div class="social"><a href="https://www.instagram.com/christian.heidenbauer/" target="_blank" rel="noopener" aria-label="Instagram">{IG}</a><a href="https://www.youtube.com/@christian.heidenbauer" target="_blank" rel="noopener" aria-label="YouTube">{YT}</a></div>
  </nav>
</header>
<main>
{body}
</main>
<script>
(function(){{var b=document.querySelector(".burger");b.addEventListener("click",function(){{var o=document.body.classList.toggle("menu-open");b.setAttribute("aria-expanded",o)}});document.querySelectorAll(".site-nav a").forEach(function(a){{a.addEventListener("click",function(){{document.body.classList.remove("menu-open")}})}})}})();
</script>
</body>
</html>
"""


def write(rel, html):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(html)
    print("wrote", rel, len(html) // 1024, "KB")


# ---------- shows: one list for home + journal ----------
cal = read("calendar.code0.html")
m = re.search(r"/\* =+\s*JOURNAL ENTRIES.*?=+ \*/\s*var JOURNAL = \[.*?\n\];\n", cal, re.S)
assert m, "JOURNAL block not found"
termine = m.group(0).replace("var JOURNAL = [", "window.JOURNAL = [")
termine = termine.replace("   Order does not matter", "   This one list feeds the home page (next show + upcoming dates) and the journal page.\n   Order does not matter")
cal = cal.replace(m.group(0), "")
open(os.path.join(ROOT, "assets", "termine.js"), "w", encoding="utf-8").write(termine)

home = read("home.code0.html")
hm = re.search(r"  var SHOWS = \[.*?\n  \];\n", home, re.S)
assert hm, "SHOWS not found"
# check: every home show also exists in the journal list
jd = set(re.findall(r'datum: "([0-9.]+)"[^}]*?titel: "([^"]+)"', termine))
hd = set(re.findall(r'datum: "([0-9.]+)"[^}]*?titel: "([^"]+)"', hm.group(0)))
missing = hd - jd
print("home shows missing in journal:", missing or "none")
home = home.replace(hm.group(0), '  var SHOWS = (window.JOURNAL || []).filter(function (s) { return s.typ !== "studio"; }).map(function (s) { return Object.assign({}, s); });\n')

# ---------- images ----------
print("images: home")
covers = re.findall(r'\["([0-9a-f-]{36}/[^"]+)",', home)
for c in covers:
    rel = fetch(CDN + c + "?format=500w", "covers", slug(c))
    home = home.replace(f'["{c}",', f'["{rel[len("/assets/img/"):]}",')
home = home.replace('var IMG = "' + CDN + '";', 'var IMG = "/assets/img/";')
home = home.replace("IMG + c[0] + '?format=500w'", "IMG + c[0]")
vids = re.findall(r'\["([A-Za-z0-9_-]{11})", "', home)
for v in vids:
    fetch(f"https://i.ytimg.com/vi/{v}/hqdefault.jpg", "yt", v)
home = home.replace("https://i.ytimg.com/vi/' + v[0] + '/hqdefault.jpg", "/assets/img/yt/' + v[0] + '.jpg")
home = localize(home)
assert "squarespace-cdn" not in home and "ytimg" not in home, "home still has remote images"

print("images: journal, contact")
cal = localize(cal)
con = localize(read("contact.code0.html"))
for t in (cal, con):
    assert "squarespace-cdn" not in t

# favicon + share image
fetch(CDN + "3091ec92-62d0-4e3b-8321-454b9641d679/favicon.ico?format=100w", "", "favicon")
fetch(CDN + "1739912486270-Q4NWC3Y7H8OSQMBI7A6F/shotbyshanti-288.jpg?format=1500w", "", "og")

# the hero rule that lived in Squarespace's custom CSS
HERO = "<style>#chh .hero2{padding-top:clamp(130px,14vw,170px) !important}</style>\n"

DESC = "Austrian guitarist, producer and musical director. Live, studio, session and touring work with artists like Michael Patrick Kelly, plus his own projects Pars Momentum and Inner Chamber."
write("index.html", page("Christian Heidenbauer | Guitarist · Producer · Musical Director", DESC, HERO + home, "/", "/",
                         '\n<script src="/assets/termine.js"></script>'))
write("calendar/index.html", page("Journal — Christian Heidenbauer",
                                  "Concerts, tours and studio sessions of guitarist Christian Heidenbauer: upcoming dates and past shows.",
                                  cal, "/calendar", "/calendar", '\n<script src="/assets/termine.js"></script>'))
write("contact/index.html", page("Contact — Christian Heidenbauer",
                                 "Booking and requests for concerts, productions and session work: contact@christianheidenbauer.com",
                                 con, "/contact", "/contact"))

# ---------- project, legal and 404 pages from templates ----------
for src, dst, title, desc, path in [
    ("_vorlagen/pro.html", "pro/index.html", "Projects — Christian Heidenbauer",
     "Pars Momentum, Resistruments, Inner Chamber and Domig × Heidenbauer: the own projects of Christian Heidenbauer.", "/pro"),
    ("_vorlagen/imprint.html", "imprint/index.html", "Impressum — Christian Heidenbauer", "Impressum / Imprint", "/imprint"),
    ("_vorlagen/privacy.html", "privacy-policy/index.html", "Datenschutz — Christian Heidenbauer", "Datenschutzerklärung / Privacy policy", "/privacy-policy"),
    ("_vorlagen/404.html", "404.html", "Page not found — Christian Heidenbauer", "", "/"),
]:
    body = localize(open(os.path.join(ROOT, src), encoding="utf-8").read())
    assert "squarespace-cdn" not in body
    write(dst, page(title, desc, body, "", path, '\n<link rel="stylesheet" href="/assets/plain.css">'))
print("done")
