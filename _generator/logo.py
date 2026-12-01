import os, cairosvg
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
NAVY='#1c3156'; GOLD='#c49a3a'; CREAM='#f6f1e6'; INK='#16233b'
def inst(w):
    f=TTFont('fonts/Cinzel%5Bwght%5D.ttf'); f=instantiateVariableFont(f,{'wght':w})
    try:
        from fontTools.ttLib.removeOverlaps import removeOverlaps; removeOverlaps(f)
    except Exception as e: print('ro',e)
    return f
C6=inst(600); C5=inst(500)
def tp(font,s,x,y,size,track=0):
    gs=font.getGlyphSet(); cm=font.getBestCmap(); upm=font['head'].unitsPerEm; sc=size/upm; cx=x; ds=[]
    for ch in s:
        n=cm[ord(ch)]; pen=SVGPathPen(gs); gs[n].draw(TransformPen(pen,(sc,0,0,-sc,cx,y))); ds.append(pen.getCommands()); cx+=gs[n].width*sc+track
    return ' '.join(ds), cx-x-track
def wid(font,s,size,track=0):
    gs=font.getGlyphSet(); cm=font.getBestCmap(); upm=font['head'].unitsPerEm
    return sum(gs[cm[ord(c)]].width for c in s)*size/upm+track*(len(s)-1)
# Emblem: the white gate on Riverside Ave: low gable, board seams, arched opening, sign plank, stucco pillars.
def emblem(gate=CREAM,line=GOLD,hole=NAVY,bg=None,simple=False,pillar=None):
    pillar=pillar or line
    g=[]
    if bg: g.append(f'<rect width="512" height="512" rx="96" fill="{bg}"/>')
    if simple:
        g.append('<g transform="translate(0 -26)">')
        g.append(f'<rect x="30" y="226" width="40" height="204" fill="{line}"/><rect x="442" y="226" width="40" height="204" fill="{line}"/>')
        g.append(f'<path d="M80 430 V222 L256 140 L432 222 V430 Z" fill="{gate}"/>')
        g.append(f'<path d="M176 430 V306 A80 80 0 0 1 336 306 V430 Z" fill="{hole}"/>')
        g.append(f'<path d="M176 430 V306 A80 80 0 0 1 336 306 V430" fill="none" stroke="{line}" stroke-width="16"/>')
        g.append(f'<path d="M64 228 L256 136 L448 228" fill="none" stroke="{line}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round"/>')
        g.append(f'<path d="M226 430 H286 L274 352 H238 Z" fill="{line}" opacity=".8"/>')
        return ''.join(g)+'</g>'
    # pillars
    for x in (34,420):
        g.append(f'<rect x="{x+6}" y="214" width="46" height="232" fill="{pillar}" opacity=".9"/><rect x="{x}" y="200" width="58" height="16" rx="2" fill="{pillar}"/><circle cx="{x+29}" cy="186" r="12" fill="{pillar}"/>')
    body='M86 446 V222 L256 146 L426 222 V446 Z'
    g.append(f'<path d="{body}" fill="{gate}"/>')
    for x in range(112,410,26):
        top=222-(222-146)*(1-abs(x-256)/170)+8
        g.append(f'<line x1="{x}" y1="{top:.0f}" x2="{x}" y2="446" stroke="{hole if gate!=hole else line}" stroke-opacity=".16" stroke-width="3"/>')
    g.append(f'<rect x="86" y="330" width="96" height="14" fill="{line}" opacity=".85"/><rect x="330" y="330" width="96" height="14" fill="{line}" opacity=".85"/>')
    g.append(f'<path d="M184 446 V318 A72 72 0 0 1 328 318 V446 Z" fill="{hole}"/>')
    g.append(f'<path d="M232 446 H280 L270 372 H242 Z" fill="{line}" opacity=".6"/>')
    g.append(f'<path d="M184 446 V318 A72 72 0 0 1 328 318 V446" fill="none" stroke="{line}" stroke-width="9"/>')
    g.append(f'<rect x="196" y="204" width="120" height="30" rx="3" fill="{line}"/><rect x="208" y="215" width="96" height="7" rx="3.5" fill="{hole if gate!=hole else CREAM}" opacity=".6"/>')
    g.append(f'<path d="M72 228 L256 142 L440 228" fill="none" stroke="{line}" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/>')
    g.append(f'<rect x="20" y="446" width="472" height="8" rx="4" fill="{line}" opacity=".9"/>')
    return ''.join(g)
