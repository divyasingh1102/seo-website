# -*- coding: utf-8 -*-
"""Static site generator for CineBook.  Usage:
   SITE_URL=https://www.yourdomain.com python3 tools/build.py
Optional env: EMAIL, PHONE, WHATSAPP (digits, country code), ADDRESS, FORM_ENDPOINT,
FACEBOOK_URL, INSTAGRAM_URL, X_URL, YOUTUBE_URL."""
import os, sys, json, html, datetime
sys.path.insert(0, os.path.dirname(__file__))
from content import MOVIES, CINEMAS, OFFERS, FAQ, POSTS

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
E = os.environ.get
SITE = E("SITE_URL", "https://www.cinebook.example").rstrip("/")
HOST = SITE.split("//")[1].replace("www.", "")
BRAND = "CineBook"
EMAIL = E("EMAIL", "hello@" + HOST)
PHONE = E("PHONE", "")
WHATSAPP = "".join(c for c in E("WHATSAPP", "") if c.isdigit())
ADDRESS = E("ADDRESS", "Panipat, Haryana, India")
ENDPOINT = E("FORM_ENDPOINT", "")
SOCIAL = [("Facebook", E("FACEBOOK_URL", ""), "facebook"), ("Instagram", E("INSTAGRAM_URL", ""), "instagram"),
          ("X (Twitter)", E("X_URL", ""), "x"), ("YouTube", E("YOUTUBE_URL", ""), "youtube")]
SOCIAL = [s for s in SOCIAL if s[1]]
TODAY = datetime.date.today().isoformat()
YEAR = datetime.date.today().year
OG_IMG = SITE + "/assets/img/og-image.jpg"
esc = html.escape
pages = {}   # path -> (title, desc)
sitemap = []

ICONS = {
 "ticket": '<path d="M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2z"/><path d="M13 5v2M13 11v2M13 17v2"/>',
 "arrow": '<path d="M5 12h14M12 5l7 7-7 7"/>', "menu": '<path d="M3 6h18M3 12h18M3 18h18"/>',
 "star": '<path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01z"/>',
 "pin": '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
 "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>', "film": '<rect x="2" y="2" width="20" height="20" rx="2"/><path d="M7 2v20M17 2v20M2 12h20M2 7h5M2 17h5M17 17h5M17 7h5"/>',
 "chat": '<path d="M21 11.5a8.4 8.4 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.4 8.4 0 0 1-3.8-.9L3 21l1.9-5.7a8.4 8.4 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.4 8.4 0 0 1 3.8-.9h.5a8.5 8.5 0 0 1 8 8z"/>',
 "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
 "card": '<rect x="1" y="4" width="22" height="16" rx="2"/><path d="M1 10h22"/>',
 "popcorn": '<path d="M5 9h14l-1.5 12h-11z"/><path d="M8 9V5a2 2 0 0 1 4 0v4M12 9V4a2 2 0 0 1 4 0v5"/>',
 "gift": '<rect x="3" y="8" width="18" height="4"/><path d="M12 8v13M19 12v9H5v-9M7.5 8a2.5 2.5 0 0 1 0-5C11 3 12 8 12 8s1-5 4.5-5a2.5 2.5 0 0 1 0 5"/>',
 "seat": '<path d="M5 11V6a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3v5"/><path d="M3 11h18v6H3zM6 17v3M18 17v3"/>',
 "map": '<path d="M1 6v16l7-4 8 4 7-4V2l-7 4-8-4z"/><path d="M8 2v16M16 6v16"/>',
 "facebook": '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
 "instagram": '<rect x="2" y="2" width="20" height="20" rx="5"/><path d="M16 11.4A4 4 0 1 1 12.6 8 4 4 0 0 1 16 11.4zM17.5 6.5h.01"/>',
 "x": '<path d="M4 4l16 16M20 4 4 20"/>',
 "youtube": '<path d="M22.5 6.4a2.8 2.8 0 0 0-1.9-2C18.9 4 12 4 12 4s-6.9 0-8.6.5a2.8 2.8 0 0 0-1.9 2A29 29 0 0 0 1 11.8a29 29 0 0 0 .5 5.3 2.8 2.8 0 0 0 1.9 2c1.7.5 8.6.5 8.6.5s6.9 0 8.6-.5a2.8 2.8 0 0 0 1.9-2 29 29 0 0 0 .5-5.3 29 29 0 0 0-.5-5.4z"/><path d="m9.7 15 5.8-3.2L9.7 8.5z"/>',
}
def ic(n, cls=""):
    return f'<svg class="icon {cls}" aria-hidden="true" focusable="false"><use href="#i-{n}"/></svg>'
SPRITE = '<svg xmlns="http://www.w3.org/2000/svg" hidden>' + "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items()) + "</svg>"

def pic(name, alt, w, h, lazy=True, prio=False, cls=""):
    attrs = f'width="{w}" height="{h}" alt="{esc(alt)}" decoding="async"'
    attrs += ' fetchpriority="high"' if prio else (' loading="lazy"' if lazy else "")
    return (f'<picture><source srcset="/assets/img/{name}.avif" type="image/avif">'
            f'<source srcset="/assets/img/{name}.webp" type="image/webp">'
            f'<img src="/assets/img/{name}.webp" {attrs}></picture>')

def url(path): return SITE + path
def ld(items):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": items}, ensure_ascii=False, separators=(",", ":")) + "</script>"

ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": BRAND, "url": SITE + "/",
       "logo": {"@type": "ImageObject", "url": SITE + "/assets/img/icon-512.png", "width": 512, "height": 512},
       "email": EMAIL, "areaServed": ["Panipat", "Delhi", "Chandigarh", "Gurugram"]}
if PHONE: ORG["contactPoint"] = {"@type": "ContactPoint", "telephone": PHONE, "contactType": "customer support", "availableLanguage": ["English", "Hindi"]}
if SOCIAL: ORG["sameAs"] = [s[1] for s in SOCIAL]
SITE_NODE = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": BRAND, "inLanguage": "en-IN", "publisher": {"@id": SITE + "/#org"}}

