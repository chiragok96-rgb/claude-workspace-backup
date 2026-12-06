import os, glob
from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__))
B=[("00100","0.1-1.8","MAANA - rope and pegs walk the plot"),("00400","2.3-3.9","GUNTHA - iron stakes and chain"),
   ("00750","4.3-6.2","DECIMAL - a gold survey grid"),("01100","6.7-9.8","SQUARE FEET - fine blueprint mesh"),
   ("01150","10.3-12.1","ONE LAND, FOUR MEASURES - all four at once"),("01600","14.5-18.1","1 DECIMAL = 435 SQ FT"),
   ("01950","18.6-20.7","1 GUNTHA = 2 1/2 DECIMAL"),("02250","21.1-23.7","MAANA CHANGES BY REGION"),
   ("02700","24.1-27.9","THE FATHER'S 2 GUNTHA"),("03200","28.2-33.2","= 5 DECIMAL = 2,178 SQ FT"),
   ("03800","33.7-39.9","THE ARCHITECT ASKS: LENGTH AND WIDTH?"),("04200","40.3-43.5","33 x 66 FT - OPEN COURTYARD HOUSE"),
   ("04600","44.0-47.1","SAME AREA, 22 x 99 FT - IT RUNS AWAY"),("04800","47.4-48.4","BOTH ARE FIVE DECIMAL"),
   ("05000","48.7-50.5","ONE GIVES AN OPEN HOUSE"),("05200","50.7-52.6","THE OTHER, A NARROW LANE"),
   ("05650","55.2-56.5","CHECK THE AREA ON THE PATTA"),("06000","56.7-59.5","HAVE AN AMIN MEASURE IT"),
   ("06300","62.1-64.1","AREA = HOW MUCH. SHAPE = WHAT HOUSE"),("06650","64.5-68.0","ONE MAANA = HOW MANY GUNTHA?"),
   ("07100","69.3-72.9","FOLLOW - END CARD UNDER THE LAST LINE")]
TW,TH,PAD,LAB,COLS=200,356,12,44,5
try: F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",12)
except Exception: F=ImageFont.load_default()
ims=[]
for n,tt,txt in B:
    p=os.path.join(H,"sb","d_%s.png"%n)
    if os.path.exists(p): ims.append((Image.open(p).convert("RGB").resize((TW,TH)),tt,txt))
    else: print("missing",n)
rows=(len(ims)+COLS-1)//COLS; CW,CH=TW+PAD*2,TH+LAB+PAD*2
sh=Image.new("RGB",(CW*COLS,CH*rows),(14,11,9)); d=ImageDraw.Draw(sh)
for i,(im,tt,txt) in enumerate(ims):
    x,y=(i%COLS)*CW+PAD,(i//COLS)*CH+PAD
    sh.paste(im,(x,y)); d.text((x,y+TH+6),"%d  %s s"%(i+1,tt),font=F,fill=(226,184,102))
    d.text((x,y+TH+24),txt[:40],font=F,fill=(176,166,150))
sh.save(os.path.join(H,"storyboard.jpg"),quality=92); print("storyboard.jpg",sh.size,len(ims))
