#!/usr/bin/env python3
"""Regenerates every page and sitemap from one template. Run from repo root:  python3 _build/build.py"""
import json, html

BASE = "https://sitebanao.info/"
WA = "919555613854"
PHONE = "+91 9555613854"
EMAIL = "contact@sitebanao.info"
BRAND_MAIN = "SiteBanao"
BRAND_SUB = "Dhanvista. Abhishek Kumar"
WA_HI = f"https://wa.me/{WA}?text=Hi%20Abhishek%2C%20I%20want%20a%20landing%20page%20from%20SiteBanao%20(Dhanvista.%20Abhishek%20Kumar)."
WA_3999 = f"https://wa.me/{WA}?text=Hi%20Abhishek%2C%20I%20want%20to%20book%20a%20professional%20landing%20page%20starting%20from%20%E2%82%B93%2C999."
MAIL_HI = f"mailto:{EMAIL}?subject=Landing%20page%20requirement%20for%20SiteBanao%20-%20Dhanvista.%20Abhishek%20Kumar"

NAV = [
    ("index.html", "Home"),
    ("work.html", "Live Demos"),
    ("services.html", "Packages"),
    ("process.html", "How it works"),
    ("about.html", "About"),
    ("contact.html", "Order Now"),
]

DEMOS = [
    {
        "id": "clinic",
        "cat": "healthcare",
        "label": "Healthcare",
        "title": "AuraSmile Care",
        "subtitle": "Dental & Clinic Landing Page",
        "desc": "Trust-first hero, interactive slot booking picker, specialist cards & WhatsApp appointment flow.",
        "img": "assets/demo-clinic.jpg",
        "live": "demos/clinic.html",
        "accent": "teal",
        "tag": "Slot Booking Demo",
    },
    {
        "id": "store",
        "cat": "ecommerce",
        "label": "Ecommerce",
        "title": "VerveThreads",
        "subtitle": "D2C Fashion & Sneaker Store",
        "desc": "Bold editorial drop hero, interactive category filters, live shopping bag counter & quick-add cards.",
        "img": "assets/demo-store.jpg",
        "live": "demos/store.html",
        "accent": "coral",
        "tag": "Live Bag Demo",
    },
    {
        "id": "cafe",
        "cat": "food",
        "label": "Food & Café",
        "title": "Masala & Roast",
        "subtitle": "Artisan Café & Kitchen",
        "desc": "Warm appetizing showcase, interactive menu tabs, featured specials & table reservation action.",
        "img": "assets/demo-cafe.jpg",
        "live": "demos/cafe.html",
        "accent": "amber",
        "tag": "Menu Tabs Demo",
    },
    {
        "id": "realestate",
        "cat": "realestate",
        "label": "Real Estate",
        "title": "SkylineNest",
        "subtitle": "Luxury Homes & Interiors",
        "desc": "Premium ivory-sapphire-gold showcase, city switcher, property highlights & brochure lead capture.",
        "img": "assets/demo-realestate.jpg",
        "live": "demos/realestate.html",
        "accent": "blue",
        "tag": "City Switcher Demo",
    },
]

# Crisp inline SVG icons (zero external dependencies)
ICO_WA = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.4-.7-1.6-.8s-.4-.1-.5.1-.6.8-.8.9-.3.2-.5.1a6.6 6.6 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.7-1.7c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 2.9 2.9 0 0 0-.9 2.2 5 5 0 0 0 1.1 2.7 11.4 11.4 0 0 0 4.4 3.9 5 5 0 0 0 3 .9 2.6 2.6 0 0 0 1.7-1.2 2.1 2.1 0 0 0 .2-1.2c-.1-.2-.2-.3-.4-.4Z"/></svg>'
ICO_MAIL = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
ICO_WEB = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>'
ICO_SW = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="8" height="8" rx="2"/><rect x="13" y="3" width="8" height="8" rx="2"/><rect x="3" y="13" width="8" height="8" rx="2"/><path d="M13 17h8M17 13v8"/></svg>'
ICO_APP = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/></svg>'
ICO_ARROW = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>'
ICO_SPARK = '<svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true"><path d="m12 2 2.2 6.8L21 11l-6.8 2.2L12 20l-2.2-6.8L3 11l6.8-2.2L12 2Z"/></svg>'
ICO_ZOOM = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5M11 8v6M8 11h6"/></svg>'
ICO_EXT = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 5h5v5M10 14 19 5M19 14v5H5V5h5"/></svg>'
ICO_DESK = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/></svg>'
ICO_MOB = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/></svg>'

def head(file, title, desc, extra="", keywords="", og_img="assets/demo-clinic.jpg", og_alt="SiteBanao — Colorful Landing Page Demo by Dhanvista. Abhishek Kumar"):
    url = f"{BASE}{'' if file=='index.html' else file}"
    kw = f'<meta name="keywords" content="{keywords}">\n' if keywords else ""
    lcp = '<link rel="preload" as="image" href="assets/demo-clinic.jpg" fetchpriority="high">\n' if file == "index.html" else ""
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{kw}<meta name="author" content="{BRAND_SUB}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<meta name="geo.region" content="IN-DL">
<meta name="geo.placename" content="New Delhi">
<meta name="geo.position" content="28.6139;77.2090">
<meta name="ICBM" content="28.6139, 77.2090">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en-IN" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<link rel="manifest" href="site.webmanifest">
<meta property="og:locale" content="en_IN">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND_MAIN} · {BRAND_SUB}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}{og_img}">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="720">
<meta property="og:image:alt" content="{og_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}{og_img}">
<meta name="theme-color" content="#4338ca">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="SiteBanao">
<link rel="icon" href="assets/favicon.png">
<link rel="apple-touch-icon" href="assets/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{lcp}<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Figtree:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css">
{extra}</head>
<body>
<div id="scrollProg" aria-hidden="true"></div>
<a class="skip" href="#main">Skip to content</a>
<div class="announce">
 <div class="wrap announce-row">
  <span>{ICO_SPARK} <b>Grand Launch Offer:</b> Custom Landing Pages starting from <strong>&#8377;3,999</strong> &middot; 4 Live Interactive Demos</span>
  <a href="contact.html?service=website&amp;note=I%20want%20the%20%E2%82%B93%2C999%20launch%20landing%20page%20offer.#brief">Claim Offer &rarr;</a>
 </div>
</div>
'''

def header(file):
    links = "".join(
        f'<a href="{h}"' + (' aria-current="page"' if h == file else "") + f">{t}</a>"
        for h, t in NAV
    )
    return f'''<header class="top" id="topHdr">
 <div class="wrap"><div class="bar">
  <a class="brand" href="index.html" aria-label="{BRAND_MAIN} {BRAND_SUB}">
   <img src="assets/logo.png" alt="Logo" width="42" height="42">
   <span class="brand-txt"><strong class="brand-big">{BRAND_MAIN}</strong><small>{BRAND_SUB}</small></span>
  </a>
  <nav class="main" aria-label="Main">{links}</nav>
  <a class="btn sm hdr-cta" href="{WA_3999}" target="_blank" rel="noopener">{ICO_WA}<span>Book &#8377;3,999+</span></a>
  <button class="menu" id="menuBtn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="drawer">&#9776;</button>
 </div></div>
 <div id="drawer">{links}<a class="drawer-mail" href="{MAIL_HI}">{ICO_MAIL} {EMAIL}</a></div>
