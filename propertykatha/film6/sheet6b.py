import os
from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__))
B=[(30,"1.0","Plot, rope and pegs - MAANA"),(96,"3.2","GUNTHA - stakes and chain"),
 (165,"5.5","DECIMAL - gold survey grid"),(255,"8.5","SQUARE FEET - blueprint mesh"),
 (345,"11.5","One land, four measures"),(480,"16.0","1 DECIMAL = 435 SQ FT"),
 (585,"19.5","1 GUNTHA = 2.5 DECIMAL"),(675,"22.5","MAANA changes by region"),
 (810,"27.0","The father's 2 GUNTHA"),(945,"31.5","= 5 decimal = 2,178 sq ft"),
 (1140,"38.0","Architect: length and width?"),(1260,"42.0","33 x 66 ft - open courtyard"),
 (1380,"46.0","22 x 99 ft - same area, long"),(1440,"48.0","Both are five decimal"),
 (1500,"50.0","One gives an open house"),(1560,"52.0","The other, a narrow lane"),
 (1695,"56.5","Check the area on the patta"),(1815,"60.5","Have an amin measure it"),
 (1890,"63.0","Area = how much, shape = what"),(1995,"66.5","1 maana = how many guntha?"),
 (2130,"71.0","Follow - end card")]
TW,TH,PAD,LAB,COLS=200,356,12,42,5
F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",12)
FB=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",12)
ims=[]
for n,tt,txt in B:
    p=os.path.join(H,"bl","f_%05d.png"%n)
    if os.path.exists(p): ims.append((Image.open(p).convert("RGB").resize((TW,TH),Image.LANCZOS),tt,txt))
    else: print("missing",n)
rows=(len(ims)+COLS-1)//COLS; CW,CH=TW+PAD*2,TH+LAB+PAD*2
sh=Image.new("RGB",(CW*COLS,CH*rows),(14,11,9)); d=ImageDraw.Draw(sh)
for i,(im,tt,txt) in enumerate(ims):
    x,y=(i%COLS)*CW+PAD,(i//COLS)*CH+PAD
    sh.paste(im,(x,y)); d.text((x,y+TH+6),"%d   %s s"%(i+1,tt),font=FB,fill=(226,184,102))
    d.text((x,y+TH+23),txt[:38],font=F,fill=(176,166,150))
sh.save(os.path.join(H,"storyboard.jpg"),quality=93); print("storyboard.jpg",sh.size,len(ims))
