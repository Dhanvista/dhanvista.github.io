#!/usr/bin/env python3
"""Regenerates every page from one template. Run from the repo root:  python3 _build/build.py"""
import json, os

BASE = "https://sitebanao.info/"
WA = "919555613854"
WA_HI = "https://wa.me/%s?text=Hi%%20Abhishek%%2C%%20I%%20want%%20to%%20discuss%%20a%%20project." % WA

NAV = [("index.html","Home"),("services.html","Services"),("work.html","Demo"),
       ("process.html","How it works"),("about.html","About"),("contact.html","Share requirement")]

def head(file, title, desc, extra=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="Abhishek Kumar">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{BASE}{'' if file=='index.html' else file}">
<meta property="og:url" content="{BASE}{'' if file=='index.html' else file}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Dhanvista">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}assets/hero-poster.jpg">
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
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==file else ""}>{t}</a>' for h,t in NAV)
    drawer = links
    return f'''<header class="top">
 <div class="wrap"><div class="bar">
  <a class="brand" href="index.html"><img src="assets/logo.png" alt="" width="38" height="38"><span>Dhanvista<small>by Abhishek Kumar</small></span></a>
  <nav class="main" aria-label="Main">{links}</nav>
  <a class="btn sm hdr-cta" href="{WA_HI}" target="_blank" rel="noopener">WhatsApp</a>
  <button class="menu" id="menuBtn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="drawer">☰</button>
 </div></div>
 <div id="drawer">{drawer}</div>
</header>
<main id="main">
'''

def footer():
    return f'''</main>
<div class="dock"><a class="btn alt sm" href="tel:+919555613854">Call now</a><a class="btn sm" href="{WA_HI}" target="_blank" rel="noopener">WhatsApp</a></div>
<footer>
 <div class="wrap">
  <div class="cols">
   <div><h4>Dhanvista</h4><p class="mute" style="font-size:.96rem;max-width:40ch">Websites, business software and mobile apps built by Abhishek Kumar in New Delhi, for businesses in Delhi, Gurugram, Noida and across India.</p></div>
   <div><h4>Pages</h4>{"".join(f'<a href="{h}">{t}</a>' for h,t in NAV)}</div>
   <div><h4>Talk to Abhishek</h4><a href="tel:+919555613854">+91 9555613854</a><a href="{WA_HI}" target="_blank" rel="noopener">WhatsApp</a><span class="mute" style="font-size:.96rem">New Delhi, India</span></div>
  </div>
  <div class="fine"><span>&copy; <span id="yr">2026</span> Dhanvista. All rights reserved.</span><span>Prices and timelines are shared after you send your requirement.</span></div>
 </div>
</footer>
<script src="assets/js/site.js" defer></script>
</body>
</html>
'''

def cta(h="Have something in mind? Tell me what you need.", p="Share your requirement first. The timeline and cost come after Abhishek has reviewed it."):
    return f'''<section class="cta"><div class="wrap"><div><h2>{h}</h2><p>{p}</p></div>
 <a class="btn gold" href="contact.html#brief">Share your requirement</a></div></section>
'''

def page(file, title, desc, body, extra=""):
    open(file,"w",encoding="utf-8").write(head(file,title,desc,extra)+header(file)+body+footer())

# ---------------- HOME ----------------
ld_home = json.dumps({"@context":"https://schema.org","@type":"ProfessionalService","name":"Dhanvista",
 "url":BASE,"description":"Website development, custom software and mobile app development by Abhishek Kumar in New Delhi, India.",
 "image":BASE+"assets/hero-poster.jpg","logo":BASE+"assets/logo-large.png","telephone":"+919555613854",
 "founder":{"@type":"Person","name":"Abhishek Kumar"},
 "address":{"@type":"PostalAddress","addressLocality":"New Delhi","addressCountry":"IN"},
 "areaServed":["Delhi","Gurugram","Noida","India"],
 "knowsAbout":["Website development","Custom software development","Android app development","iOS app development","Business automation"]},ensure_ascii=False)

