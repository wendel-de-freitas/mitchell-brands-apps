from PIL import Image, ImageDraw, ImageFont
W,H=900,1125
F='/usr/share/fonts/opentype/inter/'
def f(n,s): return ImageFont.truetype(F+n,s)
lime=(200,241,53); green=(60,181,78); deep=(46,123,62); ink=(245,245,240); muted=(152,161,145); tt=(37,244,238); panel=(26,29,26)
def base(eyebrow,t1,t2):
    im=Image.new('RGB',(W,H),(17,19,17)); d=ImageDraw.Draw(im)
    for y in range(0,H,26):
        for x in range(0,W,26): d.point((x,y),fill=(34,40,30))
    d.text((60,70),eyebrow,font=f('Inter-Medium.otf',20),fill=lime)
    d.text((60,110),t1,font=f('Inter-ExtraBold.otf',96),fill=ink)
    fn=f('Inter-ExtraBold.otf',96)
    while d.textlength(t2,font=fn)>780: fn=f('Inter-ExtraBold.otf',fn.size-4)
    d.text((60,215),t2,font=fn,fill=lime)
    d.text((60,1060),'wendelfreitas.com',font=f('Inter-Medium.otf',18),fill=muted)
    return im,d
def tiles(d,items,y=880):
    x=60
    for i,(b,s) in enumerate(items):
        bg=lime if i==0 else panel; fc=(10,10,10) if i==0 else ink; sc=(43,58,8) if i==0 else muted
        d.rounded_rectangle((x,y,x+250,y+150),16,fill=bg,outline=(37,42,35))
        d.text((x+22,y+28),b,font=f('Inter-ExtraBold.otf',54),fill=fc)
        d.text((x+22,y+100),s,font=f('Inter-Medium.otf',20),fill=sc); x+=265
# scoring
im,d=base('SCORING MODEL  ·  FIT + ENGAGEMENT','Fit says who.','Engagement, when.')
rows=[('Target industry',15,lime),('Buying role',15,lime),('Company size',10,lime),('Territory',10,lime),('Trigger',10,lime),('Quote request',15,tt),('Pricing visits',10,tt),('Guide download',8,tt)]
y=370
for lab,n,col in rows:
    d.text((60,y+6),lab,font=f('Inter-Medium.otf',22),fill=ink)
    d.rounded_rectangle((330,y,840,y+34),8,fill=panel); d.rounded_rectangle((330,y,330+int(510*n/15),y+34),8,fill=col)
    d.text((850-50,y+4),str(n),font=f('Inter-Bold.otf',22),fill=muted); y+=60
tiles(d,[('55','MQL threshold'),('30/60','Min fit'),('15/40','Min engagement')])
im.save('b2b/thumb-scoring.webp',quality=88,method=6)
# playbook
im,d=base('PLAYBOOK  ·  FIRST 90 DAYS','Definitions first,','dashboard wk 10')
steps=[('WK 1–2','Audit and agree'),('WK 3–4','Build scoring'),('WK 5–6','Launch motions'),('WK 7–8','Tune weights'),('WK 9–10','Dashboard'),('WK 11–12','Plan the quarter')]
y=370
for i,(w,t) in enumerate(steps):
    col=lime if i<2 else (green if i<4 else deep)
    d.ellipse((70,y+8,98,y+36),fill=col)
    if i<5: d.line((84,y+40,84,y+76),fill=(55,62,52),width=3)
    d.text((120,y),w,font=f('Inter-Medium.otf',18),fill=muted); d.text((120,y+22),t,font=f('Inter-Bold.otf',30),fill=ink); y+=80
tiles(d,[('24h','SLA to contact'),('5','Handoff steps'),('8','Weekly metrics')])
im.save('b2b/thumb-playbook.webp',quality=88,method=6)
print('ok')