</header>
<main id="main">
'''

def footer(file="index.html"):
    def tab_cls(h):
        return ' class="mtab act" aria-current="page"' if h == file else ' class="mtab"'
    return f'''</main>
<nav class="mob-tabs" aria-label="Mobile navigation">
 <a href="index.html"{tab_cls("index.html")}>
  <svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V20a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V9.5"/></svg>
  <span>Home</span>
 </a>
 <a href="work.html"{tab_cls("work.html")}>
  <svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="14" rx="2"/><path d="m10 9 5 2-5 2V9Z"/></svg>
  <span>Demos</span>
 </a>
 <a href="contact.html?service=website&amp;note=I%20want%20a%20landing%20page%20starting%20from%20%E2%82%B93%2C999.#brief" class="mtab mtab-fab" aria-label="Order landing page from 3999">
  <span class="fab-pill">&#8377;3,999+</span>
  <span>Order</span>
 </a>
 <a href="services.html"{tab_cls("services.html")}>
  <svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>
  <span>Packages</span>
 </a>
 <button type="button" class="mtab" id="mobChatTab" aria-label="Open assistant chat">
  <svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H8l-5 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>
  <span>Chat</span>
 </button>
</nav>
<div class="sheet-backdrop" id="sheetBg" hidden></div>
<footer>
 <div class="wrap">
  <div class="cols">
   <div>
    <a class="brand foot-brand" href="index.html">
     <img src="assets/logo.png" alt="" width="40" height="40">
     <span class="brand-txt"><strong class="brand-big">{BRAND_MAIN}</strong><small>{BRAND_SUB}</small></span>
    </a>
    <p class="foot-desc">Colorful, high-converting landing pages, websites, custom business software &amp; mobile apps built in New Delhi for ambitious brands across India.</p>
    <div class="mkt-pill">{ICO_SPARK}<span><b>sitebanao.info</b> &middot; Landing Pages from &#8377;3,999</span></div>
   </div>
   <div><h4>Pages</h4>{"".join(f'<a href="{h}">{t}</a>' for h,t in NAV)}</div>
   <div><h4>Live Demos</h4><a href="demos/clinic.html" target="_blank" rel="noopener">AuraSmile Clinic</a><a href="demos/store.html" target="_blank" rel="noopener">VerveThreads Store</a><a href="demos/cafe.html" target="_blank" rel="noopener">Masala &amp; Roast Caf&eacute;</a><a href="demos/realestate.html" target="_blank" rel="noopener">SkylineNest Homes</a></div>
   <div>
    <h4>Talk to Abhishek</h4>
    <a href="tel:+919555613854">{PHONE}</a>
    <a href="{MAIL_HI}">{EMAIL}</a>
    <a href="{WA_HI}" target="_blank" rel="noopener">WhatsApp chat</a>
    <span class="foot-loc">New Delhi, India</span>
   </div>
  </div>
  <div class="fine">
   <span>&copy; <span id="yr">2026</span> <b>{BRAND_MAIN}</b> &middot; {BRAND_SUB}. All rights reserved.</span>
   <span>Demo concepts shown are sample designs. Landing pages start from &#8377;3,999.</span>
  </div>
 </div>
</footer>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Screenshot preview" hidden>
 <button class="lb-close" id="lbClose" type="button" aria-label="Close preview">&#10005;</button>
 <div class="lb-inner">
  <img id="lbImg" src="" alt="">
  <div class="lb-bar"><span id="lbTitle"></span><a class="btn sm gold" id="lbLive" href="#" target="_blank" rel="noopener">Open Live Demo {ICO_EXT}</a></div>
 </div>
</div>
<script src="assets/js/site.js" defer></script>
</body>
</html>
'''

def cta(h="Ready to launch a page that makes visitors act?", p="Book your professional landing page starting from ₹3,999 — or share any custom website, software or app idea for a fast quote."):
    return f'''<section class="cta"><div class="wrap cta-wrap">
 <div><span class="cta-eyebrow">{ICO_SPARK} {BRAND_MAIN} &middot; {BRAND_SUB}</span><h2>{h}</h2><p>{p}</p></div>
 <div class="cta-actions">
  <a class="btn gold" href="contact.html?service=website&amp;note=I%20want%20to%20launch%20a%20landing%20page%20starting%20from%20%E2%82%B93%2C999.#brief">Launch from &#8377;3,999 {ICO_ARROW}</a>
  <a class="btn ghost" href="{WA_3999}" target="_blank" rel="noopener">{ICO_WA}<span>WhatsApp Now</span></a>
 </div>
</div></section>
'''

def demo_cards_html():
    out = []
    for i, d in enumerate(DEMOS):
        delay = f' style="--d:{i*70}ms"'
        order_url = f"contact.html?service=website&amp;note=I%20liked%20the%20{d['title'].replace(' ', '%20').replace('&', '%26')}%20({d['label'].replace(' ', '%20')})%20demo%20and%20want%20a%20landing%20page%20from%20%E2%82%B93%2C999.#brief"
        out.append(f'''<article class="shot-card tilt-card reveal" data-cat="{d['cat']}"{delay}>
 <div class="shot-glare" aria-hidden="true"></div>
 <div class="shot-chrome" aria-hidden="true"><span class="dots"><i></i><i></i><i></i></span><span class="shot-url">{d['live']}</span><span class="demo-chip">Demo by Dhanvista</span></div>
 <div class="shot-img-wrap">
  <span class="shot-stamp" aria-hidden="true">Demo by Dhanvista</span>
  <img src="{d['img']}" alt="{d['title']} — {d['subtitle']} sample landing page screenshot — Demo by Dhanvista" loading="lazy" decoding="async" width="1280" height="720">
  <div class="shot-overlay">
   <button class="ov-btn" type="button" data-zoom="{d['img']}" data-title="{d['title']} — {d['subtitle']}" data-live="{d['live']}">{ICO_ZOOM}<span>Zoom</span></button>
   <a class="ov-btn primary" href="{d['live']}" target="_blank" rel="noopener">{ICO_EXT}<span>Live Demo</span></a>
  </div>
 </div>
 <div class="shot-body">
  <div class="shot-meta"><span class="ind-tag t-{d['accent']}">{d['label']}</span><span class="feat-mini">{d['tag']}</span></div>
  <h3>{d['title']}</h3>
  <p>{d['desc']}</p>
  <div class="shot-actions">
   <a class="btn sm" href="{d['live']}" target="_blank" rel="noopener">Try Live Demo {ICO_EXT}</a>
   <a class="btn alt sm" href="{order_url}">Want this?</a>
  </div>
 </div>
