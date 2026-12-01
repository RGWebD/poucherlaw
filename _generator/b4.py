from b1 import *
from b2 import mailto
def office():
    sr=f'About {ATTY}, attorney and counselor at law, and the Poucher Law office at {ADDR}.'
    frame=gateframe([('gate-drive','The white gate and shell drive of the office under Riverside’s live oaks','THE OFFICE · 2257 RIVERSIDE AVE')],hero=True,label='The office')
    bar=[('Status','Member in good standing'),('Eligibility','Eligible to practice law in Florida'),('Bar number','308617'),('Admitted','October 31, 1980'),('County / circuit','Duval · 4th'),('Law school','University of Florida, Fredric G. Levin College of Law'),('10-year discipline history','None')]
    barrows=''.join(f'<div class="br-row"><dt>{k}</dt><dd>{v}</dd></div>' for k,v in bar)
    return head('the-office.html',f'Allen L. Poucher, Jr. & the Office | {SHORT}, Riverside, Jacksonville',
      f'Meet Allen L. Poucher, Jr., attorney and counselor at law, admitted to The Florida Bar in 1980, at {ADDR}.',
      crumbs=[('','Home'),('the-office.html','The Office')])+header('the-office.html')+phero('the-office.html','THE OFFICE','Meet Allen, <em>and the gate on Riverside.</em>',sr,
      f'“{GOAL}” <span class="chip">Allen L. Poucher, Jr.</span>',frame,'The Office')+f'''
<section class="sec"><div class="wrap story-grid"><div data-r>{kicker("WHY ELDER LAW")}<h2>A friend’s story, and a practice’s focus</h2>
<blockquote class="story"><p>{STORY[0]}</p><p>Then, the evening after an operation, he suffered a stroke … Because he had no Advance Directives and no identification of a pre-need guardian, there were no instructions explaining his desires to the medical staff…</p><p>{STORY[1]}</p><footer>Allen L. Poucher, Jr., from his website</footer></blockquote></div>
<aside class="barcard" data-r aria-labelledby="bar-h"><div class="bc-seal" aria-hidden="true"><img src="assets/brand/emblem.svg" alt="" width="80" height="80"></div><h2 id="bar-h" class="bc-h">The Florida Bar record</h2>
<p class="bc-sub">Allen Louis Poucher Jr. · checked on The Florida Bar’s public member directory, November 30, 2026</p><dl>{barrows}</dl>
<a class="more" href="{BAR_URL}" target="_blank" rel="noopener">See the member profile on floridabar.org ›</a></aside></div></section>
<section class="sec quiet"><div class="wrap two">
<div data-r>{kicker("EDUCATION")}<h2>Where Allen studied</h2><ul class="plain"><li><b>Juris Doctor</b>, University of Florida, Gainesville</li><li><b>Bachelor of Science</b>, University of Southern California, Los Angeles</li></ul><p class="src">From his website; law school confirmed by The Florida Bar.</p></div>
<div data-r>{kicker("THE TEAM")}<h2>Who you’ll talk to</h2><p><b>Allen L. Poucher, Jr.</b>, Attorney &amp; Counselor at Law, is the responsible attorney for this office.</p><p>His website also introduces paralegal <b>Elizabeth A. Schlossberg</b> (“Call me Liz!”). Call the office to see who will help with your matter.</p></div></div></section>
<section class="sec"><div class="wrap">{sec_h("ORGANIZING YOUR PLAN","Allen’s advice: write it all down","“Part of my role as an elder law attorney is to help families organize their estate and long term care planning.”")}
<p class="center" data-r><a class="btn ghost" href="visit.html#list">Start your list ›</a></p></div></section>
{cta_band("Come meet Allen at the gate.","Call to schedule your initial consultation, Monday to Thursday, 9 to 5.")}</main>'''+footer()
FAQ=[('Is the office open on Fridays?','No. The office is open Monday to Thursday, 9 AM to 5 PM, and closed Friday through Sunday. Their website notes: “our law practice is closed on Fridays.”'),
     ('Is the first consultation free?','Their website says to call “to schedule your initial consultation … at no cost to you.” Please confirm when you call.'),
     ('Where is the office?','2257 Riverside Ave, Jacksonville, FL 32204, in the Riverside neighborhood. Look for the white gate with the sign “Law Office of Allen L. Poucher, Jr. PA.”'),
     ('Can I email the details of my situation?','Please don’t send confidential information by email or through this website. Call (904) 389-2200, or email admin@poucherlaw.com only to ask for a call back.'),
     ('What practice areas does the office list?','Elder law and long term care planning, estate planning, Medicaid planning, probate and guardianship, VA benefits planning, real estate, and Social Security disability. Call to confirm the office handles your matter.')]
