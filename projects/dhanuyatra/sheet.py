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
 (4,'12.7–17.4 s','ଏଗାର ଦିନ ପାଇଁ ସହର ହୋଇଯାଏ ମଥୁରା','Sambalpuri ikat (Bargarh’s own cloth)','Feather drifts over the cloth; ବରଗଡ଼ unweaves, ମଥୁରା weaves in'),
 (5,'17.8–21.4 s','ଜିରା → ଯମୁନା, ଆମ୍ବପାଲି → ଗୋପପୁର','Sambalpuri ikat (same cloth, panned)','The shuttle weaves indigo over grey; the woven road leads down to the street'),
 (6,'21.9–28.3 s','ଅଫିସରଙ୍କୁ ଡାକନ୍ତି… ମୁଖ୍ୟମନ୍ତ୍ରୀ ବି ହାଜର','Torch-shadow theatre on a limewashed wall','Camera rises up the shadow to the torch smoke'),
 (7,'28.7–31.1 s','କିନ୍ତୁ ଏ ଯାତ୍ରା ଆରମ୍ଭ ହେଲା କାହିଁକି?','Night sky · smoke writing','The smoke-sky ages into the sepia sky of a photograph'),
 (8,'31.5–36.3 s','୧୯୪୮… ସ୍ୱାଧୀନ ହେବାକୁ କିଛି ମାସ','Hand-tinted sepia photograph','A crack in the old print runs on as the crack in the floor'),
 (9,'36.8–41.4 s','ଇଂରେଜଙ୍କ ଅତ୍ୟାଚାରର ଘା’… ତାଜା','Linocut · black ink, one vermilion wound','A lamp set beside the broken jhoti becomes the stage petromax'),
 (10,'41.8–46.1 s','କୃଷ୍ଣ ଲୀଳାରେ ନିଜ କାହାଣୀ ଦେଖିଲେ','Petromax village stage, 1948 · gouache','Camera pushes past the audience to the painted cloth'),
 (11,'46.6–50.3 s','କଂସଙ୍କ ଭିତରେ… ଇଂରେଜ ଶାସନ','Shadow on cloth (shadow morph)','Kansa’s shadow becomes a colonial officer; the child’s feather crosses the light'),
 (12,'50.8–54.1 s','କୃଷ୍ଣଙ୍କ ଭିତରେ — ସ୍ୱାଧୀନ ଭାରତର ସ୍ୱପ୍ନ','Iridescent feather macro','Push into the feather’s eye: its rings are saffron, white, green, the wheel'),
 (13,'54.5–60.4 s','କଂସଙ୍କୁ ବଧ… କେବଳ ନାଟକ ନୁହେଁ','Dhokra brass (callback) · light shaft','The bow (ଧନୁ) snaps, the crown falls; pull far back through the light'),
 (14,'60.7–62.1 s','ସ୍ୱାଧୀନତାର ଉତ୍ସବ!','Festival night from above','Fireworks spend and fall; camera comes down into the crowd'),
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
    d.text((pad,40),'Dhanu Yatra · Bargarh — storyboard %d / 3'%(sh+1),font=ImageFont.truetype(F+'CormorantGaramond.ttf',52),fill=(240,198,114))
    d.text((pad,104),'One continuous camera · 67.7 s · loops: the last frame is the first',font=CI,fill=(220,206,184))
    for i,(n,tm,od,med,car) in enumerate(rows):
        x=pad+i*(tw+pad); y=150
        S.paste(Image.open('s/t_%d.jpg'%n).resize((tw,th),Image.LANCZOS),(x,y))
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
    S.save('STORYBOARD_%d.jpg'%(sh+1),quality=90)
print('ok')
