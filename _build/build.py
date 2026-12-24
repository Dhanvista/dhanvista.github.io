#!/usr/bin/env python3
"""Regenerates every page from one template. Run from the repo root:  python3 _build/build.py"""
import json, os

BASE = "https://sitebanao.info/"
WA = "919555613854"
PHONE = "+91 9555613854"
EMAIL = "contact@sitebanao.info"
WA_HI = "https://wa.me/%s?text=Hi%%20Abhishek%%2C%%20I%%20want%%20to%%20discuss%%20a%%20project%%20(via%%20SiteBanao)." % WA
MAIL_HI = "mailto:%s?subject=Project%%20requirement%%20for%%20Dhanvista" % EMAIL

NAV = [
    ("index.html", "Home"),
    ("services.html", "Services"),
    ("work.html", "Demo"),
    ("process.html", "How it works"),
    ("about.html", "About"),
    ("contact.html", "Share requirement"),
]

# Crisp inline SVG icons (zero external dependencies)
ICO_WA = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.4-.7-1.6-.8s-.4-.1-.5.1-.6.8-.8.9-.3.2-.5.1a6.6 6.6 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.7-1.7c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 2.9 2.9 0 0 0-.9 2.2 5 5 0 0 0 1.1 2.7 11.4 11.4 0 0 0 4.4 3.9 5 5 0 0 0 3 .9 2.6 2.6 0 0 0 1.7-1.2 2.1 2.1 0 0 0 .2-1.2c-.1-.2-.2-.3-.4-.4Z"/></svg>'
ICO_MAIL = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
ICO_WEB = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>'
ICO_SW = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="8" height="8" rx="2"/><rect x="13" y="3" width="8" height="8" rx="2"/><rect x="3" y="13" width="8" height="8" rx="2"/><path d="M13 17h8M17 13v8"/></svg>'
ICO_APP = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/></svg>'
ICO_USER = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 20a8 8 0 0 1 16 0"/></svg>'
ICO_CODE = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m8 6-6 6 6 6M16 6l6 6-6 6M14 4l-4 16"/></svg>'
ICO_PIN = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s7-6 7-12a7 7 0 0 0-14 0c0 6 7 12 7 12Z"/><circle cx="12" cy="10" r="2.5"/></svg>'
ICO_ARROW = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>'
ICO_SPARK = '<svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true"><path d="m12 2 2.2 6.8L21 11l-6.8 2.2L12 20l-2.2-6.8L3 11l6.8-2.2L12 2Z"/></svg>'

def head(file, title, desc, extra=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="Abhishek Kumar, Dhanvista">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{BASE}{'' if file=='index.html' else file}">
<meta property="og:url" content="{BASE}{'' if file=='index.html' else file}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Dhanvista · SiteBanao">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}assets/hero-poster.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}assets/hero-poster.jpg">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

def header(file):
    links = "".join(
        f'<a href="{h}"' + (' aria-current="page"' if h == file else "") + f">{t}</a>"
        for h, t in NAV
    )
    return f'''<header class="top" id="topHdr">
 <div class="wrap"><div class="bar">
  <a class="brand" href="index.html">
   <img src="assets/logo.png" alt="Dhanvista logo" width="40" height="40">
   <span>Dhanvista<small>by Abhishek Kumar &middot; <em>SiteBanao</em></small></span>
  </a>
  <nav class="main" aria-label="Main">{links}</nav>
  <a class="btn sm hdr-cta" href="{WA_HI}" target="_blank" rel="noopener">{ICO_WA}<span>WhatsApp</span></a>
  <button class="menu" id="menuBtn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="drawer">&#9776;</button>
 </div></div>
 <div id="drawer">{links}<a class="drawer-mail" href="{MAIL_HI}">{ICO_MAIL} {EMAIL}</a></div>
</header>
<main id="main">
'''

