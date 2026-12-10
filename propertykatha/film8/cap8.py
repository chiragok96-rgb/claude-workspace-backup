# Composites captions and the sign-off over film8/frames -> film8/final
import os, math, glob
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
FD='../film2/fonts/'
NSO=lambda s: ImageFont.truetype(FD+'noto-serif-oriya-oriya-700-normal.ttf',s)
IT =lambda s: ImageFont.truetype(FD+'inter-tight-latin-600-normal.ttf',s)
CGI=lambda s: ImageFont.truetype(FD+'cormorant-garamond-latin-600-italic.ttf',s)
CG =lambda s: ImageFont.truetype(FD+'cormorant-garamond-latin-600-normal.ttf',s)
GOLD=(226,184,102); WHT=(252,248,240)
B=[(0.03, 2.85,"ଆପଣ ଦଶ ଲକ୍ଷ ଦେଇ ଜମି କିଣିଲେ","","YOU BOUGHT LAND FOR TEN LAKH"),
   (2.95, 7.96,"ହେଲେ Registry ବେଳକୁ ଜଣାପଡ଼ିଲା","ଆହୁରି ସତୁରି ହଜାର ଦେବାକୁ ହେବ","SEVENTY THOUSAND MORE"),
   (7.96, 9.95,"ଏ ଟଙ୍କା ଯିବ ସରକାରଙ୍କୁ","","THE MONEY GOES TO THE GOVERNMENT"),
   (9.95,12.50,"ହେଲେ କାହିଁକି? ଚାଲନ୍ତୁ ବୁଝିବା","","BUT WHY?"),
   (12.50,19.12,"Stamp Duty ମାନେ ଜମି ନିଜ ନାଁରେ","କରିବାର ଖର୍ଚ୍ଚ, ପାଞ୍ଚ ପ୍ରତିଶତ","STAMP DUTY — FIVE PERCENT"),
   (19.12,26.41,"ତା'ପରେ Registration Fee","ଦୁଇ ପ୍ରତିଶତ, କୋଡ଼ିଏ ହଜାର","REGISTRATION FEE — TWO PERCENT"),
   (26.41,30.89,"ଦଲିଲରେ କମ୍ ଦାମ୍ ଲେଖି","ଟଙ୍କା ବଞ୍ଚାଇହେବ? ନା","WRITE A LOWER PRICE? NO"),
   (30.89,36.84,"ସରକାର ପ୍ରତି ଜମିର ଗୋଟିଏ","ସରକାରୀ ଦାମ୍ ଠିକ୍ କରିଛନ୍ତି","BENCHMARK VALUE"),
   (36.84,41.29,"ଦଲିଲ ଦାମ୍ କମ୍ ହେଲେ ଖର୍ଚ୍ଚ","Benchmark Value ଅନୁସାରେ ଲାଗିବ","THE HIGHER ONE DECIDES"),
   (41.29,42.86,"ଟଙ୍କା ବଞ୍ଚାଇବାକୁ ଚାହାଁନ୍ତି?","","WANT TO SAVE MONEY?"),
   (42.86,48.26,"ଜମି ମା', ପତ୍ନୀ ବା ଝିଅଙ୍କ ନାଁରେ","କିଣନ୍ତୁ, ସାତ ବଦଳରେ ଛଅ ପ୍ରତିଶତ","SEVEN BECOMES SIX"),
   (48.26,50.96,"ମାନେ ଦଶ ଲକ୍ଷରେ ଦଶ ହଜାର ବଞ୍ଚିବ","","TEN THOUSAND SAVED"),
   (50.96,56.81,"ବାପା ପୁଅକୁ ଜମି ଦାନ କଲେ","ତାହାକୁ Gift Deed କୁହାଯାଏ, ମାଗଣା?","GIFT DEED — IS IT FREE?"),
   (56.81,61.93,"ନା, ସେଠି ବି ସାତ ପ୍ରତିଶତ","ଝିଅ ବା ବୋହୂଙ୍କୁ ଦେଲେ ଛଅ ପ୍ରତିଶତ","SON SEVEN, DAUGHTER SIX"),
   (61.93,67.85,"ଉତ୍ତରାଧିକାରରେ ଜମି ପାଇଲେ Stamp Duty ନାହିଁ","କେବଳ ତହସିଲରେ Mutation ଦରକାର","INHERITANCE — NO STAMP DUTY"),
   (67.85,72.53,"Registry ପୂର୍ବରୁ IGR Odisha ରେ","ନିଜ ଜମିର ଖର୍ଚ୍ଚ ଦେଖିନିଅନ୍ତୁ","CHECK BEFORE YOU REGISTER"),
   # the closing line used to have no caption and no picture: the end card simply ate the
   # last seven and a half seconds of the voiceover.
   (72.53,77.02,"ଜମି କିଣୁଥିବା ପରିଚିତଙ୍କୁ","ଏହି ଭିଡିଓଟି ପଠାନ୍ତୁ","SEND THIS TO SOMEONE BUYING LAND")]