</article>''')
    return "\n".join(out)

def live_previewer_html():
    tabs = "".join(
        f'<button type="button" class="pv-tab{" act" if i==0 else ""}" data-src="{d["live"]}" data-url="sitebanao.info/{d["live"]}" data-title="{d["title"]}">{d["title"]}<small>{d["label"]}</small></button>'
        for i, d in enumerate(DEMOS)
    )
    first = DEMOS[0]
    return f'''<div class="pv-shell reveal">
 <div class="pv-top">
  <div class="pv-tabs" role="tablist" aria-label="Choose a live demo website">{tabs}</div>
  <div class="pv-modes" role="group" aria-label="Switch viewport size">
   <button type="button" class="mode-btn act" data-mode="desk">{ICO_DESK}<span>Desktop</span></button>
   <button type="button" class="mode-btn" data-mode="mob">{ICO_MOB}<span>Mobile 3D</span></button>
  </div>
 </div>
 <div class="pv-stage desk" id="pvStage">
  <div class="pv-device">
   <div class="pv-chrome" aria-hidden="true">
    <span class="dots"><i></i><i></i><i></i></span>
    <span class="pv-addr" id="pvAddr">sitebanao.info/{first['live']}</span>
    <a class="pv-ext" id="pvExt" href="{first['live']}" target="_blank" rel="noopener">Full screen {ICO_EXT}</a>
   </div>
   <iframe id="pvFrame" src="{first['live']}" title="Interactive live demo website preview" loading="lazy"></iframe>
  </div>
 </div>
 <div class="pv-foot">
  <span>&#10024; <b>Click inside the preview!</b> These are real working demo pages &mdash; tap slots, filter products, switch menu tabs &amp; book demos.</span>
  <a class="btn sm gold" href="contact.html?service=website&amp;note=I%20tested%20the%20live%20demos%20and%20want%20my%20own%20landing%20page%20from%20%E2%82%B93%2C999.#brief">Order Your Page {ICO_ARROW}</a>
 </div>
</div>'''

def frame(url_label, inner):
    return f'''<div class="screen tilt-soft">
 <div class="chrome" aria-hidden="true"><span class="dots"><i></i><i></i><i></i></span><span class="addr">{url_label}</span></div>
 <div class="media">{inner}</div>
</div>'''

def crumbs(name, file):
    data = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": name, "item": f"{BASE}{file}"},
        ],
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n'

def page(file, title, desc, body, extra="", keywords="", og_img="assets/demo-clinic.jpg"):
    open(file, "w", encoding="utf-8").write(head(file, title, desc, extra, keywords, og_img) + header(file) + body + footer(file))

# ---------------- HOME ----------------
ld_home = json.dumps({
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "@id": BASE + "#business",
    "name": f"{BRAND_MAIN} — {BRAND_SUB}",
    "alternateName": [BRAND_SUB, "Dhanvista Software", "Dhanvista", "SiteBanao", "SiteBanao by Dhanvista"],
    "url": BASE,
    "description": "Colorful, high-converting landing page maker & website studio starting from ₹3,999. Built by Dhanvista. Abhishek Kumar in New Delhi, India.",
    "image": [BASE + d["img"] for d in DEMOS],
    "logo": BASE + "assets/logo-large.png",
    "telephone": "+919555613854",
    "email": EMAIL,
    "priceRange": "Landing pages starting from ₹3,999",
    "currenciesAccepted": "INR",
    "founder": {"@type": "Person", "name": "Abhishek Kumar", "jobTitle": "Lead Developer & Designer"},
    "sameAs": ["https://github.com/Dhanvista"],
    "address": {"@type": "PostalAddress", "addressLocality": "New Delhi", "addressRegion": "Delhi", "addressCountry": "IN"},
    "geo": {"@type": "GeoCoordinates", "latitude": 28.6139, "longitude": 77.2090},
    "contactPoint": {
        "@type": "ContactPoint",
        "telephone": "+919555613854",
        "email": EMAIL,
        "contactType": "sales",
        "areaServed": "IN",
        "availableLanguage": ["English", "Hindi"],
    },
    "openingHoursSpecification": {
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
        "opens": "00:00",
        "closes": "23:59",
    },
    "areaServed": [
        {"@type": "City", "name": "New Delhi"},
        {"@type": "City", "name": "Gurugram"},
        {"@type": "City", "name": "Noida"},
        {"@type": "Country", "name": "India"},
    ],
    "hasOfferCatalog": {
        "@type": "OfferCatalog",
        "name": "Landing Page Maker & Development Packages",
        "itemListElement": [
            {
                "@type": "Offer",
                "name": "Professional Landing Page Starter",
                "price": "3999",
                "priceCurrency": "INR",
                "availability": "https://schema.org/InStock",
                "url": BASE + "services.html#website",
                "description": "Custom colorful, mobile-first landing page starting from ₹3,999 with WhatsApp & SEO setup.",
                "priceSpecification": {"@type": "PriceSpecification", "minPrice": 3999, "priceCurrency": "INR"},
            },
            {"@type": "Offer", "name": "Multi-Page Website & Online Store", "url": BASE + "services.html#website"},
            {"@type": "Offer", "name": "Custom Business Software (ERP / CRM / Billing)", "url": BASE + "services.html#software"},
            {"@type": "Offer", "name": "Android & iOS Mobile App Development", "url": BASE + "services.html#app"},
        ],
    },
    "knowsAbout": ["Landing page design", "Best landing page maker India", "Website designer near me", "Website development New Delhi", "Affordable web design Delhi NCR", "Custom software development", "ERP CRM billing software", "Android app development", "iOS app development", "Flutter app developer India", "Business automation", "SEO optimization"],
}, ensure_ascii=False)

home = f'''<section class="hero">
 <div class="orb o1" aria-hidden="true"></div>
 <div class="orb o2" aria-hidden="true"></div>
 <div class="orb o3" aria-hidden="true"></div>
 <div class="wrap hero-grid">
  <div class="hero-copy">
   <div class="hero-lockup">
    <span class="big-site">{BRAND_MAIN}</span>
    <span class="lockup-meta"><b>{BRAND_SUB}</b><small><span class="pulse" aria-hidden="true"></span> Landing Page Maker Studio &middot; New Delhi</small></span>
   </div>
   <div class="mob-mode-chip" aria-hidden="true">&#128241; App-Optimized Mobile View</div>
   <h1>Turn Every Visitor Into a <span class="grad-txt">Paying Customer</span></h1>
   <p class="lede">We specialize in <b>high-converting, colorful, mobile-first landing pages</b> built to impress at first glance &mdash; launching from <b>&#8377;3,999</b>. Preview real interactive demos below, pick your vibe, and launch with Abhishek directly.</p>
   <div class="hero-actions">
    <a class="btn xl" href="contact.html?service=website&amp;note=I%20want%20a%20professional%20landing%20page%20starting%20from%20%E2%82%B93%2C999.#brief">Get Your Page &middot; &#8377;3,999+ {ICO_ARROW}</a>
    <a class="btn alt xl" href="#live-demo">Try Live 3D Demos</a>
   </div>
   <div class="hero-trust">
    <div><strong>&#8377;3,999</strong><span>Starting price</span></div>
    <div><strong>4 Demos</strong><span>Click &amp; test live</span></div>
    <div><strong>100%</strong><span>Mobile &amp; SEO ready</span></div>
    <div><strong>Direct</strong><span>No middlemen</span></div>
   </div>
  </div>
  <div class="stage-3d" id="stage3d" aria-label="3D layered landing page showcase">
   <div class="stack-3d" id="stack3d">
    <figure class="card-3d c-back-l"><img src="assets/demo-realestate.jpg" alt="Real estate sample landing page" width="1280" height="720"></figure>
    <figure class="card-3d c-back-r"><img src="assets/demo-cafe.jpg" alt="Cafe sample landing page" width="1280" height="720"></figure>
    <figure class="card-3d c-main">
     <div class="shot-chrome" aria-hidden="true"><span class="dots"><i></i><i></i><i></i></span><span class="shot-url">sitebanao.info/demos/clinic.html</span><span class="demo-chip">Demo by Dhanvista</span></div>
     <img src="assets/demo-clinic.jpg" alt="AuraSmile dental clinic sample landing page — Demo by Dhanvista" width="1280" height="720" fetchpriority="high" decoding="async">
    </figure>
    <div class="float-badge fb-1"><span>&#128293; Landing Pages</span><b>From &#8377;3,999</b></div>
    <div class="float-badge fb-2"><span>&#9889; Ready to Convert</span><b>WhatsApp + SEO</b></div>
    <div class="float-badge fb-3"><img src="assets/demo-store.jpg" alt="" width="48" height="27"><div><span>D2C Store Demo</span><b>Live Preview</b></div></div>
   </div>
  </div>
 </div>