home = f'''<section class="hero"><div class="wrap grid">
 <div>
  <h1>Tell me what you need built. I'll come back with the time and the cost.</h1>
  <p class="lede">Dhanvista is Abhishek Kumar, a developer in New Delhi who builds websites, business software and mobile apps. You share the requirement first. The plan, timeline and quote follow after we talk.</p>
  <div class="facts"><div><b>Direct</b>you talk to the developer</div><div><b>Custom</b>written for your business</div><div><b>New Delhi</b>serving all of India</div></div>
 </div>
 <form class="sheet brief" id="quickBrief">
  <h2>Start your requirement</h2>
  <p class="mute">Takes a minute. You can add details on the next page.</p>
  <div class="chips" role="radiogroup" aria-label="What do you need?">
   <label class="chip"><input type="radio" name="qs" value="website" checked><span>Website</span></label>
   <label class="chip"><input type="radio" name="qs" value="software"><span>Business software</span></label>
   <label class="chip"><input type="radio" name="qs" value="app"><span>Mobile app</span></label>
   <label class="chip"><input type="radio" name="qs" value="unsure"><span>Not sure yet</span></label>
  </div>
  <label class="l" for="qnote">What should it do?</label>
  <textarea id="qnote" rows="4" placeholder="Example: I run a garment shop in Lajpat Nagar. I want customers to browse my catalogue and order on WhatsApp."></textarea>
  <button class="btn" type="submit" style="width:100%;margin-top:18px">Continue with this brief</button>
  <p class="hint">No prices here on purpose. Cost and time depend on what you need, so Abhishek shares them after reading your brief.</p>
 </form>
</div></section>

<section class="tint"><div class="wrap split">
 <div class="screen">
  <video id="v1" autoplay muted loop playsinline preload="metadata" poster="assets/hero-poster.jpg" aria-label="Dhanvista overview video"><source src="assets/hero-video.mp4" type="video/mp4"></video>
  <div class="ctrls"><button id="v1mute" type="button">Sound on</button><button id="v1play" type="button">Pause</button></div>
 </div>
 <div>
  <h2>One person from first call to launch</h2>
  <p class="lede">No agency layers and no sales middlemen. The person who listens to your requirement is the person who writes the code, so nothing gets lost on the way.</p>
  <ul class="ticks"><li>Fast sites that work on phone and PC</li><li>Software that replaces manual, repeated work</li><li>Android and iOS apps from one codebase</li></ul>
  <div class="row-btn"><a class="btn alt" href="about.html">About Abhishek</a></div>
 </div>
</div></section>

<section><div class="wrap">
 <h2>What I build</h2><p class="lede mute">Pick one, or combine them. Every project starts with a free call to understand your goal.</p>
 <div class="svc-list">
  <div class="svc"><div><h3>Websites</h3></div><div><p>Business sites, landing pages and online stores that load fast and look right on every screen.</p><ul><li>Works on phone and PC</li><li>SEO-ready pages</li></ul></div><a class="btn alt sm" href="services.html#website">Website details</a></div>
  <div class="svc"><div><h3>Business software</h3></div><div><p>Replace manual work with billing tools, ERP, CRM, admin panels and automation.</p><ul><li>Accounting and invoice matching</li><li>Secure databases and APIs</li></ul></div><a class="btn alt sm" href="services.html#software">Software details</a></div>
  <div class="svc"><div><h3>Mobile apps</h3></div><div><p>One codebase for Android and iOS, with notifications, payments, camera and GPS.</p><ul><li>Flutter and React Native</li><li>Play Store and App Store publishing</li></ul></div><a class="btn alt sm" href="services.html#app">App details</a></div>
 </div>
</div></section>

<section class="tint"><div class="wrap">
 <h2>How a project starts</h2><p class="lede mute">You never pay to share a requirement, and you never see a surprise price.</p>
 <ol class="steps">
  <li><h3>You share the requirement</h3><p>Tell us what you need in plain words. Hinglish is fine.</p></li>
  <li><h3>Abhishek calls you</h3><p>A free call to understand your goal and ask the right questions.</p></li>
  <li><h3>You get the plan</h3><p>A clear scope, the timeline and the cost, in writing, before any code.</p></li>
  <li><h3>Build and launch</h3><p>Development, launch and support afterwards.</p></li>
 </ol>
 <div class="row-btn"><a class="btn" href="contact.html#brief">Share your requirement</a><a class="btn alt" href="process.html">Read the full process</a></div>
</div></section>
''' + cta()