EC0,EC1=77.02,79.97
def runs(line):
    out,cur,od=[],"",None
    for ch in line:
        o=('଀'<=ch<='୿')
        if ch==' ' and cur: cur+=ch; continue
        if od is None or o==od: cur+=ch; od=o
        else: out.append((cur,od)); cur,od=ch,o
    if cur: out.append((cur,od))
    return out
def fitsz(d,line,base,maxw):
    s=base
    while s>34:
        parts=runs(line); fo,fl=NSO(s),CGI(int(s*1.12))
        if sum(d.textlength(t,font=(fo if o else fl)) for t,o in parts)<=maxw: return s
        s-=2
    return s
def mixed(d,line,cy,y,sz):
    parts=runs(line); fo,fl=NSO(sz),CGI(int(sz*1.12))
    w=sum(d.textlength(t,font=(fo if o else fl)) for t,o in parts); x=cy-w/2
    for t,o in parts:
        f=fo if o else fl
        d.text((x,y),t,font=f,fill=(WHT if o else GOLD),anchor='ls'); x+=d.textlength(t,font=f)
def build_cap(l1,l2,en):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    y2=1452; y1=y2-(96 if l2 else 0)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rectangle([0,y1-128,W,y2+78],fill=(12,7,3,132))
    lay=Image.alpha_composite(lay,sh.filter(ImageFilter.GaussianBlur(36))); d=ImageDraw.Draw(lay)
    if l1: mixed(d,l1,540,y1,fitsz(d,l1,62,900))
    if l2: mixed(d,l2,540,y2,fitsz(d,l2,62,900))
    if en: d.text((540,y2+58),en,font=IT(27),fill=GOLD,anchor='ms')
    return lay
def build_end():
    # The established PropertyKatha end card: cream field, logo in a gold ring, the name
    # in Cormorant (mixed case, as on films 1-5), the line, the FOLLOW pill.
    lay=Image.new('RGBA',(W,H),(0,0,0,0))
    gl=Image.new('L',(W,H),0); ImageDraw.Draw(gl).ellipse([-760,-300,1840,2220],fill=255)
    gl=gl.filter(ImageFilter.GaussianBlur(150))
    cream=Image.new('RGBA',(W,H),(248,238,218,255)); cream.putalpha(gl)
    lay=Image.alpha_composite(lay,cream)
    d=ImageDraw.Draw(lay)
    y0=600; LS=290
    LG=Image.open('../deliverables/propertykatha_logo.png').convert('RGBA').resize((LS,LS),Image.LANCZOS)
    lx,ly=W//2-LS//2,y0+8
    lay.paste(LG,(lx,ly),LG); d=ImageDraw.Draw(lay)
    d.ellipse([lx-10,ly-10,lx+LS+10,ly+LS+10],outline=GOLD+(255,),width=4)
    d.text((540,y0+420),'PropertyKatha',font=CG(104),fill=(59,36,22,255),anchor='ms')
    d.text((540,y0+478),'ODISHA PROPERTY, EXPLAINED',font=IT(30),fill=(122,82,38,255),anchor='ms')
    pw,ph,py=300,82,y0+518
    d.rounded_rectangle([540-pw//2,py,540+pw//2,py+ph],radius=41,fill=(59,36,22,255))
    d.text((540,py+ph/2+12),'FOLLOW',font=IT(33),fill=(240,217,160,255),anchor='ms')
    return lay
LAYERS=[build_cap(a,b,c) for _,_,a,b,c in B]; ENDL=build_end()
os.makedirs('final',exist_ok=True)
def alpha_of(t,a,b,fi=.20,fo=.20):
    # strictly inside the beat: two caption blocks can never be on screen together
    if t<a or t>b: return 0.0
    if t<a+fi: return (t-a)/fi
    if t>b-fo: return max(0.0,(b-t)/fo)
    return 1.0
def one(i):
    src='frames/f_%05d.png'%i; dst='final/f_%05d.png'%i
    if os.path.exists(dst) or not os.path.exists(src): return
    t=i/FPS; im=Image.open(src).convert('RGBA')
    for k,(a,b,l1,l2,en) in enumerate(B):
        al=alpha_of(t,a,b)
        if al>0.004:
            L=LAYERS[k]
            if al<1 or True:
                dy=int((1-al)*16)
                lay=Image.new('RGBA',(W,H),(0,0,0,0)); lay.paste(L,(0,dy))
                A=lay.getchannel('A').point(lambda v,m=al: int(v*m)); lay.putalpha(A)
                im=Image.alpha_composite(im,lay)
    ae=alpha_of(t,EC0,EC1,.55,.01)
    if ae>0.004:
        lay=ENDL.copy(); A=lay.getchannel('A').point(lambda v,m=ae: int(v*m)); lay.putalpha(A)
        im=Image.alpha_composite(im,lay)
    im.convert('RGB').save(dst,compress_level=1)
    try: os.remove(src)
    except OSError: pass
if __name__=='__main__':
    idx=sorted(int(os.path.basename(f)[2:7]) for f in glob.glob('frames/f_*.png'))
    with Pool(6) as p:
        for n,_ in enumerate(p.imap_unordered(one,idx,chunksize=24)):
            if n%400==0: print(n,flush=True)
    print('done',len(idx))