</section>

<div class="marquee-wrap" aria-label="Capabilities">
 <div class="marquee-track">
  <span>&#10022; Dedicated Landing Page Maker</span><span>&#10022; Starting from &#8377;3,999</span><span>&#10022; 3D Modern Visual Polish</span><span>&#10022; Instant WhatsApp Lead Capture</span><span>&#10022; Mobile-First Responsive UI</span><span>&#10022; Google SEO &amp; Search Console Ready</span><span>&#10022; {BRAND_MAIN} &middot; {BRAND_SUB}</span>
  <span>&#10022; Dedicated Landing Page Maker</span><span>&#10022; Starting from &#8377;3,999</span><span>&#10022; 3D Modern Visual Polish</span><span>&#10022; Instant WhatsApp Lead Capture</span><span>&#10022; Mobile-First Responsive UI</span><span>&#10022; Google SEO &amp; Search Console Ready</span><span>&#10022; {BRAND_MAIN} &middot; {BRAND_SUB}</span>
 </div>
</div>

<section id="showcase" class="sec-color"><div class="wrap">
 <div class="sec-center reveal">
  <span class="eyebrow pink">Portfolio Concept Screenshots</span>
  <h2>See what your landing page <span class="grad-txt-2">can look like</span></h2>
  <p class="lede mute">Explore 4 colorful, industry-ready demo concepts crafted to show our design quality. Every card opens a zoomed screenshot <b>and</b> a real clickable live demo website.</p>
  <div class="filter-bar" id="shotFilters" role="tablist" aria-label="Filter demo categories">
   <button type="button" class="flt act" data-filter="all">All Demos (4)</button>
   <button type="button" class="flt" data-filter="healthcare">Healthcare</button>
   <button type="button" class="flt" data-filter="ecommerce">Ecommerce</button>
   <button type="button" class="flt" data-filter="food">Food &amp; Caf&eacute;</button>
   <button type="button" class="flt" data-filter="realestate">Real Estate</button>
  </div>
 </div>
 <div class="swipe-hint" aria-hidden="true">Swipe demos &rarr;</div>
 <div class="shot-grid" id="shotGrid">{demo_cards_html()}</div>
 <div class="carousel-dots" id="shotDots" aria-hidden="true"></div>
 <p class="demo-disclaimer">Every sample website above is labeled <b>Demo by Dhanvista</b> &mdash; fictional concepts built to demonstrate our visual and interactive quality.</p>
</div></section>

<section id="live-demo" class="tint"><div class="wrap">
 <div class="sec-center reveal">
  <span class="eyebrow cyan">Interactive 3D Preview</span>
  <h2>Test our websites <span class="grad-txt">live right here</span></h2>
  <p class="lede mute">Switch industries and toggle between <b>Desktop</b> and <b>Mobile 3D Phone</b> views. Click buttons inside the frame &mdash; this is how fast and smooth your customers' experience will feel.</p>
 </div>
 {live_previewer_html()}
</div></section>

<section id="pricing"><div class="wrap">
 <div class="sec-center reveal">
  <span class="eyebrow gold">Transparent Launch Packages</span>
  <h2>Start big without a huge agency bill</h2>
  <p class="lede mute">Landing pages start at a clear <b>&#8377;3,999</b>. Full stores, business software and mobile apps are custom-quoted after reviewing your goals.</p>
 </div>
 <div class="swipe-hint" aria-hidden="true">Swipe packages &rarr;</div>
 <div class="price-grid" id="priceGrid">
  <article class="p-card popular reveal">
   <span class="p-ribbon">&#9733; Most Popular &middot; Grand Launch</span>
   <div class="p-ico c1">{ICO_WEB}</div>
   <h3>Landing Page Starter</h3>
   <div class="p-num"><small>Starting from</small><strong>&#8377;3,999</strong><span>one-time build</span></div>
   <p>A vibrant, high-converting single-page website built to capture leads from ads, Instagram &amp; Google.</p>
   <ul class="ticks">
    <li>Custom colorful design (zero boring templates)</li>
    <li>Interactive 3D-feel hover &amp; motion polish</li>
    <li>Phone, tablet &amp; desktop responsive</li>
    <li>WhatsApp, call &amp; enquiry form integration</li>
    <li>SEO structure + Google Search Console guidance</li>
    <li>Direct revisions with Abhishek before launch</li>
   </ul>
   <a class="btn" style="width:100%;margin-top:auto" href="contact.html?service=website&amp;note=I%20want%20the%20Landing%20Page%20Starter%20(%E2%82%B93%2C999%2B).#brief">Book &#8377;3,999+ Page {ICO_ARROW}</a>
  </article>
  <article class="p-card reveal" style="--d:90ms">
   <div class="p-ico c2">{ICO_SW}</div>
   <h3>Multi-Page Site &amp; Store</h3>
   <div class="p-num"><small>Tailored scope</small><strong>Custom</strong><span>quoted after brief</span></div>
   <p>Complete multi-page company websites, product catalogues, online stores &amp; Razorpay/Stripe checkout.</p>
   <ul class="ticks">
    <li>Multi-page architecture &amp; interactive menus</li>
    <li>Product filters, cart &amp; WhatsApp ordering</li>
    <li>Razorpay / Stripe payment gateway setup</li>
    <li>Admin dashboards &amp; custom automation</li>
    <li>Billing, ERP, CRM &amp; invoice matching</li>
   </ul>
   <a class="btn alt" style="width:100%;margin-top:auto" href="contact.html?service=software&amp;note=I%20need%20a%20multi-page%20website%20or%20custom%20business%20software.#brief">Get Custom Quote</a>
  </article>
  <article class="p-card reveal" style="--d:180ms">
   <div class="p-ico c3">{ICO_APP}</div>
   <h3>Mobile Apps (Android &amp; iOS)</h3>
   <div class="p-num"><small>Tailored scope</small><strong>Custom</strong><span>quoted after brief</span></div>
   <p>One smooth codebase for Android &amp; iOS apps connected with your landing page &amp; admin dashboard.</p>
   <ul class="ticks">
    <li>Flutter / React Native cross-platform builds</li>
    <li>Push notifications, payments, camera &amp; GPS</li>
    <li>Customer login + live admin sync panel</li>
    <li>Play Store &amp; App Store publishing support</li>
    <li>Post-launch updates &amp; technical support</li>
   </ul>
   <a class="btn alt" style="width:100%;margin-top:auto" href="contact.html?service=app&amp;note=I%20want%20an%20Android%20%26%20iOS%20mobile%20app.#brief">Discuss App Idea</a>
  </article>
 </div>
 <div class="carousel-dots" id="priceDots" aria-hidden="true"></div>
 <p class="hint" style="text-align:center;margin-top:18px">Domain, hosting &amp; extra custom pages/integrations are quoted transparently up front before any work begins.</p>
</div></section>