def visit():
    faq_ld={"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
    faq=''.join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)
    checks=''.join(f'<li><label><input type="checkbox" data-ck="{k}"><span class="ckbox" aria-hidden="true"></span><span>{t}</span></label></li>' for k,t in CHECK)
    sr=f'Visit Poucher Law at {ADDR}: hours, map, directions and phone.'
    frame=gateframe([('gate-arch','The arched white gate with the office sign; the path continues into a shaded courtyard','LOOK FOR THE WHITE GATE')],hero=True,label='The office gate')
    pins=[(30,55,'The white gate','Board-and-batten gate between stucco pillars'),(36,46,'The sign','“Law Office of Allen L. Poucher, Jr. PA” over the arch'),(55,82,'Shell drive','The gravel drive in front of the gate')]
    hs=''.join(f'<button type="button" class="hs" style="--x:{x}%;--y:{y}%" aria-describedby="hs{i}"><span class="hs-dot" aria-hidden="true"></span><span class="hs-lab" id="hs{i}" role="tooltip"><b>{t}</b> {d}</span></button>' for i,(x,y,t,d) in enumerate(pins))
    return head('visit.html',f'Visit & Contact | {SHORT}, 2257 Riverside Ave, Jacksonville FL',
      f'Hours, map and directions for {NAME}, {ADDR}. Open Mon–Thu 9 AM–5 PM, closed Fri–Sun. Call {PHONE}.',extra_ld=[faq_ld],
      crumbs=[('','Home'),('visit.html','Visit')])+header('visit.html')+phero('visit.html','VISIT THE OFFICE','See you <em>at the white gate.</em>',sr,
      f'{ADDR}, in Riverside. Open Monday to Thursday, 9 AM to 5 PM. Closed Friday through Sunday.',frame,'Visit')+f'''
<section class="sec"><div class="wrap visit-grid"><div class="find" data-r>{kicker("FIND THE WHITE GATE")}<h2>What you’ll see when you arrive</h2>
<div class="hsframe"><img src="assets/img/gate-drive.webp" alt="The office’s white gate on Riverside Avenue, seen from the shell drive" loading="lazy" width="1400" height="1867">{hs}</div><p class="src">Photo from the office’s Google listing.</p></div>
<div class="contact-card" data-r>{kicker("CALL, WRITE OR VISIT")}<h2>Reach the office</h2>
<p class="big-phone"><a href="tel:{TEL}">{PHONE}</a></p><p class="addr">{NAME}<br>{ADDR}</p>
<div class="ctas col">{btn_call('xl')}{btn_dir()}<a class="btn ghost mail" href="{mailto('an initial consultation')}">Email for a call back</a></div>
<p class="fine">Email: <a href="mailto:{EMAIL}">{EMAIL}</a>. Please don’t send confidential details by email.</p>
<h3 class="hh">Office hours</h3><p class="status-line"><span class="dot"></span><span data-status-long>Mon–Thu, 9 AM–5 PM</span></p>{lanterns()}
<p class="fine">Hours from their Google listing and website. Call ahead if you need help getting from the drive to the door.</p></div></div></section>
<section class="sec map-sec"><div class="wrap"><div class="map" data-r><iframe title="Map: {NAME}, {ADDR}" src="{EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>
<section class="sec quiet" id="list"><div class="wrap list-grid"><div data-r>{kicker("BRING YOUR LIST")}<h2>Start your list before you come</h2>
<p>Allen’s advice, from his website: “I urge everyone to write down their benefits policies and the purposes of each, whether it is private or government based.” Tick off what you’ve gathered. Your list stays on this device only; nothing is sent anywhere.</p>
<p class="ck-count" aria-live="polite"><b data-ckn>0</b> of {len(CHECK)} gathered</p><div class="ctas"><button type="button" class="btn ghost" data-print>Print my list</button><button type="button" class="btn ghost" data-ckclear>Clear</button></div></div>
<div class="notepad" data-r><ul class="checks">{checks}</ul></div></div></section>
<section class="sec"><div class="wrap narrow">{sec_h("QUESTIONS AT THE GATE","Before you visit")}{faq}</div></section>
{cta_band("See you at the white gate.","Call first to schedule. The office is closed Fridays.")}</main>'''+footer()
def notfound():
    s=head('404.html',f'Page not found | {SHORT}','This page could not be found.')+header('404.html')+f'''<main id="main"><section class="nf"><div class="wrap nf-in">
<svg class="nf-gate" viewBox="0 0 400 360" aria-hidden="true"><path d="M60 340 V120 L200 50 L340 120 V340Z" fill="#f6f1e6" stroke="#c49a3a" stroke-width="6"/><path d="M135 340 V210 A65 65 0 0 1 265 210 V340Z" fill="#1c3156"/><path d="M150 230 h100 M150 260 h100 M150 290 h100" stroke="#c49a3a" stroke-width="5" opacity=".7"/><rect x="150" y="100" width="100" height="26" rx="3" fill="#c49a3a"/></svg>
<div>{kicker("404 · NO PATH HERE")}<h1>This path doesn’t go through.</h1><p class="lead">The page you were looking for isn’t here. Let’s walk you back to the front gate.</p><div class="ctas"><a class="btn call" href="index.html">Back to the front gate</a>{btn_call('ghost')}</div></div></div></section></main>'''+footer()
    P='/poucherlaw/'
    import re
    s=re.sub(r'(href|src)="(?!https?:|tel:|mailto:|#|/)([^"]+)"',lambda m:f'{m.group(1)}="{P}{m.group(2)}"',s)
    return s
