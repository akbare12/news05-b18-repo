from PIL import Image, ImageDraw, ImageFont
import math, os
W=1024; img=Image.new('RGB',(W,W),(244,236,217)); d=ImageDraw.Draw(img)
FD='/usr/share/fonts/truetype/dejavu/'
def F(n,s): return ImageFont.truetype(FD+n,s)
SER=lambda s:F('DejaVuSerif-Bold.ttf',s); SANS=lambda s:F('DejaVuSans.ttf',s); BOLD=lambda s:F('DejaVuSans-Bold.ttf',s)
INK=(28,24,32); PLUM=(59,16,38); GOLD=(232,184,75); RED=(178,34,52); TEAL=(13,84,84); CREAM=(250,246,235); MUT=(96,88,80)
def wrap(t,font,mw):
    words=t.split(); lines=[]; cur=''
    for w in words:
        s=(cur+' '+w).strip()
        if d.textlength(s,font=font)<=mw or not cur: cur=s
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,t,font,fill=INK,mw=900,lh=None,maxl=9):
    lh=lh or int(font.size*1.18)
    for i,ln in enumerate(wrap(t,font,mw)[:maxl]): d.text((x,y+i*lh),ln,font=font,fill=fill)
    return y+min(len(wrap(t,font,mw)),maxl)*lh
def pill(x,y,t,fill):
    f=BOLD(10); w=d.textlength(t,font=f)+14; d.rounded_rectangle([x,y,x+w,y+17],8,fill=fill); d.text((x+7,y+3),t,font=f,fill=(255,255,255)); return x+w
def num(x,y,n,fill=RED):
    d.ellipse([x,y,x+28,y+28],fill=fill); f=BOLD(15); s=str(n); d.text((x+14-d.textlength(s,font=f)/2,y+5),s,font=f,fill=(255,255,255))