def footer():
    return f'''</main>
<div class="dock"><a class="btn alt sm" href="tel:+919555613854">Call now</a><a class="btn sm" href="{WA_HI}" target="_blank" rel="noopener">{ICO_WA}<span>WhatsApp</span></a></div>
<footer>
 <div class="wrap">
  <div class="cols">
   <div>
    <a class="brand foot-brand" href="index.html"><img src="assets/logo.png" alt="" width="36" height="36"><span>Dhanvista<small>by Abhishek Kumar</small></span></a>
    <p class="mute" style="font-size:.95rem;max-width:36ch;margin-top:12px">Websites, business software and mobile apps crafted in New Delhi for businesses in Delhi NCR and across India.</p>
    <div class="mkt-pill">{ICO_SPARK}<span>Marketed by <b>SiteBanao</b> &middot; sitebanao.info</span></div>
   </div>
   <div><h4>Pages</h4>{"".join(f'<a href="{h}">{t}</a>' for h,t in NAV)}</div>
   <div><h4>Services</h4><a href="services.html#website">Websites &amp; Stores</a><a href="services.html#software">Business Software</a><a href="services.html#app">Mobile Apps</a><a href="work.html">Watch Demo</a></div>
   <div>
    <h4>Talk to Abhishek</h4>
    <a href="tel:+919555613854">{PHONE}</a>
    <a href="{MAIL_HI}">{EMAIL}</a>
    <a href="{WA_HI}" target="_blank" rel="noopener">WhatsApp chat</a>
    <span class="mute" style="display:block;font-size:.94rem;padding:4px 0">New Delhi, India</span>
   </div>
  </div>
  <div class="fine">
   <span>&copy; <span id="yr">2026</span> Dhanvista &middot; Marketed by SiteBanao (sitebanao.info). All rights reserved.</span>
   <span>Landing pages start from &#8377;3,999. Custom projects are quoted after reviewing your requirement.</span>
  </div>
 </div>
</footer>
<script src="assets/js/site.js" defer></script>
</body>
</html>
'''

def cta(h="Have something in mind? Let's plan it properly.", p="Share your requirement first. Abhishek reviews it personally and shares the timeline and cost in writing."):
    return f'''<section class="cta"><div class="wrap">
 <div><span class="cta-eyebrow">{ICO_SPARK} Dhanvista &middot; SiteBanao</span><h2>{h}</h2><p>{p}</p></div>
 <div class="cta-actions">
  <a class="btn gold" href="contact.html#brief">Share your requirement {ICO_ARROW}</a>
  <a class="btn ghost" href="{WA_HI}" target="_blank" rel="noopener">{ICO_WA}<span>WhatsApp</span></a>
 </div>
</div></section>
'''

def frame(url_label, inner):
    return f'''<div class="screen">
 <div class="chrome" aria-hidden="true"><span class="dots"><i></i><i></i><i></i></span><span class="addr">{url_label}</span></div>
 <div class="media">{inner}</div>
</div>'''

def page(file, title, desc, body, extra=""):
    open(file, "w", encoding="utf-8").write(head(file, title, desc, extra) + header(file) + body + footer())

# ---------------- HOME ----------------
ld_home = json.dumps({
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "name": "Dhanvista",
    "alternateName": ["Dhanvista by Abhishek Kumar", "SiteBanao", "Dhanvista x SiteBanao"],
    "url": BASE,
    "description": "Dhanvista builds websites, custom business software and mobile apps in New Delhi, India. Marketed by SiteBanao (sitebanao.info).",
    "image": BASE + "assets/hero-poster.jpg",
    "logo": BASE + "assets/logo-large.png",
    "telephone": "+919555613854",
    "email": EMAIL,
    "priceRange": "Landing pages starting from ₹3,999",
    "founder": {"@type": "Person", "name": "Abhishek Kumar"},
    "brand": {"@type": "Brand", "name": "Dhanvista"},
    "address": {"@type": "PostalAddress", "addressLocality": "New Delhi", "addressCountry": "IN"},
    "areaServed": ["Delhi", "Gurugram", "Noida", "India"],
    "hasOfferCatalog": {
        "@type": "OfferCatalog",
        "name": "Dhanvista Services",
        "itemListElement": [
            {
                "@type": "Offer",
                "name": "Professional Landing Page",
                "price": "3999",
                "priceCurrency": "INR",
                "description": "Custom responsive landing page starting from ₹3,999, built by Dhanvista and marketed via SiteBanao.",
                "priceSpecification": {
                    "@type": "PriceSpecification",
                    "minPrice": 3999,
                    "priceCurrency": "INR",
                },
            }
        ],
    },
    "knowsAbout": [
        "Website development",
        "Custom software development",
        "Android app development",
        "iOS app development",
        "Business automation",
    ],
}, ensure_ascii=False)