def crumb_ld(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": url(p)} for i, (n, p) in enumerate(trail)]}
def crumb_html(trail):
    li = "".join(f'<li><a href="{p}">{esc(n)}</a></li>' for n, p in trail[:-1]) + f'<li aria-current="page">{esc(trail[-1][0])}</li>'
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{li}</ol></nav>'

NAV = [("/movies/", "Movies"), ("/cinemas/", "Cinemas"), ("/offers/", "Offers"), ("/services/", "Services"), ("/blog/", "Blog"), ("/about/", "About"), ("/contact/", "Contact")]

def layout(path, title, desc, body, schema, og_type="website", noindex=False, hero_preload=False, article=None, in_sitemap=True, lastmod=None):
    assert len(title) <= 62, (path, len(title), title)
    assert 70 <= len(desc) <= 160, (path, len(desc), desc)
    pages[path] = (title, desc)
    if in_sitemap and not noindex: sitemap.append((path, lastmod or TODAY))
    canon = url(path)
    nav = "".join(f'<a href="{p}"{" aria-current=\"page\"" if path.startswith(p) else ""}>{n}</a>' for p, n in NAV)
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large, max-snippet:-1"
    art = ""
    if article:
        art = f'<meta property="article:published_time" content="{article}"><meta property="article:author" content="{BRAND}">'
    pre = '<link rel="preload" as="image" href="/assets/img/hero-cinema.avif" type="image/avif" fetchpriority="high">' if hero_preload else ""
    wa = (f'<a class="wa" href="https://wa.me/{WHATSAPP}?text={esc("Hi CineBook, I need help with a booking.")}" target="_blank" rel="noopener noreferrer" aria-label="Chat with us on WhatsApp (opens in a new tab)">{ic("chat")}<span>WhatsApp us</span></a>' if WHATSAPP else "")
    soc = "".join(f'<a href="{esc(u)}" target="_blank" rel="noopener noreferrer" aria-label="{n} (opens in a new tab)">{ic(i)}</a>' for n, u, i in SOCIAL)
    soc = f'<div class="social">{soc}</div>' if soc else ""
    mailto = f'data-mailto="{esc(EMAIL)}"'
    ep = f' data-endpoint="{esc(ENDPOINT)}"' if ENDPOINT else ""
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#0a0b10">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:locale" content="en_IN">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{OG_IMG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="CineBook logo over golden projector beams on a dark background">
{art}<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{OG_IMG}">
{pre}<link rel="stylesheet" href="/assets/css/style.css">
{ld(schema)}
</head>
<body>
{SPRITE}
<a class="skip" href="#main">Skip to main content</a>
<header class="site-header">
<div class="wrap bar">
<a class="brand" href="/" aria-label="{BRAND} home">{ic("ticket")}<span>Cine<b>Book</b></span></a>
<button class="menu-btn" id="menu-btn" aria-expanded="false" aria-controls="site-nav" aria-label="Menu">{ic("menu")}</button>
<nav class="nav" id="site-nav" aria-label="Main">{nav}<a class="btn small" href="/book/">Book tickets</a></nav>
</div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
<div class="wrap">
<div class="foot">
<div><a class="brand" href="/">{ic("ticket")}<span>Cine<b>Book</b></span></a>
<p class="muted" style="margin-top:.9rem">Book movie tickets online with a live seat map, clear prices and cinemas in Panipat, Delhi, Chandigarh and Gurugram.</p>{soc}</div>
<div><h2>Explore</h2><ul><li><a href="/movies/">Now showing</a></li><li><a href="/cinemas/">Cinemas</a></li><li><a href="/offers/">Offers</a></li><li><a href="/book/">Book tickets</a></li><li><a href="/services/">Services</a></li></ul></div>
<div><h2>Company</h2><ul><li><a href="/about/">About us</a></li><li><a href="/blog/">Blog</a></li><li><a href="/contact/">Contact us</a></li><li><a href="/privacy-policy/">Privacy policy</a></li><li><a href="/terms-and-conditions/">Terms and conditions</a></li></ul></div>
<div><h2 id="news-h">Get offers in your inbox</h2>
<form class="form" data-form="newsletter" {mailto}{ep} novalidate aria-labelledby="news-h">
<div class="field"><label class="sr" for="n-email">Email address</label>
<div class="news"><input id="n-email" name="email" type="email" autocomplete="email" placeholder="you@example.com" required aria-describedby="n-email-err"><button class="btn" type="submit">Subscribe</button></div>
<div class="err" id="n-email-err" role="alert"></div></div>
<input class="hp" type="text" name="company" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="muted" style="font-size:.85rem;margin:0">One email a month at most. Unsubscribe any time. See our <a href="/privacy-policy/">privacy policy</a>.</p>
<div class="status" role="status"></div></form></div>
</div>
<div class="legal"><span>&copy; {YEAR} {BRAND}. All rights reserved.</span><span>Made for movie lovers in India</span></div>
</div>
</footer>
{wa}
<script src="/assets/js/site.js" defer></script>
</body>
</html>'''

def write(path, content):
    fp = os.path.join(ROOT, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.strip("/"))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(content)

def movie_card(m, lazy=True):
    gen = m["genre"].lower().replace("/", " ")
    return f'''<article class="movie" data-genre="{gen}" data-title="{esc(m["title"].lower())}">
<picture><source srcset="/assets/img/poster-{m["slug"]}.avif" type="image/avif"><source srcset="/assets/img/poster-{m["slug"]}.webp" type="image/webp"><img src="/assets/img/poster-{m["slug"]}.webp" width="480" height="720" alt="{esc(m["title"])} poster artwork" {'loading="lazy" ' if lazy else ''}decoding="async"></picture>
<div class="body"><h3><a href="/movies/{m["slug"]}/">{esc(m["title"])}</a></h3>
<span class="rating">{ic("star","fill")} IMDb {m["imdb"]}</span>
<span class="meta">{esc(m["genre"])} &middot; {m["language"]} &middot; {m["duration"]}</span>
<a class="btn small" href="/book/?movie={m["slug"]}" aria-label="Book tickets for {esc(m["title"])}">Book tickets</a></div></article>'''

def cinema_card(c):
    tags = "".join(f"<li>{esc(a)}</li>" for a in c["amenities"])
    return f'''<article class="card"><h3>{esc(c["name"])}</h3>
<p class="muted">{ic("pin")} {esc(c["address"])}</p><p class="muted">{c["screens"]} screens</p>
<ul class="tags">{tags}</ul><a class="btn small" href="/book/?cinema={c["slug"]}" aria-label="See shows at {esc(c["name"])}">See shows</a></article>'''

def offer_card(o):
    code = f'<span class="code">{o["code"]}</span>' if o["code"] else '<span class="code">At checkout</span>'
    return f'<div class="coupon">{ic(o["icon"])}<div><h3>{esc(o["title"])}</h3><p>{esc(o["text"])}</p></div>{code}</div>'

def post_card(p):
    d = datetime.date.fromisoformat(p["date"]).strftime("%d %B %Y").lstrip("0")
    return f'''<article class="card post-card"><p class="meta"><time datetime="{p["date"]}">{d}</time> &middot; {p["read"]}</p>
<h3><a href="/blog/{p["slug"]}/">{esc(p["title"])}</a></h3><p class="muted">{esc(p["excerpt"])}</p><a class="more" href="/blog/{p["slug"]}/">Read the guide</a></article>'''

def cta(h, p, label, href):
    return f'<section class="section"><div class="wrap"><div class="cta-band"><div><h2>{h}</h2><p>{p}</p></div><a class="btn" href="{href}">{label}</a></div></div></section>'

def hero_head(trail, h1, lead):
    return f'<section class="page-hero"><div class="wrap">{crumb_html(trail)}<h1>{h1}</h1><p>{lead}</p></div></section>'

# ---------------- HOME ----------------
def home():
    cards = "".join(movie_card(m) for m in MOVIES)
    cin = "".join(cinema_card(c) for c in CINEMAS[:3])
    off = "".join(offer_card(o) for o in OFFERS[:3])
    posts = "".join(post_card(p) for p in POSTS[:3])
    m0 = MOVIES[0]
    body = f'''<section class="hero">{pic("hero-cinema","Rows of empty cinema seats lit by golden projector beams",1600,900,prio=True)}
<div class="wrap hero-grid"><div>
<h1>Book movie tickets online in Panipat and nearby cities</h1>
<p class="lead">Choose a film, pick the exact seats you want on a live seat map and confirm in about a minute. No box-office queue.</p>
<div class="hero-actions"><a class="btn" href="/book/">Book tickets {ic("arrow")}</a><a class="btn ghost" href="/movies/">Browse all movies</a></div></div>
<aside class="stub" aria-label="Pricing at a glance"><h2>Know the price before you pick</h2><p style="margin:0">No surprises at checkout.</p><div class="tear"></div>
<dl><div><dt>Regular seat</dt><dd>₹250</dd></div><div><dt>Premium seat</dt><dd>₹350</dd></div><div><dt>Booking fee</dt><dd>₹30 per order</dd></div><div><dt>Seats per order</dt><dd>Up to 8</dd></div></dl>
<a class="btn" href="/book/?movie={m0["slug"]}">Start with {esc(m0["title"])}</a></aside></div></section>
<section class="section"><div class="wrap"><div class="sec-head"><div><h2>Now showing</h2><p>Four films on our listings right now. Open a film for cast, running time and booking.</p></div><a class="btn ghost small" href="/movies/">View all movies</a></div>
<div class="grid g4 movies">{cards}</div></div></section>
<section class="section alt"><div class="wrap"><div class="sec-head"><div><h2>How booking works</h2><p>Three steps from film to ticket.</p></div></div>
<ol class="grid g3" style="list-style:none;padding:0;margin:0">
<li class="card">{ic("film")}<h3>1. Choose your film and show</h3><p>Pick a movie, a cinema and a date. Showtimes run from morning to late night.</p></li>
<li class="card">{ic("seat")}<h3>2. Pick your seats</h3><p>See booked and premium seats on the live map, then select up to 8 seats.</p></li>
<li class="card">{ic("check")}<h3>3. Confirm and walk in</h3><p>Check the total, apply an offer code if you have one and confirm your booking.</p></li></ol></div></section>
<section class="section"><div class="wrap"><div class="sec-head"><div><h2>Why people book with CineBook</h2></div></div>
<div class="grid g3"><div class="card">{ic("map")}<h3>Cinemas in four cities</h3><p>Panipat, Delhi, Chandigarh and Gurugram, with the formats each cinema offers listed up front.</p></div>
<div class="card">{ic("card")}<h3>Honest, visible pricing</h3><p>Seat prices and the booking fee are shown in your summary before you confirm.</p></div>
<div class="card">{ic("users")}<h3>Easy group bookings</h3><p>Book up to 8 seats together and save with the group code on 6 or more.</p><a class="more" href="/blog/group-movie-booking-tips/">Read the group tips</a></div></div></div></section>
<section class="section alt"><div class="wrap"><div class="sec-head"><div><h2>Cinemas near you</h2><p>Check screens and formats before you choose a show.</p></div><a class="btn ghost small" href="/cinemas/">All cinemas</a></div><div class="grid g3">{cin}</div></div></section>
<section class="section"><div class="wrap"><div class="sec-head"><div><h2>Offers you can use today</h2><p>Enter a code on the booking page to see your new total instantly.</p></div><a class="btn ghost small" href="/offers/">All offers</a></div><div class="grid g3">{off}</div></div></section>
<section class="section alt"><div class="wrap"><div class="sec-head"><div><h2>From the CineBook blog</h2><p>Practical guides for a better night at the cinema.</p></div><a class="btn ghost small" href="/blog/">All articles</a></div><div class="grid g3">{posts}</div></div></section>
{cta("Your seat is waiting.", "Pick a film, choose your seats and confirm in about a minute.", "Book tickets now", "/book/")}'''
    sc = [ORG, SITE_NODE, {"@type": "WebPage", "@id": SITE + "/#webpage", "url": SITE + "/", "name": "CineBook: Book Movie Tickets Online in Panipat and Nearby", "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#org"}, "inLanguage": "en-IN"}]
    write("/", layout("/", "CineBook: Book Movie Tickets Online in Panipat & Nearby",
        "Book movie tickets online with a live seat map, clear prices and offer codes. Cinemas in Panipat, Delhi, Chandigarh and Gurugram.", body, sc, hero_preload=True))

# ---------------- ABOUT ----------------
def about():
    trail = [("Home", "/"), ("About us", "/about/")]
    body = hero_head(trail, "About CineBook", "We help people in Panipat and nearby cities book the cinema seat they actually want, without the queue.") + f'''
<section class="section"><div class="wrap split"><div class="prose">
<h2>Why we built CineBook</h2>
<p>Booking a film should take a minute, not a phone call or a trip to the box office. CineBook started from a simple idea: show people the real seat map, the real price and the real showtimes, and let them decide.</p>
<p>We focus on the places we know best. Today that means partner cinemas in Panipat, Delhi, Chandigarh and Gurugram, from multiplexes with recliner seats to screens with IMAX and Dolby Atmos.</p>
<h2>What we believe</h2>
<h3>Clear prices</h3><p>Regular seats are ₹250, premium seats are ₹350 and the booking fee is ₹30 per order. You see the total before you confirm, every time.</p>
<h3>Seats you choose</h3><p>You should pick your own row, not accept whatever is left. Our live seat map shows booked seats and premium rows so you can compare.</p>
<h3>Useful information</h3><p>Our <a href="/blog/">blog</a> explains cinema formats, seating and group planning in plain language, so you can book with confidence.</p>
<h2>How we work with cinemas</h2>
<p>Each cinema listing shows its address, number of screens and facilities, such as Dolby Atmos, 4K laser projection, recliner seats or a food court. You can compare them on the <a href="/cinemas/">cinemas page</a> before booking.</p>
<h2>Talk to us</h2>
<p>Questions, feedback or a cinema you would like to see listed? <a href="/contact/">Contact us</a> and we will reply within one working day.</p>
</div>
<aside class="aside card"><h2 style="font-size:1.2rem">At a glance</h2><ul class="contact-list" style="margin-top:1rem">
<li>{ic("map")}<span>Cinemas in Panipat, Delhi, Chandigarh and Gurugram</span></li>
<li>{ic("ticket")}<span>Seats from ₹250, booking fee ₹30 per order</span></li>
<li>{ic("users")}<span>Up to 8 seats per order, group offer on 6 or more</span></li></ul>
<a class="btn" href="/book/">Book tickets</a></aside></div></section>'''
    sc = [ORG, SITE_NODE, {"@type": "AboutPage", "@id": url("/about/") + "#webpage", "url": url("/about/"), "name": "About CineBook", "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#org"}}, crumb_ld(trail)]
    write("/about/", layout("/about/", "About CineBook | Online Movie Ticket Booking",
        "Learn why CineBook exists: live seat maps, clear prices and easy booking for cinemas in Panipat, Delhi, Chandigarh and Gurugram.", body, sc))

# ---------------- SERVICES ----------------
def services():
    trail = [("Home", "/"), ("Services", "/services/")]
    svcs = [
     ("seat", "Online seat booking", "Choose a film, cinema, date and showtime, then confirm in about a minute.", "/book/", "Start booking"),
     ("map", "Live seat map", "See booked seats and premium rows before you pay, so your seats match your plans.", "/book/", "Choose seats"),
     ("users", "Group bookings", "Book up to 8 seats in one order and save 15% on 6 or more with the group code.", "/blog/group-movie-booking-tips/", "Group booking tips"),
     ("gift", "Offers and promo codes", "First-booking, weekday and group codes that update your total straight away.", "/offers/", "See offers"),
     ("pin", "Cinema listings in four cities", "Compare screens and formats such as IMAX, 4DX, Dolby Atmos, 4K laser and recliners.", "/cinemas/", "Find a cinema"),
     ("ticket", "Booking history", "Your confirmed bookings are listed on the booking page, with seats and totals.", "/book/#my-bookings", "View bookings")]
    cards = "".join(f'<article class="card">{ic(i)}<h3>{t}</h3><p>{d}</p><a class="more" href="{h}">{l}</a></article>' for i, t, d, h, l in svcs)
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in FAQ)
    body = hero_head(trail, "Movie ticket booking services", "Everything you need to go from choosing a film to walking into the hall, in one place.") + f'''
<section class="section"><div class="wrap"><h2 class="sr">What we offer</h2><div class="grid g3">{cards}</div></div></section>
<section class="section alt"><div class="wrap split"><div><h2>Pricing in plain numbers</h2>
<p>These are the standard rates for every booking:</p>
<div class="grid g2"><div class="card"><h3>Regular seat</h3><p style="font-size:1.8rem;font-weight:800;color:var(--gold);margin:0">₹250</p></div><div class="card"><h3>Premium seat</h3><p style="font-size:1.8rem;font-weight:800;color:var(--gold);margin:0">₹350</p></div></div>
<p style="margin-top:1rem">A convenience fee of ₹30 is added once per booking. Offer codes are applied before you confirm.</p></div>
<div class="faq"><h2>Frequently asked questions</h2>{faq}</div></div></section>
{cta("Ready to book your next film?", "Choose your show, pick your seats and confirm in about a minute.", "Book tickets", "/book/")}'''
    sc = [ORG, SITE_NODE, {"@type": "WebPage", "@id": url("/services/") + "#webpage", "url": url("/services/"), "name": "Movie ticket booking services", "isPartOf": {"@id": SITE + "/#website"}},
          {"@type": "Service", "name": "Online movie ticket booking", "serviceType": "Movie ticket booking", "provider": {"@id": SITE + "/#org"}, "areaServed": ["Panipat", "Delhi", "Chandigarh", "Gurugram"]},
          {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}, crumb_ld(trail)]
    write("/services/", layout("/services/", "Movie Ticket Booking Services & Pricing | CineBook",
        "Explore CineBook services: online seat booking, live seat maps, group bookings and offers, with clear prices from ₹250 per seat.", body, sc))

# ---------------- MOVIES ----------------
def movies():
    trail = [("Home", "/"), ("Movies", "/movies/")]
    genres = sorted({g.strip() for m in MOVIES for g in m["genre"].split("/")})
    chips = '<li><button class="chip" data-filter="all" aria-pressed="true">All</button></li>' + "".join(f'<li><button class="chip" data-filter="{g.lower()}" aria-pressed="false">{g}</button></li>' for g in genres)
    cards = "".join(movie_card(m) for m in MOVIES)
    body = hero_head(trail, "Movies now showing near Panipat", "Browse every film on our listings. Open a title for cast, running time and booking.") + f'''
<section class="section"><div class="wrap">
<h2 class="sr">Browse movies</h2>
<div class="field" style="max-width:420px;margin-bottom:1rem"><label for="movie-search">Search by title</label><input id="movie-search" type="search" placeholder="For example, Inception" autocomplete="off"></div>
<ul class="chips" aria-label="Filter by genre">{chips}</ul>
<p class="muted" id="filter-count" role="status" aria-live="polite">{len(MOVIES)} movies shown</p>
<div class="grid g4 movies" id="movie-grid">{cards}</div></div></section>
<section class="section alt"><div class="wrap prose"><h2>Choosing a film and a seat</h2><p>Not sure what to watch? Our guide to <a href="/blog/inception-vs-interstellar/">Inception vs Interstellar</a> compares two Christopher Nolan favourites. To pick the right row, read <a href="/blog/best-seats-in-cinema-hall/">how to choose the best seats</a>, then <a href="/cinemas/">check which cinema</a> has the format you want.</p></div></section>'''
    sc = [ORG, SITE_NODE, {"@type": "CollectionPage", "@id": url("/movies/") + "#webpage", "url": url("/movies/"), "name": "Movies now showing", "isPartOf": {"@id": SITE + "/#website"}},
          {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": url(f"/movies/{m['slug']}/"), "name": m["title"]} for i, m in enumerate(MOVIES)]}, crumb_ld(trail)]
    write("/movies/", layout("/movies/", "Movies Now Showing Near Panipat | Book on CineBook",
        "See every movie now showing near Panipat, including Inception, Interstellar and Avengers: Endgame. Filter by genre and book your seats.", body, sc))
    for m in MOVIES:
        t2 = [("Home", "/"), ("Movies", "/movies/"), (m["title"], f"/movies/{m['slug']}/")]
        others = "".join(movie_card(o) for o in MOVIES if o is not m)
        tags = "".join(f"<li>{esc(x.strip())}</li>" for x in m["genre"].split("/"))
        body = f'''<section class="page-hero"><div class="wrap">{crumb_html(t2)}<h1>{esc(m["title"])}: tickets and showtimes</h1><p>{esc(m["summary"])}</p></div></section>
<section class="section"><div class="wrap detail">{pic("poster-" + m["slug"], m["title"] + " poster artwork", 480, 720, lazy=False)}
<div class="prose"><ul class="tags">{tags}<li>{m["language"]}</li><li>{m["duration"]}</li><li>Age {m["age"]}</li></ul>
<p><span class="rating">{ic("star","fill")} IMDb {m["imdb"]}</span></p>
<dl class="facts"><div><dt>Release</dt><dd>{m["release"]}</dd></div><div><dt>Director</dt><dd>{esc(m["director"])}</dd></div><div><dt>Running time</dt><dd>{m["duration"]}</dd></div><div><dt>Cast</dt><dd>{esc(", ".join(m["cast"]))}</dd></div></dl>
<h2>About the film</h2><p>{esc(m["about"])}</p><h2>Why see it in a cinema</h2><p>{esc(m["big"])}</p>
<p>Need help picking where to sit? Read <a href="/blog/best-seats-in-cinema-hall/">how to choose the best seats</a> or <a href="/cinemas/">compare cinemas</a>.</p>
<a class="btn" href="/book/?movie={m["slug"]}">Book tickets for {esc(m["title"])} {ic("arrow")}</a></div></div></section>
<section class="section alt"><div class="wrap"><div class="sec-head"><h2>More films to book</h2></div><div class="grid g3 movies">{others}</div></div></section>'''
        mv = {"@type": "Movie", "@id": url(f"/movies/{m['slug']}/") + "#movie", "name": m["title"], "description": m["about"], "image": url(f"/assets/img/poster-{m['slug']}.webp"),
              "datePublished": m["date"], "duration": m["iso"], "inLanguage": "en", "genre": [x.strip() for x in m["genre"].split("/")],
              "director": [{"@type": "Person", "name": d.strip()} for d in m["director"].split(",")], "actor": [{"@type": "Person", "name": a} for a in m["cast"]], "url": url(f"/movies/{m['slug']}/")}
        sc = [ORG, SITE_NODE, {"@type": "WebPage", "url": url(f"/movies/{m['slug']}/"), "name": m["title"], "isPartOf": {"@id": SITE + "/#website"}, "mainEntity": {"@id": mv["@id"]}}, mv, crumb_ld(t2)]
        title = f'{m["title"]}: Tickets & Showtimes | CineBook'
        desc = f'Book {m["title"]} tickets online. {m["duration"]}, directed by {m["director"].split(",")[0]}, starring {m["cast"][0]}. Pick your seats on CineBook.'
        write(f"/movies/{m['slug']}/", layout(f"/movies/{m['slug']}/", title if len(title) <= 62 else f'{m["title"]} Tickets | CineBook', desc[:160], body, sc))

# ---------------- CINEMAS ----------------
def cinemas():
    trail = [("Home", "/"), ("Cinemas", "/cinemas/")]
    by = {}
    for c in CINEMAS: by.setdefault(c["city"], []).append(c)
    secs = "".join(f'<section class="section{" alt" if i % 2 else ""}"><div class="wrap"><div class="sec-head"><h2>Cinemas in {city}</h2></div><div class="grid g3">{"".join(cinema_card(c) for c in cs)}</div></div></section>' for i, (city, cs) in enumerate(by.items()))
    body = hero_head(trail, "Cinemas in Panipat, Delhi, Chandigarh and Gurugram", "Compare screens and formats, then choose a show at the cinema that suits you.") + secs + f'''
<section class="section"><div class="wrap prose"><h2>Not sure which format to choose?</h2><p>Our guide to <a href="/blog/cinema-formats-explained/">Dolby Atmos, 4K laser, IMAX and 4DX</a> explains what each label means and when an upgrade is worth it.</p></div></section>'''
    theatres = [{"@type": "MovieTheater", "name": c["name"], "address": {"@type": "PostalAddress", "streetAddress": c["address"], "addressLocality": c["city"], "addressCountry": "IN"},
                 "screenCount": c["screens"], "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": a, "value": True} for a in c["amenities"]]} for c in CINEMAS]
    sc = [ORG, SITE_NODE, {"@type": "CollectionPage", "url": url("/cinemas/"), "name": "Cinemas", "isPartOf": {"@id": SITE + "/#website"}}] + theatres + [crumb_ld(trail)]
    write("/cinemas/", layout("/cinemas/", "Cinemas in Panipat, Delhi, Chandigarh & Gurugram | CineBook",
        "Find partner cinemas in Panipat, Delhi, Chandigarh and Gurugram with screens, addresses and formats like IMAX, Dolby Atmos and recliners.", body, sc))

# ---------------- OFFERS ----------------
def offers():
    trail = [("Home", "/"), ("Offers", "/offers/")]
    body = hero_head(trail, "Movie ticket offers and promo codes", "Apply a code on the booking page and pay less for the same seats.") + f'''
<section class="section"><div class="wrap"><h2 class="sr">Current offers</h2><div class="grid g2">{"".join(offer_card(o) for o in OFFERS)}</div>
<div class="prose" style="margin-top:2.5rem"><h2>How to use a promo code</h2><ol><li>Choose your film, cinema, showtime and seats on the <a href="/book/">booking page</a>.</li><li>Type the code into the promo code box and press Apply.</li><li>Check the new total in your summary, then confirm.</li></ol>
<p>One code applies to each booking. Group offers need 6 or more seats, weekday offers apply to Monday to Thursday shows, and the first-booking offer works once per customer. Offers without a code are applied at checkout or at the cinema counter, and may change without notice.</p></div></div></section>
{cta("Plan a group outing?", "Read our tips for booking 6 or more seats and using the group code.", "Read group tips", "/blog/group-movie-booking-tips/")}'''
    sc = [ORG, SITE_NODE, {"@type": "WebPage", "url": url("/offers/"), "name": "Movie ticket offers", "isPartOf": {"@id": SITE + "/#website"}}, crumb_ld(trail)]
    write("/offers/", layout("/offers/", "Movie Ticket Offers & Promo Codes | CineBook",
        "Save on movie tickets with CineBook promo codes: ₹100 off your first booking, 15% off groups and 10% off weekday shows.", body, sc))

# ---------------- BLOG ----------------
SEO_TITLES = {"best-seats-in-cinema-hall": "How to Choose the Best Cinema Seats | CineBook",
              "cinema-formats-explained": "Dolby Atmos, IMAX, 4K Laser & 4DX Explained | CineBook",
              "inception-vs-interstellar": "Inception vs Interstellar: Which to See First | CineBook",
              "group-movie-booking-tips": "Group Movie Booking Tips for 6 or More | CineBook"}
def blog():
    trail = [("Home", "/"), ("Blog", "/blog/")]
    body = hero_head(trail, "The CineBook blog", "Practical guides on seats, cinema formats and planning a better night at the movies.") + f'<section class="section"><div class="wrap"><h2 class="sr">Latest articles</h2><div class="grid g2">{"".join(post_card(p) for p in POSTS)}</div></div></section>'
    sc = [ORG, SITE_NODE, {"@type": "Blog", "@id": url("/blog/") + "#blog", "url": url("/blog/"), "name": "CineBook blog", "publisher": {"@id": SITE + "/#org"},
          "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": url(f"/blog/{p['slug']}/"), "datePublished": p["date"]} for p in POSTS]}, crumb_ld(trail)]
    write("/blog/", layout("/blog/", "Movie Booking Tips & Cinema Guides | CineBook Blog",
        "Read CineBook guides on choosing cinema seats, understanding IMAX and Dolby Atmos, comparing films and booking for groups.", body, sc, lastmod=max(p["date"] for p in POSTS)))
    for p in POSTS:
        path = f"/blog/{p['slug']}/"; t3 = [("Home", "/"), ("Blog", "/blog/"), (p["title"], path)]
        d = datetime.date.fromisoformat(p["date"]).strftime("%d %B %Y").lstrip("0")
        u = url(path)
        from urllib.parse import quote
        eu, et = quote(u, safe=""), quote(p["title"], safe="")
        share = (f'<div class="share"><strong>Share this guide:</strong>'
                 f'<a class="btn ghost small" href="https://www.facebook.com/sharer/sharer.php?u={eu}" target="_blank" rel="noopener noreferrer" aria-label="Share on Facebook (opens in a new tab)">{ic("facebook")} Facebook</a>'
                 f'<a class="btn ghost small" href="https://twitter.com/intent/tweet?url={eu}&amp;text={et}" target="_blank" rel="noopener noreferrer" aria-label="Share on X (opens in a new tab)">{ic("x")} X</a>'
                 f'<a class="btn ghost small" href="https://wa.me/?text={et}%20{eu}" target="_blank" rel="noopener noreferrer" aria-label="Share on WhatsApp (opens in a new tab)">{ic("chat")} WhatsApp</a></div>')
        rel = "".join(post_card(r) for r in [x for x in POSTS if x is not p][:2])
        body = f'''<section class="page-hero"><div class="wrap">{crumb_html(t3)}<h1>{esc(p["title"])}</h1><p class="meta" style="font-size:.95rem"><time datetime="{p["date"]}">{d}</time> &middot; {p["read"]} &middot; By the {BRAND} team</p></div></section>
<article class="section"><div class="wrap prose">{p["body"]}{share}</div></article>
<section class="section alt"><div class="wrap"><div class="sec-head"><h2>Keep reading</h2></div><div class="grid g2">{rel}</div></div></section>
{cta("Ready to pick your seats?", "Choose a film and book in about a minute.", "Book tickets", "/book/")}'''
        sc = [ORG, SITE_NODE, {"@type": "BlogPosting", "@id": u + "#post", "mainEntityOfPage": u, "headline": p["title"], "description": p["desc"], "image": [OG_IMG], "datePublished": p["date"], "dateModified": p["date"],
              "author": {"@type": "Organization", "name": BRAND, "url": SITE + "/"}, "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-IN"}, crumb_ld(t3)]
        ttl = SEO_TITLES[p["slug"]]
        write(path, layout(path, ttl, p["desc"], body, sc, og_type="article", article=p["date"], lastmod=p["date"]))

# ---------------- CONTACT ----------------
def contact():
    trail = [("Home", "/"), ("Contact us", "/contact/")]
    ep = f' data-endpoint="{esc(ENDPOINT)}"' if ENDPOINT else ""
    items = f'<li>{ic("mail")}<span><strong>Email</strong><br><a href="mailto:{esc(EMAIL)}">{esc(EMAIL)}</a></span></li>'
    if PHONE: items += f'<li>{ic("phone")}<span><strong>Phone</strong><br><a href="tel:{esc(PHONE)}">{esc(PHONE)}</a></span></li>'
    items += f'<li>{ic("pin")}<span><strong>Location</strong><br>{esc(ADDRESS)}</span></li><li>{ic("clock")}<span><strong>Response time</strong><br>Within one working day</span></li>'
    wa = (f'<p><a class="btn" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener noreferrer">{ic("chat")} Chat on WhatsApp<span class="sr"> (opens in a new tab)</span></a></p>' if WHATSAPP else "")
    from urllib.parse import quote
    soc = "".join(f'<a href="{esc(u)}" target="_blank" rel="noopener noreferrer" aria-label="{n} (opens in a new tab)">{ic(i)}</a>' for n, u, i in SOCIAL)
    soc = f'<div class="social">{soc}</div>' if soc else ""
    body = hero_head(trail, "Contact CineBook", "Questions about a booking, an offer or a cinema listing? Send us a message and we will reply within one working day.") + f'''
<section class="section"><div class="wrap split"><div>
<h2>Send us a message</h2>
<form class="form" data-form="contact" data-mailto="{esc(EMAIL)}"{ep} novalidate>
<div class="field"><label for="c-name">Your name</label><input id="c-name" name="name" autocomplete="name" required aria-describedby="c-name-err"><div class="err" id="c-name-err" role="alert"></div></div>
<div class="field"><label for="c-email">Email address</label><input id="c-email" name="email" type="email" autocomplete="email" required aria-describedby="c-email-err"><div class="err" id="c-email-err" role="alert"></div></div>
<div class="field"><label for="c-phone">Phone number (optional)</label><input id="c-phone" name="phone" type="tel" autocomplete="tel" aria-describedby="c-phone-err"><div class="err" id="c-phone-err" role="alert"></div></div>
<div class="field"><label for="c-subject">What is this about?</label><select id="c-subject" name="subject" required aria-describedby="c-subject-err"><option value="">Choose a topic</option><option>A booking I made</option><option>Offers and promo codes</option><option>Group or bulk booking</option><option>Adding a cinema</option><option>Something else</option></select><div class="err" id="c-subject-err" role="alert"></div></div>
<div class="field"><label for="c-message">Your message</label><textarea id="c-message" name="message" required aria-describedby="c-message-err"></textarea><div class="err" id="c-message-err" role="alert"></div></div>
<div class="field"><label style="display:flex;gap:.7rem;align-items:flex-start;font-weight:400"><input id="c-consent" name="consent" type="checkbox" style="width:22px;min-height:22px;margin-top:.2rem" aria-describedby="c-consent-err"><span>I agree that CineBook may use these details to reply to me, as described in the <a href="/privacy-policy/">privacy policy</a>.</span></label><div class="err" id="c-consent-err" role="alert"></div></div>
<input class="hp" type="text" name="company" tabindex="-1" autocomplete="off" aria-hidden="true">
<div><button class="btn" type="submit">Send message</button></div><div class="status" role="status"></div></form></div>
<aside class="aside"><div class="card"><h2 style="font-size:1.25rem">Get in touch</h2><ul class="contact-list" style="margin-top:1rem">{items}</ul>{wa}{soc}</div></aside></div></section>
<section class="section alt"><div class="wrap"><div class="sec-head"><h2>Find us</h2></div>
<iframe class="map" title="Map showing {esc(ADDRESS)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={quote(ADDRESS)}&amp;output=embed"></iframe></div></section>'''
    sc = [ORG, SITE_NODE, {"@type": "ContactPage", "url": url("/contact/"), "name": "Contact CineBook", "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#org"}}, crumb_ld(trail)]
    write("/contact/", layout("/contact/", "Contact CineBook | Booking Help & Support",
        "Contact CineBook for help with a booking, offer codes or group tickets. Send a message and we reply within one working day.", body, sc))

# ---------------- LEGAL ----------------
EFFECTIVE = "4 December 2026"
def legal():
    t = [("Home", "/"), ("Privacy policy", "/privacy-policy/")]
    body = hero_head(t, "Privacy policy", f"How CineBook collects, uses and protects your information. Effective {EFFECTIVE}.") + f'''
<section class="section"><div class="wrap prose">
<h2>Who we are</h2><p>CineBook (&ldquo;we&rdquo;, &ldquo;us&rdquo;) operates this website at {SITE} to help people find films and cinemas and book seats. You can reach us at <a href="mailto:{esc(EMAIL)}">{esc(EMAIL)}</a>.</p>
<h2>Information we collect</h2>
<ul><li><strong>Details you give us:</strong> your name, email address and optional phone number when you use the contact form, subscribe to the newsletter or confirm a booking, plus the content of your message.</li>
<li><strong>Booking details:</strong> the film, cinema, showtime, seats and total of each booking you make. These are stored in your own browser (local storage) so we can show them on the booking page.</li>
<li><strong>Technical data:</strong> basic information such as your IP address, browser type and pages visited, which our hosting provider may record in server logs for security and reliability.</li></ul>
<h2>How we use it</h2>
<ul><li>To reply to your messages and give you booking support.</li><li>To process and show your bookings.</li><li>To send our newsletter, only if you subscribe, and only at the frequency we state.</li><li>To keep the website secure and fix problems.</li></ul>
<p>We do not sell your personal information.</p>
<h2>Cookies and local storage</h2><p>We do not use advertising cookies. We use your browser&rsquo;s local storage only to keep your booking history on your device. You can clear it from the booking page or in your browser settings.</p>
<h2>Third-party services</h2><p>The contact page embeds a Google Maps view, and Google may set its own cookies when it loads. Blog share buttons open Facebook, X or WhatsApp only when you click them. Those services have their own privacy policies.</p>
<h2>How long we keep information</h2><p>We keep messages and newsletter details only as long as needed to respond or until you ask us to delete them, unless the law requires us to keep them longer.</p>
<h2>Your rights</h2><p>Under India&rsquo;s Digital Personal Data Protection Act, 2023 and other applicable law, you may ask to access, correct or erase your personal data, or withdraw consent to newsletters. Email <a href="mailto:{esc(EMAIL)}">{esc(EMAIL)}</a> and we will respond within a reasonable time. You can unsubscribe from the newsletter at any time using the link in each email.</p>
<h2>Children</h2><p>CineBook is not directed at children under 13, and we do not knowingly collect their personal data.</p>
<h2>Security</h2><p>The site is served over HTTPS. No method of transmission or storage is completely secure, so we cannot guarantee absolute security.</p>
<h2>Changes to this policy</h2><p>We may update this policy and will change the effective date above when we do.</p>
<h2>Contact</h2><p>Questions about privacy? Use our <a href="/contact/">contact page</a> or email <a href="mailto:{esc(EMAIL)}">{esc(EMAIL)}</a>.</p></div></section>'''
    sc = [ORG, SITE_NODE, {"@type": "WebPage", "url": url("/privacy-policy/"), "name": "Privacy policy", "isPartOf": {"@id": SITE + "/#website"}}, crumb_ld(t)]
    write("/privacy-policy/", layout("/privacy-policy/", "Privacy Policy | CineBook",
        "Read how CineBook collects, uses and protects your personal information, your choices and your rights under Indian data protection law.", body, sc))
    t = [("Home", "/"), ("Terms and conditions", "/terms-and-conditions/")]
    body = hero_head(t, "Terms and conditions", f"The rules for using CineBook and booking tickets through it. Effective {EFFECTIVE}.") + f'''
<section class="section"><div class="wrap prose">
<h2>1. Using this website</h2><p>By using CineBook you agree to these terms. If you do not agree, please do not use the website. You must be able to enter a binding contract under Indian law to make a booking.</p>
<h2>2. Bookings</h2><ul><li>A booking is confirmed when you see the confirmation message with a booking ID.</li><li>You can book up to 8 seats in one order.</li><li>Showtimes, seat availability and formats depend on each cinema and may change.</li></ul>
<h2>3. Prices and fees</h2><p>Seat prices (₹250 regular, ₹350 premium) and the convenience fee (₹30 per booking) are shown in your summary before you confirm. Offer codes apply to one booking each, cannot be combined and may have conditions such as a minimum number of seats or specific days. We may change prices and offers at any time, but not for a booking you have already confirmed.</p>
<h2>4. Cancellations and refunds</h2><p>Confirmed tickets are non-refundable and non-transferable unless the cinema cancels or reschedules the show, in which case you may ask us for a refund or a new show at <a href="mailto:{esc(EMAIL)}">{esc(EMAIL)}</a>.</p>
<h2>5. Age ratings and entry</h2><p>Each cinema enforces the age rating of a film and its own entry rules. Please carry valid ID where required. Entry can be refused if a rule is not met.</p>
<h2>6. Acceptable use</h2><p>You agree not to misuse the website, including attempting to disrupt it, use automated tools to block seats, resell tickets for profit or submit false information.</p>
<h2>7. Content and intellectual property</h2><p>The CineBook name, design and original content belong to us. Film titles and names belong to their owners and appear here only to describe what is playing.</p>
<h2>8. Third-party links</h2><p>We link to external services such as Google Maps and social networks. We are not responsible for their content or policies.</p>
<h2>9. Limitation of liability</h2><p>We provide the website on an &ldquo;as is&rdquo; basis and take reasonable care to keep information accurate. To the extent the law allows, we are not liable for indirect losses, or for losses caused by events outside our control such as cinema closures. Nothing in these terms limits any right you have under applicable consumer law.</p>
<h2>10. Governing law</h2><p>These terms are governed by the laws of India. Courts in Haryana will have jurisdiction, subject to any rights you have under consumer protection law.</p>
<h2>11. Changes and contact</h2><p>We may update these terms and will change the effective date when we do. Questions? Visit our <a href="/contact/">contact page</a>. Please also read our <a href="/privacy-policy/">privacy policy</a>.</p></div></section>'''
    sc = [ORG, SITE_NODE, {"@type": "WebPage", "url": url("/terms-and-conditions/"), "name": "Terms and conditions", "isPartOf": {"@id": SITE + "/#website"}}, crumb_ld(t)]
    write("/terms-and-conditions/", layout("/terms-and-conditions/", "Terms and Conditions | CineBook",
        "Read the CineBook terms and conditions: how bookings, prices, offer codes, cancellations and refunds work when you book movie tickets.", body, sc))

# ---------------- BOOK (noindex app page) ----------------
def book():
    catalog = {"movies": [{"slug": m["slug"], "title": m["title"]} for m in MOVIES], "cinemas": [{"slug": c["slug"], "name": c["name"], "city": c["city"]} for c in CINEMAS]}
    cj = json.dumps(catalog, ensure_ascii=False).replace("</", "<\\/")
    t = [("Home", "/"), ("Book tickets", "/book/")]
    body = hero_head(t, "Book your movie tickets", "Choose a show, pick your seats and confirm. Takes about a minute.") + f'''
<section class="section"><div class="wrap"><div class="demo-note"><strong>Demo checkout.</strong> Bookings on this page are saved in your browser only and no payment is taken.</div>
<div class="grid g2" style="margin-bottom:1.6rem">
<div class="field"><label for="sel-movie">Movie</label><select id="sel-movie"></select></div>
<div class="field"><label for="sel-cinema">Cinema</label><select id="sel-cinema"></select></div>
<div class="field"><label for="sel-date">Date</label><select id="sel-date"></select></div>
<div class="field"><label for="sel-time">Showtime</label><select id="sel-time"></select></div></div>
<div class="bk"><div><h2 style="font-size:1.4rem">Choose your seats</h2><div class="screen" aria-hidden="true">Screen this way</div>
<div class="seats" id="seat-grid" role="group" aria-label="Seat map"></div>
<div class="legend" aria-hidden="true"><span><i></i>Regular ₹250</span><span><i style="border-color:#f5b642"></i>Premium ₹350</span><span><i style="background:#f5b642"></i>Selected</span><span><i style="background:#2a2b36"></i>Booked</span></div>
<p class="muted" id="seat-msg" role="status" style="text-align:center;margin-top:1rem"></p></div>
<aside class="sum" aria-label="Booking summary"><h2 style="font-size:1.25rem">Booking summary</h2>
<div class="row"><span>Movie</span><strong id="s-movie"></strong></div><div class="row"><span>Cinema</span><strong id="s-cinema"></strong></div><div class="row"><span>Show</span><strong id="s-when"></strong></div><div class="row"><span>Seats</span><strong id="s-seats"></strong></div>
<div class="row"><span>Tickets</span><strong id="s-sub"></strong></div><div class="row" id="disc-row" hidden><span>Offer discount</span><strong id="s-disc"></strong></div><div class="row"><span>Booking fee</span><strong id="s-fee"></strong></div><div class="row total"><span>Total</span><strong id="s-total"></strong></div>
<form id="booking-form" class="form" style="margin-top:1rem" novalidate>
<div class="field"><label for="b-promo">Promo code (optional)</label><div class="news"><input id="b-promo" autocomplete="off" style="text-transform:uppercase"><button type="button" class="btn ghost small" id="promo-btn">Apply</button></div><div class="err" id="promo-msg" role="status"></div></div>
<div class="field"><label for="b-name">Your name</label><input id="b-name" autocomplete="name" required></div>
<div class="field"><label for="b-email">Email</label><input id="b-email" type="email" autocomplete="email" required></div>
<div class="err" id="b-err" role="alert"></div>
<button class="btn" id="confirm-btn" type="submit" disabled>Confirm booking</button></form></aside></div>
<div class="status" id="done" tabindex="-1" role="status"></div>
<section id="my-bookings-wrap" style="margin-top:3rem"><div class="sec-head"><h2 id="my-bookings-h">My bookings</h2><button class="btn ghost small" id="clear-btn" type="button" hidden>Clear my bookings</button></div><div id="my-bookings" aria-labelledby="my-bookings-h"></div></section>
</div></section>
<script type="application/json" id="catalog">{cj}</script><script src="/assets/js/booking.js" defer></script>'''
    sc = [ORG, SITE_NODE]
    write("/book/", layout("/book/", "Book Movie Tickets Online | CineBook",
        "Choose your film, cinema and showtime, pick seats on a live seat map and confirm your CineBook booking in about a minute.", body, sc, noindex=True, in_sitemap=False))

def notfound():
    body = '''<section class="section"><div class="wrap prose" style="text-align:center;margin-inline:auto"><h1>This page is not on the schedule</h1><p>The page you wanted may have moved or never existed. Try one of these instead.</p>
<p><a class="btn" href="/">Go to the home page</a> <a class="btn ghost" href="/movies/">Browse movies</a></p></div></section>'''
    write("/404.html", layout("/404.html", "Page Not Found | CineBook", "We could not find that page. Go back to the CineBook home page or browse movies now showing near you.", body, [ORG, SITE_NODE], noindex=True, in_sitemap=False))

def static_files():
    urls = "".join(f"<url><loc>{url(p)}</loc><lastmod>{d}</lastmod></url>" for p, d in sorted(sitemap, key=lambda x: (x[0] != "/", x[0])))
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    json.dump({"name": "CineBook", "short_name": "CineBook", "description": "Book movie tickets online.", "start_url": "/", "display": "standalone", "background_color": "#0a0b10", "theme_color": "#0a0b10",
               "icons": [{"src": "/assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, open(os.path.join(ROOT, "manifest.webmanifest"), "w"), indent=1)

if __name__ == "__main__":
    for f in (home, about, services, movies, cinemas, offers, blog, contact, legal, book, notfound): f()
    static_files()
    titles = [t for t, _ in pages.values()]; descs = [d for _, d in pages.values()]
    assert len(set(titles)) == len(titles) and len(set(descs)) == len(descs), "duplicate title/description"
    print(f"built {len(pages)} pages for {SITE}; {len(sitemap)} in sitemap")