SC={'kyiv':((24,34,72),(240,180,80)),'gambia':((245,190,90),(146,64,32)),'hood':((150,190,220),(70,80,95)),'jet':((120,190,225),(20,90,140)),'riyadh':((250,205,140),(160,90,50)),'fujian':((55,48,55),(245,110,40)),'mine':((190,170,140),(95,70,50)),'btc':((25,28,55),(245,170,40)),'power':((35,40,70),(250,220,110)),'doha':((170,215,225),(30,110,125)),'tanker':((110,180,210),(40,60,90)),'sarov':((165,180,170),(90,105,95)),'flags':((235,220,190),(170,45,55))}
def scene(kind,x,y,w,h):
    sky,acc=SC[kind]
    for i in range(h):
        t=i/max(h-1,1); c=tuple(int(sky[j]*(1-t*.35)+245*t*.12) for j in range(3)); d.line([x,y+i,x+w,y+i],fill=c)
    d.ellipse([x+w*.78,y+h*.10,x+w*.78+26,y+h*.10+26],fill=(255,230,150))
    gy=y+h*.78; d.rectangle([x,gy,x+w,y+h],fill=tuple(max(0,c-45) for c in acc))
    if kind in('kyiv','riyadh','sarov','doha'):
        for i,bh in enumerate([.42,.62,.5,.7,.38]):
            bx=x+10+i*(w-20)/5; d.rectangle([bx,gy-bh*h,bx+(w-30)/5,gy],fill=(35,38,55) if kind=='kyiv' else (235,225,205))
            for r in range(3): d.rectangle([bx+5,gy-bh*h+8+r*13,bx+11,gy-bh*h+14+r*13],fill=(255,215,120))
        d.arc([x+15,y+8,x+w*.75,y+h*.75],200,330,fill=(255,90,70),width=4); d.ellipse([x+w*.62,y+h*.18,x+w*.62+15,y+h*.18+15],fill=(255,120,60))
    elif kind=='gambia':
        d.rounded_rectangle([x+w*.30,gy-h*.42,x+w*.70,gy],8,fill=(250,246,235),outline=INK,width=3); d.rectangle([x+w*.38,gy-h*.50,x+w*.62,gy-h*.40],fill=INK)
        for i,c in enumerate([(200,50,50),(50,120,200),(50,170,90),(245,200,60)]): d.ellipse([x+w*.18+i*24,y+h*.22,x+w*.18+i*24+19,y+h*.22+19],fill=c,outline=(255,255,255),width=2)
    elif kind=='hood':
        d.polygon([(x+w*.12,gy-h*.48),(x+w*.5,gy-h*.72),(x+w*.88,gy-h*.48)],fill=(240,238,230),outline=INK)
        for i in range(5): cx=x+w*(.20+i*.15); d.rectangle([cx,gy-h*.46,cx+13,gy],fill=(245,243,235),outline=INK)
        d.rectangle([x+w*.10,gy-6,x+w*.90,gy],fill=INK)
    elif kind in('jet','tanker'):
        for i in range(4): d.arc([x+8+i*30,gy-8,x+70+i*30,gy+22],0,180,fill=(255,255,255),width=3)
        if kind=='jet':
            d.polygon([(x+w*.18,y+h*.52),(x+w*.78,y+h*.28),(x+w*.62,y+h*.55),(x+w*.82,y+h*.62),(x+w*.45,y+h*.66)],fill=(235,240,245),outline=INK); d.line([x+w*.15,y+h*.62,x+w*.45,y+h*.60],fill=(255,255,255),width=5)
        else:
            d.polygon([(x+w*.12,gy-18),(x+w*.88,gy-18),(x+w*.78,gy+8),(x+w*.24,gy+8)],fill=(45,55,75)); d.rectangle([x+w*.62,gy-48,x+w*.78,gy-18],fill=(220,225,230)); d.ellipse([x+w*.30,gy-62,x+w*.30+30,gy-32],fill=(245,120,50))
    elif kind=='fujian':
        d.pieslice([x+w*.14,gy-h*.78,x+w*.86,gy+h*.30],180,360,fill=(35,32,38)); d.pieslice([x+w*.30,gy-h*.55,x+w*.70,gy+h*.12],180,360,fill=(255,140,45))
        for i in range(5): d.polygon([(x+w*(.38+i*.06),gy-8),(x+w*(.42+i*.06),gy-h*(.34+.08*(i%2))),(x+w*(.47+i*.06),gy-8)],fill=(255,90,35) if i%2 else (255,190,60))
    elif kind in('mine','flags'):
        d.polygon([(x,gy),(x+w*.34,gy-h*.62),(x+w*.58,gy-h*.30),(x+w*.82,gy-h*.55),(x+w,gy)],fill=acc)
        if kind=='mine': d.pieslice([x+w*.38,gy-h*.42,x+w*.64,gy+14],180,360,fill=(30,25,22))
        else:
            for i,c in enumerate([(190,45,55),(35,120,90),(245,200,70)]): px=x+w*(.25+i*.22); d.line([px,gy,px,gy-h*.55],fill=INK,width=4); d.polygon([(px,gy-h*.55),(px+42,gy-h*.47),(px,gy-h*.38)],fill=c)
    elif kind=='btc':
        pts=[(x+12+i*(w-24)/6,gy-8-[.55,.48,.52,.34,.30,.16,.10][i]*h) for i in range(7)]; d.line(pts,fill=(255,90,80),width=5)
        d.ellipse([x+w*.62,y+h*.12,x+w*.62+54,y+h*.12+54],fill=GOLD,outline=(255,255,255),width=3); d.text((x+w*.62+17,y+h*.12+12),'B',font=BOLD(30),fill=INK)
    elif kind=='power':
        for cx in(x+w*.28,x+w*.72):
            d.line([cx,gy,cx,gy-h*.62],fill=(220,225,235),width=5); d.line([cx-34,gy-h*.55,cx+34,gy-h*.55],fill=(220,225,235),width=4); d.line([cx-24,gy,cx,gy-h*.62],fill=(180,190,205),width=3); d.line([cx+24,gy,cx,gy-h*.62],fill=(180,190,205),width=3)
        d.line([x+w*.28,gy-h*.55,x+w*.72,gy-h*.55],fill=(255,220,110),width=3)
    d.rectangle([x,y,x+w-1,y+h-1],outline=(0,0,0),width=1)
# Masthead / ticker / KPI
d.rectangle([0,0,W,112],fill=PLUM); d.rectangle([0,108,W,112],fill=GOLD)
d.text((18,12),'Saturday 5 December 2026',font=SER(43),fill=CREAM)
d.text((20,66),'THE WORLD IN ONE DAY  ·  31 dated stories  ·  13 pictured  ·  map + date check',font=BOLD(16),fill=GOLD)
d.text((842,18),'ONE',font=SER(30),fill=CREAM); d.text((842,52),'DAY',font=SER(30),fill=GOLD); d.text((922,30),'31\nSTORIES',font=BOLD(15),fill=CREAM)
d.rectangle([0,112,W,138],fill=RED); d.text((14,117),'LIVE WIRE  ·  Kyiv–Kaniv barrage  ·  Gambia votes  ·  Fort Hood 1pm CST  ·  F-16 down off Oman  ·  Bitcoin below $50k',font=BOLD(15),fill=(255,255,255))
KPI=[('1.15M','Gambia voters'),('4','killed Kyiv/Kaniv'),('123','drones overnight'),('26','Fujian tunnel dead'),('5 + ~30','Reko Diq dead/host.'),('1961','last US execution'),('3rd','night over Riyadh')]
for i,(v,l) in enumerate(KPI):
    x=12+i*143; d.rounded_rectangle([x,144,x+136,186],7,fill=(255,252,244),outline=(190,175,150)); d.text((x+8,147),v,font=BOLD(20),fill=RED if i%2 else TEAL); text(x+8,170,l,BOLD(10),MUT,122,11,2)