home = f'''<section class="hero"><div class="wrap grid">
 <div class="hero-copy">
  <div class="status-pill"><span class="pulse" aria-hidden="true"></span><span><b>Dhanvista</b> &middot; Marketed by <b>SiteBanao</b></span></div>
  <h1>Tell me what you need built. <span class="hl">I'll come back with the time and the cost.</span></h1>
  <p class="lede">Dhanvista is Abhishek Kumar, a developer in New Delhi who builds fast websites, custom business software and mobile apps. Marketed online through SiteBanao &mdash; you share the requirement first, and get a clear plan before any code is written.</p>
  <div class="hero-actions">
   <a class="btn" href="contact.html?service=website&amp;note=I%20want%20a%20professional%20landing%20page%20(starting%20from%20%E2%82%B93%2C999).#brief">Start from &#8377;3,999 {ICO_ARROW}</a>
   <a class="btn alt" href="work.html">Watch demo</a>
  </div>
  <div class="hero-note">Professional landing pages <b>starting from &#8377;3,999</b> &middot; Custom software &amp; apps quoted after review</div>
  <div class="facts">
   <div class="fact"><span class="fi">{ICO_USER}</span><div><b>Direct</b>Talk to Abhishek</div></div>
   <div class="fact"><span class="fi">{ICO_CODE}</span><div><b>Custom</b>Built for your goal</div></div>
   <div class="fact"><span class="fi">{ICO_PIN}</span><div><b>New Delhi</b>Serving all India</div></div>
  </div>
 </div>
 <form class="sheet brief" id="quickBrief">
  <div class="sheet-top">
   <h2>Start your requirement</h2>
   <span class="mini-tag">Free call</span>
  </div>
  <p class="mute">Takes under a minute. Add full details on the next step.</p>
  <div class="chips" role="radiogroup" aria-label="What do you need?">
   <label class="chip"><input type="radio" name="qs" value="website" checked><span>Website</span></label>
   <label class="chip"><input type="radio" name="qs" value="software"><span>Business software</span></label>
   <label class="chip"><input type="radio" name="qs" value="app"><span>Mobile app</span></label>
   <label class="chip"><input type="radio" name="qs" value="unsure"><span>Not sure yet</span></label>
  </div>
  <label class="l" for="qnote">What should it do?</label>
  <textarea id="qnote" rows="4" placeholder="Example: I run a garment shop in Lajpat Nagar. I want customers to browse my catalogue and order on WhatsApp."></textarea>
  <button class="btn" type="submit" style="width:100%;margin-top:16px">Continue with this brief {ICO_ARROW}</button>
  <p class="hint">Landing pages start from <b>&#8377;3,999</b>. Final cost and timeline depend on your scope &mdash; Abhishek confirms everything after reading your brief.</p>
 </form>
</div></section>

<div class="ribbon" aria-label="Highlights">
 <div class="wrap ribbon-row">
  <span><b>Brand:</b> Dhanvista</span>
  <span class="sep" aria-hidden="true"></span>
  <span><b>Marketing:</b> SiteBanao (sitebanao.info)</span>
  <span class="sep" aria-hidden="true"></span>
  <span><b>Landing pages:</b> From &#8377;3,999</span>
  <span class="sep" aria-hidden="true"></span>
  <span>Mobile-first &amp; SEO ready</span>
  <span class="sep" aria-hidden="true"></span>
  <span>Written scope before build</span>
 </div>
</div>

<section class="tint"><div class="wrap split">
 <div class="reveal">
  {frame("sitebanao.info", '<video id="v1" autoplay muted loop playsinline preload="metadata" poster="assets/hero-poster.jpg" aria-label="Dhanvista overview video"><source src="assets/hero-video.mp4" type="video/mp4"></video><div class="ctrls"><button id="v1mute" type="button">Sound on</button><button id="v1play" type="button">Pause</button></div>')}
 </div>
 <div class="reveal" style="--d:80ms">
  <span class="eyebrow">Direct developer workflow</span>
  <h2>One person from first call to launch</h2>
  <p class="lede">No agency layers and no sales middlemen. The person who listens to your requirement is the person who writes the code, so nothing gets lost on the way.</p>
  <ul class="ticks">
   <li>Fast sites that work cleanly on phone and PC</li>
   <li>Custom software that replaces manual, repeated work</li>
   <li>Android and iOS apps shipped from one codebase</li>
  </ul>
  <div class="row-btn"><a class="btn alt" href="about.html">About Abhishek {ICO_ARROW}</a></div>
 </div>
</div></section>

<section><div class="wrap">
 <div class="spotlight reveal">
  <div class="spot-copy">
   <span class="eyebrow">Featured offer &middot; Landing Pages</span>
   <h2>Launch a high-converting landing page starting from <span class="price-inline">&#8377;3,999</span></h2>
   <p class="lede">Designed to turn visitors into real WhatsApp, call and email enquiries &mdash; engineered cleanly by Abhishek Kumar under <b>Dhanvista</b> and marketed through <b>SiteBanao</b>.</p>
   <div class="spot-price-row">
    <div class="spot-price"><small>Starting from</small><strong>&#8377;3,999</strong><span>one-time build</span></div>
    <div class="spot-meta"><b>No bloated templates</b><span>Exact scope, pages &amp; timeline confirmed before coding starts.</span></div>
   </div>
   <div class="row-btn">
    <a class="btn" href="contact.html?service=website&amp;note=I%20want%20a%20professional%20landing%20page%20(starting%20from%20%E2%82%B93%2C999).#brief">Book landing page {ICO_ARROW}</a>
    <a class="btn alt" href="{WA_HI}" target="_blank" rel="noopener">{ICO_WA}<span>Ask on WhatsApp</span></a>
   </div>
  </div>
  <div class="spot-card">
   <div class="spot-card-head"><h3>What's included</h3><span class="badge-ok">Ready to convert</span></div>
   <ul class="ticks">
    <li>Custom, brand-matched responsive layout (phone, tablet &amp; PC)</li>
    <li>Clear headline, service sections &amp; strong call-to-action flow</li>
    <li>Direct WhatsApp, call &amp; enquiry form integration</li>
    <li>Fast performance, clean code &amp; on-page SEO fundamentals</li>
    <li>Google Search Console &amp; custom domain connection support</li>
    <li>Direct revisions with Abhishek before going live</li>
   </ul>
   <p class="hint" style="margin-top:16px">Domain, hosting &amp; extra pages/integrations (payments, multi-page sites, stores) are quoted clearly up front if needed.</p>
  </div>
 </div>
</div></section>

<section class="tint"><div class="wrap">
 <div class="sec-head reveal">
  <div>
   <span class="eyebrow">Services</span>
   <h2>What Dhanvista builds</h2>
   <p class="lede mute">Pick one or combine them into a complete package. Every project starts with a free requirement call.</p>
  </div>
  <a class="btn alt sm" href="services.html">Compare all services {ICO_ARROW}</a>
 </div>
 <div class="svc-grid">
  <article class="svc-card featured reveal">
   <span class="pop-badge">From &#8377;3,999</span>
   <div class="ico">{ICO_WEB}</div>
   <h3>Websites &amp; Landing Pages</h3>
   <div class="svc-price"><strong>&#8377;3,999</strong><span>starting for landing pages</span></div>
   <p>High-converting landing pages, business websites and online stores built to load fast and rank cleanly on Google.</p>
   <ul class="ticks sm"><li>Phone &amp; PC responsive</li><li>SEO-ready structure &amp; forms</li><li>Payment gateway ready</li></ul>
   <div class="mini-tools"><span>Next.js</span><span>React</span><span>Tailwind</span></div>
   <a class="card-link" href="services.html#website">Website details {ICO_ARROW}</a>
  </article>
  <article class="svc-card reveal" style="--d:90ms">
   <span class="pop-badge neutral">Custom quote</span>
   <div class="ico">{ICO_SW}</div>
   <h3>Business software</h3>
   <div class="svc-price"><strong>Custom</strong><span>quoted after brief</span></div>
   <p>Replace spreadsheets and manual entry with custom billing tools, ERP, CRM, dashboards and workflow automation.</p>
   <ul class="ticks sm"><li>Billing &amp; invoice matching</li><li>Role-based admin panels</li><li>WhatsApp &amp; email alerts</li></ul>
   <div class="mini-tools"><span>Python</span><span>Node.js</span><span>APIs</span></div>
   <a class="card-link" href="services.html#software">Software details {ICO_ARROW}</a>
  </article>
  <article class="svc-card reveal" style="--d:180ms">
   <span class="pop-badge neutral">Custom quote</span>
   <div class="ico">{ICO_APP}</div>
   <h3>Mobile apps</h3>
   <div class="svc-price"><strong>Custom</strong><span>quoted after brief</span></div>
   <p>One codebase for both Android and iOS &mdash; with payments, notifications, camera, GPS and store publishing.</p>
   <ul class="ticks sm"><li>Android &amp; iOS together</li><li>Push notifications &amp; login</li><li>Play Store &amp; App Store launch</li></ul>
   <div class="mini-tools"><span>Flutter</span><span>React Native</span></div>
   <a class="card-link" href="services.html#app">App details {ICO_ARROW}</a>
  </article>
 </div>
</div></section>

<section><div class="wrap">
 <div class="reveal">
  <span class="eyebrow">Why choose Dhanvista</span>
  <h2>Built like a partner, not a ticket queue</h2>
 </div>
 <div class="compare-grid">
  <div class="cmp good reveal">
   <div class="cmp-head"><h3>With Dhanvista</h3><span class="badge-ok">Direct model</span></div>
   <ul class="ticks">
    <li>Speak directly with Abhishek, the developer writing the code</li>
    <li>Clear written scope, timeline and cost before starting</li>
    <li>Built around your exact workflow &mdash; no bloated templates</li>
    <li>Direct post-launch fixes, domain setup and hosting help</li>
   </ul>
  </div>
  <div class="cmp muted reveal" style="--d:100ms">
   <div class="cmp-head"><h3>Typical agency</h3><span class="badge-soft">Multi-layer</span></div>
   <ul class="cross">
    <li>Sales team promises one thing, junior devs build another</li>
    <li>Fixed packages packed with features you do not need</li>
    <li>Slow feedback loops across managers and tickets</li>
    <li>Extra surprise fees after the project goes live</li>
   </ul>
  </div>
 </div>
 <div class="stack-bar reveal">
  <span class="stack-lbl">Modern stack</span>
  <div class="tools">
   <span>Next.js</span><span>React</span><span>Node.js</span><span>Python</span><span>Tailwind CSS</span><span>Flutter</span><span>React Native</span><span>PostgreSQL</span><span>Razorpay</span><span>Custom Domains</span>
  </div>
 </div>
</div></section>

<section class="tint"><div class="wrap">
 <div class="reveal">
  <span class="eyebrow">Simple 4-step process</span>
  <h2>How a project starts</h2>
  <p class="lede mute">Landing pages start from &#8377;3,999. You never pay to share a requirement, and you never see a surprise price.</p>
 </div>
 <ol class="steps reveal">
  <li><h3>You share the requirement</h3><p>Tell us what you need in plain words. Hindi or Hinglish is completely fine.</p></li>
  <li><h3>Abhishek calls you</h3><p>A free call to understand your goal and ask the right practical questions.</p></li>
  <li><h3>You get the plan</h3><p>Clear scope, timeline and cost in writing before any code is written.</p></li>
  <li><h3>Build and launch</h3><p>Development with progress reviews, launch on your domain, and ongoing support.</p></li>
 </ol>
 <div class="row-btn reveal"><a class="btn" href="contact.html#brief">Share your requirement {ICO_ARROW}</a><a class="btn alt" href="process.html">Read the full process</a></div>
</div></section>
''' + cta()

