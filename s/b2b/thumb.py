from PIL import Image, ImageDraw, ImageFont
W,H=900,1125
im=Image.new('RGB',(W,H),(17,19,17))
d=ImageDraw.Draw(im)
# dotted grid like the site
for y in range(0,H,26):
    for x in range(0,W,26):
        d.point((x,y),fill=(34,40,30))
F='/usr/share/fonts/opentype/inter/'
def f(n,s): return ImageFont.truetype(F+n,s)
lime=(200,241,53); green=(60,181,78); deep=(46,123,62); ink=(245,245,240); muted=(152,161,145)
# eyebrow
d.text((60,70),'B2B DEMAND GENERATION  ·  MODELED',font=f('Inter-Medium.otf',20),fill=lime)
# title
d.text((60,110),'MQL → SQL',font=f('Inter-ExtraBold.otf',96),fill=ink)
d.text((60,215),'pipeline model',font=f('Inter-ExtraBold.otf',96),fill=lime)
# funnel bars centered
rows=[('ENGAGED',1000,lime,(10,10,10)),('MQL',320,lime,(10,10,10)),('SQL',128,green,ink),('OPP',51,green,ink),('WON',18,deep,ink)]
y=380; cx=W//2+60; maxw=640
for lab,n,col,tc in rows:
    w=max(int(maxw*n/1000),120)
    d.rounded_rectangle((cx-maxw//2,y,cx+maxw//2,y+78),12,fill=(26,29,26))
    d.rounded_rectangle((cx-w//2,y,cx+w//2,y+78),12,fill=col)
    d.text((60,y+26),lab,font=f('Inter-Medium.otf',20),fill=muted)
    t=format(n,','); fn=f('Inter-ExtraBold.otf',34); tw=d.textlength(t,font=fn)
    d.text((cx-tw/2,y+18),t,font=fn,fill=tc)
    y+=96
# KPI tiles
tiles=[('40%','MQL → SQL'),('3.5h','Speed to lead'),('$188','Cost per SQL')]
x=60; y=880
for i,(b,s) in enumerate(tiles):
    bg=lime if i==0 else (26,29,26); fc=(10,10,10) if i==0 else ink; sc=(43,58,8) if i==0 else muted
    d.rounded_rectangle((x,y,x+250,y+150),16,fill=bg,outline=(37,42,35))
    d.text((x+22,y+28),b,font=f('Inter-ExtraBold.otf',54),fill=fc)
    d.text((x+22,y+100),s,font=f('Inter-Medium.otf',20),fill=sc)
    x+=265
# WF mark bottom right
d.text((60,1060),'wendelfreitas.com',font=f('Inter-Medium.otf',18),fill=muted)
im.save('b2b/thumb.webp',quality=88,method=6)
im.resize((450,562)).save('b2b/thumb-preview.jpg',quality=80)
print('ok')