ld_site = json.dumps({"@context":"https://schema.org","@type":"WebSite","name":"Dhanvista","alternateName":["Dhanvista by Abhishek Kumar"],"url":BASE},ensure_ascii=False)
page("index.html","Dhanvista | Websites, software and mobile apps by Abhishek Kumar, New Delhi",
 "Share your requirement and get a plan, timeline and cost from Abhishek Kumar. Dhanvista builds websites, custom business software and Android/iOS apps in New Delhi.",
 home, f'<script type="application/ld+json">{ld_home}</script>\n<script type="application/ld+json">{ld_site}</script>\n')

# ---------------- SERVICES ----------------
def svc_block(id_, name, intro, items, tools, use, svc_param):
    lis = "".join(f"<li>{i}</li>" for i in items)
    tl = "".join(f"<span>{t}</span>" for t in tools)
    return f'''<section id="{id_}"><div class="wrap split">
 <div><h2>{name}</h2><p class="lede">{intro}</p>
  <div class="row-btn"><a class="btn" href="contact.html?service={svc_param}#brief">Share a {use} requirement</a></div></div>
 <div class="card"><h3>What is included</h3><ul class="ticks">{lis}</ul><div class="tools" aria-label="Tools used">{tl}</div></div>
</div></section>
'''
services = '''<div class="page-head"><div class="wrap"><h1>Three things Dhanvista builds</h1><p class="lede">Each one starts the same way: you describe what you need, and Abhishek comes back with a plan, a timeline and a cost.</p></div></div>
''' + svc_block("website","Websites","Business sites, landing pages and online stores that load fast, look right on every screen and are ready for search engines.",
 ["Works on phone and PC","SEO-ready pages","Online stores and catalogues","Payment gateway, if you need one (Razorpay or Stripe)","Contact and enquiry forms"],["Next.js","React","Tailwind","Node.js"],"website","website") \
 + '<div class="tint">' + svc_block("software","Business software","Stop repeating the same work by hand. Custom tools for billing, accounts, customer records and day-to-day operations.",
 ["Billing, ERP and CRM tools","Admin panels and dashboards","Accounting and invoice matching","Workflow automation","Secure databases and APIs","WhatsApp and email alerts"],["Python","Node.js","APIs","Databases"],"software","software") + '</div>' \
 + svc_block("app","Mobile apps","One codebase for Android and iOS, so you do not pay for two separate apps. Payments, notifications, camera and GPS can all be part of it.",
 ["Android and iOS from one codebase","Push notifications","Payments","Camera and GPS","Play Store and App Store publishing","Client login and admin dashboard"],["Flutter","React Native"],"app","app") \
 + cta("Not sure which one you need?","Describe the problem you want solved. Abhishek will tell you what fits.")
page("services.html","Services | Website, software and mobile app development | Dhanvista",
 "Website development, custom business software and Android/iOS app development by Dhanvista in New Delhi. Share your requirement to get a plan, timeline and cost.",services)

# ---------------- DEMO ----------------
work = '''<div class="page-head"><div class="wrap"><h1>See an app and a dashboard working together</h1><p class="lede">This walkthrough shows how a customer app and an admin dashboard stay in sync.</p></div></div>
<section><div class="wrap split">
 <div class="screen">
  <video id="v2" muted loop playsinline preload="metadata" poster="assets/demo-poster.jpg" aria-label="Software walkthrough video"><source src="assets/demo-video.mp4" type="video/mp4"></video>
  <div class="ctrls"><button id="v2mute" type="button">Sound on</button><button id="v2play" type="button">Play</button></div>
 </div>
 <div>
  <h2>What the demo shows</h2>
  <ul class="ticks"><li>Changes appear in the app and the dashboard instantly</li><li>Separate logins for admins and customers</li><li>You review the plan with Abhishek before coding starts</li></ul>
  <div class="row-btn"><a class="btn" href="contact.html?service=software&note=I%20watched%20the%20demo%20and%20want%20a%20similar%20system.#brief">I want a system like this</a><a class="btn alt" href="services.html">See all services</a></div>
 </div>
</div></section>
''' + cta("Want something similar for your business?","Tell us what it should do. The cost and time are shared after Abhishek reads your requirement.")
page("work.html","Demo | App and admin dashboard walkthrough | Dhanvista",
 "Watch a walkthrough of a customer app and an admin dashboard staying in sync, built by Dhanvista.",work)

