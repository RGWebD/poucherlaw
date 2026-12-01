from b1 import *
from urllib.parse import quote
def mailto(area):
    subj=f'Call-back request: {area}'
    body=(f'Hello, please call me back to schedule an initial consultation about {area}.\n\nName:\nBest phone number:\nBest time to reach me:\n\n'
          '(I understand I should not include confidential details in this email.)')
    return f'mailto:{EMAIL}?subject={quote(subj)}&body={quote(body)}'
def fingerpost():
    tabs=''; panels=''
    for i,(aid,name,sit,words,items) in enumerate(AREAS):
        side='l' if i%2 else 'r'
        tabs+=f'<button type="button" role="tab" class="board {side}" id="fpt-{aid}" aria-controls="fpp-{aid}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}" style="--i:{i}"><span>{sit}</span></button>'
        chip='From their website'
        panels+=f'''<div class="fpp" role="tabpanel" id="fpp-{aid}" aria-labelledby="fpt-{aid}" tabindex="0"{"" if i==0 else " hidden"}>
<p class="fpp-to">This way to</p><h3 class="fpp-area">{name}</h3><p class="fpp-q">{words}</p>
<ul class="fpp-list">{''.join(f"<li>{x}</li>" for x in items)}</ul><p class="fpp-note">Every family’s situation is different. A short call is the quickest way to know where yours fits.</p>
<div class="ctas">{btn_call('', 'Call about this')}<a class="btn ghost mail" href="{mailto(name)}">Ask for a call back</a></div>
<a class="more" href="{SLUG[aid]}">Explore {name} ›</a></div>'''
    return f'''<section class="sec fp-sec" id="which-way"><div class="wrap">
{sec_h("WHICH WAY?","Not sure where to start? Pick the sign that sounds like you.","Every visit starts with a question. Choose the one closest to yours and we’ll point you down the right path.")}
<div class="fp"><div class="fp-postwrap"><span class="fp-cap" aria-hidden="true"></span><span class="fp-post" aria-hidden="true"></span>
<div class="fp-boards" role="tablist" aria-label="Choose your situation" aria-orientation="vertical">{tabs}</div><span class="fp-gravel" aria-hidden="true"></span></div>
<div class="fp-panels">{panels}<nav class="allpaths" aria-label="All practice areas"><p class="rlab">All seven paths</p>{''.join(f'<a class="rchip" href="{SLUG[a[0]]}">{a[1]}</a>' for a in AREAS)}</nav><p class="gen">General information, not legal advice. The call-back email opens your own mail app; please don’t include confidential details.</p></div></div></div></section>'''
STEPS=[('Call to schedule','Call us at 904-389-2200 to schedule your initial consultation, at no cost to you.',''),
       ('Talk it through','At Poucher Law, we work closely with clients to help them find the answers they need.',''),
       ('Shape a family plan','“…identify and implement a family plan for you tailored to address you or your family’s particular circumstances.”','Allen L. Poucher, Jr.'),
       ('Write it down','“Start with a list of your assets, then your liabilities. By doing this, you can be proactive rather than reactive…”','Allen L. Poucher, Jr.')]
def path():
    st=''.join(f'<li class="stone" style="--i:{i}"><span class="st-n" aria-hidden="true">{i+1}</span><h3>{t}</h3><p>{q}</p>{f'<p class="src">{s}</p>' if s else ''}</li>' for i,(t,q,s) in enumerate(STEPS))
    return f'''<section class="sec path-sec" id="path"><div class="wrap">{sec_h("THE PATH TO A PLAN","How a first visit goes","Four calm steps, from the first call to a plan in hand.")}
<div class="path"><svg class="path-line" viewBox="0 0 1000 120" preserveAspectRatio="none" aria-hidden="true"><path d="M0 60 C 160 10, 320 110, 500 60 S 840 10, 1000 60" pathLength="1"/></svg><ol class="stones">{st}</ol></div>
<p class="path-more"><a href="visit.html#list">Start your list before you come ›</a></p></div></section>'''
PLAQ=[('1980','Admitted to The Florida Bar','Oct. 31, 1980 · The Florida Bar'),('4.4','Google rating','From 20 reviews'),('20','Google reviews','And counting'),('7','Practice areas','One front gate')]
def plaques():
    p=''.join(f'<li class="plq" data-r style="--i:{i}"><span class="plq-board">{odo(v)}</span><b>{t}</b><span class="src">{s}</span></li>' for i,(v,t,s) in enumerate(PLAQ))
    return f'''<section class="sec plq-sec"><div class="wrap">{sec_h("HOUSE NUMBERS","The numbers on the post","Four numbers that say a lot about the office on Riverside.")}<ul class="plaques">{p}</ul>
<p class="gb"><a href="{GOOGLE}" target="_blank" rel="noopener">Read all {REVIEWS} reviews on Google ›</a></p></div></section>'''
def porch():
    return f'''<section class="sec porch-sec"><div class="wrap porch-in"><div class="porch-lamp" aria-hidden="true"></div><div data-r>{kicker("PORCH TALK")}<h2>Why Allen chose elder law</h2>
<blockquote class="story"><p>{STORY[0]}</p><p>{STORY[1]}</p><footer>Allen L. Poucher, Jr.</footer></blockquote>
<a class="more" href="the-office.html">Meet Allen and the office ›</a></div></div></section>'''
def intro():
    return '''<div class="intro" hidden aria-hidden="true"><div class="in-wall"></div><div class="in-gate"><svg class="in-svg" viewBox="0 0 400 420"><path class="in-gable" d="M20 140 L200 40 L380 140" pathLength="1"/><path class="in-arch" d="M110 420 V250 A90 90 0 0 1 290 250 V420" pathLength="1"/></svg><div class="in-light"></div><p class="in-sign">LAW OFFICE OF<br>ALLEN L. POUCHER, JR. PA</p></div><p class="in-hint">Come on through <span>›</span></p></div>'''
def home():
    sr=f'{SHORT}, {NAME}: elder law, estate planning, Medicaid planning, probate and guardianship, and VA benefits planning in Riverside, Jacksonville, Florida.'
    bricks=' '.join(f'<span>{a[1]}</span>' for a in AREAS)
    return head('index.html',f'{SHORT} | Elder Law, Estate & Medicaid Planning in Riverside, Jacksonville FL',
      f'{NAME} in Riverside, Jacksonville: elder law, estate planning, Medicaid planning, probate and guardianship, VA benefits, real estate and Social Security disability. Call {PHONE}. Open Mon–Thu 9–5.')+header('index.html')+intro()+f'''
<main id="main"><section class="hero"><canvas class="dapple big" aria-hidden="true"></canvas><div class="wrap hero-in"><div class="hero-copy">
{kicker("ELDER LAW · ESTATE · MEDICAID · VA BENEFITS")}
<h1><span class="sr">{sr}</span><span aria-hidden="true" class="h1v"><span class="w">Come through</span> <span class="w">the gate.</span> <em class="w">Let’s plan ahead,</em> <em class="w">together.</em></span></h1>
<p class="lead">{LEAD}</p><div class="ctas">{btn_call('xl')}{btn_dir()}</div>{shingle()}</div>
<div class="hero-prop">{gateframe()}</div></div></section>
<div class="bricks" aria-hidden="true"><div class="br-track"><div>{bricks} {bricks}</div><div>{bricks} {bricks}</div></div></div>
{fingerpost()}{path()}{plaques()}{porch()}
{cta_band("Come through the gate, Monday to Thursday.","Call to schedule your initial consultation. The office is closed on Fridays.")}</main>'''+footer()
