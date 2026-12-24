/* SiteBanao · Dhanvista. Abhishek Kumar — 3D tilt, live previewer, lightbox, filters, forms & assistant */
(function(){
"use strict";
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var WA="919555613854",PHONE="+91 9555613854",EMAIL="contact@sitebanao.info";
var reduce=matchMedia("(prefers-reduced-motion:reduce)").matches;
var waLink=function(t){return "https://wa.me/"+WA+(t?"?text="+encodeURIComponent(t):"")};
var mailLink=function(sub,body){return "mailto:"+EMAIL+"?subject="+encodeURIComponent(sub||"Landing page requirement — SiteBanao · Dhanvista. Abhishek Kumar")+(body?"&body="+encodeURIComponent(body):"")};

/* real-time device sync: mobile (app mode) | tablet | desktop (3D studio mode) */
var mqMob=matchMedia("(max-width:768px)"),mqTab=matchMedia("(max-width:980px)");
function syncDevice(firstRun){
  var dev=mqMob.matches?"mobile":mqTab.matches?"tablet":"desktop";
  document.documentElement.setAttribute("data-device",dev);
  /* auto-sync live previewer mode on load & breakpoint switch */
  var stage=$("#pvStage");
  if(stage&&firstRun!==false){
    var mBtns=$$(".mode-btn"),wantMob=dev==="mobile";
    stage.classList.toggle("mob",wantMob);
    stage.classList.toggle("desk",!wantMob);
    mBtns.forEach(function(b){b.classList.toggle("act",(b.getAttribute("data-mode")==="mob")===wantMob)});
  }
}
syncDevice(true);
var onBp=function(){syncDevice(true)};
if(mqMob.addEventListener){mqMob.addEventListener("change",onBp);mqTab.addEventListener("change",onBp)}

/* year + scroll progress rainbow bar + sticky header shadow + mobile bottom-sheet menu */
var yr=$("#yr");if(yr)yr.textContent=new Date().getFullYear();
var hdr=$("#topHdr"),prog=$("#scrollProg"),rafTick=false;
function onScroll(){
  if(hdr)hdr.classList.toggle("scrolled",window.scrollY>12);
  if(prog&&!rafTick){
    rafTick=true;
    requestAnimationFrame(function(){
      var max=document.documentElement.scrollHeight-window.innerHeight;
      prog.style.width=(max>0?Math.min(100,(window.scrollY/max)*100):0).toFixed(2)+"%";
      rafTick=false;
    });
  }
}
onScroll();window.addEventListener("scroll",onScroll,{passive:true});

var mb=$("#menuBtn"),dr=$("#drawer"),sbg=$("#sheetBg");
function setMenu(open){
  if(!mb||!dr)return;
  dr.classList.toggle("open",open);
  mb.setAttribute("aria-expanded",open);
  mb.innerHTML=open?"&#10005;":"&#9776;";
  if(sbg)sbg.hidden=!(open&&mqMob.matches);
}
if(mb&&dr){
  mb.addEventListener("click",function(){setMenu(!dr.classList.contains("open"))});
}
if(sbg){
  sbg.addEventListener("click",function(){setMenu(false);if(box&&box.classList.contains("open"))closeChat()});
}

/* mobile swipe carousel dot pagers */
function bindDots(trackSel,dotsSel){
  var tr=$(trackSel),dt=$(dotsSel);if(!tr||!dt)return;
  var cards=$$(":scope > *",tr);if(cards.length<2)return;
  dt.innerHTML="";
  var dots=cards.map(function(c,idx){
    var dot=document.createElement("i");if(idx===0)dot.className="act";
    dot.addEventListener("click",function(){c.scrollIntoView({behavior:"smooth",inline:"center",block:"nearest"})});
    dt.appendChild(dot);return dot;
  });
  var tTick=false;
  tr.addEventListener("scroll",function(){
    if(tTick)return;tTick=true;
    requestAnimationFrame(function(){
      var mid=tr.scrollLeft+tr.clientWidth/2,best=0,bd=1e9;
      cards.forEach(function(c,i){var d=Math.abs((c.offsetLeft+c.offsetWidth/2)-mid);if(d<bd){bd=d;best=i}});
      dots.forEach(function(d,i){d.classList.toggle("act",i===best)});
      tTick=false;
    });
  },{passive:true});
}
bindDots("#shotGrid","#shotDots");
bindDots("#priceGrid","#priceDots");

/* smooth scroll reveal */
var revs=$$(".reveal");
if(revs.length){
  if(reduce||!("IntersectionObserver" in window)){
    revs.forEach(function(el){el.classList.add("in")});
  }else{
    var io=new IntersectionObserver(function(entries){
      entries.forEach(function(en){if(en.isIntersecting){en.target.classList.add("in");io.unobserve(en.target)}});
    },{threshold:0.08,rootMargin:"0px 0px -24px 0px"});
    revs.forEach(function(el){io.observe(el)});
  }
}

/* 3D mouse-tracking hero mockup stage */
var stg=$("#stage3d"),stk=$("#stack3d");
if(stg&&stk&&!reduce&&matchMedia("(hover:hover)").matches){
  stg.addEventListener("mousemove",function(e){
    var r=stg.getBoundingClientRect();
    var x=((e.clientX-r.left)/r.width-0.5)*2;
    var y=((e.clientY-r.top)/r.height-0.5)*2;
    stk.style.transform="rotateY("+(-10+x*12).toFixed(2)+"deg) rotateX("+(6-y*10).toFixed(2)+"deg)";
  });
  stg.addEventListener("mouseleave",function(){
    stk.style.transform="rotateY(-12deg) rotateX(8deg)";
  });
}

/* 3D tilt-on-hover portfolio screenshot cards with glossy glare */
if(!reduce&&matchMedia("(hover:hover)").matches){
  $$(".tilt-card").forEach(function(card){
    var glare=$(".shot-glare",card);
    card.addEventListener("mousemove",function(e){
      var r=card.getBoundingClientRect();
      var px=(e.clientX-r.left)/r.width,py=(e.clientY-r.top)/r.height;
      var rx=(0.5-py)*9,ry=(px-0.5)*11;
      card.style.transform="rotateX("+rx.toFixed(2)+"deg) rotateY("+ry.toFixed(2)+"deg) translateY(-4px)";
      if(glare){
        glare.style.opacity="1";
        glare.style.background="radial-gradient(420px circle at "+(px*100).toFixed(1)+"% "+(py*100).toFixed(1)+"%,rgba(255,255,255,.32),transparent 55%)";
      }
    });
    card.addEventListener("mouseleave",function(){
      card.style.transform="";
      if(glare)glare.style.opacity="0";
    });
  });
}

/* category filter for demo screenshot gallery */
var fbar=$("#shotFilters");
if(fbar){
  $$(".flt",fbar).forEach(function(btn){
    btn.addEventListener("click",function(){
      $$(".flt",fbar).forEach(function(x){x.classList.remove("act")});
      btn.classList.add("act");
      var cat=btn.getAttribute("data-filter");
      $$("#shotGrid .shot-card").forEach(function(c){
        c.classList.toggle("hide",!(cat==="all"||c.getAttribute("data-cat")===cat));
      });
      var sg=$("#shotGrid");if(sg)sg.scrollTo({left:0,behavior:"smooth"});
    });
  });
}

/* screenshot lightbox */
var lb=$("#lightbox"),lbImg=$("#lbImg"),lbTitle=$("#lbTitle"),lbLive=$("#lbLive"),lbX=$("#lbClose");
if(lb){
  $$("[data-zoom]").forEach(function(b){
    b.addEventListener("click",function(){
      lbImg.src=b.getAttribute("data-zoom");
      lbImg.alt=b.getAttribute("data-title");
      lbTitle.textContent=b.getAttribute("data-title");
      lbLive.href=b.getAttribute("data-live");
      lb.hidden=false;
      if(lbX)lbX.focus();
    });
  });
  var closeLb=function(){lb.hidden=true;lbImg.src=""};
  if(lbX)lbX.addEventListener("click",closeLb);
  lb.addEventListener("click",function(e){if(e.target===lb)closeLb()});
  document.addEventListener("keydown",function(e){if(e.key==="Escape"&&!lb.hidden)closeLb()});
}

/* interactive live demo previewer (tabs + Desktop / Mobile 3D switch) */
var pvFrame=$("#pvFrame"),pvAddr=$("#pvAddr"),pvExt=$("#pvExt"),pvStage=$("#pvStage");
if(pvFrame){
  $$(".pv-tab").forEach(function(t){
    t.addEventListener("click",function(){
      $$(".pv-tab").forEach(function(x){x.classList.remove("act")});
      t.classList.add("act");
      var src=t.getAttribute("data-src");
      pvFrame.src=src;
      if(pvAddr)pvAddr.textContent=t.getAttribute("data-url");
      if(pvExt)pvExt.href=src;
    });
  });
  $$(".mode-btn").forEach(function(m){
    m.addEventListener("click",function(){
      $$(".mode-btn").forEach(function(x){x.classList.remove("act")});
      m.classList.add("act");
      if(pvStage){
        pvStage.classList.toggle("mob",m.getAttribute("data-mode")==="mob");
        pvStage.classList.toggle("desk",m.getAttribute("data-mode")!=="mob");
      }
    });
  });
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
  if(reduce){v.removeAttribute("autoplay");v.pause()}
  if(pl){pl.addEventListener("click",function(){v.paused?v.play():v.pause()});
    v.addEventListener("play",function(){pl.textContent="Pause"});v.addEventListener("pause",function(){pl.textContent="Play"});
    pl.textContent=v.paused?"Play":"Pause"}
  if(mu){mu.addEventListener("click",function(){v.muted=!v.muted;mu.textContent=v.muted?"Sound on":"Sound off"})}
  v.addEventListener("error",function(){if(pl)pl.disabled=true;if(mu)mu.disabled=true});
}
bindVideo("v1");bindVideo("v2");

/* quick brief -> contact page */
var qb=$("#quickBrief");
if(qb){
  qb.addEventListener("submit",function(e){
    e.preventDefault();
    var s=$("input[name=qs]:checked",qb),n=$("#qnote").value.trim();
    var q=[];if(s)q.push("service="+encodeURIComponent(s.value));if(n)q.push("note="+encodeURIComponent(n));
    location.href="contact.html"+(q.length?"?"+q.join("&"):"")+"#brief";
  });
}

/* requirement / order form */
var f=$("#reqForm");
if(f){
  var p=new URLSearchParams(location.search),sv=p.get("service"),nt=p.get("note");
  var map={website:"Landing Page Starter (from ₹3,999)",software:"Business software and automation",app:"Mobile app (Android / iOS)",unsure:"Not sure yet, I need advice"};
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
      st.textContent=!okName?"Please enter your name.":!okPh?"Please enter a valid phone number, for example 9876543210.":!okD?"Please describe what you need (at least 10 characters).":"That email address does not look right.";
      st.scrollIntoView({block:"center",behavior:"smooth"});return null;
    }
    var feats=$$("input[name=ft]:checked",f).map(function(i){return i.value});
    var lines=["Hello Abhishek! New requirement from SiteBanao · Dhanvista. Abhishek Kumar:","",
      "Name: "+n.value.trim(),"Phone: "+ph.value.trim()];
    if(em.value.trim())lines.push("Email: "+em.value.trim());
    if($("#rb").value.trim())lines.push("Business: "+$("#rb").value.trim());
    lines.push("Service: "+$("#rs").value);
    if(feats.length)lines.push("Needs: "+feats.join(", "));
    lines.push("Requirement: "+d.value.trim());
    if($("#rr").value.trim())lines.push("Reference: "+$("#rr").value.trim());
    lines.push("","Please share the final plan, timeline and quote.");
    return {text:lines.join("\n"),subject:"New "+$("#rs").value+" — "+n.value.trim()};
  }
  function finish(mode,res){
    lastMsg=res.text;st.className="";st.textContent="";
    f.hidden=true;done.hidden=false;
    var wa=waLink(lastMsg),ml=mailLink(res.subject,lastMsg);
    $("#again").href=wa;var am=$("#againMail");if(am)am.href=ml;
    if(mode==="mail"){
      if(doneTitle)doneTitle.textContent="Press Send in your email app";
      if(doneBody)doneBody.innerHTML="Email opened addressed to <b>"+EMAIL+"</b>. Press <b>Send</b> there, or use WhatsApp below.";
      location.href=ml;
    }else{
      if(doneTitle)doneTitle.textContent="Press Send in WhatsApp";
      if(doneBody)doneBody.innerHTML="WhatsApp opened with your brief filled in. Press <b>Send</b> there, or use Email below.";
      window.open(wa,"_blank","noopener");
    }
    done.scrollIntoView({block:"start",behavior:"smooth"});
  }
  f.addEventListener("submit",function(e){e.preventDefault();var r=collect();if(r)finish("wa",r)});
  if(sendMail){sendMail.addEventListener("click",function(){var r=collect();if(r)finish("mail",r)})}
}

