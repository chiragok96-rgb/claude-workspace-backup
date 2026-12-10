# Composites captions and the sign-off over film7/frames -> film7/final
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
B=[(0.00,3.40,"ଆପଣ ଦଶ ଲକ୍ଷ ଦେଇ ଜମି କିଣିଲେ","","YOU BOUGHT LAND FOR TEN LAKH"),
   (3.76,9.60,"ହେଲେ Registry ବେଳକୁ ଜଣାପଡ଼ିଲା","ଆହୁରି ସତୁରି ହଜାର ଦେବାକୁ ହେବ","SEVENTY THOUSAND MORE"),
   (9.99,12.00,"ଏ ଟଙ୍କା ଯିବ ସରକାରଙ୍କୁ","","THE MONEY GOES TO THE GOVERNMENT"),
   (12.53,16.56,"ହେଲେ କାହିଁକି? ଚାଲନ୍ତୁ ବୁଝିବା","","BUT WHY?"),
   (16.86,26.09,"Stamp Duty ମାନେ ଜମି ନିଜ ନାଁରେ","କରିବାର ଖର୍ଚ୍ଚ, ପାଞ୍ଚ ପ୍ରତିଶତ","STAMP DUTY — FIVE PERCENT"),
   (26.45,30.85,"ତା'ପରେ Registration Fee","ଦୁଇ ପ୍ରତିଶତ, କୋଡ଼ିଏ ହଜାର","REGISTRATION FEE — TWO PERCENT"),
   (31.15,36.33,"ଦଲିଲରେ କମ୍ ଦାମ୍ ଲେଖି","ଟଙ୍କା ବଞ୍ଚାଇହେବ? ନା","WRITE A LOWER PRICE? NO"),
   (36.62,42.73,"ସରକାର ପ୍ରତି ଜମିର ଗୋଟିଏ","ସରକାରୀ ଦାମ୍ ଠିକ୍ କରିଛନ୍ତି","BENCHMARK VALUE"),
   (43.03,50.80,"ଦଲିଲ ଦାମ୍ କମ୍ ହେଲେ ଖର୍ଚ୍ଚ","Benchmark Value ଅନୁସାରେ ଲାଗିବ","THE HIGHER ONE DECIDES"),
   (51.10,54.75,"ଟଙ୍କା ବଞ୍ଚାଇବାକୁ ଚାହାଁନ୍ତି?","","WANT TO SAVE MONEY?"),
   (54.75,58.97,"ଜମି ମା', ପତ୍ନୀ ବା ଝିଅଙ୍କ ନାଁରେ","କିଣନ୍ତୁ, ସାତ ବଦଳରେ ଛଅ ପ୍ରତିଶତ","SEVEN BECOMES SIX"),
   (58.97,61.64,"ମାନେ ଦଶ ଲକ୍ଷରେ ଦଶ ହଜାର ବଞ୍ଚିବ","","TEN THOUSAND SAVED"),
   (61.90,67.66,"ବାପା ପୁଅକୁ ଜମି ଦାନ କଲେ","ତାହାକୁ Gift Deed କୁହାଯାଏ, ମାଗଣା?","GIFT DEED — IS IT FREE?"),
   (67.90,72.40,"ନା, ସେଠି ବି ସାତ ପ୍ରତିଶତ","ଝିଅ ବା ବୋହୂଙ୍କୁ ଦେଲେ ଛଅ ପ୍ରତିଶତ","SON SEVEN, DAUGHTER SIX"),
   (72.40,75.60,"ଉତ୍ତରାଧିକାରରେ ଜମି ପାଇଲେ Stamp Duty ନାହିଁ","କେବଳ ତହସିଲରେ Mutation ଦରକାର","INHERITANCE — NO STAMP DUTY"),
   (75.60,79.90,"Registry ପୂର୍ବରୁ IGR Odisha ରେ","ନିଜ ଜମିର ଖର୍ଚ୍ଚ ଦେଖିନିଅନ୍ତୁ","CHECK BEFORE YOU REGISTER")]
EC0,EC1=80.00,83.00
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
    lay=Image.new('RGBA',(W,H),(0,0,0,0))
    gl=Image.new('L',(W,H),0); ImageDraw.Draw(gl).ellipse([-320,430,1400,1700],fill=255)
    gl=gl.filter(ImageFilter.GaussianBlur(170))
    cream=Image.new('RGBA',(W,H),(248,238,218,255)); cream.putalpha(gl); lay=Image.alpha_composite(lay,cream)
    d=ImageDraw.Draw(lay); LS=286
    LG=Image.open('../deliverables/propertykatha_logo.png').convert('RGBA').resize((LS,LS),Image.LANCZOS)
    ly=700; lay.paste(LG,(540-LS//2,ly),LG); d=ImageDraw.Draw(lay)
    d.ellipse([540-LS//2-9,ly-9,540+LS//2+9,ly+LS+9],outline=GOLD+(255,),width=4)
    NAME='PROPERTYKATHA'; LSP=11; sz=96
    while sz>40:
        f=CG(sz); wdt=sum(d.textlength(c,font=f) for c in NAME)+LSP*(len(NAME)-1)
        if wdt<=880: break
        sz-=2
    f=CG(sz); wdt=sum(d.textlength(c,font=f) for c in NAME)+LSP*(len(NAME)-1); x=540-wdt/2
    for ch in NAME: d.text((x,ly+LS+96),ch,font=f,fill=(59,36,22,255),anchor='ls'); x+=d.textlength(ch,font=f)+LSP
    d.text((540,ly+LS+150),'ODISHA PROPERTY, EXPLAINED',font=IT(29),fill=(122,82,38,255),anchor='ma')
    py=ly+LS+206
    d.rounded_rectangle([390,py,690,py+84],radius=42,fill=(59,36,22,255))
    d.text((540,py+24),'FOLLOW',font=IT(34),fill=(240,217,160,255),anchor='ma')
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