HERO=[(1,'kyiv','EUROPE · WAR','Russian barrage hits Kyiv and Kaniv overnight','123 drones and 25 cruise missiles; 4 killed. WHY: the night attack also darkened Ukraine.','Wire reports','CONFIRMED'),
(2,'gambia','AFRICA · ELECTION','Gambia votes as Barrow seeks a third term','1.15M voters, marble ballots, 7 candidates. WHY: a test of the young democracy.','Wire reports','CONFIRMED'),
(3,'hood','AMERICAS · JUSTICE','Fort Hood: Hasan firing squad set for 1pm CST','First US military execution since 1961, scheduled today — not yet carried out.','Wire reports','CONFIRMED')]
# hero 1 left large
x,y,w,h=12,192,502,214; d.rounded_rectangle([x,y,x+w,y+h],9,fill=(255,252,244),outline=(180,165,140)); scene('kyiv',x+8,y+8,w-16,104); num(x+14,y+14,1)
text(x+14,y+116,'EUROPE · WAR',BOLD(11),RED,300); text(x+14,y+130,HERO[0][3],SER(23),INK,w-28,26,2); text(x+14,y+182,HERO[0][4],SANS(12),MUT,w-120,14,2); pill(x+w-108,y+h-24,'CONFIRMED',TEAL)
for j in(1,2):
    n,kind,kick,head,why,src,st=HERO[j]; x=522; y=192+(j-1)*110; w=490; h=104
    d.rounded_rectangle([x,y,x+w,y+h],9,fill=(255,252,244),outline=(180,165,140)); scene(kind,x+7,y+7,168,h-14); num(x+12,y+12,n)
    text(x+186,y+9,kick,BOLD(11),RED,280); yy=text(x+186,y+24,head,SER(19),INK,w-200,21,2); text(x+186,yy+2,why,SANS(11.5 if False else 11),MUT,w-200,13,2); pill(x+w-104,y+h-23,st,TEAL)
CARDS=[(4,'jet','MIDDLE EAST · AIR','US F-16 down off Oman','Pilot rescued by drone boat.','REPORTED'),
(5,'riyadh','MIDDLE EAST · MISSILES','Houthi missile downed','Over Riyadh, 3rd night.','REPORTED'),
(6,'fujian','ASIA · DISASTER','Fujian tunnel fire kills 26','Truck fire inside a tunnel.','CONFIRMED'),
(7,'mine','ASIA · ATTACK','Reko Diq attack: 5 killed','~24–30 hostages; 950+ secured.','REPORTED'),
(8,'btc','MARKETS · CRYPTO','Bitcoin below $50k','Near $41–45k intraday.','REPORTED'),
(9,'power','EUROPE · ENERGY','Ukraine all-day power cuts','After grid strikes.','CONFIRMED'),
(10,'doha','MIDDLE EAST · DIPLOMACY','Doha Forum opens','Iran–US stalemate; Araghchi.','REPORTED'),
(11,'tanker','MIDDLE EAST · SHIPPING','Tankers hit off Fujairah','Fire reported near Hormuz.','REPORTED'),
(12,'sarov','EUROPE · EXPLOSION','Sarov explosion kills 5','Radiation reported normal.','REPORTED'),
(13,'flags','MIDDLE EAST · POLITICS','Qassem protest campaign','Hezbollah mobilisation drive.','REPORTED')]
def card(c,x,y,w,h,sh):
    n,kind,kick,head,why,st=c; d.rounded_rectangle([x,y,x+w,y+h],8,fill=(255,252,244),outline=(190,175,150)); scene(kind,x+6,y+6,w-12,sh); num(x+10,y+10,n)
    text(x+10,y+sh+10,kick,BOLD(9),RED,w-20); yy=text(x+10,y+sh+22,head,BOLD(13),INK,w-20,15,2); text(x+10,yy+1,why,SANS(10),MUT,w-20,12,1)
    pill(x+10,y+h-20,st,TEAL if st=='CONFIRMED' else (176,116,20)); d.text((x+w-82,y+h-17),'Wire reports',font=SANS(9),fill=MUT)
