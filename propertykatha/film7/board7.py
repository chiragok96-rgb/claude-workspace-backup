# builds the approval board: beat stills + Odia hero caption + small gold English label
import glob, os
from PIL import Image, ImageDraw, ImageFont
FD='../film2/fonts/'
NSO=lambda s: ImageFont.truetype(FD+'noto-serif-oriya-oriya-700-normal.ttf',s)
IT =lambda s: ImageFont.truetype(FD+'inter-tight-latin-600-normal.ttf',s)
CGI=lambda s: ImageFont.truetype(FD+'cormorant-garamond-latin-600-italic.ttf',s)
GOLD=(226,184,102); WHT=(252,248,240)
def runs(line):
    out,cur,od=[],"",None
    for ch in line:
        o=('଀'<=ch<='୿')
        if ch==' ' and cur: cur+=ch; continue
        if od is None or o==od: cur+=ch; od=o
        else: out.append((cur,od)); cur,od=ch,o
    if cur: out.append((cur,od))
    return out
def mixed(d,line,cy,y,sz):
    parts=runs(line); fo,fl=NSO(sz),CGI(int(sz*1.12))
    w=sum(d.textlength(t,font=(fo if o else fl)) for t,o in parts)
    x=cy-w/2
    for t,o in parts:
        f=fo if o else fl; col=WHT if o else GOLD
        d.text((x,y),t,font=f,fill=col,anchor='ls'); x+=d.textlength(t,font=f)
BEATS=[(1.7,"ଆପଣ ଦଶ ଲକ୍ଷ ଦେଇ ଜମି କିଣିଲେ","","YOU BOUGHT LAND FOR TEN LAKH",""),
 (6.7,"ହେଲେ Registry ବେଳକୁ ଜଣାପଡ଼ିଲା","ଆହୁରି ସତୁରି ହଜାର ଦେବାକୁ ହେବ","SEVENTY THOUSAND MORE","BUYER — lower left"),
 (11.0,"ଏ ଟଙ୍କା ଯିବ ସରକାରଙ୍କୁ","","THE MONEY GOES TO THE GOVERNMENT",""),
 (14.8,"ହେଲେ କାହିଁକି? ଚାଲନ୍ତୁ ବୁଝିବା","","BUT WHY?",""),
 (21.5,"Stamp Duty ମାନେ ଜମି ନିଜ ନାଁରେ","କରିବାର ଖର୍ଚ୍ଚ, ପାଞ୍ଚ ପ୍ରତିଶତ","STAMP DUTY — FIVE PERCENT",""),
 (28.6,"ତା'ପରେ Registration Fee","ଦୁଇ ପ୍ରତିଶତ, କୋଡ଼ିଏ ହଜାର","REGISTRATION FEE — TWO PERCENT",""),
 (33.7,"ଦଲିଲରେ କମ୍ ଦାମ୍ ଲେଖି","ଟଙ୍କା ବଞ୍ଚାଇହେବ? ନା","WRITE A LOWER PRICE? NO","HAND writing — right of centre"),
 (39.7,"ସରକାର ପ୍ରତି ଜମିର ଗୋଟିଏ","ସରକାରୀ ଦାମ୍ ଠିକ୍ କରିଛନ୍ତି","BENCHMARK VALUE",""),
 (46.9,"ଦଲିଲ ଦାମ୍ କମ୍ ହେଲେ ଖର୍ଚ୍ଚ","Benchmark Value ଅନୁସାରେ ଲାଗିବ","THE HIGHER ONE DECIDES",""),
 (52.9,"ଟଙ୍କା ବଞ୍ଚାଇବାକୁ ଚାହାଁନ୍ତି?","","WANT TO SAVE MONEY?",""),
 (56.9,"ଜମି ମା', ପତ୍ନୀ ବା ଝିଅଙ୍କ ନାଁରେ","କିଣନ୍ତୁ, ସାତ ବଦଳରେ ଛଅ ପ୍ରତିଶତ","SEVEN BECOMES SIX","MOTHER / WIFE / DAUGHTER — right"),
 (60.3,"ମାନେ ଦଶ ଲକ୍ଷରେ ଦଶ ହଜାର ବଞ୍ଚିବ","","TEN THOUSAND SAVED",""),
 (64.8,"ବାପା ପୁଅକୁ ଜମି ଦାନ କଲେ","ତାହାକୁ Gift Deed କୁହାଯାଏ, ମାଗଣା?","GIFT DEED — IS IT FREE?","FATHER and SON — either side"),
 (70.1,"ନା, ସେଠି ବି ସାତ ପ୍ରତିଶତ","ଝିଅ ବା ବୋହୂଙ୍କୁ ଦେଲେ ଛଅ ପ୍ରତିଶତ","SON SEVEN, DAUGHTER SIX",""),
 (74.0,"ଉତ୍ତରାଧିକାରରେ ଜମି ପାଇଲେ Stamp Duty ନାହିଁ","କେବଳ ତହସିଲରେ Mutation ଦରକାର","INHERITANCE — NO STAMP DUTY",""),
 (77.8,"Registry ପୂର୍ବରୁ IGR Odisha ରେ","ନିଜ ଜମିର ଖର୍ଚ୍ଚ ଦେଖିନିଅନ୍ତୁ","CHECK BEFORE YOU REGISTER",""),
 (81.5,"","","PROPERTYKATHA","")]
os.makedirs('boards',exist_ok=True)
tiles=[]
for t,l1,l2,en,ch in BEATS:
    f='sb/d_%05d.png'%round(t*100)
    im=Image.open(f).convert('RGB'); d=ImageDraw.Draw(im)
    # caption plate, kept clear of the top 250 px and bottom 450 px
    y2=1452; y1=y2-(96 if l2 else 0)
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ds=ImageDraw.Draw(sh)
    ds.rectangle([0,y1-120,1080,y2+70],fill=(14,8,4,118))
    im=Image.alpha_composite(im.convert('RGBA'),sh.filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(34))).convert('RGB')
    d=ImageDraw.Draw(im)
    if l1: mixed(d,l1,540,y1,60)
    if l2: mixed(d,l2,540,y2,60)
    if en: d.text((540,y2+58),en,font=IT(27),fill=GOLD,anchor='ms')
    tag='%.1fs'%t
    d.text((34,36),tag,font=IT(30),fill=(190,170,140),anchor='ls')
    if ch: d.text((540,300),'CHARACTER SPACE: '+ch,font=IT(26),fill=(255,205,120),anchor='ms')
    im.save('boards/b_%05d.jpg'%round(t*100),quality=92)
    tiles.append(im.resize((360,640)))
S=Image.new('RGB',(360*6,640*3),'#0d0906')
for i,im in enumerate(tiles): S.paste(im,((i%6)*360,(i//6)*640))
S.save('storyboard7.jpg',quality=90)
print('board ok',len(tiles))