ld_site = json.dumps({
    "@context": "https://schema.org",
    "@type": "WebSite",
    "name": "Dhanvista",
    "alternateName": ["Dhanvista by Abhishek Kumar", "SiteBanao"],
    "url": BASE,
}, ensure_ascii=False)
page(
    "index.html",
    "Dhanvista | Professional Landing Pages from ₹3,999, Software & Apps (SiteBanao)",
    "Professional landing pages starting from ₹3,999, custom business software and Android/iOS apps by Dhanvista in New Delhi. Marketed by SiteBanao (sitebanao.info).",
    home,
    f'<script type="application/ld+json">{ld_home}</script>\n<script type="application/ld+json">{ld_site}</script>\n',
)

# ---------------- SERVICES ----------------
def svc_block(id_, ico, name, intro, items, tools, use, svc_param, badge=""):
    lis = "".join(f"<li>{i}</li>" for i in items)
    tl = "".join(f"<span>{t}</span>" for t in tools)
    b = f'<span class="tag">{badge}</span>' if badge else ""
    return f'''<section id="{id_}"><div class="wrap split">
 <div class="reveal">{b}<div class="svc-ico-lg">{ico}</div><h2>{name}</h2><p class="lede">{intro}</p>
  <div class="row-btn"><a class="btn" href="contact.html?service={svc_param}#brief">Share a {use} requirement {ICO_ARROW}</a></div></div>
 <div class="card card-elev reveal" style="--d:90ms"><h3>What is included</h3><ul class="ticks">{lis}</ul><div class="tools" aria-label="Tools used">{tl}</div></div>
</div></section>
'''

