/* Dhanvista x SiteBanao - shared behaviour: header scroll, reveals, menu, video, forms, assistant */
(function(){
"use strict";
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var WA="919555613854",PHONE="+91 9555613854",EMAIL="contact@sitebanao.info";
var waLink=function(t){return "https://wa.me/"+WA+(t?"?text="+encodeURIComponent(t):"")};
var mailLink=function(sub,body){return "mailto:"+EMAIL+"?subject="+encodeURIComponent(sub||"Project requirement for Dhanvista")+(body?"&body="+encodeURIComponent(body):"")};

/* year + sticky header shadow + mobile menu */
var yr=$("#yr");if(yr)yr.textContent=new Date().getFullYear();
var hdr=$("#topHdr");
if(hdr){
  var onScroll=function(){hdr.classList.toggle("scrolled",window.scrollY>12)};
  onScroll();window.addEventListener("scroll",onScroll,{passive:true});
}
var mb=$("#menuBtn"),dr=$("#drawer");
if(mb&&dr){
  mb.addEventListener("click",function(){var o=dr.classList.toggle("open");mb.setAttribute("aria-expanded",o);mb.innerHTML=o?"&#10005;":"&#9776;"});
}

/* smooth scroll reveal */
var revs=$$(".reveal");
if(revs.length){
  if(matchMedia("(prefers-reduced-motion:reduce)").matches||!("IntersectionObserver" in window)){
    revs.forEach(function(el){el.classList.add("in")});
  }else{
    var io=new IntersectionObserver(function(entries){
      entries.forEach(function(en){if(en.isIntersecting){en.target.classList.add("in");io.unobserve(en.target)}});
    },{threshold:0.12,rootMargin:"0px 0px -30px 0px"});
    revs.forEach(function(el){io.observe(el)});
  }
}

/* copy-to-clipboard buttons */
$$("[data-copy]").forEach(function(b){
  b.addEventListener("click",function(){
    var val=b.getAttribute("data-copy"),orig=b.textContent;
    var ok=function(){b.textContent="Copied: "+val;b.disabled=true;setTimeout(function(){b.textContent=orig;b.disabled=false},1800)};
    if(navigator.clipboard&&navigator.clipboard.writeText){
      navigator.clipboard.writeText(val).then(ok,function(){});
    }else{
      var ta=document.createElement("textarea");ta.value=val;document.body.appendChild(ta);ta.select();
      try{document.execCommand("copy");ok()}catch(e){}
      ta.remove();
    }
  });
});

/* video controls */
function bindVideo(id){
  var v=$("#"+id);if(!v)return;
  var pl=$("#"+id+"play"),mu=$("#"+id+"mute");
  if(matchMedia("(prefers-reduced-motion:reduce)").matches){v.removeAttribute("autoplay");v.pause()}
  if(pl){pl.addEventListener("click",function(){v.paused?v.play():v.pause()});
    v.addEventListener("play",function(){pl.textContent="Pause"});v.addEventListener("pause",function(){pl.textContent="Play"});
    pl.textContent=v.paused?"Play":"Pause"}
  if(mu){mu.addEventListener("click",function(){v.muted=!v.muted;mu.textContent=v.muted?"Sound on":"Sound off"})}
  v.addEventListener("error",function(){if(pl)pl.disabled=true;if(mu)mu.disabled=true});
}
bindVideo("v1");bindVideo("v2");

/* quick brief on the home page -> carries over to the full requirement form */
var qb=$("#quickBrief");
if(qb){
  qb.addEventListener("submit",function(e){
    e.preventDefault();
    var s=$("input[name=qs]:checked",qb),n=$("#qnote").value.trim();
    var q=[];if(s)q.push("service="+encodeURIComponent(s.value));if(n)q.push("note="+encodeURIComponent(n));
    location.href="contact.html"+(q.length?"?"+q.join("&"):"")+"#brief";
  });
}

/* requirement form (supports WhatsApp and Email) */
var f=$("#reqForm");
if(f){
  var p=new URLSearchParams(location.search),sv=p.get("service"),nt=p.get("note");
  var map={website:"Website development",software:"Business software and automation",app:"Mobile app (Android / iOS)",unsure:"Not sure yet, I need advice"};
  if(sv&&map[sv])$("#rs").value=map[sv];
  if(nt)$("#rd").value=nt.slice(0,1500);
  var st=$("#status"),done=$("#done"),doneTitle=$("#doneTitle"),doneBody=$("#doneBody"),sendMail=$("#sendEmail"),lastMsg="";
  var bad=function(el,on){el.setAttribute("aria-invalid",on?"true":"false")};
  function collect(){
    var n=$("#rn"),ph=$("#rp"),d=$("#rd"),em=$("#re");
    var okName=n.value.trim().length>1,okPh=/^[+\d][\d\s-]{8,16}$/.test(ph.value.trim()),okD=d.value.trim().length>9,okEm=!em.value.trim()||/^\S+@\S+\.\S+$/.test(em.value.trim());
    bad(n,!okName);bad(ph,!okPh);bad(d,!okD);bad(em,!okEm);
    if(!(okName&&okPh&&okD&&okEm)){
      st.className="err";
      st.textContent=!okName?"Please enter your name.":!okPh?"Please enter a valid phone number, for example 9876543210.":!okD?"Please describe what you need in a few words (at least 10 characters).":"That email address does not look right. Check it or leave it empty.";
      st.scrollIntoView({block:"center",behavior:"smooth"});return null;
    }
    var feats=$$("input[name=ft]:checked",f).map(function(i){return i.value});
    var lines=["Hello Abhishek! New requirement for Dhanvista (via SiteBanao):","",
      "Name: "+n.value.trim(),"Phone: "+ph.value.trim()];
    if(em.value.trim())lines.push("Email: "+em.value.trim());
    if($("#rb").value.trim())lines.push("Business: "+$("#rb").value.trim());
    lines.push("Service: "+$("#rs").value);
    if(feats.length)lines.push("Needs: "+feats.join(", "));
    lines.push("Requirement: "+d.value.trim());
    if($("#rr").value.trim())lines.push("Reference: "+$("#rr").value.trim());
    lines.push("","Please review and share the timeline and cost.");
    return {text:lines.join("\n"),subject:"New "+$("#rs").value+" requirement - "+n.value.trim()};
  }
  function finish(mode,res){
    lastMsg=res.text;
    st.className="";st.textContent="";
    f.hidden=true;done.hidden=false;
    var wa=waLink(lastMsg),ml=mailLink(res.subject,lastMsg);
    $("#again").href=wa;
    var am=$("#againMail");if(am)am.href=ml;
    if(mode==="mail"){
      if(doneTitle)doneTitle.textContent="Press Send in your email app";
      if(doneBody)doneBody.innerHTML="Your email app should have opened with the requirement addressed to <b>"+EMAIL+"</b>. Press <b>Send</b> there, or use WhatsApp below.";
      location.href=ml;
    }else{
      if(doneTitle)doneTitle.textContent="Press Send in WhatsApp";
      if(doneBody)doneBody.innerHTML="WhatsApp should have opened with your requirement filled in. Press <b>Send</b> there, or use Email below.";
      window.open(wa,"_blank","noopener");
    }
    done.scrollIntoView({block:"start",behavior:"smooth"});
  }
  f.addEventListener("submit",function(e){e.preventDefault();var r=collect();if(r)finish("wa",r)});
  if(sendMail){sendMail.addEventListener("click",function(){var r=collect();if(r)finish("mail",r)})}
}

/* assistant: answers questions about Dhanvista & SiteBanao (runs fully in the browser) */
var KB=[
 {id:"greet",k:/\b(hi|hii+|hello|hey|namaste|namaskar|good (morning|evening|afternoon))\b/,
  en:"Hi! I'm the Dhanvista assistant (marketed by SiteBanao). I can answer questions about services, process, cost and timeline, or how to contact Abhishek. What would you like to know?",
  hi:"Namaste! Main Dhanvista ka assistant hoon (marketed by SiteBanao). Services, process, cost aur time, ya Abhishek se contact ke baare mein poochiye."},
 {id:"sitebanao",k:/(sitebanao|site banao|marketing|partner|domain|sitebanao\.info)/,
  en:"Dhanvista is the development brand led by Abhishek Kumar. SiteBanao (sitebanao.info) is the marketing and web platform connecting businesses directly with Dhanvista.",
  hi:"Dhanvista hamara main development brand hai (Abhishek Kumar). SiteBanao (sitebanao.info) marketing aur website platform hai jo clients ko seedha Dhanvista se jodta hai.",
  links:[["About Dhanvista & SiteBanao","about.html"]]},
 {id:"price",k:/(\b(price|pricing|cost|costs|charge|charges|fee|fees|rate|rates|budget|quote|quotation|how much|kitna paisa|kitne paise|paisa|paise|kharcha|kharch|rupee|rupay|amount|kimat|daam|expensive|cheap|sasta|3999|3,999)\b|₹)/,
  en:"Professional landing pages start from ₹3,999. Larger websites, custom business software and mobile apps depend on your features and scope, so Abhishek shares the exact cost and timeline after reviewing your brief. The first call is free.",
  hi:"Professional landing page ₹3,999 se start hota hai. Badi website, custom software aur mobile app ka cost scope par depend karta hai — Abhishek requirement dekhkar exact quote aur time batate hain. Pehli call free hai.",
  links:[["Book from ₹3,999","contact.html?service=website&note=I%20want%20a%20professional%20landing%20page%20(starting%20from%20%E2%82%B93%2C999).#brief"]]},
 {id:"time",k:/\b(how long|timeline|time (will|does|to)|duration|deadline|delivery|days|weeks|months|kitna time|kitne din|samay|kab tak|kab milega|jaldi|urgent|turnaround)\b/,
  en:"The time depends on what you need, so it is shared after Abhishek reviews your requirement. Mention any target launch date in your brief.",
  hi:"Time is par depend karta hai ki aapko kya chahiye, isliye requirement dekhne ke baad batate hain. Target launch date ho to requirement mein likh dijiye.",
  links:[["Share your requirement","contact.html#brief"]]},
 {id:"process",k:/(process|how (does|do) (it|this|you) work|how it works|steps|procedure|kaise (hota|kaam|karte|shuru)|kaam kaise|start|begin|get started|next step|shuruat|workflow)/,
  en:"It works in four steps:\n1. You share your requirement on the website.\n2. Abhishek reviews it and calls you.\n3. You get a written plan with timeline and cost.\n4. Build, launch and post-launch support.",
  hi:"Kaam 4 steps mein hota hai:\n1. Aap website par requirement bhejte hain.\n2. Abhishek use dekhkar call karte hain.\n3. Aapko timeline aur cost ke saath written plan milta hai.\n4. Build, launch aur uske baad support.",
  links:[["How it works","process.html"],["Share your requirement","contact.html#brief"]]},
 {id:"requirement",k:/(requirement|requirements|brief|enquiry|inquiry|submit|fill|form|apply|order|book|hire|project idea|zarurat|jarurat|chahiye|chahta|chahti|banwana|banvana|banana hai)/,
  en:"Fill the short form with your name, phone number and what you need. You can send it directly on WhatsApp or via email ("+EMAIL+").",
  hi:"Chhote form mein naam, phone aur requirement bhariye. Aap seedha WhatsApp ya email ("+EMAIL+") par bhej sakte hain.",
  links:[["Share your requirement","contact.html#brief"]]},
 {id:"services",k:/(service|services|what (do|can) you (do|build|make|offer)|kya (karte|banate|banate ho|services)|kaun si|provide|build for)/,
  en:"Dhanvista builds three things:\n• Websites: business sites, landing pages and online stores\n• Business software: billing, ERP, CRM, admin panels and automation\n• Mobile apps: Android and iOS from one codebase",
  hi:"Dhanvista teen cheezein banata hai:\n• Website: business site, landing page, online store\n• Business software: billing, ERP, CRM, admin panel, automation\n• Mobile app: Android aur iOS, ek hi codebase se",
  links:[["See all services","services.html"]]},
 {id:"website",k:/(website|web site|web ?page|landing|online store|ecommerce|e-commerce|shop|store|portfolio|seo|responsive|site banana|website banwa)/,
  en:"Professional landing pages start from ₹3,999. Website projects cover landing pages, business sites and online stores — fast, responsive on phone and PC, and SEO-ready.",
  hi:"Professional landing page ₹3,999 se start hota hai. Website projects mein landing page, business site aur online store aate hain — fast, phone/PC responsive aur SEO-ready.",
  links:[["Website details","services.html#website"],["Book from ₹3,999","contact.html?service=website&note=I%20want%20a%20professional%20landing%20page%20(starting%20from%20%E2%82%B93%2C999).#brief"]]},
 {id:"software",k:/(software|erp|crm|billing|invoice|accounting|automation|automate|admin panel|dashboard|workflow|database|api|scraping|inventory|stock|excel)/,
  en:"Custom software replaces manual work: billing tools, ERP, CRM, admin panels, accounting and invoice matching, automation, and secure APIs.",
  hi:"Custom software manual kaam automate karta hai: billing tool, ERP, CRM, admin panel, accounting aur invoice matching, automation, aur secure APIs.",
  links:[["Software details","services.html#software"]]},
 {id:"app",k:/(\bapp\b|\bapps\b|mobile|android|ios|iphone|play ?store|app ?store|flutter|react native|application)/,
  en:"Mobile apps are built for Android and iOS from one codebase using Flutter or React Native, with Play Store and App Store publishing included.",
  hi:"Mobile app Android aur iOS dono ke liye ek hi codebase se banta hai (Flutter ya React Native), Play Store / App Store publishing ke saath.",
  links:[["App details","services.html#app"]]},
 {id:"tech",k:/(tech|technology|technologies|stack|language|framework|next ?js|react|node|python|tailwind|wordpress|which tools|konsi technology)/,
  en:"Abhishek works with Next.js, React, Node.js, Python, Tailwind CSS, Flutter, React Native and PostgreSQL.",
  hi:"Abhishek Next.js, React, Node.js, Python, Tailwind CSS, Flutter, React Native aur PostgreSQL par kaam karte hain."},
 {id:"payment",k:/(payment|razorpay|stripe|gateway|upi|checkout|online pay|whatsapp (alert|automation|notification)|notification|alert|login|client portal)/,
  en:"Yes. Razorpay/Stripe payments, client logins, dashboards, and WhatsApp/email alerts can be added. Mention them in your requirement.",
  hi:"Haan. Razorpay/Stripe payment, client login, dashboard, aur WhatsApp/email alerts jode ja sakte hain. Requirement mein likh dijiye.",
  links:[["Share your requirement","contact.html#brief"]]},
 {id:"support",k:/(support|maintenance|maintain|after launch|after (the )?project|bug|fix|update|updates|hosting|host|domain|server|cloud|warranty|baad mein|rakhrakhav)/,
  en:"After launch Abhishek helps with bug fixes, updates, domain setup and cloud hosting.",
  hi:"Launch ke baad bug fix, update, domain setup aur cloud hosting mein madad milti hai."},
 {id:"demo",k:/(demo|sample|example|portfolio|previous work|past work|work you|video|walkthrough|dikhao|dikha)/,
  en:"The demo page has a walkthrough video of a customer app and an admin dashboard working in sync.",
  hi:"Demo page par customer app aur admin dashboard ke sync hone ka video walkthrough hai.",
  links:[["Watch the demo","work.html"]]},
 {id:"contact",k:/(contact|phone|call|number|mobile no|whatsapp|talk|speak|reach|email|mail|address|office|meet|baat|sampark)/,
  en:"Call or WhatsApp Abhishek on "+PHONE+", or email "+EMAIL+". Based in New Delhi, India.",
  hi:"Aap Abhishek ko "+PHONE+" par call ya WhatsApp kar sakte hain, ya "+EMAIL+" par email bhejiye. Base: New Delhi, India.",
  links:[["Open WhatsApp",waLink("Hi Abhishek, I have a question (via SiteBanao).")],["Email",mailLink()],["Call now","tel:+919555613854"]]},
 {id:"location",k:/(where|location|located|city|delhi|gurugram|gurgaon|noida|ncr|india|kahan|kahaan)/,
  en:"Dhanvista is based in New Delhi and serves Delhi, Gurugram, Noida and clients across India.",
  hi:"Dhanvista New Delhi mein hai aur Delhi, Gurugram, Noida aur poore India ke clients ke saath kaam karta hai."},
 {id:"about",k:/(who (are|is)|about|abhishek|founder|owner|developer|team|company|dhanvista|kaun)/,
  en:"Dhanvista is run by Abhishek Kumar in New Delhi and marketed through SiteBanao (sitebanao.info). You talk directly to the developer.",
  hi:"Dhanvista Abhishek Kumar chalate hain (New Delhi) aur marketing SiteBanao (sitebanao.info) se hoti hai. Seedha developer se baat hoti hai.",
  links:[["About Abhishek","about.html"]]},
 {id:"human",k:/(human|real person|agent|someone|representative|owner|talk to (you|someone|abhishek))/,
  en:"Sure. Abhishek replies personally on WhatsApp or "+EMAIL+".",hi:"Zaroor. Abhishek WhatsApp ya "+EMAIL+" par khud reply karte hain.",
  links:[["Message Abhishek",waLink("Hi Abhishek, I'd like to talk about a project.")],["Email",mailLink()]]},
 {id:"thanks",k:/\b(thanks|thank you|thankyou|thx|shukriya|dhanyavaad|dhanyawad|ok thanks|great|awesome|nice)\b/,
  en:"You're welcome! Whenever you're ready, share your requirement and Abhishek will take it from there.",
  hi:"Aapka swagat hai! Taiyar hon to requirement bhej dijiye, aage Abhishek sambhal lenge.",
  links:[["Share your requirement","contact.html#brief"]]},
 {id:"bye",k:/\b(bye|goodbye|see you|alvida|tata)\b/,en:"Goodbye! Come back any time.",hi:"Alvida! Kabhi bhi wapas aaiye."}
];
var FALLBACK={
 en:"I'm not sure about that one. Ask me about services, process, cost, SiteBanao, or contact details — or reach Abhishek directly.",
 hi:"Is baare mein pakka nahi pata. Services, process, cost, SiteBanao ya contact poochiye — ya seedha Abhishek se baat karein.",
 links:[["Ask on WhatsApp",waLink("Hi Abhishek, I have a question.")],["Email "+EMAIL,mailLink()]]
};
var HINGLISH=/\b(kya|kitna|kitne|kaise|kaun|kab|kahan|hai|hain|ho|hoga|karo|karna|chahiye|batao|bataiye|mujhe|mera|meri|aap|tum|banao|banana|banwana|nahi|haan|paisa|kharcha|samay|din|baat|zarurat)\b/;
var QUICK=[["What services do you offer?"],["How much will it cost?"],["Dhanvista & SiteBanao?"],["How does it work?"],["Contact Abhishek"]];

function norm(s){return s.toLowerCase().replace(/[^\w\s₹+@.-]/g," ").replace(/\s+/g," ").trim()}
function answer(text){
  var t=norm(text),hi=HINGLISH.test(t),best=null,bestScore=0;
  KB.forEach(function(it){
    var m=t.match(new RegExp(it.k.source,"g")),sc=m?m.length:0;
    if(it.id==="greet"&&t.split(" ").length>4)sc=0;
    if(sc>bestScore){bestScore=sc;best=it}
  });
  var r=best||FALLBACK;
  return {text:(hi&&r.hi)?r.hi:r.en,links:r.links||[]};
}

var btn=document.createElement("button");
btn.id="chatBtn";btn.type="button";btn.setAttribute("aria-expanded","false");btn.setAttribute("aria-controls","chat");
btn.innerHTML='<span class="dot" aria-hidden="true"></span><span>Ask a question</span>';
var box=document.createElement("div");
box.id="chat";box.setAttribute("role","dialog");box.setAttribute("aria-label","Dhanvista assistant");
box.innerHTML='<div class="chat-head"><div><b>Dhanvista assistant</b><small>Brand: Dhanvista &middot; Marketed by SiteBanao</small></div><button type="button" id="chatX" aria-label="Close chat">&#10005;</button></div>'+
 '<div id="msgs" role="log" aria-live="polite"></div><div class="quick" id="quick"></div>'+
 '<form class="chat-form" id="chatForm" autocomplete="off"><input type="text" id="chatIn" placeholder="Type your question" aria-label="Your question" maxlength="200"><button type="submit">Send</button></form>';
document.body.appendChild(box);document.body.appendChild(btn);
var msgs=$("#msgs"),quick=$("#quick"),input=$("#chatIn"),started=false;

function addMsg(who,text,links){
  var d=document.createElement("div");d.className="m "+who;d.textContent=text;
  (links||[]).forEach(function(l){var a=document.createElement("a");a.className="lk";a.textContent=l[0];a.href=l[1];
    if(/^https?:/.test(l[1])){a.target="_blank";a.rel="noopener"}d.appendChild(a)});
  msgs.appendChild(d);msgs.scrollTop=msgs.scrollHeight;return d;
}
function ask(text){
  text=text.trim();if(!text)return;
  addMsg("me",text);
  var tp=document.createElement("div");tp.className="m bot";tp.innerHTML='<span class="typing"><i></i><i></i><i></i></span>';
  msgs.appendChild(tp);msgs.scrollTop=msgs.scrollHeight;
  setTimeout(function(){tp.remove();var r=answer(text);addMsg("bot",r.text,r.links)},420);
}
QUICK.forEach(function(q){
  var b=document.createElement("button");b.type="button";b.textContent=q[0];
  b.addEventListener("click",function(){ask(q[0])});quick.appendChild(b);
});
function openChat(){
  box.classList.add("open");btn.setAttribute("aria-expanded","true");
  if(!started){started=true;addMsg("bot","Hi! I'm the Dhanvista assistant (marketed by SiteBanao). Ask me about services, process, cost and timeline, or contact details.\n\nTip: you can also type in Hinglish.")}
  setTimeout(function(){input.focus()},50);
}
function closeChat(){box.classList.remove("open");btn.setAttribute("aria-expanded","false");btn.focus()}
btn.addEventListener("click",function(){box.classList.contains("open")?closeChat():openChat()});
$("#chatX").addEventListener("click",closeChat);
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&box.classList.contains("open"))closeChat()});
$("#chatForm").addEventListener("submit",function(e){e.preventDefault();var v=input.value;input.value="";ask(v)});
})();
