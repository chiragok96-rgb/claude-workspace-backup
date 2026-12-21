from PIL import Image, ImageDraw, ImageFont
F='/home/user/dhanuyatra/fonts/'
CG=ImageFont.truetype(F+'CormorantGaramond.ttf',30); CGs=ImageFont.truetype(F+'CormorantGaramond.ttf',24)
CI=ImageFont.truetype(F+'CormorantGaramond-Italic.ttf',26); OD=ImageFont.truetype(F+'NotoSansOriya-600.ttf',22)
try: CG.set_variation_by_axes([600]); CGs.set_variation_by_axes([600]); CI.set_variation_by_axes([600])
except Exception: pass
B=[ # n, time, odia, medium, motion, carrier into next
 (1,'0.0–3.3 s','ଜୟ ଜଗନ୍ନାଥ କହିଥିବାରୁ… ଜୋରିମାନା!','Lamplit durbar · chiaroscuro','His words leave his lips in gold, fall to the scroll; the seal slams down and stamps ଜୋରିମାନା. Kansa’s eyes glint in the dark','Dive into the red stamp; a gold mohur drops over it'),
 (2,'3.8–5.5 s','ସତୁରି ଲକ୍ଷ ସୁନା ମୋହର!','Gold repoussé + tarakasi','Pull back out of the coin; mohurs rain, seven towers build; ୭୦,୦୦,୦୦୦ is stamped in left to right','Camera cranes up from the treasury to the court above it'),
 (3,'5.9–12.3 s','ମହାରାଜା କଂସ… କୃଷ୍ଣଙ୍କ ନାଁ ନେବା ମନା','Dhokra brass, cast on screen','A clay mould fills with molten brass; on କଂସ it reaches the crown, his eyes burn, cool. On କୃଷ୍ଣଙ୍କ his eyes turn to the feather; it writes କୃଷ୍ଣ in light; on ମନା the spears cross and the name falls apart','The feather escapes upward; the camera tips down onto the pallu'),
 (4,'12.7–17.4 s','ଧନୁଯାତ୍ରା · ଏଗାର ଦିନ · ମଥୁରା','Sambalpuri ikat pallu','The cloth sways; the bow’s string draws on ଧନୁ; 11 lamps light one per day; the shuttle reweaves ବରଗଡ଼ as ମଥୁରା','Camera pulls back along the cloth to its lower panel'),
 (5,'17.8–21.4 s','ଜିରା → ଯମୁନା · ଆମ୍ବପାଲି → ଗୋପପୁର','Sambalpuri ikat pallu','Indigo dye runs down the grey Jira and its name becomes ଯମୁନା; fish appear; cattle walk into the mango village; ଗୋପପୁର is woven','The woven road runs off the cloth onto a real street at night'),
 (6,'21.9–28.3 s','ଅଫିସରଙ୍କୁ ଡାକନ୍ତି… ମୁଖ୍ୟମନ୍ତ୍ରୀ ବି ହାଜର','Torch shadow on a limewashed wall','Kansa’s elephant shadow sweeps across the wall; officers walk in with red summons; a white car pulls up, red beacon turning; the man in white steps out','Camera rises up the shadow to the torch smoke'),
 (7,'28.7–31.1 s','କିନ୍ତୁ ଏ ଯାତ୍ରା ଆରମ୍ଭ ହେଲା କାହିଁକି?','Night sky · smoke','The smoke curls into a question mark, then on ଉଣେଇଶ ଶହ ଅଠଚାଳିଶ it writes ୧୯୪୮','The smoke-sky warms into the sepia sky of a photograph'),
 (8,'31.5–36.3 s','୧୯୪୮… ସ୍ୱାଧୀନ ହେବାକୁ କିଛି ମାସ','Hand-tinted photograph','The new flag stirs on its bamboo pole, the only colour; the bullock cart rolls; the photo is held in old hands','Camera slides down to the hand that holds it'),
 (9,'36.8–41.4 s','ଇଂରେଜଙ୍କ ଅତ୍ୟାଚାରର ଘା’… ତାଜା','Linocut · one vermilion wound','The fist opens and rises; the shackle cracks and falls away in two; under it, on ଘା’, the raw wrist; on ତାଜା it glistens','The carved rays become the light of a petromax'),
 (10,'41.8–46.1 s','କୃଷ୍ଣ ଲୀଳାରେ ନିଜ କାହାଣୀ ଦେଖିଲେ','Petromax village stage, 1948','The lamp sways; Kansa strides on, the child Krishna faces him; the audience leans in; the backdrop shows their own village','Push past the audience onto the painted cloth'),
 (11,'46.6–50.3 s','କଂସଙ୍କ ଭିତରେ… ଇଂରେଜ ଶାସନ','Shadow on cloth','As the lamp swings, Kansa’s shadow stretches and turns into a colonial officer: crown to sola topi, sword to cane','The child’s feather crosses the light; push into it'),
 (12,'50.8–54.1 s','କୃଷ୍ଣଙ୍କ ଭିତରେ — ସ୍ୱାଧୀନ ଭାରତର ସ୍ୱପ୍ନ','Peacock feather close-up','Feather and flute in Krishna’s mukuta; dawn light runs across the eye: saffron, pale gold, green; the wheel catches the light in its heart','Out of the eye, into a shaft of light on Kansa’s throne'),
 (13,'54.5–60.4 s','କଂସଙ୍କୁ ବଧ… କେବଳ ନାଟକ ନୁହେଁ','Dhokra brass · light shaft','On ବଧ the bow snaps; the crown tumbles down the empty throne’s steps; the feather drifts through the light','Pull far back: the stage is a dot in a sea of people'),
 (14,'60.7–62.1 s','ସ୍ୱାଧୀନତାର ଉତ୍ସବ!','Festival night, inside the crowd','Fireworks bloom; abir thrown up in saffron and green; hands rise; the crown lies on the lit stage','Camera comes down through the crowd to the man in white'),
 (15,'62.5–67.7 s','ଜୟ ଜଗନ୍ନାଥ କହିବା ଆଗରୁ… ଚାହିଁନେବେ!','Lamplit durbar (= frame 1)','He looks left, right, behind him, then turns back, joins his hands and opens his mouth','LOOP: the last frame is frame 1'),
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
    rows=B[sh*5:sh*5+5]; Wd=cols*(tw+pad)+pad; Hd=150+th+430
    S=Image.new('RGB',(Wd,Hd),(16,10,7)); d=ImageDraw.Draw(S)
    d.text((pad,40),'Dhanu Yatra · Bargarh — storyboard v3 · %d / 3'%(sh+1),font=ImageFont.truetype(F+'CormorantGaramond.ttf',52),fill=(240,198,114))
    d.text((pad,104),'One continuous camera · 67.7 s · loops: the last frame is the first',font=CI,fill=(220,206,184))
    for i,(n,tm,od,med,mot,car) in enumerate(rows):
        x=pad+i*(tw+pad); y=150
        S.paste(Image.open('sb3/t_%d.jpg'%n).resize((tw,th),Image.LANCZOS),(x,y))
        yy=y+th+14
        d.text((x,yy),'%d   %s'%(n,tm),font=CG,fill=(240,198,114)); yy+=40
        mdraw(d,x,yy,od,CG,OD,(236,226,208),oy=2); yy+=40
        d.text((x,yy),med,font=CI,fill=(200,186,164)); yy+=38
        def wrap(text,col):
            global yy
            words=text.split(); line=''
            for w in words:
                t=(line+' '+w).strip()
                if mw(d,t,CGs,OD2)>tw: mdraw(d,x,yy,line,CGs,OD2,col,oy=1); yy+=29; line=w
                else: line=t
            mdraw(d,x,yy,line,CGs,OD2,col,oy=1); yy+=36
        wrap('Moves: '+mot,(214,200,178)); wrap('→ '+car,(170,156,136))
        continue
        words=('→ '+car).split(); line=''
        for w in words:
            t=(line+' '+w).strip()
            if mw(d,t,CGs,OD2)>tw: mdraw(d,x,yy,line,CGs,OD2,(170,156,136),oy=1); yy+=30; line=w
            else: line=t
        mdraw(d,x,yy,line,CGs,OD2,(170,156,136),oy=1)
    S.save('STORYBOARD_v3_%d.jpg'%(sh+1),quality=90)
print('ok')

T=['0.0','1.2','2.2','2.85','3.5','4.4','5.2','6.4','6.9','7.6','9.4','10.9','12.25','13.0','13.9','15.6','16.7','18.0','19.4','21.2']
tw2,th2=300,533; c2=10; Wd=c2*(tw2+18)+18
S=Image.new('RGB',(Wd,140+2*(th2+60)),(16,10,7)); d=ImageDraw.Draw(S)
d.text((18,30),'The opening, 0–21.6 s — one camera, no cut (frames from the rendered clip)',font=ImageFont.truetype(F+'CormorantGaramond.ttf',46),fill=(240,198,114))
for i,tt in enumerate(T):
    x=18+(i%c2)*(tw2+18); y=120+(i//c2)*(th2+60)
    S.paste(Image.open('sop/t_%s.jpg'%tt).resize((tw2,th2),Image.LANCZOS),(x,y)); d.text((x,y+th2+8),tt+' s',font=CG,fill=(236,226,208))
S.save('STORYBOARD_v3_opening.jpg',quality=90)