services = f'''<div class="page-head"><div class="wrap"><span class="eyebrow">Services &middot; Dhanvista</span><h1>Three things Dhanvista builds</h1><p class="lede">Each project starts the same way: you describe what you need, and Abhishek comes back with a plan, a timeline and a cost. Marketed via SiteBanao.</p></div></div>
''' + svc_block(
    "website", ICO_WEB, "Websites &amp; Landing Pages",
    "Professional landing pages starting from ₹3,999, plus full business websites and online stores that load fast, look sharp on every screen and are ready for search engines.",
    ["Landing pages starting from ₹3,999", "Works smoothly on phone, tablet and PC", "SEO-ready pages & Search Console setup", "Online stores and product catalogues", "Payment gateway (Razorpay or Stripe)", "Contact, WhatsApp and email enquiry forms"],
    ["Next.js", "React", "Tailwind", "Node.js"], "website", "website", "Starting from ₹3,999"
) + '<div class="tint">' + svc_block(
    "software", ICO_SW, "Business software",
    "Stop repeating the same work by hand. Custom tools for billing, accounts, customer records and day-to-day operations.",
    ["Billing, ERP and CRM tools", "Admin panels and live dashboards", "Accounting and invoice matching", "Workflow automation", "Secure databases and APIs", "WhatsApp and email alerts"],
    ["Python", "Node.js", "APIs", "Databases"], "software", "software", "Most requested"
) + '</div>' + svc_block(
    "app", ICO_APP, "Mobile apps",
    "One codebase for Android and iOS, so you do not pay for two separate apps. Payments, notifications, camera and GPS can all be part of it.",
    ["Android and iOS from one codebase", "Push notifications", "Payments & checkout", "Camera and GPS features", "Play Store and App Store publishing", "Client login and admin dashboard"],
    ["Flutter", "React Native"], "app", "app", "Android & iOS"
) + cta("Not sure which one you need?", "Describe the problem you want solved. Abhishek will suggest what fits best.")

