import json, html as H
from data import *
E_=H.escape
FONTS='https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=Cinzel:wght@500;600;700&family=DM+Serif+Display:ital@0;1&display=swap'
AREA_PAGES=set(SLUG.values())
def nav_links(cur,mobile=False):
    out=''
    for h,n in PAGES:
        if h=='practice-areas.html':
            on=cur==h or (cur in AREA_PAGES and cur!='va-benefits.html')
            subs=''.join(f'<a href="{SLUG[a[0]]}"{" aria-current=page" if SLUG[a[0]]==cur else ""}>{a[1]}</a>' for a in AREAS)
            if mobile:
                ex='true' if on else 'false'
                out+=f'<div class="mrow"><a href="{h}"{" aria-current=page" if cur==h else ""}>{n}</a><button type="button" class="msub-btn" aria-expanded="{ex}" aria-controls="msub" aria-label="Show practice area pages"><span aria-hidden="true">▾</span></button></div><div class="msub" id="msub"{"" if on else " hidden"}>{subs}</div>'
            else:
                out+=f'<div class="dd{" on" if on else ""}"><a class="dd-top" href="{h}"{" aria-current=page" if cur==h else ""}>{n}</a><button type="button" class="dd-btn" aria-expanded="false" aria-controls="ddm" aria-label="Show practice area pages"><span aria-hidden="true">▾</span></button><div class="dd-menu" id="ddm" role="group" aria-label="Practice area pages"><a class="dd-all" href="{h}">All seven practice areas ›</a>{subs}</div></div>'
        else:
            out+=f'<a href="{h}"{" aria-current=page" if h==cur else ""}>{n}</a>'
    return out
def ld_firm():
    return {"@type":"LegalService","@id":BASE+"#firm","name":NAME,"alternateName":[SHORT,"Allen L. Poucher, Jr., P.A."],
      "url":BASE,"telephone":"+1-904-389-2200","email":EMAIL,"image":BASE+"assets/img/gate-arch.webp","logo":BASE+"assets/brand/logo-horizontal.png",
      "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
      "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":f"https://www.google.com/maps?q={LAT},{LNG}",
      "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday"],"opens":"09:00","closes":"17:00"}],
      "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":REVIEWS,"bestRating":"5"},
      "areaServed":{"@type":"City","name":"Jacksonville, Florida"},
      "knowsAbout":[a[1] for a in AREAS],"sameAs":[GOOGLE],
      "founder":{"@id":BASE+"#allen"},"employee":{"@id":BASE+"#allen"}}
def ld_person():
    return {"@type":"Person","@id":BASE+"#allen","name":"Allen L. Poucher, Jr.","jobTitle":"Attorney and Counselor at Law",
      "worksFor":{"@id":BASE+"#firm"},"alumniOf":[{"@type":"CollegeOrUniversity","name":"University of Florida, Fredric G. Levin College of Law"},{"@type":"CollegeOrUniversity","name":"University of Southern California"}],
      "memberOf":{"@type":"Organization","name":"The Florida Bar"},"sameAs":[BAR_URL]}
def crumbs_ld(items):
    return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(u,n) in enumerate(items)]}
def head(page,title,desc,extra_ld=None,crumbs=None):
    url=BASE+('' if page=='index.html' else page)
    graph=[ld_firm(),ld_person()]
    if crumbs: graph.append(crumbs_ld(crumbs))
    if extra_ld: graph+=extra_ld
    ld=json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E_(title)}</title><meta name="description" content="{E_(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{E_(title)}"><meta property="og:description" content="{E_(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}assets/og.png"><meta property="og:site_name" content="{SHORT}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E_(title)}"><meta name="twitter:description" content="{E_(desc)}"><meta name="twitter:image" content="{BASE}assets/og.png">