<section class="tint"><div class="wrap split">
 <div class="reveal">
  {frame("sitebanao.info", '<video id="v1" autoplay muted loop playsinline preload="metadata" poster="assets/hero-poster.jpg" aria-label="Overview video"><source src="assets/hero-video.mp4" type="video/mp4"></video><div class="ctrls"><button id="v1mute" type="button">Sound on</button><button id="v1play" type="button">Pause</button></div>')}
 </div>
 <div class="reveal" style="--d:80ms">
  <span class="eyebrow">Direct Studio Advantage</span>
  <h2>One expert from first call to grand launch</h2>
  <p class="lede">No agency layers, no slow ticket queues, no sales middlemen. Under <b>{BRAND_MAIN} &middot; {BRAND_SUB}</b>, the person who understands your business is the exact developer who crafts your design &amp; code.</p>
  <ul class="ticks">
   <li>Fast delivery with clear milestone previews</li>
   <li>Built for Google Ads, Instagram &amp; organic SEO traffic</li>
   <li>Full post-launch help with domain, SSL &amp; business email</li>
  </ul>
  <div class="row-btn"><a class="btn alt" href="about.html">Meet Abhishek {ICO_ARROW}</a><a class="btn" href="work.html">All Live Demos</a></div>
 </div>
</div></section>

<section><div class="wrap">
 <div class="sec-center reveal">
  <span class="eyebrow pink">Simple 4-Step Launch</span>
  <h2>How your website goes live</h2>
 </div>
 <ol class="steps reveal">
  <li><h3>Pick a style or share your idea</h3><p>Tell us your business &amp; goal in plain words (Hindi or Hinglish works great).</p></li>
  <li><h3>Free quick call with Abhishek</h3><p>We align on colors, sections, target audience &amp; exact final scope.</p></li>
  <li><h3>Live preview &amp; revisions</h3><p>You inspect the real interactive preview link and request tweaks directly.</p></li>
  <li><h3>Go live &amp; start converting</h3><p>Launch on your custom domain with HTTPS, WhatsApp leads &amp; Google indexing.</p></li>
 </ol>
</div></section>