page(
    "services.html",
    "Services | Website, Software & Mobile App Development | Dhanvista · SiteBanao",
    "Website development, custom business software and Android/iOS app development by Dhanvista in New Delhi (marketed by SiteBanao). Share your requirement for a plan, timeline and cost.",
    services,
)

# ---------------- DEMO ----------------
work = f'''<div class="page-head"><div class="wrap"><span class="eyebrow">Live walkthrough</span><h1>See an app and a dashboard working together</h1><p class="lede">This walkthrough shows how a customer app and an admin dashboard stay in sync in real time.</p></div></div>
<section><div class="wrap split">
 <div class="reveal">
  {frame("demo.sitebanao.info", '<video id="v2" muted loop playsinline preload="metadata" poster="assets/demo-poster.jpg" aria-label="Software walkthrough video"><source src="assets/demo-video.mp4" type="video/mp4"></video><div class="ctrls"><button id="v2mute" type="button">Sound on</button><button id="v2play" type="button">Play</button></div>')}
 </div>
 <div class="reveal" style="--d:90ms">
  <span class="eyebrow">Customer app + Admin panel</span>
  <h2>What the demo shows</h2>
  <ul class="ticks">
   <li>Changes appear in the app and the dashboard instantly</li>
   <li>Separate, secure logins for admins and customers</li>
   <li>You review the full plan with Abhishek before coding starts</li>
  </ul>
  <div class="row-btn">
   <a class="btn" href="contact.html?service=software&note=I%20watched%20the%20demo%20and%20want%20a%20similar%20system.#brief">I want a system like this {ICO_ARROW}</a>
   <a class="btn alt" href="services.html">See all services</a>
  </div>
 </div>
</div></section>
''' + cta("Want something similar for your business?", "Tell us what it should do. The cost and time are shared after Abhishek reads your requirement.")

page(
    "work.html",
    "Demo | App & Admin Dashboard Walkthrough | Dhanvista · SiteBanao",
    "Watch a walkthrough of a customer app and an admin dashboard staying in sync, built by Dhanvista (marketed by SiteBanao).",
    work,
)

# ---------------- PROCESS + FAQ ----------------
FAQ = [
    ("How much will my project cost?", "Professional landing pages start from ₹3,999. Larger websites, custom business software and mobile apps depend on your features and scope, so there is no fixed price list for those. Share your requirement first and Abhishek shares the exact cost and timeline before any work starts."),
    ("How long will it take?", "That also depends on the requirement. Abhishek shares the timeline together with the cost, before any work starts. If you have a launch date in mind, mention it."),
    ("Do I pay to share my requirement?", "No. Sharing your requirement and the first call to understand your goal are completely free."),
    ("Who will I talk to?", "Directly to Abhishek Kumar, the developer who builds your project under the Dhanvista brand. There are no sales middlemen."),
    ("What is the relationship between Dhanvista and SiteBanao?", "Dhanvista is the development brand led by Abhishek Kumar. SiteBanao (sitebanao.info) is the marketing and web platform used to connect businesses directly with Dhanvista."),
    ("I am not sure what I need. Can I still write to you?", "Yes. Describe the problem or the work you want to save time on. Abhishek will suggest what fits."),
    ("Can you build a website and an app together?", "Yes. Choose the complete business package in the requirement form, or describe both in your own words."),
    ("Which technologies do you use?", "Next.js, React, Node.js, Python and Tailwind CSS for web and software, and Flutter or React Native for Android and iOS apps."),
    ("Will you help after the project is live?", "Yes. Support after launch includes bug fixes, updates, domain setup and cloud hosting."),
    ("Can you publish my app on the Play Store and App Store?", "Yes. Publishing is part of the mobile app service."),
    ("Where are you based?", "New Delhi. Dhanvista serves Delhi, Gurugram, Noida and clients across India."),
]
faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
ld_faq = json.dumps({
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in FAQ
    ],
}, ensure_ascii=False)

