from PIL import Image, ImageDraw, ImageFilter
W,H=1200,630
bg=Image.new('RGB',(W,H),'#f6f1e6');d=ImageDraw.Draw(bg)
for x in range(0,W,48): d.line([(x,0),(x,H)],fill='#e6e0d2',width=2)
ph=Image.open('/workspace/lead-v4of/g01.jpg').convert('RGB');ph=ph.resize((420,560))
m=Image.new('L',(420,560),0);ImageDraw.Draw(m).rounded_rectangle((0,0,420,760),radius=210,fill=255)
bg.paste(ph,(720,40),m);ImageDraw.Draw(bg).rounded_rectangle((716,36,1144,800),radius=214,outline='#c49a3a',width=6)
lg=Image.open('assets/brand/logo-horizontal.png').convert('RGBA');lg.thumbnail((640,200));bg.paste(lg,(48,200),lg)
d.text((56,430),'Elder law · Estate & Medicaid planning · Probate · VA benefits',fill='#1c3156')
d.text((56,460),'2257 Riverside Ave, Jacksonville FL · (904) 389-2200',fill='#4a5263')
bg.save('assets/og.png')
