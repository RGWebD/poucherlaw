from b1 import *
from b2 import mailto
from b3 import icon, ROMAN
from areas import P, BY, W
from art import ART
CK=lambda key,items:f'''<div class="notepad cklist" data-key="{key}" data-r><ul class="checks">{''.join(f'<li><label><input type="checkbox" data-ck="{k}"><span class="ckbox" aria-hidden="true"></span><span>{t}</span></label></li>' for k,t in items)}</ul>
<div class="ck-foot"><p class="ck-count" aria-live="polite"><b data-ckn>0</b> of {len(items)} gathered</p><div class="ctas"><button type="button" class="btn ghost sm" data-print>Print my list</button><button type="button" class="btn ghost sm" data-ckclear>Clear</button></div></div></div>'''
REVIEW='<p class="review-note" role="note"><b>Draft for attorney review.</b> This page is general information written for this design preview. Allen L. Poucher, Jr. should review it before it is published. It is not legal advice, and every situation is different.</p>'
def va_extras():
    cards=''.join(f'<li class="bunt" data-r style="--i:{i}"><span class="bunt-top" aria-hidden="true"></span><p>{x}</p></li>' for i,x in enumerate(VA_LIST))
    stars=''.join(f'<circle cx="{60+(i%5)*20+(i//5)*10}" cy="{90-(i//5)*18}" r="3.2"/>' for i in range(12))
    return f'''<section class="sec va-sec"><div class="wrap">{sec_h("WHAT THE VA MAY COVER","Benefits families often don’t know about","For example, you may not know that the VA may pay for your:")}
<ul class="bunting">{cards}</ul>
<p class="va-close" data-r>“We encourage you to talk to us about whether you qualify for any of these. You have earned the right by serving your country.”</p></div></section>
<section class="sec mem-sec"><div class="wrap mem-in"><div class="mem-flag" aria-hidden="true"><svg viewBox="0 0 200 120"><path d="M10 110 L100 12 L190 110Z" fill="#1c3156"/><g fill="#f6f1e6">{stars}</g><path d="M10 110 L100 12 L190 110" fill="none" stroke="#c49a3a" stroke-width="4"/></svg></div>
<div data-r>{kicker("RIVERSIDE REMEMBERS")}<h2>Just down Riverside Avenue</h2>
<p>Memorial Park, a short way down Riverside Avenue from the office, was dedicated on Christmas Day, 1924, to honor the Floridians who died in World War I. Its bronze sculpture, <i>Life</i>, is by Charles Adrian Pillars, and the park was designed by the Olmsted Brothers.</p>
<p><a href="https://www.jacksonville.gov/departments/parks-and-recreation/jaxparks/all-parks/memorial-park" target="_blank" rel="noopener" class="more">More about Memorial Park ›</a></p></div></div></section>'''
def area_page(p):
    a=W[p['id']]; i=[x['id'] for x in P].index(p['id'])
    svc={"@type":"Service","@id":BASE+p['slug']+"#service","name":p['name'],"serviceType":p['name'],"description":p['desc'],"provider":{"@id":BASE+"#firm"},
         "areaServed":{"@type":"City","name":"Jacksonville, Florida"},"url":BASE+p['slug'],"audience":{"@type":"Audience","audienceType":", ".join(p['who'])}}
    faq_ld={"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q,ans in p['faq']]}
    if p['id']=='va':
        frame=gateframe([('memorial-park','Memorial Park on the St. Johns River in Riverside, with the bronze sculpture Life','MEMORIAL PARK · RIVERSIDE')],sign=p['plank'],label='Memorial Park, Riverside')
    else:
        frame=gateframe(p['plank'],sign=f'PATH {ROMAN[i]}',label=p['name'],art=ART[p['art']])
    sr=f"{p['name']} at Poucher Law, {ADDR}: general information on {p['name'].lower()} for families in Jacksonville, Florida."
    chips=''
    who=''.join(f'<li data-r style="--i:{k}"><span class="tick" aria-hidden="true"></span>{w}</li>' for k,w in enumerate(p['who']))
    sit=''.join(f'<li class="sitb {"l" if k%2 else "r"}" data-r style="--i:{k}"><span>“{s}”</span></li>' for k,s in enumerate(p['situations']))
    st=''.join(f'<li class="stone" style="--i:{k}"><span class="st-n" aria-hidden="true">{k+1}</span><h3>{t}</h3><p>{d}</p></li>' for k,(t,d) in enumerate(p['process']))
    n=len(p['process'])
    faq=''.join(f'<details class="faq"{" open" if k==0 else ""}><summary>{q}</summary><p>{ans}</p></details>' for k,(q,ans) in enumerate(p['faq']))
    rel=''.join(f'<li data-r style="--i:{k}"><a class="relc" href="{BY[r]["slug"]}"><span class="relg" aria-hidden="true">{icon(r)}</span><b>{BY[r]["name"]}</b><span>“{W[r][2]}”</span><em>Explore this path ›</em></a></li>' for k,r in enumerate(p['related']))
    words=f'''<aside class="words" data-r aria-label="Our approach">{kicker("OUR APPROACH")}<blockquote><p>{a[3]}</p></blockquote>
<h3 class="area-lh">This includes</h3><ul class="area-list">{''.join(f"<li>{x}</li>" for x in a[4])}</ul></aside>'''
    body=head(p['slug'],f"{p['title']} | {SHORT}",p['desc'],extra_ld=[svc,faq_ld],crumbs=[('','Home'),('practice-areas.html','Practice Areas'),(p['slug'],p['short'])])+header(p['slug'])
    body+=phero(p['slug'],p['plank'],p['h1'],sr,p['lead'],frame,p['short'],mid=('practice-areas.html','Practice Areas'),extra=chips)
    body+=f'''<section class="sec quiet"><div class="wrap ov-grid"><div data-r>{kicker("IN PLAIN LANGUAGE")}<h2>What {p['short'].lower() if p['id']!='ssd' else 'Social Security Disability'} means</h2>{''.join(f"<p class=ov>{x}</p>" for x in p['overview'])}</div>{words}</div></section>
<section class="sec"><div class="wrap who-grid"><div>{sec_h("WHO THIS PATH IS FOR","Who it helps")}<ul class="who">{who}</ul></div>
<div>{sec_h("SOUNDS LIKE YOU?","Common situations")}<ul class="sits">{sit}</ul></div></div></section>'''
    if p['id']=='va': body+=va_extras()
    body+=f'''<section class="sec path-sec"><div class="wrap">{sec_h("THE PATH, STEP BY STEP","How the process typically works","Every matter is different. This is the general shape of it.")}
<div class="path"><svg class="path-line" viewBox="0 0 1000 120" preserveAspectRatio="none" aria-hidden="true"><path d="M0 60 C 160 10, 320 110, 500 60 S 840 10, 1000 60" pathLength="1"/></svg><ol class="stones n{n}">{st}</ol></div></div></section>
<section class="sec quiet ck-sec" id="documents"><div class="wrap list-grid"><div data-r>{kicker("BRING YOUR LIST")}<h2>Documents to gather</h2>
<p>Bring what you have to your initial consultation. Missing something? Bring it anyway; the office can tell you what matters for your situation. Your list stays on this device only; nothing is sent anywhere.</p>
<div class="ctas">{btn_call('','Call to schedule')}</div></div>{CK(p['id'],p['docs'])}</div></section>
<section class="sec"><div class="wrap narrow">{sec_h("QUESTIONS AT THE GATE",f"{p['short']}: common questions")}{faq}<p class="gen">General information only, not legal advice. Laws and program rules change, and the right answer for your family depends on your own details.</p></div></section>
<section class="sec rel-sec"><div class="wrap">{sec_h("NEARBY PATHS","Related practice areas")}<ul class="rels">{rel}</ul>
<p class="center"><a class="more" href="practice-areas.html">See all seven practice areas ›</a></p></div></section>
{cta_band(p['cta'][0],p['cta'][1])}</main>'''+footer()
    return body
def redirect():
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved: VA Benefits Planning | {SHORT}</title><meta name="robots" content="noindex"><link rel="canonical" href="{BASE}va-benefits.html"><meta http-equiv="refresh" content="0; url=va-benefits.html"></head><body><p><a href="va-benefits.html">This page moved to VA Benefits Planning.</a></p></body></html>'''