process = f'''<div class="page-head"><div class="wrap"><span class="eyebrow">Transparent workflow</span><h1>How a project works, from first message to launch</h1><p class="lede">You start by sharing your requirement. Prices and timelines come after, once Abhishek understands what you need.</p></div></div>
<section><div class="wrap">
 <ol class="steps tall reveal">
  <li><h3>You share your requirement</h3><p>Fill the short form with your name, phone number and what you need. Add features and reference links if you have them. Send it via WhatsApp or email ({EMAIL}) directly to Abhishek.</p></li>
  <li><h3>Abhishek reviews it and calls you</h3><p>A free call to understand your business and your goal, and to ask what the form could not.</p></li>
  <li><h3>You receive the plan</h3><p>The scope, the timeline and the cost, shared with you in writing before any code is written. You decide whether to go ahead.</p></li>
  <li><h3>Build, review and launch</h3><p>Development with you reviewing the progress, then launch on your domain and hosting.</p></li>
  <li><h3>Support after launch</h3><p>Bug fixes, updates, domain setup and cloud hosting help once you are live.</p></li>
 </ol>
 <div class="row-btn"><a class="btn" href="contact.html#brief">Share your requirement {ICO_ARROW}</a></div>
</div></section>
<section class="tint"><div class="wrap" style="max-width:860px">
 <span class="eyebrow">FAQ</span>
 <h2>Questions people ask</h2>
 <div class="faq-box reveal" style="margin-top:22px">{faq_html}</div>
 <p class="mute" style="margin-top:26px">Still have a question? Use the <b>Ask a question</b> button at the bottom right, email <a href="{MAIL_HI}" style="color:var(--blue-d);font-weight:600">{EMAIL}</a>, or message Abhishek on <a href="{WA_HI}" target="_blank" rel="noopener" style="color:var(--blue-d);font-weight:600">WhatsApp</a>.</p>
</div></section>
'''

page(
    "process.html",
    "How it works & FAQ | Dhanvista · SiteBanao",
    "How a Dhanvista project works: share your requirement, get a free call, receive the plan with timeline and cost, then build and launch. Answers to common questions.",
    process,
    f'<script type="application/ld+json">{ld_faq}</script>\n',
)

# ---------------- ABOUT ----------------
about = f'''<div class="page-head"><div class="wrap"><span class="eyebrow">About</span><h1>One person to talk to, from idea to launch</h1><p class="lede">You speak directly with Abhishek Kumar under the Dhanvista brand &mdash; marketed through SiteBanao &mdash; with no sales middlemen.</p></div></div>
<section><div class="wrap split">
 <div class="card card-elev reveal">
  <div class="id-top"><img src="assets/logo-large.png" alt="Dhanvista emblem" width="76" height="76" loading="lazy"><div><h3 style="margin:0">Abhishek Kumar</h3><span class="mute">Lead developer, Dhanvista</span><div class="mkt-pill sm">{ICO_SPARK}<span>Marketed by <b>SiteBanao</b></span></div></div></div>
  <div class="rows">
   <div class="r"><span>Phone</span><b><a href="tel:+919555613854">{PHONE}</a></b></div>
   <div class="r"><span>Email</span><b><a href="{MAIL_HI}">{EMAIL}</a></b></div>
   <div class="r"><span>WhatsApp</span><b><a href="{WA_HI}" target="_blank" rel="noopener">Message anytime</a></b></div>
   <div class="r"><span>Website</span><b><a href="{BASE}">sitebanao.info</a></b></div>
   <div class="r"><span>Location</span><b>New Delhi, India</b></div>
   <div class="r"><span>Serves</span><b>Delhi, Gurugram, Noida &amp; all India</b></div>
  </div>
 </div>
 <div class="reveal" style="--d:90ms">
  <span class="eyebrow">Brand &amp; marketing</span>
  <h2>Dhanvista builds. SiteBanao connects.</h2>
  <p>Dhanvista is the engineering brand behind every website, custom software tool and mobile app. <b>SiteBanao</b> (sitebanao.info) handles our marketing and outreach so business owners can reach Abhishek directly without agency friction.</p>
  <h3 style="margin-top:30px">Tools I work with</h3>
  <p class="mute">I pick the tool that fits your project instead of forcing one stack on every client.</p>
  <div class="tools"><span>Next.js</span><span>React</span><span>Node.js</span><span>Python</span><span>Tailwind CSS</span><span>Flutter</span><span>React Native</span><span>PostgreSQL</span></div>
  <h3 style="margin-top:30px">After launch</h3>
  <p>Bug fixes, domain setup, cloud hosting and updates, so you are not left alone once the project is live.</p>
  <div class="row-btn"><a class="btn" href="contact.html#brief">Share your requirement {ICO_ARROW}</a><a class="btn alt" href="process.html">How it works</a></div>
 </div>
</div></section>
''' + cta()

page(
    "about.html",
    "About Abhishek Kumar | Dhanvista · Marketed by SiteBanao",
    "Dhanvista is run by Abhishek Kumar, a web, software and mobile app developer in New Delhi, marketed through SiteBanao (sitebanao.info).",
    about,
)