def svg(w,h,body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'
def horiz(txt=NAVY,sub=None,gate=CREAM,hole=NAVY,line=GOLD):
    sub=sub or txt
    d1,w1=tp(C6,'POUCHER LAW',300,150,112,6)
    s2='ALLEN L. POUCHER, JR., P.A.'; d2,w2=tp(C5,s2,302,212,40,4.2)
    s3='ATTORNEY & COUNSELOR AT LAW'; d3,w3=tp(C5,s3,302,262,30,5.6)
    W=int(300+max(w1,w2,w3)+20)
    em=f'<g transform="translate(0,22) scale(.5)">{emblem(gate,line,hole)}</g>'
    body=em+f'<path d="{d1}" fill="{txt}"/><rect x="302" y="176" width="{w1:.0f}" height="3" fill="{line}"/><path d="{d2}" fill="{sub}"/><path d="{d3}" fill="{sub}" opacity=".8"/>'
    return svg(W,300,body)
def stacked(txt=NAVY,line=GOLD,gate=CREAM,hole=NAVY):
    d1,w1=tp(C6,'POUCHER LAW',0,0,110,6); s2='ALLEN L. POUCHER, JR., P.A.'; w2=wid(C5,s2,40,4)
    W=int(max(w1,w2)+40)
    d1,_=tp(C6,'POUCHER LAW',(W-w1)/2,470,110,6); d2,_=tp(C5,s2,(W-w2)/2,535,40,4)
    em=f'<g transform="translate({(W-320)/2},20) scale(.625)">{emblem(gate,line,hole)}</g>'
    return svg(W,560,em+f'<path d="{d1}" fill="{txt}"/><path d="{d2}" fill="{txt}" opacity=".85"/>')
os.makedirs('assets/brand',exist_ok=True)
out={
 'logo-horizontal.svg':horiz(gate=NAVY,hole=CREAM),
 'logo-horizontal-light.svg':horiz(txt=CREAM,gate=CREAM,hole=NAVY),
 'logo-stacked.svg':stacked(gate=NAVY,hole=CREAM),
 'logo-stacked-light.svg':stacked(txt=CREAM),
 'emblem.svg':svg(512,512,emblem()),
 'emblem-navy.svg':svg(512,512,emblem(gate=NAVY,hole=CREAM)),
 'emblem-onecolor.svg':svg(512,512,emblem(gate=NAVY,line=NAVY,hole='#fff',pillar=NAVY)),
 'favicon.svg':svg(512,512,emblem(bg=NAVY,simple=True)),
}
for k,v in out.items(): open('assets/brand/'+k,'w').write(v)
for s in [16,32,180,512]:
    cairosvg.svg2png(bytestring=out['favicon.svg'].encode(),write_to=f'assets/brand/favicon-{s}.png',output_width=s,output_height=s)
from PIL import Image
Image.open('assets/brand/favicon-512.png').save('assets/brand/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
cairosvg.svg2png(bytestring=out['logo-horizontal.svg'].encode(),write_to='assets/brand/logo-horizontal.png',output_width=1200)
cairosvg.svg2png(bytestring=out['logo-horizontal-light.svg'].encode(),write_to='assets/brand/logo-horizontal-light.png',output_width=1200)
# presentation sheet (PIL composite)
from PIL import Image as I
def png(svgs,w):
    import io; b=cairosvg.svg2png(bytestring=svgs.encode(),output_width=w); return I.open(io.BytesIO(b))
sh=I.new('RGB',(1600,1000),CREAM)
a=png(out['logo-horizontal.svg'],900); sh.paste(a,(60,90),a)
sh.paste(I.new('RGB',(1600,480),NAVY),(0,520))
b=png(out['logo-horizontal-light.svg'],900); sh.paste(b,(60,600),b)
for s,(x,y) in [(300,(1180,80)),(64,(1180,420)),(32,(1270,436)),(16,(1320,444))]:
    f=png(out['favicon.svg'],s); sh.paste(f,(x,y),f)
c=png(out['logo-stacked-light.svg'],420); sh.paste(c,(1120,560),c)
d=png(out['emblem-onecolor.svg'],160); sh.paste(d,(1380,300),d)
sh.save('/workspace/poucherlaw-work/logo_sheet_3.png'); print('ok')