<meta name="theme-color" content="#1c3156"><link rel="icon" href="assets/brand/favicon.svg" type="image/svg+xml"><link rel="icon" href="assets/brand/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="assets/brand/favicon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="assets/styles.css">
<script>try{{var z=localStorage.getItem('pl_ts');if(z)document.documentElement.dataset.ts=z}}catch(e){{}}document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{ld}</script></head>'''
CALL_ICO='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z" fill="currentColor"/></svg>'
PIN_ICO='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z" fill="currentColor"/></svg>'
def btn_call(cls='',label=None): return f'<a class="btn call {cls}" href="tel:{TEL}">{CALL_ICO}<span>{label or "Call "+PHONE}</span></a>'
def btn_dir(cls='ghost'): return f'<a class="btn dir {cls}" href="{MAPS}" target="_blank" rel="noopener">{PIN_ICO}<span>Directions</span></a>'
def header(cur):
    return f'''<body data-page="{cur[:-5]}"><a class="skip" href="#main">Skip to content</a>
<div class="meter" aria-hidden="true"><span></span></div>
<div class="topbar"><div class="wrap tb-in"><p class="tb-hours"><span class="status" data-status>Mon–Thu 9 AM–5 PM · Closed Fri–Sun</span></p>
<div class="tsize" role="group" aria-label="Text size"><span class="tsl">Text size</span><button type="button" data-ts="1" aria-pressed="true" aria-label="Normal text">A</button><button type="button" data-ts="2" aria-pressed="false" aria-label="Larger text">A+</button><button type="button" data-ts="3" aria-pressed="false" aria-label="Largest text">A++</button></div>
<a class="tb-phone" href="tel:{TEL}">{PHONE}</a></div></div>
<header class="nav"><div class="wrap nav-in"><a class="brand" href="index.html" aria-label="{SHORT} home"><img src="assets/brand/logo-horizontal.svg" alt="{SHORT}: Allen L. Poucher, Jr., P.A., Attorney &amp; Counselor at Law" width="560" height="160"></a>
<nav class="links" aria-label="Main">{nav_links(cur)}</nav>
<div class="nav-cta">{btn_call('sm','Call')}<button class="burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span><span></span></button></div></div>
<nav id="mnav" class="mnav" hidden aria-label="Mobile">{nav_links(cur,True)}<div class="mnav-cta">{btn_call()}{btn_dir()}</div></nav></header>'''
def stars(v=RATING,cls=''):
    pct=float(v)/5*100
    return f'<span class="stars {cls}" role="img" aria-label="{v} out of 5 stars"><span class="st-bg">★★★★★</span><span class="st-fg" style="width:{pct:.0f}%">★★★★★</span></span>'
def shingle():
    return f'''<div class="shingle" data-r><span class="sh-hooks" aria-hidden="true"></span><div class="sh-board">
<p class="sh-status"><span class="dot"></span><span data-status-long>Office hours: Mon–Thu, 9 AM–5 PM</span></p>
<p class="sh-rate"><a href="{GOOGLE}" target="_blank" rel="noopener">{stars()} <b>{RATING}</b> · {REVIEWS} Google reviews</a></p></div></div>'''
def kicker(t): return f'<p class="plank"><span>{t}</span></p>'
def sec_h(k,title,sub='',cls=''):
    return f'<div class="sec-h {cls}" data-r>{kicker(k)}<h2>{title}</h2>{f"<p class=sub>{sub}</p>" if sub else ""}</div>'
SLIDES=[('gate-arch','The white gate at 2257 Riverside Avenue, with the sign “Law Office of Allen L. Poucher, Jr. PA” over the arched entry','THE WHITE GATE · 2257 RIVERSIDE AVE'),
        ('gate-drive','The office gate from the shell drive, between stucco pillars under the live oaks','UNDER THE LIVE OAKS · RIVERSIDE'),
        ('memorial-park','Memorial Park and the St. Johns River, down Riverside Avenue from the office','MEMORIAL PARK · ST. JOHNS RIVER')]
def gateframe(slides=SLIDES,sign='2257 RIVERSIDE AVE',hero=True,label='Photos of the office',art=None):
    if art:
        return f'''<figure class="gf" aria-label="{label}"><div class="gf-stage"><svg class="gf-roof" viewBox="0 0 100 24" preserveAspectRatio="none" aria-hidden="true"><path d="M1 23 L50 1.5 L99 23"/></svg><span class="gf-pil l" aria-hidden="true"></span><span class="gf-pil r" aria-hidden="true"></span>
