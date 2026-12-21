from PIL import Image, ImageDraw, ImageFont
F='/home/user/dhanuyatra/fonts/'
CG=ImageFont.truetype(F+'CormorantGaramond.ttf',30); CGs=ImageFont.truetype(F+'CormorantGaramond.ttf',24)
CI=ImageFont.truetype(F+'CormorantGaramond-Italic.ttf',26); OD=ImageFont.truetype(F+'NotoSansOriya-600.ttf',22)
try: CG.set_variation_by_axes([600]); CGs.set_variation_by_axes([600]); CI.set_variation_by_axes([600])
except Exception: pass
B=[ # n, time, odia, medium, carrier into next
 (1,'0.0–3.3 s','ଜୟ ଜଗନ୍ନାଥ କହିଥିବାରୁ… ଜୋରିମାନା!','Lamplit durbar · chiaroscuro','LOOP FRAME. The red seal’s gleam → the gold mohur'),
 (2,'3.8–5.5 s','ସତୁରି ଲକ୍ଷ ସୁନା ମୋହର!','Gold repoussé + Cuttack tarakasi','Coin towers become the steps of Kansa’s throne'),
 (3,'5.9–12.3 s','…ମହାରାଜା କଂସ — କୃଷ୍ଣଙ୍କ ନାଁ ନେବା ମନା','Dhokra brass (lost-wax, W. Odisha)','Spears cross on “ମନା”; the feather slips away upward'),
 (4,'12.7–17.4 s','ଧନୁଯାତ୍ରା · ଏଗାର ଦିନ · ସହର ହୋଇଯାଏ ମଥୁରା','Sambalpuri ikat pallu, hanging','Feather lands on the cloth; 11 woven lamps light one per day; the shuttle reweaves ବରଗଡ଼ as ମଥୁରା'),
 (5,'17.8–21.4 s','ଜିରା → ଯମୁନା, ଆମ୍ବପାଲି → ଗୋପପୁର','Sambalpuri ikat (same cloth, camera pans down)','Indigo dye runs down the grey river; cattle walk into the mango village; the woven road leads to the street'),
 (6,'21.9–28.3 s','ଅଫିସରଙ୍କୁ ଡାକନ୍ତି… ମୁଖ୍ୟମନ୍ତ୍ରୀ ବି ହାଜର','Torch-shadow theatre on a limewashed wall','Camera rises up the shadow to the torch smoke'),
 (7,'28.7–31.1 s','କିନ୍ତୁ ଏ ଯାତ୍ରା ଆରମ୍ଭ ହେଲା କାହିଁକି?','Night sky · smoke writing','The smoke-sky ages into the sepia sky of a photograph'),
 (8,'31.5–36.3 s','୧୯୪୮… ସ୍ୱାଧୀନ ହେବାକୁ କିଛି ମାସ','Hand-tinted sepia photograph','Camera slides down from the photograph to the hand that holds it'),
 (9,'36.8–41.4 s','ଇଂରେଜଙ୍କ ଅତ୍ୟାଚାରର ଘା’… ତାଜା','Linocut · black ink, one vermilion wound','Free hand, shackle broken, the wrist still raw. The carved rays become the petromax light'),
 (10,'41.8–46.1 s','କୃଷ୍ଣ ଲୀଳାରେ ନିଜ କାହାଣୀ ଦେଖିଲେ','Petromax village stage, 1948 · gouache','The backdrop is painted with their own village; push past the audience to it'),
 (11,'46.6–50.3 s','କଂସଙ୍କ ଭିତରେ… ଇଂରେଜ ଶାସନ','Shadow on cloth (shadow morph)','Kansa’s shadow becomes a colonial officer; the child’s feather crosses the light'),
 (12,'50.8–54.1 s','କୃଷ୍ଣଙ୍କ ଭିତରେ — ସ୍ୱାଧୀନ ଭାରତର ସ୍ୱପ୍ନ','Iridescent feather macro','The feather in the child Krishna’s mukuta; its eye holds saffron, white, green and the wheel'),
 (13,'54.5–60.4 s','କଂସଙ୍କୁ ବଧ… କେବଳ ନାଟକ ନୁହେଁ','Dhokra brass (callback) · light shaft','The bow (ଧନୁ) snaps, the crown falls; pull far back through the light'),
 (14,'60.7–62.1 s','ସ୍ୱାଧୀନତାର ଉତ୍ସବ!','Festival night, inside the crowd','Raised hands, abir in the air, the crown on the stage floor; camera finds the man in white'),
 (15,'62.5–67.7 s','ଜୟ ଜଗନ୍ନାଥ କହିବା ଆଗରୁ… ଚାହିଁନେବେ!','Lamplit durbar (= frame 1)','He glances round, turns back — and the film is at frame 1 again'),
]
OD2=ImageFont.truetype(F+'NotoSansOriya-600.ttf',20)
def isod(ch): return '\u0b00'<=ch<='\u0b7f' or ch=='\u200c' or ch=='\u200d'
def runs(t):
    out=[]
    for ch in t:
        k=isod(ch) or (ch==' ' and out and out[-1][0] and True)
        if out and out[-1][0]==k: out[-1][1]+=ch
        else: out.append([k,ch])
    return out