# ---------------- PROCESS + FAQ ----------------
FAQ = [
("How much will my project cost?","It depends on what you need, so there is no fixed price list. Send your requirement first. After Abhishek has reviewed it, he shares the cost with you."),
("How long will it take?","That also depends on the requirement. Abhishek shares the timeline together with the cost, before any work starts. If you have a launch date in mind, mention it."),
("Do I pay to share my requirement?","No. Sharing your requirement and the first call to understand your goal are free."),
("Who will I talk to?","Directly to Abhishek Kumar, the developer who builds your project. There are no sales middlemen."),
("I am not sure what I need. Can I still write to you?","Yes. Describe the problem or the work you want to save time on. Abhishek will suggest what fits."),
("Can you build a website and an app together?","Yes. Choose the complete business package in the requirement form, or describe both in your own words."),
("Which technologies do you use?","Next.js, React, Node.js, Python and Tailwind for web and software, and Flutter or React Native for Android and iOS apps."),
("Will you help after the project is live?","Yes. Support after launch includes bug fixes, updates, domain setup and cloud hosting."),
("Can you publish my app on the Play Store and App Store?","Yes. Publishing is part of the mobile app service."),
("Where are you based?","New Delhi. Dhanvista serves Delhi, Gurugram, Noida and clients across India."),
]
faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in FAQ)
ld_faq = json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
 {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},ensure_ascii=False)
process = f'''<div class="page-head"><div class="wrap"><h1>How a project works, from first message to launch</h1><p class="lede">You start by sharing your requirement. Prices and timelines come after, once Abhishek understands what you need.</p></div></div>
<section><div class="wrap">
 <ol class="steps tall">
  <li><h3>You share your requirement</h3><p>Fill the short form with your name, phone number and what you need. Add features and reference links if you have them. The form opens WhatsApp with your message ready, so it reaches Abhishek directly.</p></li>
  <li><h3>Abhishek reviews it and calls you</h3><p>A free call to understand your business and your goal, and to ask what the form could not.</p></li>
  <li><h3>You receive the plan</h3><p>The scope, the timeline and the cost, shared with you before any code is written. You decide whether to go ahead.</p></li>
  <li><h3>Build, review and launch</h3><p>Development with you reviewing the progress, then launch on your domain and hosting.</p></li>
  <li><h3>Support after launch</h3><p>Bug fixes, updates, domain setup and cloud hosting help once you are live.</p></li>
 </ol>
 <div class="row-btn"><a class="btn" href="contact.html#brief">Share your requirement</a></div>
</div></section>
<section class="tint"><div class="wrap" style="max-width:860px"><h2>Questions people ask</h2><div style="margin-top:20px">{faq_html}</div>
 <p class="mute" style="margin-top:26px">Still have a question? Use the <b>Ask a question</b> button at the bottom right, or message Abhishek on <a href="{WA_HI}" target="_blank" rel="noopener" style="color:var(--blue-d);font-weight:600">WhatsApp</a>.</p></div></section>
'''
page("process.html","How it works and FAQ | Dhanvista",
 "How a Dhanvista project works: share your requirement, get a free call, receive the plan with timeline and cost, then build and launch. Answers to common questions.",
 process, f'<script type="application/ld+json">{ld_faq}</script>\n')