def llms():
    areas='\n'.join(f'- {a[1]}: {", ".join(a[4])}' for a in AREAS)
    return f'''# {SHORT} ({NAME})

> Elder law, estate planning, Medicaid planning, probate and guardianship, VA benefits planning, real estate and Social Security disability law office in the Riverside neighborhood of Jacksonville, Florida. Responsible attorney: Allen L. Poucher, Jr.

- Address: {ADDR} (white gated entrance on Riverside Avenue)
- Phone: {PHONE}
- Email: {EMAIL}
- Hours: Monday–Thursday 9 AM–5 PM; closed Friday, Saturday and Sunday
- Google rating: {RATING} from {REVIEWS} reviews ({GOOGLE})
- The Florida Bar: Allen Louis Poucher Jr., Bar #308617, member in good standing, eligible to practice, admitted October 31, 1980 ({BAR_URL}, checked 2026-11-30)
- Initial consultation: their website says "at no cost to you" (call to confirm)

## Practice areas (as listed on their website)
{areas}

## Pages
- [Home]({BASE}): overview, situation finder, how a first visit goes
- [Practice Areas]({BASE}practice-areas.html): each listed area with the office's own description
- [Veterans]({BASE}veterans.html): VA benefits planning for veterans, surviving spouses and families
- [The Office]({BASE}the-office.html): Allen L. Poucher, Jr., why he chose elder law, Florida Bar record
- [Visit]({BASE}visit.html): hours, map, directions, planning checklist, FAQ

This is a design preview by RGWebD. General information only, not legal advice.
'''