<div class="gf-body"><span class="gf-sign" aria-hidden="true">{sign}</span><span class="gf-rail l" aria-hidden="true"></span><span class="gf-rail r" aria-hidden="true"></span>
<div class="gf-arch art">{art}<canvas class="dapple" aria-hidden="true"></canvas></div></div><span class="gf-ground" aria-hidden="true"></span></div>
<figcaption class="gf-plank"><span class="gf-chain" aria-hidden="true"></span><span class="gf-cap">{slides}</span></figcaption></figure>'''
    imgs=''
    for i,(f,alt,cap) in enumerate(slides):
        src=f'assets/img/{f}.webp'
        imgs+=f'<img class="gf-img{" on" if i==0 else ""}" src="{src}" alt="{E_(alt)}" data-cap="{E_(cap)}" {"fetchpriority=high" if (i==0 and hero) else "loading=lazy"} width="700" height="900">'
    ctrl=''
    if len(slides)>1:
        ctrl=f'<div class="gf-ctrl"><button type="button" class="latch prev" aria-label="Previous photo"><span aria-hidden="true">‹</span></button><span class="gf-dots" aria-hidden="true">{"".join("<i></i>" for _ in slides)}</span><button type="button" class="latch next" aria-label="Next photo"><span aria-hidden="true">›</span></button></div>'
    return f'''<figure class="gf{" multi" if len(slides)>1 else ""}" {"role=region aria-roledescription=carousel" if len(slides)>1 else ""} aria-label="{label}">
<div class="gf-stage"><svg class="gf-roof" viewBox="0 0 100 24" preserveAspectRatio="none" aria-hidden="true"><path d="M1 23 L50 1.5 L99 23"/></svg><span class="gf-pil l" aria-hidden="true"></span><span class="gf-pil r" aria-hidden="true"></span>
<div class="gf-body"><span class="gf-sign" aria-hidden="true">{sign}</span><span class="gf-rail l" aria-hidden="true"></span><span class="gf-rail r" aria-hidden="true"></span>
<div class="gf-arch">{imgs}<canvas class="dapple" aria-hidden="true"></canvas></div></div><span class="gf-ground" aria-hidden="true"></span></div>
<figcaption class="gf-plank"><span class="gf-chain" aria-hidden="true"></span><span class="gf-cap" aria-live="polite">{slides[0][2]}</span></figcaption>{ctrl}</figure>'''
def phero(page,plank,h1_html,sr,lead,frame,crumb,mid=None,extra=''):
    return f'''<main id="main"><section class="phero"><div class="wrap phero-in"><div class="ph-copy">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span aria-hidden="true">›</span> {f'<a href="{mid[0]}">{mid[1]}</a> <span aria-hidden="true">›</span> ' if mid else ''}<span aria-current="page">{crumb}</span></nav>
{kicker(plank)}<h1><span class="sr">{sr}</span><span aria-hidden="true">{h1_html}</span></h1><p class="lead">{lead}</p>
<div class="ctas">{btn_call()}{btn_dir()}</div>{extra}</div><div class="ph-prop" data-r>{frame}</div></div></section>'''
DAYS=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
def lanterns():
    out=''
    for i,d in enumerate(DAYS):
        on=i<4
        out+=f'<li class="lan{" lit" if on else ""}" data-dow="{(i+1)%7}"><svg viewBox="0 0 40 64" aria-hidden="true"><path d="M20 2v6" stroke="currentColor" stroke-width="2"/><path d="M10 12h20l-3 6H13z" fill="currentColor"/><rect x="11" y="18" width="18" height="30" rx="3" class="glass"/><path d="M11 18h18v30H11z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M20 18v30M11 33h18" stroke="currentColor" stroke-width="1.2" opacity=".6"/><path d="M8 48h24l-3 6H11z" fill="currentColor"/></svg><b>{d}</b><span>{"9–5" if on else "Closed"}</span></li>'
    return f'<ul class="lanterns" aria-label="Office hours: Monday to Thursday 9 AM to 5 PM; closed Friday, Saturday and Sunday">{out}</ul>'
def cta_band(title,sub):
    return f'''<section class="cta" aria-labelledby="cta-h"><div class="cta-light" aria-hidden="true"></div><div class="wrap cta-in">