# ---------------- CONTACT / REQUIREMENT ----------------
feats = [
    "Online payments", "Customer login", "Admin dashboard",
    "WhatsApp or email alerts", "Online store or catalogue",
    "Billing or invoices", "Reports", "Not sure yet",
]
feat_html = "".join(f'<label class="chip"><input type="checkbox" name="ft" value="{x}"><span>{x}</span></label>' for x in feats)
contact = f'''<div class="page-head" id="brief"><div class="wrap"><span class="eyebrow">Free requirement review</span><h1>Share your requirement</h1><p class="lede">Tell us what you need. Abhishek reads it, calls you, and then shares the timeline and the cost. Nothing to pay at this step.</p></div></div>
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
    <div class="field"><label class="l" for="rb">Business name <small>(optional)</small></label><input type="text" id="rb" autocomplete="organization" placeholder="Sharma Garments"></div>
   </div>
   <div class="field"><label class="l" for="rs">What do you need?</label>
    <select id="rs"><option>Website development</option><option>Business software and automation</option><option>Mobile app (Android / iOS)</option><option>Complete business package</option><option>Not sure yet, I need advice</option></select></div>
   <div class="field"><span class="l" style="display:block;font-weight:600;font-size:.92rem;color:var(--ink);margin-bottom:8px">Features you may need <small style="font-weight:400;color:var(--mute)">(pick any)</small></span><div class="chips" style="margin:0">{feat_html}</div></div>
   <div class="field"><label class="l" for="rd">Describe what you want</label><textarea id="rd" rows="5" placeholder="What is your business, who will use this, and what should it do?" required></textarea>
    <p class="hint">Plain words are fine. Hindi or Hinglish works too.</p></div>
   <div class="field"><label class="l" for="rr">A website or app you like <small>(optional)</small></label><input type="url" id="rr" placeholder="https://"></div>
   <div class="submit-row">
    <button class="btn" type="submit">{ICO_WA}<span>Send on WhatsApp</span></button>
    <button class="btn alt" type="button" id="sendEmail">{ICO_MAIL}<span>Send via Email</span></button>
   </div>
   <p class="hint">WhatsApp opens with your message ready for Abhishek. Email opens your mail app addressed to <b>{EMAIL}</b>.</p>
  </form>
  <div class="card card-elev" id="done" hidden>
   <span class="tag">Almost done</span>
   <h2 id="doneTitle">Press Send in WhatsApp</h2>
   <p id="doneBody">WhatsApp should have opened with your requirement filled in. Press <b>Send</b> there to deliver it. If nothing opened, use the buttons below.</p>
   <div class="row-btn">
    <a class="btn" id="again" href="#" target="_blank" rel="noopener">{ICO_WA}<span>Open WhatsApp again</span></a>
    <a class="btn alt" id="againMail" href="{MAIL_HI}">{ICO_MAIL}<span>Send by Email</span></a>
    <a class="btn alt" href="index.html">Back to home</a>
   </div>
   <h3 style="margin-top:30px">What happens next</h3>
   <p>Abhishek reviews your requirement and calls you. After that you get the plan with the timeline and the cost.</p>
  </div>
 </div>
 <aside class="aside card card-elev">
  <h3>What happens next</h3>
  <ol class="steps tall" style="margin-top:18px">
   <li style="padding-bottom:22px"><h3 style="font-size:1.05rem">Abhishek reads it</h3><p style="font-size:.95rem">Usually replies on WhatsApp or email within 24 hours.</p></li>
   <li style="padding-bottom:22px"><h3 style="font-size:1.05rem">You get the plan</h3><p style="font-size:.95rem">Scope, timeline and cost, before any code.</p></li>
   <li style="padding-bottom:0"><h3 style="font-size:1.05rem">You decide</h3><p style="font-size:.95rem">Go ahead only if it feels right.</p></li>
  </ol>
  <div class="rows" style="margin-top:22px">
   <div class="r"><span>Phone</span><b><a href="tel:+919555613854">{PHONE}</a></b></div>
   <div class="r"><span>Email</span><b><a href="{MAIL_HI}">{EMAIL}</a></b></div>
  </div>
  <button class="btn alt sm copy-btn" type="button" data-copy="{EMAIL}" style="width:100%;margin-top:14px">Copy email address</button>
  <p class="hint" style="text-align:center;margin-top:12px">Dhanvista &middot; Marketed by <b>SiteBanao</b></p>
 </aside>
</div></section>
'''

page(
    "contact.html",
    "Share your requirement | Dhanvista · SiteBanao",
    "Tell Dhanvista what you need via WhatsApp or contact@sitebanao.info. Abhishek Kumar reviews your requirement, calls you, then shares the timeline and cost.",
    contact,
)

# ---------------- sitemap ----------------
urls = "".join(
    f"  <url><loc>{BASE}{'' if h=='index.html' else h}</loc><lastmod>2026-12-24</lastmod><changefreq>monthly</changefreq><priority>{'1.0' if h=='index.html' else '0.8'}</priority></url>\n"
    for h, _ in NAV
)
open("sitemap.xml", "w", encoding="utf-8").write(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n'
)
print("built", [h for h, _ in NAV])