# ---------------- ABOUT ----------------
about = f'''<div class="page-head"><div class="wrap"><h1>One person to talk to, from idea to launch</h1><p class="lede">You speak directly with Abhishek, with no sales middlemen. Every page and every line of code is written for speed and reliability.</p></div></div>
<section><div class="wrap split">
 <div class="card">
  <div class="id-top"><img src="assets/logo-large.png" alt="Dhanvista emblem" width="72" height="72" loading="lazy"><div><h3 style="margin:0">Abhishek Kumar</h3><span class="mute">Lead developer, Dhanvista</span></div></div>
  <div class="rows">
   <div class="r"><span>Phone</span><b><a href="tel:+919555613854">+91 9555613854</a></b></div>
   <div class="r"><span>WhatsApp</span><b><a href="{WA_HI}" target="_blank" rel="noopener">Message anytime</a></b></div>
   <div class="r"><span>Location</span><b>New Delhi, India</b></div>
   <div class="r"><span>Serves</span><b>Delhi, Gurugram, Noida and all India</b></div>
  </div>
 </div>
 <div>
  <h2>Tools I work with</h2>
  <p class="lede">I pick the tool that fits your project instead of forcing one stack on every client.</p>
  <div class="tools"><span>Next.js</span><span>React</span><span>Node.js</span><span>Python</span><span>Tailwind</span><span>Flutter</span><span>React Native</span></div>
  <h3 style="margin-top:34px">After launch</h3>
  <p>Bug fixes, domain setup, cloud hosting and updates, so you are not left alone once the project is live.</p>
  <div class="row-btn"><a class="btn" href="contact.html#brief">Share your requirement</a><a class="btn alt" href="process.html">How it works</a></div>
 </div>
</div></section>
'''
page("about.html","About Abhishek Kumar | Dhanvista, New Delhi",
 "Dhanvista is run by Abhishek Kumar, a web, software and mobile app developer in New Delhi. Talk directly to the person who writes your code.",about)

# ---------------- CONTACT / REQUIREMENT ----------------
feats = ["Online payments","Customer login","Admin dashboard","WhatsApp or email alerts","Online store or catalogue","Billing or invoices","Reports","Not sure yet"]
feat_html = "".join(f'<label class="chip"><input type="checkbox" name="ft" value="{x}"><span>{x}</span></label>' for x in feats)
contact = f'''<div class="page-head" id="brief"><div class="wrap"><h1>Share your requirement</h1><p class="lede">Tell us what you need. Abhishek reads it, calls you, and then shares the timeline and the cost. Nothing to pay at this step.</p></div></div>
<section><div class="wrap contact-grid">
 <div>
  <form class="card" id="reqForm" novalidate>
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
   <button class="btn" type="submit" style="width:100%">Send requirement on WhatsApp</button>
   <p class="hint">This opens WhatsApp with your message ready. Press Send there to deliver it to Abhishek.</p>
  </form>
  <div class="card" id="done" hidden>
   <span class="tag">Almost done</span>
   <h2>Press Send in WhatsApp</h2>
   <p>WhatsApp should have opened with your requirement filled in. Press <b>Send</b> there to deliver it. If nothing opened, use the button below.</p>
   <div class="row-btn"><a class="btn" id="again" href="#" target="_blank" rel="noopener">Open WhatsApp again</a><a class="btn alt" href="index.html">Back to home</a></div>
   <h3 style="margin-top:30px">What happens next</h3>
   <p>Abhishek reviews your requirement and calls you. After that you get the plan with the timeline and the cost.</p>
  </div>
 </div>
 <aside class="aside card">
  <h3>What happens next</h3>
  <ol class="steps tall" style="margin-top:18px">
   <li style="padding-bottom:22px"><h3 style="font-size:1.05rem">Abhishek reads it</h3><p style="font-size:.95rem">Usually he replies on WhatsApp or calls you.</p></li>
   <li style="padding-bottom:22px"><h3 style="font-size:1.05rem">You get the plan</h3><p style="font-size:.95rem">Scope, timeline and cost, before any code.</p></li>
   <li style="padding-bottom:0"><h3 style="font-size:1.05rem">You decide</h3><p style="font-size:.95rem">Go ahead only if it feels right.</p></li>
  </ol>
  <div class="rows" style="margin-top:22px">
   <div class="r"><span>Prefer to talk?</span><b><a href="tel:+919555613854">+91 9555613854</a></b></div>
  </div>
 </aside>
</div></section>
'''
page("contact.html","Share your requirement | Dhanvista",
 "Tell Dhanvista what you need. Abhishek Kumar reviews your requirement, calls you, then shares the timeline and cost.",contact)

# ---------------- sitemap ----------------
urls = "".join(f"  <url><loc>{BASE}{'' if h=='index.html' else h}</loc><lastmod>2026-12-07</lastmod><changefreq>monthly</changefreq><priority>{'1.0' if h=='index.html' else '0.8'}</priority></url>\n" for h,_ in NAV)
open("sitemap.xml","w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
print("built", [h for h,_ in NAV])
