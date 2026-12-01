# Gold line illustrations that sit inside the gate arch on each practice page.
G='#e2c178'
def wrap(inner,label):
    stars=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f6f1e6" opacity="{o}"/>' for x,y,r,o in [(40,60,1.4,.7),(250,48,1.2,.6),(210,96,1,.5),(70,128,1,.45),(150,30,1.3,.6),(270,140,1,.4)])
    return f'''<svg class="gf-art" viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{label}"><defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f1d36"/><stop offset=".62" stop-color="#22406e"/><stop offset="1" stop-color="#3a5680"/></linearGradient><radialGradient id="glow" cx=".5" cy=".55" r=".5"><stop offset="0" stop-color="#f6dc98" stop-opacity=".55"/><stop offset="1" stop-color="#f6dc98" stop-opacity="0"/></radialGradient></defs>
<rect width="300" height="400" fill="url(#dusk)"/>{stars}<ellipse cx="150" cy="230" rx="150" ry="140" fill="url(#glow)"/>
<path d="M118 400 L136 318 H164 L182 400Z" fill="{G}" opacity=".22"/><path d="M0 360 Q150 330 300 360 V400 H0Z" fill="#132744" opacity=".85"/>
<g fill="none" stroke="{G}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">{inner}</g></svg>'''
ART={
'elder':wrap('''<path d="M210 70v34"/><path d="M190 108h40l-6 10h-28z" fill="#e2c178"/><rect x="194" y="118" width="32" height="50" rx="4"/><rect x="198" y="122" width="24" height="42" rx="3" fill="#f6dc98" opacity=".55" stroke="none"/><path d="M190 168h40l-6 9h-28z" fill="#e2c178"/>
<path d="M78 170 q0-20 18-20 h34 q18 0 18 20 v70"/><path d="M78 170 v70"/><path d="M78 196h70M78 216h70"/><path d="M70 240h86"/><path d="M84 240 l-8 56 M142 240 l8 56"/><path d="M52 300 q61 26 122 0"/><path d="M60 248 v-40 h-12"/><path d="M166 248 v-40 h12"/>''','Illustration: a porch rocking chair under a glowing lantern'),
'estate':wrap('''<path d="M70 150 h150 a14 14 0 0 1 0 28 h-150 a14 14 0 0 1 0-28z"/><path d="M84 178 v110 h150 v-110"/><path d="M234 178 a14 14 0 0 0 0-28"/><path d="M104 206h108M104 226h108M104 246h80"/>
<circle cx="200" cy="276" r="20" fill="#9a4a34" stroke="#e2c178"/><path d="M192 296 l-6 26 l14-9 l14 9 l-6-26" fill="#9a4a34"/><path d="M193 276 l5 5 l10-11"/>
<path d="M246 80 q-40 50 -72 116"/><path d="M246 80 q6 30 -22 60 q-14 4 -24 2"/>''','Illustration: a will scroll with a red wax seal and a quill'),
'medicaid':wrap('''<path d="M60 200 L150 128 L240 200"/><path d="M76 190 v100 h148 v-100"/><path d="M134 290 v-56 h32 v56"/><rect x="92" y="214" width="30" height="28"/><rect x="178" y="214" width="30" height="28" fill="#f6dc98" opacity=".6"/><path d="M107 214v28M92 228h30M193 214v28M178 228h30"/>
<path d="M150 96 c-8-14 -30-8 -26 8 c3 12 26 26 26 26 s23-14 26-26 c4-16 -18-22 -26-8z" fill="#9a4a34" stroke="#e2c178"/><path d="M40 290h220"/>''','Illustration: a Riverside home with a lit window under a heart'),
'probate':wrap('''<circle cx="150" cy="120" r="34"/><circle cx="118" cy="160" r="24"/><circle cx="118" cy="160" r="9"/><path d="M136 176 L214 254"/><path d="M190 230 l14-14 M202 242 l12-12 M214 254 l10-10"/>
<path d="M90 300 q60-30 120 0"/><path d="M150 86 v-20"/><path d="M80 260 c10-30 40-30 46-10 c-24 4 -36 10 -46 10z" fill="#2f4a3a"/>''','Illustration: an old brass key on a ring'),
'realestate':wrap('''<path d="M48 210 L150 140 L252 210"/><path d="M64 200 v96 h172 v-96"/><path d="M96 200 L150 164 L204 200"/><path d="M96 200 h108"/><path d="M104 200 v96 M196 200 v96"/><rect x="134" y="236" width="32" height="60"/><rect x="72" y="230" width="22" height="26" fill="#f6dc98" opacity=".6"/><rect x="206" y="230" width="22" height="26" fill="#f6dc98" opacity=".6"/>
<path d="M150 178 v10"/><path d="M30 296 h240"/><path d="M262 296 v-80"/><path d="M262 220 c-30-6 -34-40 -6-48 c-4-26 30-30 34-8 c22 2 22 34 2 40 c4 14 -14 22 -30 16z" fill="#2f4a3a"/>''','Illustration: a Riverside bungalow with a front porch and an oak'),
'ssd':wrap('''<rect x="84" y="110" width="132" height="176" rx="8"/><rect x="122" y="98" width="56" height="24" rx="5" fill="#e2c178"/><path d="M106 152h88M106 174h88M106 196h60"/><path d="M108 230 l14 14 l28-30" stroke-width="5"/><path d="M180 248 h18"/>
<path d="M232 300 v-110"/><path d="M232 200 h40 l10 10 l-10 10 h-40z" fill="#e2c178"/><path d="M60 300 h220"/>''','Illustration: a clipboard with a checked form beside a signpost'),
}