# map left-middle
mx,my,mw,mh=12,414,292,226; d.rounded_rectangle([mx,my,mx+mw,my+mh],9,fill=(10,62,70),outline=TEAL)
d.text((mx+12,my+8),'WHERE IT HAPPENED',font=BOLD(14),fill=GOLD); d.text((mx+12,my+27),'Pins match story numbers 1–13',font=SANS(10),fill=CREAM)
blobs=[[(20,80),(70,62),(105,78),(92,118),(55,132),(28,112)],[(105,105),(140,100),(150,145),(128,182),(108,150)],[(150,70),(205,58),(255,72),(268,105),(225,122),(180,112),(155,95)],[(168,112),(205,118),(198,160),(175,178),(160,140)],[(232,125),(268,132),(262,168),(235,158)]]
for b in blobs: d.polygon([(mx+px,my+py) for px,py in b],fill=(112,178,164),outline=(210,235,220))
pins=[(1,170,70),(2,122,134),(3,58,96),(4,232,112),(5,193,124),(6,262,100),(7,226,90),(8,268,68),(9,152,90),(10,214,136),(11,248,128),(12,204,62),(13,174,106)]
for n,px,py in pins:
    d.ellipse([mx+px-9,my+py-9,mx+px+9,my+py+9],fill=RED,outline=(255,255,255),width=2); f=BOLD(10); d.text((mx+px-d.textlength(str(n),font=f)/2,my+py-6),str(n),font=f,fill=(255,255,255))
d.text((mx+12,my+mh-22),'Schematic map — not to scale',font=SANS(9),fill=(190,220,210))
for i,c in enumerate(CARDS[:6]):
    col=i%3; row=i//3; card(c,312+col*236,414+row*116,228,108,36)
for i,c in enumerate(CARDS[6:]):
    card(c,12+i*254,648,246,132,48)
BRIEFS=[(14,'Waltz named WH press secretary','REPORTED'),(15,'Artex hack claim; China denies','CLAIM'),(16,'Farasan pier hit, limited damage','REPORTED'),(17,'Kaniv dam hit claim; traffic closed','CLAIM'),(18,'Hormuz F-16 cause: rival claims','CLAIM'),(19,'Gambia marbles + 7 candidates','CONFIRMED'),(20,'Reko Diq: 950+ secured','REPORTED'),(21,'Bitcoin: quantum/AI fears','REPORTED'),(22,'Doha: Araghchi, Iran–US stalemate','REPORTED'),(23,'Fujairah tankers: fire near Hormuz','REPORTED'),(24,'Sarov: radiation reported normal','REPORTED'),(25,'Fort Hood: 2009 killed 13','CONFIRMED'),(26,'Kyiv numbers: 123 + 25','CONFIRMED'),(27,'Ukraine grid strikes, cuts','CONFIRMED'),(28,'Fujian: truck fire inside tunnel','CONFIRMED'),(29,'DATE CHECK Bolton: 4 Dec','4 DEC'),(30,'DATE CHECK jobs −6k: 4 Dec','4 DEC'),(31,'DATE CHECK Tunisia 23: 4 Dec','4 DEC')]
d.rectangle([0,788,W,986],fill=(24,32,44)); d.rectangle([0,788,W,792],fill=GOLD)
d.text((14,796),'ALSO TODAY — BRIEFS 14–31',font=BOLD(16),fill=GOLD); d.text((330,798),'Every brief: wire/aggregator consensus + status. Date-check items are 4 Dec finals, kept out of the leads.',font=SANS(11),fill=CREAM)
for i,(n,t,st) in enumerate(BRIEFS):
    col=i//6; row=i%6; x=14+col*338; y=824+row*26
    d.ellipse([x,y,x+21,y+21],fill=GOLD); f=BOLD(11); d.text((x+10.5-d.textlength(str(n),font=f)/2,y+4),str(n),font=f,fill=INK)
    text(x+27,y+3,t,BOLD(11),CREAM,238,13,1); d.text((x+268,y+3),st,font=BOLD(8),fill=(255,170,150) if st in('CLAIM','4 DEC') else (150,220,200))
d.rectangle([0,986,W,1024],fill=PLUM)
d.text((14,994),'DATE CHECK: Bolton / jobs / Tunisia = 4 Dec finals · CLAIM = disputed · Sources: wire + aggregator consensus',font=BOLD(12),fill=CREAM)
d.text((14,1010),'Saturday 5 December 2026 · 31 stories · 13 pictured · Numbers on map match story numbers.',font=SANS(10),fill=GOLD)
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'entry.png'))
print('entry.png 1024x1024')
