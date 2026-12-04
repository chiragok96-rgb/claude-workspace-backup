import os, numpy as np
from PIL import Image, ImageDraw, ImageFont
S=os.environ['S']; FD='/home/user/srimandir/fonts'
W,H=1080,1920
od=lambda s,w=600: ImageFont.truetype(f'{FD}/NotoSansOriya-{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
lat=lambda s: ImageFont.truetype(f'{FD}/CormorantGaramond.ttf',s)
GOLD=(240,198,114); WH=(255,255,255)
LINES=[
("ଯଦି ଆପଣ ପୁରୀ ସମୁଦ୍ରକୂଳରେ ମହାପ୍ରଭୁଙ୍କ ପାଇଁ ଘର ତୋଳିବେ,","ପୁରୀ"),
("ପ୍ରଥମ ବାତ୍ୟା ହିଁ ସବୁ ଭସାଇ ନେବ।","ବାତ୍ୟା"),
("ତେଣୁ ଉଚ୍ଚ ପଥର ମଞ୍ଚ ଉପରେ ତୋଳନ୍ତୁ।","ପଥର ମଞ୍ଚ"),
("ହେଲେ ଛୋଟ ଦେଉଳ ଦୂର ସମୁଦ୍ରରୁ ନାବିକଙ୍କୁ ଦିଶୁନି।","ଦିଶୁନି"),
("ତେଣୁ ଦେଉଳକୁ ଉପରକୁ ଉଠାନ୍ତୁ।","ଉଠାନ୍ତୁ"),
("ପ୍ରତି ସ୍ତରକୁ ଟିକେ ଭିତରକୁ ଘୁଞ୍ଚାଇ, ଲୁହା ଖିଲରେ ଜାକନ୍ତୁ।","ଲୁହା ଖିଲ"),
("ଏଇଟା ରେଖା ଦେଉଳ, ଦୁଇଶହ ଚଉଦ ଫୁଟ।","ରେଖା ଦେଉଳ"),
("ନାବିକମାନେ ଏହାକୁ ଦେଖି ବାଟ ଚିହ୍ନିଲେ, ଆଉ ଡାକିଲେ White Pagoda।","White Pagoda"),
("ହେଲେ ଛୋଟ ଦ୍ୱାରରେ ଭକ୍ତଙ୍କ ଭିଡ଼ ଜମିଗଲା।","ଭିଡ଼"),
("ତେଣୁ ଆଗରେ ଥାକ ଥାକ ଛାତର ହଲ୍ ଯୋଡ଼ନ୍ତୁ।","ଥାକ ଥାକ ଛାତ"),
("ଏଇଟା ଜଗମୋହନ।","ଜଗମୋହନ"),
("ହେଲେ ନୃତ୍ୟ ଓ ଭୋଗ ପାଇଁ ଜାଗା ନାହିଁ।","ଜାଗା ନାହିଁ"),
("ତେଣୁ ସେଇ ଧାଡ଼ିରେ ଆଉ ଦୁଇଟି ଯୋଡ଼ନ୍ତୁ: ନାଟମଣ୍ଡପ ଆଉ ଭୋଗମଣ୍ଡପ।","ନାଟମଣ୍ଡପ"),
("ହେଲେ ଲକ୍ଷ ଲକ୍ଷ ଭକ୍ତଙ୍କ ପେଟ ଭରିବ କେମିତି?","ଲକ୍ଷ ଲକ୍ଷ"),
("ତେଣୁ ଦୁଇଶହ ଚାଳିଶ ଚୁଲିର ରୋଷଘର ତୋଳନ୍ତୁ।","ରୋଷଘର"),
("କାଠ ଚୁଲିରେ ହାଣ୍ଡି ଉପରେ ହାଣ୍ଡି ଥାକ ଥାକ, ଆଉ ସବା ଉପରଟା ସବୁଠୁ ଆଗ ସିଝେ।","ସବୁଠୁ ଆଗ ସିଝେ"),
("ହେଲେ ମନ୍ଦିରର ଧନସମ୍ପଦ ଲୁଟିବାକୁ ଅଠର ଥର ଆକ୍ରମଣ ହେଲା।","ଅଠର ଥର"),
("ତେଣୁ ଦୁଇଟି ପାଚେରୀରେ ଘେରନ୍ତୁ: ଭିତରେ କୂର୍ମ ବେଢ଼ା, ବାହାରେ ମେଘନାଦ ପାଚେରୀ।","ମେଘନାଦ ପାଚେରୀ"),
("ହେଲେ ଏବେ ସମସ୍ତେ ତାଙ୍କ ପାଖକୁ ଆସିପାରିବେ ନାହିଁ।","ଆସିପାରିବେ ନାହିଁ"),
("ତେଣୁ ବର୍ଷକେ ଥରେ ମହାପ୍ରଭୁ ନିଜେ ନୂଆ ରଥରେ ସମସ୍ତଙ୍କ ପାଖକୁ ଆସନ୍ତି।","ନୂଆ ରଥ"),
("ଏଇଟା ରଥଯାତ୍ରା।","ରଥଯାତ୍ରା"),
("ସିଂହଦ୍ୱାର ଆଉ ବାଇଶି ପାହାଚ ଯୋଡ଼ନ୍ତୁ। ଚୂଡ଼ାରେ ଅଷ୍ଟଧାତୁର ନୀଳଚକ୍ର ବସାନ୍ତୁ।","ନୀଳଚକ୍ର"),
("ଆଉ ଜଣେ ସେବାୟତ ଯିଏ ପ୍ରତିଦିନ ଖାଲି ପାଦରେ ସେଠିକୁ ଚଢ଼ି ପତିତପାବନ ବାନା ବଦଳାନ୍ତି।","ପତିତପାବନ ବାନା"),
("ଜୟ ଜଗନ୍ନାଥ।","ଜୟ ଜଗନ୍ନାଥ"),
("ଆପଣ ତୋଳିଦେଲେ ପୁରୀର ଶ୍ରୀମନ୍ଦିର।","ଶ୍ରୀମନ୍ଦିର"),
]
def runs(t):
    out=[];cur='';mode=None
    for ch in t:
        # Noto Sans Oriya has the danda but NO comma (49px tofu); Cormorant is the reverse.
        m='od' if (('\u0b00'<=ch<='\u0b7f') or ch in '\u0964\u0965') else 'lat'
        if m is None: m=mode or 'od'
        if m!=mode and cur: out.append((mode,cur)); cur=''
        mode=m; cur+=ch
    if cur: out.append((mode,cur))
    return out
FO=od(50,600); FL=lat(62)
def wid(d,t): return sum(d.textlength(s,font=(FO if m=='od' else FL)) for m,s in runs(t))
def draw(d,xy,t,col,ow=3):
    x,y=xy
    for m,s in runs(t):
        f=FO if m=='od' else FL
        for dx in range(-ow,ow+1):
            for dy in range(-ow,ow+1):
                if dx*dx+dy*dy<=ow*ow: d.text((x+dx,y+dy),s,font=f,fill=(0,0,0,225))
        d.text((x,y),s,font=f,fill=col); x+=d.textlength(s,font=f)
def wrap(d,t,maxw):
    words=t.split(' '); lines=[]; cur=''
    for w in words:
        trial=(cur+' '+w).strip()
        if wid(d,trial)<=maxw or not cur: cur=trial
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines[:2]
tmp=Image.new('RGBA',(10,10)); dt=ImageDraw.Draw(tmp)
MAXW=W-170
for i,(txt,key) in enumerate(LINES,1):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    ls=wrap(dt,txt,MAXW)
    base=H-470-(len(ls)-1)*66
    for j,ln in enumerate(ls):
        w=wid(d,ln); x=(W-w)/2; y=base+j*66
        if key and key in ln:
            pre=ln.split(key)[0]; post=ln.split(key,1)[1]
            draw(d,(x,y),pre,WH); px=wid(d,pre)
            draw(d,(x+px,y),key,GOLD); kx=wid(d,key)
            draw(d,(x+px+kx,y),post,WH)
        else:
            draw(d,(x,y),ln,WH)
    im.save(f'{S}/subs/s{i:02d}.png')
print('subs', len(LINES))
