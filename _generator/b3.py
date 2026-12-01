from b1 import *
from b2 import mailto
IC={
'elder':'<path d="M24 6v6M14 14h20l-3 5H17zM16 19h16v20H16zM24 19v20M16 29h16M12 39h24l-2 4H14z"/>',
'estate':'<path d="M12 6h18l6 6v30H12zM30 6v6h6M17 20h14M17 26h14M17 32h8"/><circle cx="31" cy="36" r="4"/>',
'medicaid':'<path d="M6 24 24 9l18 15M11 21v20h26V21M24 26v10M19 31h10"/>',
'probate':'<circle cx="16" cy="24" r="7"/><path d="M23 24h19M36 24v6M41 24v4"/>',
'va':'<path d="M14 4h20v14l-10 6-10-6zM24 26l3.5 7 7.6 1-5.5 5.3 1.3 7.6L24 43.3l-6.9 3.6 1.3-7.6-5.5-5.3 7.6-1z"/>',
'realestate':'<path d="M5 26 24 10l19 16M10 22v19h28V22M19 41V30h10v11M14 18V8h5v6"/>',
'ssd':'<path d="M12 6h24v36H12zM17 14h14M17 20h14M17 26h9M20 34l3 3 7-7"/>',
}
def icon(k): return f'<svg class="ico" viewBox="0 0 48 48" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{IC[k]}</g></svg>'
ROMAN=['I','II','III','IV','V','VI','VII']
def practice():
    roster=''.join(f'<a href="#{a[0]}" class="rchip">{a[1]}</a>' for a in AREAS)
    arts=''
    for i,(aid,name,sit,words,items) in enumerate(AREAS):
        arts+=f'''<article class="area" id="{aid}" data-r><div class="area-gate" aria-hidden="true"><span class="ag-n">{ROMAN[i]}</span>{icon(aid)}</div>
<div class="area-body">{kicker("PATH "+ROMAN[i])}<h2>{name}</h2><p class="area-sit">Sounds like: “{sit}”</p>
<blockquote class="area-q"><p>{words}</p><footer>From their website</footer></blockquote>
<h3 class="area-lh">Listed under this area</h3><ul class="area-list">{''.join(f"<li>{x}</li>" for x in items)}</ul>
<div class="ctas">{btn_call('sm','Call about this')}<a class="btn ghost sm mail" href="{mailto(name)}">Ask for a call back</a></div></div></article>'''
    sr='Practice areas at Poucher Law: elder law and long term care planning, estate planning, Medicaid planning, probate and guardianship, VA benefits planning, real estate, and Social Security disability.'
    frame=gateframe([('gate-arch','The office’s arched gate on Riverside Avenue with its painted sign','SEVEN PATHS · ONE FRONT GATE')],hero=True,label='The office gate')
    return head('practice-areas.html',f'Practice Areas | Elder Law, Estate Planning, Medicaid, Probate | {SHORT}',
      f'Practice areas listed by {NAME}, Jacksonville: elder law and long term care planning, estate planning, Medicaid planning, probate and guardianship, VA benefits planning, real estate and Social Security disability.',
      crumbs=[('','Home'),('practice-areas.html','Practice Areas')])+header('practice-areas.html')+phero('practice-areas.html','PRACTICE AREAS','Seven paths, <em>one front gate.</em>',sr,LEAD,frame,'Practice Areas')+f'''
<section class="sec"><div class="wrap"><div class="roster" data-r><p class="rlab">Jump to a path</p>{roster}</div>
<p class="note-box" data-r><b>Please call to confirm.</b> These are the practice areas exactly as the office’s own website lists them. The descriptions are general information, not legal advice. Every situation is different, so call {PHONE} to confirm the office handles yours.</p>
<div class="areas">{arts}</div></div></section>
{cta_band("Not sure which path is yours? Call and ask.","A short phone call is the quickest way to find out where your question fits.")}</main>'''+footer()
def veterans():
    cards=''.join(f'<li class="bunt" data-r style="--i:{i}"><span class="bunt-top" aria-hidden="true"></span><p>{x}</p></li>' for i,x in enumerate(VA_LIST))
    sr='VA benefits planning for veterans, surviving spouses and their families at Poucher Law in Riverside, Jacksonville.'
    frame=gateframe([('memorial-park','Memorial Park on the St. Johns River in Riverside, with the bronze sculpture Life','MEMORIAL PARK · RIVERSIDE')],sign='MEMORIAL PARK<br>RIVERSIDE',hero=True,label='Memorial Park, Riverside')
    return head('veterans.html',f'Veterans & VA Benefits Planning | {SHORT}, Jacksonville FL',
      f'VA benefits planning for veterans, surviving spouses and their families at {NAME}, 2257 Riverside Ave, Jacksonville. Call {PHONE}.',
      crumbs=[('','Home'),('veterans.html','Veterans')])+header('veterans.html')+phero('veterans.html','FOR VETERANS & FAMILIES','You’ve earned it. <em>Let’s sort it out together.</em>',sr,
      '“Many of those who risked their lives for our country, and even those who served but didn’t see the battlefield, are not getting all of the benefits they are entitled to. We will help you sort it out.”',frame,'Veterans')+f'''
<section class="sec va-sec"><div class="wrap">{sec_h("WHAT THE VA MAY COVER","Benefits families often don’t know about","In the office’s words: “For example, you may not know that the VA may pay for your:”")}
<ul class="bunting">{cards}</ul>
<p class="va-close" data-r>“We encourage you to talk to us about whether you qualify for any of these. You have earned the right by serving your country.” <span class="chip">From their website</span></p>
<p class="gen">General information, not legal advice. Whether a benefit applies depends on the VA’s rules and your own service and family situation.</p></div></section>
<section class="sec mem-sec"><div class="wrap mem-in"><div class="mem-flag" aria-hidden="true"><svg viewBox="0 0 200 120"><path d="M10 110 L100 12 L190 110Z" fill="#1c3156"/><g fill="#f6f1e6">{''.join(f'<circle cx="{60+ (i%5)*20 + (i//5)*10}" cy="{90-(i//5)*18}" r="3.2"/>' for i in range(12))}</g><path d="M10 110 L100 12 L190 110" fill="none" stroke="#c49a3a" stroke-width="4"/></svg></div>
<div data-r>{kicker("RIVERSIDE REMEMBERS")}<h2>Just down Riverside Avenue</h2>
<p>Down Riverside Avenue, Memorial Park was dedicated on Christmas Day, 1924, to honor the Floridians who died in World War I. Its bronze sculpture, <i>Life</i>, is by Charles Adrian Pillars, and the park was designed by the Olmsted Brothers. The photo above is from the office’s own Google listing.</p>
<p class="src">Park history: <a href="https://www.jacksonville.gov/departments/parks-and-recreation/jaxparks/all-parks/memorial-park" target="_blank" rel="noopener">City of Jacksonville, Memorial Park</a></p></div></div></section>
{cta_band("Served our country? Let’s talk it through.","Veterans, surviving spouses and their families: call to schedule your initial consultation.")}</main>'''+footer()