<section class="tint" id="quick-order"><div class="wrap split">
 <div class="reveal">
  <span class="eyebrow gold">Fast Booking &middot; Replies in 24h</span>
  <h2>Ready to build your landing page?</h2>
  <p class="lede">Send a quick brief in 30 seconds. Abhishek replies personally on WhatsApp or <b>{EMAIL}</b> with your exact plan and timeline.</p>
  <div class="quick-perks">
   <div><b>&#10003; Free first call</b><span>Zero pressure, clear advice</span></div>
   <div><b>&#10003; From &#8377;3,999</b><span>Landing page starter offer</span></div>
   <div><b>&#10003; Direct WhatsApp</b><span>{PHONE}</span></div>
  </div>
 </div>
 <form class="sheet brief reveal" id="quickBrief" style="--d:90ms">
  <div class="sheet-top"><h3>Start your brief</h3><span class="mini-tag">Free review</span></div>
  <p class="mute">Choose what you need &amp; continue to WhatsApp or Email.</p>
  <div class="chips" role="radiogroup" aria-label="What do you need?">
   <label class="chip"><input type="radio" name="qs" value="website" checked><span>Landing Page (&#8377;3,999+)</span></label>
   <label class="chip"><input type="radio" name="qs" value="software"><span>Business Software</span></label>
   <label class="chip"><input type="radio" name="qs" value="app"><span>Mobile App</span></label>
   <label class="chip"><input type="radio" name="qs" value="unsure"><span>Need Advice</span></label>
  </div>
  <label class="l" for="qnote">Tell us about your business</label>
  <textarea id="qnote" rows="3" placeholder="Example: I run a clinic / shop / coaching center and want a colorful landing page like the AuraSmile demo."></textarea>
  <button class="btn" type="submit" style="width:100%;margin-top:16px">Continue to Order {ICO_ARROW}</button>
 </form>
</div></section>
<section><div class="wrap">
 <div class="sec-center reveal">
  <span class="eyebrow">Industries &amp; Locations Served</span>
  <h2>Best landing page, website, software &amp; app studio in Delhi NCR &amp; India</h2>
  <p class="lede mute">Looking for a reliable <b>landing page maker</b>, <b>website designer</b>, <b>custom software developer</b> or <b>mobile app developer</b> near you? SiteBanao (Dhanvista. Abhishek Kumar) serves <b>clinics &amp; doctors</b>, <b>D2C stores &amp; garment shops</b>, <b>caf&eacute;s &amp; restaurants</b>, <b>real estate &amp; interiors</b>, <b>coaching institutes</b> and <b>startups</b> across <b>New Delhi</b>, <b>South Delhi</b>, <b>Dwarka</b>, <b>Rohini</b>, <b>Gurugram</b>, <b>Noida</b>, <b>Faridabad</b>, <b>Ghaziabad</b> and all of <b>India</b>.</p>
 </div>
 <div class="tools" style="justify-content:center;margin-top:22px">
  <span>Landing Page Maker (&#8377;3,999+)</span><span>Business Website Design</span><span>Online Store &amp; Ecommerce</span><span>Custom ERP / CRM Software</span><span>Android &amp; iOS Apps</span><span>Delhi &middot; Gurugram &middot; Noida</span><span>Pan-India Remote Delivery</span>
 </div>
</div></section>
''' + cta()

ld_site = json.dumps({
    "@context": "https://schema.org",
    "@type": "WebSite",
    "name": f"{BRAND_MAIN} — {BRAND_SUB}",
    "alternateName": ["Dhanvista Software", "Dhanvista", "SiteBanao", BRAND_SUB],
    "url": BASE,
    "inLanguage": "en-IN",
    "potentialAction": {
        "@type": "ContactAction",
        "target": BASE + "contact.html#brief",
        "name": "Book a landing page starting from ₹3,999",
    },
}, ensure_ascii=False)
page(
    "index.html",
    "SiteBanao — Landing Page, Website & App Maker (₹3,999+)",
    "Professional landing page maker, website designer, custom software & app developer in New Delhi & India. Pages from ₹3,999 by SiteBanao (Dhanvista. Abhishek Kumar).",
    home,
    f'<script type="application/ld+json">{ld_home}</script>\n<script type="application/ld+json">{ld_site}</script>\n',
    "SiteBanao, Dhanvista, Dhanvista Software, landing page maker near me, best website designer near me, website developer Delhi NCR, landing page 3999, affordable website maker India, app developer near me, software developer New Delhi, ERP CRM developer India, Flutter app developer, custom website design, WhatsApp landing page, ecommerce store maker",
)

# ---------------- LIVE DEMOS PAGE ----------------
work = f'''<div class="page-head color-head"><div class="wrap">
 <span class="eyebrow pink">Interactive Portfolio Showcase</span>
 <h1>Explore our live demo websites</h1>
 <p class="lede">Click, zoom, filter and test all 4 colorful landing page concepts built by <b>{BRAND_MAIN} &middot; {BRAND_SUB}</b> &mdash; plus watch our app + admin dashboard walkthrough video.</p>
</div></div>
<section><div class="wrap">
 <div class="swipe-hint" aria-hidden="true">Swipe demos &rarr;</div>
 <div class="shot-grid" id="shotGrid">{demo_cards_html()}</div>
 <div class="carousel-dots" id="shotDots" aria-hidden="true"></div>
</div></section>
<section class="tint"><div class="wrap">
 <div class="sec-center reveal"><span class="eyebrow cyan">Desktop &amp; Mobile 3D</span><h2>Try any demo inside the frame</h2></div>
 {live_previewer_html()}
</div></section>
<section><div class="wrap split">
 <div class="reveal">
  {frame("demo.sitebanao.info", '<video id="v2" muted loop playsinline preload="metadata" poster="assets/demo-poster.jpg" aria-label="Software walkthrough video"><source src="assets/demo-video.mp4" type="video/mp4"></video><div class="ctrls"><button id="v2mute" type="button">Sound on</button><button id="v2play" type="button">Play</button></div>')}
 </div>
 <div class="reveal" style="--d:90ms">
  <span class="eyebrow gold">Bonus &middot; Custom Systems</span>
  <h2>App &amp; admin dashboard walkthrough</h2>
  <ul class="ticks">
   <li>Changes appear in the customer app and admin dashboard instantly</li>
   <li>Separate, secure logins for admins and customers</li>
   <li>Full plan reviewed with Abhishek before any code is written</li>
  </ul>
  <div class="row-btn">
   <a class="btn" href="contact.html?service=software&amp;note=I%20watched%20the%20demo%20and%20want%20a%20similar%20system.#brief">Request Similar System {ICO_ARROW}</a>
   <a class="btn alt" href="services.html">See Packages</a>
  </div>
 </div>
</div></section>
''' + cta()

ld_work = json.dumps({
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    "name": f"Live Landing Page Demos | {BRAND_MAIN}",
    "url": BASE + "work.html",
    "mainEntity": {
        "@type": "ItemList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": f"{d['title']} — {d['subtitle']}", "url": BASE + d["live"]}
            for i, d in enumerate(DEMOS)
        ],
    },
}, ensure_ascii=False)
page(
    "work.html",
    f"Live Website Demos & Screenshots | {BRAND_MAIN} — {BRAND_SUB}",
    "Test 4 live colorful landing page demos (Clinic, D2C Store, Café, Real Estate) by SiteBanao & Dhanvista. Abhishek Kumar, plus an app + admin dashboard walkthrough.",
    work,
    f'<script type="application/ld+json">{ld_work}</script>\n' + crumbs("Live Demos", "work.html"),
    "landing page demo, website design samples India, dental clinic website demo, D2C store demo, cafe website sample, real estate landing page demo, SiteBanao demos",
    "assets/demo-store.jpg",
)

# ---------------- SERVICES / PACKAGES ----------------
def svc_block(id_, ico, name, intro, items, tools, use, svc_param, badge=""):
    lis = "".join(f"<li>{i}</li>" for i in items)
    tl = "".join(f"<span>{t}</span>" for t in tools)
    b = f'<span class="eyebrow gold">{badge}</span>' if badge else ""
    return f'''<section id="{id_}"><div class="wrap split">
 <div class="reveal">{b}<div class="svc-ico-lg">{ico}</div><h2>{name}</h2><p class="lede">{intro}</p>
  <div class="row-btn"><a class="btn" href="contact.html?service={svc_param}#brief">Share a {use} requirement {ICO_ARROW}</a></div></div>
 <div class="card card-elev reveal" style="--d:90ms"><h3>What is included</h3><ul class="ticks">{lis}</ul><div class="tools" aria-label="Tools used">{tl}</div></div>
</div></section>
'''

services = f'''<div class="page-head color-head"><div class="wrap"><span class="eyebrow gold">Packages &middot; {BRAND_MAIN}</span><h1>Landing pages from &#8377;3,999, built for growth</h1><p class="lede">Start with a bold landing page or scale into a multi-page website, custom business software, or mobile app with <b>{BRAND_SUB}</b>.</p></div></div>
''' + svc_block(
    "website", ICO_WEB, "Landing Pages &amp; Websites",
    "Professional landing pages starting from ₹3,999, plus full business websites and online stores engineered to load fast, wow visitors and convert leads.",
    ["Landing pages starting from ₹3,999", "Colorful, 3D-feel custom responsive UI", "SEO-ready pages & Search Console setup", "Online stores, carts & catalogues", "Razorpay or Stripe payment gateway", "WhatsApp, call & email lead forms"],
    ["Next.js", "React", "Tailwind", "Node.js"], "landing page", "website", "Starting from ₹3,999"
) + '<div class="tint">' + svc_block(
    "software", ICO_SW, "Business software",
    "Stop repeating manual work. Custom billing, ERP, CRM, dashboards and workflow automation tailored to your operations.",
    ["Billing, ERP and CRM tools", "Admin panels and live dashboards", "Accounting and invoice matching", "Workflow automation", "Secure databases and APIs", "WhatsApp and email alerts"],
    ["Python", "Node.js", "APIs", "Databases"], "software", "software", "Custom quote"
) + '</div>' + svc_block(
    "app", ICO_APP, "Mobile apps",
    "One codebase for Android and iOS &mdash; with payments, push notifications, camera, GPS and full Play Store / App Store launch.",
    ["Android and iOS from one codebase", "Push notifications", "Payments & checkout", "Camera and GPS features", "Play Store and App Store publishing", "Client login and admin dashboard"],
    ["Flutter", "React Native"], "mobile app", "app", "Custom quote"
) + cta("Not sure which package fits?", "Describe your goal. Abhishek will reply with the cleanest option and honest timeline.")

ld_svc = json.dumps({
    "@context": "https://schema.org",
    "@type": "Service",
    "name": "Landing Page, Website, Software & Mobile App Development",
    "provider": {"@id": BASE + "#business"},
    "areaServed": "IN",
    "offers": {"@type": "Offer", "name": "Landing Page Starter", "price": "3999", "priceCurrency": "INR"},
}, ensure_ascii=False)
page(
    "services.html",
    f"Packages: Landing Pages from ₹3,999 | {BRAND_MAIN} — {BRAND_SUB}",
    "Landing pages starting from ₹3,999, multi-page business websites, online stores, custom ERP/CRM software and Android/iOS apps by SiteBanao (Dhanvista. Abhishek Kumar).",
    services,
    f'<script type="application/ld+json">{ld_svc}</script>\n' + crumbs("Packages", "services.html"),
    "landing page packages India, ₹3999 website package, website development Delhi, ERP CRM software developer, Flutter app developer India",
    "assets/demo-realestate.jpg",
)

# ---------------- PROCESS + FAQ ----------------
FAQ = [
    ("How much does a landing page cost?", "Professional, colorful landing pages start from ₹3,999 (one-time build). Domain, hosting, extra pages, ecommerce stores, custom business software and mobile apps are quoted clearly after reviewing your requirement."),
    ("Are the demo websites on this site real?", "Yes! AuraSmile Care, VerveThreads, Masala & Roast, and SkylineNest are interactive fictional demo concepts built by us so you can click, explore and see the exact quality before ordering."),
    ("How long will it take to launch?", "Timeline depends on the scope and revisions. Abhishek shares the exact delivery schedule together with your quote before starting. Mention any target launch date in your brief."),
    ("Do I pay to share my requirement?", "No. Sharing your requirement and the first call to understand your business are completely free."),
    ("Who will I talk to?", f"Directly to Abhishek Kumar under {BRAND_MAIN} · {BRAND_SUB}. There are no sales middlemen."),
    ("Can you build a website and a mobile app together?", "Yes. Choose the complete business package in the requirement form, or describe both in your own words."),
    ("Which technologies do you use?", "HTML/CSS/JS, Next.js, React, Node.js, Python and Tailwind CSS for fast web builds, plus Flutter or React Native for Android and iOS apps."),
    ("Will you help after the project is live?", "Yes. Post-launch support includes bug fixes, updates, domain/DNS setup, HTTPS, business email and Search Console guidance."),
    ("Can you publish my app on the Play Store and App Store?", "Yes. Store publishing is included in the mobile app service."),
    ("Where are you based?", "New Delhi. We serve Delhi, Gurugram, Noida and clients across India."),
]
faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
ld_faq = json.dumps({
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ],
}, ensure_ascii=False)

process = f'''<div class="page-head color-head"><div class="wrap"><span class="eyebrow cyan">Transparent Workflow</span><h1>From first message to grand launch</h1><p class="lede">Landing pages start from <b>&#8377;3,999</b>. Every project follows a clear 5-step process with zero surprises.</p></div></div>
<section><div class="wrap">
 <ol class="steps tall reveal">
  <li><h3>You share your requirement</h3><p>Pick a demo vibe or describe your goal in the short form. Send it on WhatsApp or email ({EMAIL}) directly to Abhishek.</p></li>
  <li><h3>Abhishek reviews it and calls you</h3><p>A free call to understand your customers, offers and target launch date.</p></li>
  <li><h3>You receive the written plan</h3><p>Exact scope, timeline and cost shared before any code is written. Decide only when you feel confident.</p></li>
  <li><h3>Design, build, preview &amp; launch</h3><p>You review the real live preview link, request revisions, and launch cleanly on your domain with HTTPS.</p></li>
  <li><h3>Support after launch</h3><p>Updates, bug fixes, SEO guidance, domain setup and email configuration help.</p></li>
 </ol>
 <div class="row-btn"><a class="btn" href="contact.html#brief">Start Your Project {ICO_ARROW}</a><a class="btn alt" href="work.html">Explore Live Demos</a></div>
</div></section>
<section class="tint"><div class="wrap" style="max-width:860px">
 <span class="eyebrow pink">FAQ</span>
 <h2>Questions people ask</h2>
 <div class="faq-box reveal" style="margin-top:22px">{faq_html}</div>
 <p class="mute" style="margin-top:26px">Still have a question? Tap <b>Ask a question</b> at the bottom right, email <a href="{MAIL_HI}" style="color:var(--indigo);font-weight:700">{EMAIL}</a>, or message Abhishek on <a href="{WA_HI}" target="_blank" rel="noopener" style="color:var(--indigo);font-weight:700">WhatsApp</a>.</p>
</div></section>
'''

ld_howto = json.dumps({
    "@context": "https://schema.org",
    "@type": "HowTo",
    "name": "How to launch a landing page with SiteBanao (Dhanvista. Abhishek Kumar)",
    "step": [
        {"@type": "HowToStep", "position": 1, "name": "Share your requirement", "text": f"Pick a demo style or send your brief via WhatsApp or {EMAIL}."},
        {"@type": "HowToStep", "position": 2, "name": "Free call with Abhishek", "text": "Align on goals, target audience and launch date."},
        {"@type": "HowToStep", "position": 3, "name": "Receive written plan", "text": "Exact scope, timeline and cost shared before any coding."},
        {"@type": "HowToStep", "position": 4, "name": "Design, preview and launch", "text": "Review the live link, request tweaks and go live with HTTPS."},
        {"@type": "HowToStep", "position": 5, "name": "Post-launch support", "text": "Bug fixes, SEO guidance, domain and email help."},
    ],
}, ensure_ascii=False)
page(
    "process.html",
    f"How It Works & FAQ | {BRAND_MAIN} — {BRAND_SUB}",
    "See how SiteBanao launches your ₹3,999+ landing page in 5 clear steps, with answers to common pricing, timeline, domain and SEO questions.",
    process,
    f'<script type="application/ld+json">{ld_faq}</script>\n<script type="application/ld+json">{ld_howto}</script>\n' + crumbs("How it works", "process.html"),
    "website design process, landing page FAQ, SiteBanao process, Dhanvista developer FAQ",
)

# ---------------- ABOUT ----------------
about = f'''<div class="page-head color-head"><div class="wrap"><span class="eyebrow pink">About the Studio</span><h1><span class="grad-txt">{BRAND_MAIN}</span> &middot; {BRAND_SUB}</h1><p class="lede">You talk directly to the designer and developer who builds your website, software or app &mdash; no sales middlemen, no rigid templates.</p></div></div>
<section><div class="wrap split">
 <div class="card card-elev reveal">
  <div class="id-top"><img src="assets/logo-large.png" alt="Logo" width="76" height="76" loading="lazy"><div><h3 style="margin:0"><span style="color:var(--indigo);font-size:1.35em">{BRAND_MAIN}</span> &middot; {BRAND_SUB}</h3><span class="mute">Landing Page Maker &amp; Full-Stack Developer</span></div></div>
  <div class="rows">
   <div class="r"><span>Phone</span><b><a href="tel:+919555613854">{PHONE}</a></b></div>
   <div class="r"><span>Email</span><b><a href="{MAIL_HI}">{EMAIL}</a></b></div>
   <div class="r"><span>WhatsApp</span><b><a href="{WA_HI}" target="_blank" rel="noopener">Message anytime</a></b></div>
   <div class="r"><span>Website</span><b><a href="{BASE}">sitebanao.info</a></b></div>
   <div class="r"><span>Starting offer</span><b>Landing pages from &#8377;3,999</b></div>
   <div class="r"><span>Location</span><b>New Delhi, serving all India</b></div>
  </div>
 </div>
 <div class="reveal" style="--d:90ms">
  <span class="eyebrow cyan">Design + Engineering</span>
  <h2>Built to look unforgettable &amp; load blazing fast</h2>
  <p>Under <b>{BRAND_MAIN} &middot; {BRAND_SUB}</b>, every landing page is handcrafted to win attention immediately with bold typography, colorful palettes, subtle 3D depth, mobile-first layouts and clear calls to action.</p>
  <h3 style="margin-top:28px">Tools I work with</h3>
  <div class="tools"><span>Next.js</span><span>React</span><span>Node.js</span><span>Python</span><span>Tailwind CSS</span><span>Flutter</span><span>React Native</span><span>PostgreSQL</span></div>
  <h3 style="margin-top:28px">After launch</h3>
  <p>Bug fixes, domain setup, HTTPS, business email, Search Console indexing and updates so your business keeps growing online.</p>
  <div class="row-btn"><a class="btn" href="contact.html#brief">Order from &#8377;3,999 {ICO_ARROW}</a><a class="btn alt" href="work.html">View Live Demos</a></div>
 </div>
</div></section>
''' + cta()

ld_about = json.dumps({
    "@context": "https://schema.org",
    "@type": "AboutPage",
    "name": f"About {BRAND_MAIN} — {BRAND_SUB}",
    "url": BASE + "about.html",
    "mainEntity": {
        "@type": "Person",
        "name": "Abhishek Kumar",
        "jobTitle": "Lead Developer & Web Designer",
        "worksFor": {"@type": "Organization", "name": f"{BRAND_MAIN} — {BRAND_SUB}", "url": BASE},
        "telephone": "+919555613854",
        "email": EMAIL,
        "address": {"@type": "PostalAddress", "addressLocality": "New Delhi", "addressCountry": "IN"},
    },
}, ensure_ascii=False)
page(
    "about.html",
    f"About {BRAND_SUB} | {BRAND_MAIN} New Delhi",
    f"Meet Abhishek Kumar behind {BRAND_MAIN} & Dhanvista (sitebanao.info): colorful landing page maker, web, software & mobile app studio in New Delhi.",
    about,
    f'<script type="application/ld+json">{ld_about}</script>\n' + crumbs("About", "about.html"),
    "Abhishek Kumar developer Delhi, Dhanvista New Delhi, SiteBanao founder, freelance web designer Delhi NCR",
)

# ---------------- CONTACT / ORDER ----------------
feats = [
    "3D colorful hero design", "WhatsApp lead button", "Online payments",
    "Customer login", "Admin dashboard", "Online store / catalogue",
    "SEO & Search Console", "Not sure yet",
]
feat_html = "".join(f'<label class="chip"><input type="checkbox" name="ft" value="{x}"><span>{x}</span></label>' for x in feats)
contact = f'''<div class="page-head color-head" id="brief"><div class="wrap"><span class="eyebrow gold">Launch Offer &middot; From &#8377;3,999</span><h1>Order your landing page or share an idea</h1><p class="lede">Send your details in 30 seconds. Abhishek reads every brief personally and replies with the plan, timeline and final quote.</p></div></div>
<section><div class="wrap contact-grid">
 <div>
  <form class="card card-elev" id="reqForm" novalidate>
   <div id="status" role="alert"></div>
   <div class="two-col">
    <div class="field"><label class="l" for="rn">Your name</label><input type="text" id="rn" autocomplete="name" placeholder="Aman Sharma" required></div>
    <div class="field"><label class="l" for="rp">Phone or WhatsApp</label><input type="tel" id="rp" autocomplete="tel" inputmode="tel" placeholder="9876543210" required></div>
   </div>
   <div class="two-col">
    <div class="field"><label class="l" for="re">Email <small>(optional)</small></label><input type="email" id="re" autocomplete="email" placeholder="you@example.com"></div>
    <div class="field"><label class="l" for="rb">Business name <small>(optional)</small></label><input type="text" id="rb" autocomplete="organization" placeholder="Sharma Dental Clinic"></div>
   </div>
   <div class="field"><label class="l" for="rs">What do you need?</label>
    <select id="rs"><option>Landing Page Starter (from ₹3,999)</option><option>Website development / Online store</option><option>Business software and automation</option><option>Mobile app (Android / iOS)</option><option>Complete business package</option><option>Not sure yet, I need advice</option></select></div>
   <div class="field"><span class="l" style="display:block;font-weight:600;font-size:.92rem;color:var(--ink);margin-bottom:8px">Features you may need <small style="font-weight:400;color:var(--mute)">(pick any)</small></span><div class="chips" style="margin:0">{feat_html}</div></div>
   <div class="field"><label class="l" for="rd">Describe what you want</label><textarea id="rd" rows="5" placeholder="Which demo style did you like? What is your business and goal?" required></textarea>
    <p class="hint">Plain words are fine. Hindi or Hinglish works too.</p></div>
   <div class="field"><label class="l" for="rr">A website or demo link you like <small>(optional)</small></label><input type="url" id="rr" placeholder="https://"></div>
   <div class="submit-row">
    <button class="btn" type="submit">{ICO_WA}<span>Send on WhatsApp</span></button>
    <button class="btn alt" type="button" id="sendEmail">{ICO_MAIL}<span>Send via Email</span></button>
   </div>
   <p class="hint">WhatsApp opens with your brief ready for Abhishek. Email opens addressed to <b>{EMAIL}</b>.</p>
  </form>
  <div class="card card-elev" id="done" hidden>
   <span class="tag">Almost done</span>
   <h2 id="doneTitle">Press Send in WhatsApp</h2>
   <p id="doneBody">WhatsApp should have opened with your requirement filled in. Press <b>Send</b> there to deliver it.</p>
   <div class="row-btn">
    <a class="btn" id="again" href="#" target="_blank" rel="noopener">{ICO_WA}<span>Open WhatsApp again</span></a>
    <a class="btn alt" id="againMail" href="{MAIL_HI}">{ICO_MAIL}<span>Send by Email</span></a>
    <a class="btn alt" href="index.html">Back to home</a>
   </div>
  </div>
 </div>
 <aside class="aside card card-elev">
  <h3>{BRAND_MAIN} &middot; {BRAND_SUB}</h3>
  <ol class="steps tall" style="margin-top:18px">
   <li style="padding-bottom:20px"><h3 style="font-size:1.02rem">Abhishek reads it</h3><p style="font-size:.93rem">Usually replies within 24 hours on WhatsApp or email.</p></li>
   <li style="padding-bottom:20px"><h3 style="font-size:1.02rem">You get the plan</h3><p style="font-size:.93rem">Landing pages from &#8377;3,999; full scope shared upfront.</p></li>
   <li style="padding-bottom:0"><h3 style="font-size:1.02rem">Preview &amp; launch</h3><p style="font-size:.93rem">Approve the live preview, then go live on your domain.</p></li>
  </ol>
  <div class="rows" style="margin-top:20px">
   <div class="r"><span>Phone</span><b><a href="tel:+919555613854">{PHONE}</a></b></div>
   <div class="r"><span>Email</span><b><a href="{MAIL_HI}">{EMAIL}</a></b></div>
  </div>
  <button class="btn alt sm copy-btn" type="button" data-copy="{EMAIL}" style="width:100%;margin-top:14px">Copy email address</button>
 </aside>
</div></section>
'''

ld_contact = json.dumps({
    "@context": "https://schema.org",
    "@type": "ContactPage",
    "name": f"Order Your Landing Page | {BRAND_MAIN}",
    "url": BASE + "contact.html",
    "mainEntity": {"@id": BASE + "#business"},
}, ensure_ascii=False)
page(
    "contact.html",
    f"Order Landing Page from ₹3,999 | {BRAND_MAIN} — {BRAND_SUB}",
    f"Order a colorful professional landing page starting from ₹3,999 on WhatsApp (+91 9555613854) or email {EMAIL}. Fast reply within 24 hours.",
    contact,
    f'<script type="application/ld+json">{ld_contact}</script>\n' + crumbs("Order Now", "contact.html"),
    "hire landing page designer India, order website Delhi, SiteBanao contact, Dhanvista WhatsApp",
)

# ---------------- sitemap (with Google Image Sitemap entries) ----------------
img_map = {
    "index.html": DEMOS,
    "work.html": DEMOS,
}
def img_xml(file):
    entries = img_map.get(file, [])
    return "".join(
        f"    <image:image><image:loc>{html.escape(BASE + d['img'])}</image:loc><image:title>{html.escape(d['title'] + ' — ' + d['subtitle'] + ' by ' + BRAND_MAIN)}</image:title></image:image>\n"
        for d in entries
    )

all_urls = [(h, "1.0" if h == "index.html" else "0.85") for h, _ in NAV] + [(d["live"], "0.75") for d in DEMOS]
urls = ""
for h, p in all_urls:
    ix = img_xml(h)
    loc = f"{BASE}{'' if h=='index.html' else h}"
    if ix:
        urls += f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>2026-12-24</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>{p}</priority>\n{ix}  </url>\n"
    else:
        urls += f"  <url><loc>{loc}</loc><lastmod>2026-12-24</lastmod><changefreq>weekly</changefreq><priority>{p}</priority></url>\n"
open("sitemap.xml", "w", encoding="utf-8").write(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n{urls}</urlset>\n'
)
print("built", [h for h, _ in NAV], "+ demos:", [d["live"] for d in DEMOS])