def mw(d,t,lf,of): return sum(d.textlength(r,font=of if k else lf) for k,r in runs(t))
def mdraw(d,x,y,t,lf,of,fill,oy=0):
    for k,r in runs(t):
        f=of if k else lf; d.text((x,y+(oy if k else 0)),r,font=f,fill=fill); x+=d.textlength(r,font=f)
tw,th=420,747; pad=28; cols=5
for sh in range(3):
    rows=B[sh*5:sh*5+5]; Wd=cols*(tw+pad)+pad; Hd=150+th+250
    S=Image.new('RGB',(Wd,Hd),(16,10,7)); d=ImageDraw.Draw(S)
    d.text((pad,40),'Dhanu Yatra · Bargarh — storyboard v2 · %d / 3'%(sh+1),font=ImageFont.truetype(F+'CormorantGaramond.ttf',52),fill=(240,198,114))
    d.text((pad,104),'One continuous camera · 67.7 s · loops: the last frame is the first',font=CI,fill=(220,206,184))
    for i,(n,tm,od,med,car) in enumerate(rows):
        x=pad+i*(tw+pad); y=150
        S.paste(Image.open('sb/t_%d.jpg'%n).resize((tw,th),Image.LANCZOS),(x,y))
        yy=y+th+14
        d.text((x,yy),'%d   %s'%(n,tm),font=CG,fill=(240,198,114)); yy+=40
        mdraw(d,x,yy,od,CG,OD,(236,226,208),oy=2); yy+=40
        d.text((x,yy),med,font=CI,fill=(200,186,164)); yy+=38
        # wrap the carrier line
        words=('→ '+car).split(); line=''
        for w in words:
            t=(line+' '+w).strip()
            if mw(d,t,CGs,OD2)>tw: mdraw(d,x,yy,line,CGs,OD2,(170,156,136),oy=1); yy+=30; line=w
            else: line=t
        mdraw(d,x,yy,line,CGs,OD2,(170,156,136),oy=1)
    S.save('STORYBOARD_v2_%d.jpg'%(sh+1),quality=90)
print('ok')

T=['1.0','2.6','3.5','3.85','4.3','5.0','6.6','9.0','11.0','12.3','13.0','13.8','14.3','15.2','16.6']
tw2,th2=300,533; c2=8; Wd=c2*(tw2+18)+18
S=Image.new('RGB',(Wd,140+2*(th2+60)),(16,10,7)); d=ImageDraw.Draw(S)
d.text((18,30),'The opening, 0–17.4 s — one camera, no cut (frames from the rendered clip)',font=ImageFont.truetype(F+'CormorantGaramond.ttf',46),fill=(240,198,114))
for i,tt in enumerate(T):
    x=18+(i%c2)*(tw2+18); y=120+(i//c2)*(th2+60)
    S.paste(Image.open('sa/t_%s.jpg'%tt).resize((tw2,th2),Image.LANCZOS),(x,y)); d.text((x,y+th2+8),tt+' s',font=CG,fill=(236,226,208))
S.save('STORYBOARD_v2_opening.jpg',quality=90)