/* assistant chatbot */
var KB=[
 {id:"greet",k:/\b(hi|hii+|hello|hey|namaste|namaskar|good (morning|evening|afternoon))\b/,
  en:"Hi! I'm the SiteBanao assistant (Dhanvista. Abhishek Kumar). Ask me about our ₹3,999+ landing pages, live demos, packages, or how to order!",
  hi:"Namaste! Main SiteBanao (Dhanvista. Abhishek Kumar) ka assistant hoon. ₹3,999+ landing pages, live demos, packages ya order karne ke baare mein poochiye!"},
 {id:"price",k:/(\b(price|pricing|cost|charge|fee|rate|budget|quote|how much|kitna|paisa|kharcha|rupee|amount|kimat|daam|3999|3,999)\b|₹)/,
  en:"Colorful, custom landing pages start from ₹3,999 (one-time build). Multi-page sites, online stores, software & mobile apps are quoted transparently after reviewing your brief.",
  hi:"Colorful custom landing page ₹3,999 se start hota hai. Multi-page website, store, software aur mobile app ka exact quote aapki requirement dekhkar bataya jaata hai.",
  links:[["Book from ₹3,999","contact.html?service=website&note=I%20want%20a%20landing%20page%20from%20%E2%82%B93%2C999.#brief"]]},
 {id:"demo",k:/(demo|sample|example|portfolio|screenshot|preview|clinic|store|cafe|real estate|dikhao|dikha)/,
  en:"We have 4 colorful interactive demo websites you can click and test right now: AuraSmile Clinic, VerveThreads D2C Store, Masala & Roast Café, and SkylineNest Real Estate!",
  hi:"Hamare paas 4 live interactive demo websites hain jinhe aap abhi click karke test kar sakte hain: Clinic, D2C Store, Café aur Real Estate!",
  links:[["Explore Live Demos","work.html"]]},
 {id:"brand",k:/(sitebanao|dhanvista|abhishek|who|owner|founder|about|kaun)/,
  en:"SiteBanao is our landing page maker brand run by Dhanvista. Abhishek Kumar in New Delhi (sitebanao.info). You talk directly to the developer.",
  hi:"SiteBanao hamara landing page maker brand hai — Dhanvista. Abhishek Kumar (New Delhi, sitebanao.info). Seedha developer se baat hoti hai.",
  links:[["About","about.html"]]},
 {id:"services",k:/(service|package|offer|website|landing|software|erp|crm|app|android|ios|flutter|kya banate)/,
  en:"We specialize in colorful Landing Pages (from ₹3,999), plus Multi-Page Websites & Stores, Custom Business Software (ERP/CRM/Billing), and Android/iOS Mobile Apps.",
  hi:"Hum colorful Landing Pages (₹3,999 se) banate hain, saath hi Multi-page Websites/Stores, Business Software (ERP/CRM/Billing) aur Android/iOS Apps bhi.",
  links:[["See Packages","services.html"]]},
 {id:"contact",k:/(contact|phone|call|number|whatsapp|email|mail|reach|talk|baat|order|book)/,
  en:"Call or WhatsApp Abhishek on "+PHONE+", or email "+EMAIL+".",
  hi:"Abhishek ko "+PHONE+" par call ya WhatsApp karein, ya "+EMAIL+" par email bhejein.",
  links:[["WhatsApp",waLink("Hi Abhishek, I want to book a landing page from ₹3,999.")],["Email",mailLink()],["Order Form","contact.html#brief"]]},
 {id:"process",k:/(process|how|time|timeline|steps|kaise|kitne din)/,
  en:"1. Pick a demo vibe or share your brief.\n2. Free call with Abhishek.\n3. Live preview & revisions.\n4. Launch on your domain with HTTPS & SEO!",
  hi:"1. Demo pasand karein ya brief bhejein.\n2. Abhishek ke saath free call.\n3. Live preview aur changes.\n4. Domain, HTTPS aur SEO ke saath launch!",
  links:[["How it works","process.html"]]}
];
var FALLBACK={
 en:"Ask me about ₹3,999+ landing pages, live demos, packages, process, or contact details — or chat directly on WhatsApp!",
 hi:"₹3,999+ landing page, live demos, packages, process ya contact ke baare mein poochiye — ya seedha WhatsApp par baat karein!",
 links:[["WhatsApp",waLink("Hi Abhishek, I have a question.")],["Live Demos","work.html"]]
};
var HINGLISH=/\b(kya|kitna|kitne|kaise|kaun|kab|kahan|hai|hain|ho|karo|chahiye|batao|mujhe|mera|aap|banao|banwana|nahi|haan|paisa|kharcha|din|baat|dikhao)\b/;
var QUICK=[["Price? (₹3,999+)"],["Show Live Demos"],["How does it work?"],["Contact Abhishek"]];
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
box.id="chat";box.setAttribute("role","dialog");box.setAttribute("aria-label","SiteBanao assistant");
box.innerHTML='<div class="chat-head"><div><b>SiteBanao &middot; Dhanvista. Abhishek Kumar</b><small>Landing Pages from &#8377;3,999 &middot; Ask in English or Hinglish</small></div><button type="button" id="chatX" aria-label="Close chat">&#10005;</button></div>'+
 '<div id="msgs" role="log" aria-live="polite"></div><div class="quick" id="quick"></div>'+
 '<form class="chat-form" id="chatForm" autocomplete="off"><input type="text" id="chatIn" placeholder="Ask about ₹3,999+ pages or demos" aria-label="Your question" maxlength="200"><button type="submit">Send</button></form>';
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
  setTimeout(function(){tp.remove();var r=answer(text);addMsg("bot",r.text,r.links)},380);
}
QUICK.forEach(function(q){
  var b=document.createElement("button");b.type="button";b.textContent=q[0];
  b.addEventListener("click",function(){ask(q[0])});quick.appendChild(b);
});
function openChat(){
  setMenu(false);
  box.classList.add("open");btn.setAttribute("aria-expanded","true");
  if(sbg&&mqMob.matches)sbg.hidden=false;
  if(!started){started=true;addMsg("bot","Hi! Welcome to SiteBanao · Dhanvista. Abhishek Kumar.\nLanding pages start from ₹3,999! Want to see live demos or book yours?")}
  setTimeout(function(){if(!mqMob.matches)input.focus()},80);
}
function closeChat(){box.classList.remove("open");btn.setAttribute("aria-expanded","false");if(sbg&&!(dr&&dr.classList.contains("open")))sbg.hidden=true;if(!mqMob.matches)btn.focus()}
btn.addEventListener("click",function(){box.classList.contains("open")?closeChat():openChat()});
var mobCT=$("#mobChatTab");
if(mobCT){mobCT.addEventListener("click",function(){box.classList.contains("open")?closeChat():openChat()})}
$("#chatX").addEventListener("click",closeChat);
document.addEventListener("keydown",function(e){if(e.key==="Escape"){if(box.classList.contains("open"))closeChat();if(dr&&dr.classList.contains("open"))setMenu(false)}});
$("#chatForm").addEventListener("submit",function(e){e.preventDefault();var v=input.value;input.value="";ask(v)});
})();