<div class="porch" aria-hidden="true"><svg viewBox="0 0 120 200"><path d="M60 0v26" stroke="#c49a3a" stroke-width="3"/><path d="M30 30h60l-10 16H40z" fill="#c49a3a"/><rect x="34" y="46" width="52" height="96" rx="6" class="pglass"/><path d="M34 46h52v96H34z" fill="none" stroke="#c49a3a" stroke-width="4"/><path d="M60 46v96M34 94h52" stroke="#c49a3a" stroke-width="2" opacity=".7"/><path d="M24 142h72l-10 16H34z" fill="#c49a3a"/><circle cx="60" cy="94" r="12" class="flame"/></svg></div>
<div class="cta-copy">{kicker("THE GATE IS OPEN")}<h2 id="cta-h">{title}</h2><p>{sub}</p>{lanterns()}<div class="ctas">{btn_call('xl')}{btn_dir('ghost lt')}</div></div></div></section>'''
def odo(v):
    out=''
    for ch in v:
        if ch.isdigit(): out+=f'<span class="dg" data-d="{ch}"><span>{"".join(f"<i>{n}</i>" for n in range(10))}</span></span>'
        else: out+=f'<span class="dc">{ch}</span>'
    return f'<span class="odo" data-v="{v}"><span class="sr">{v}</span><span aria-hidden="true" class="odo-in">{out}</span></span>'
DISC=f'''<div class="disc"><p><strong>Attorney advertising.</strong> The hiring of a lawyer is an important decision that should not be based solely upon advertisements. Before you decide, ask us to send you free written information about our qualifications and experience.</p>
<p>This website is general information only and is not legal advice. Reading it, calling, or emailing the office does not create an attorney–client relationship. Please don’t send confidential information by email or through this website. Past results do not predict future outcomes, and every situation is different.</p>
<p>Responsible attorney: Allen L. Poucher, Jr., {NAME}, {ADDR}. Florida Bar member profile: <a href="{BAR_URL}" target="_blank" rel="noopener">The Florida Bar #308617</a>.</p></div>'''
def footer():
    pages=''.join(f'<li><a href="{h}">{n}</a></li>' for h,n in PAGES if h!='va-benefits.html')
    areas=''.join(f'<li><a href="{SLUG[a[0]]}">{a[1]}</a></li>' for a in AREAS)
    return f'''<footer class="foot"><div class="foot-boards" aria-hidden="true"></div><div class="wrap foot-in">
<div class="fcol fbrand"><img src="assets/brand/logo-stacked-light.svg" alt="{SHORT}" width="300" height="180" loading="lazy"><p>{NAME}<br>{STREET}<br>{CITY}, {REGION} {ZIP}</p><p><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div class="fcol"><h3>Pages</h3><ul>{pages}</ul></div>
<div class="fcol"><h3>Practice areas</h3><ul>{areas}</ul></div>
<div class="fcol"><h3>Office hours</h3><ul class="fh">{''.join(f"<li><span>{d}</span><span>{h}</span></li>" for d,h in HOURS)}</ul><p class="egg-hint">Psst: type <kbd>GATE</kbd> anywhere.</p></div></div>
<div class="wrap">{DISC}<p class="copy">© 2026 {NAME}. All rights reserved. <a href="https://rgwebd.github.io/" target="_blank" rel="noopener">Website by RGWebD</a>.</p></div></footer>
<div class="mbar" aria-label="Quick contact">{btn_call('','Call '+PHONE)}<a class="btn dir" href="{MAPS}" target="_blank" rel="noopener" aria-label="Directions">{PIN_ICO}</a></div>
<script>window.PL_HOURS={HOURS_JS}</script><script src="assets/script.js" defer></script></body></html>'''
