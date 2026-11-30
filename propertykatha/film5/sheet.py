"""Build the image storyboard contact sheet from captioned stills in sbcap/."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__))
SD=os.path.join(HERE,"sbcap")
BEATS=[("f_00030","0.1-1.8","ପଚିଶ ଲକ୍ଷର Plot ପାଇଁ / FOR A 25 LAKH PLOT"),
 ("f_00078","1.9-3.4","ପାଞ୍ଚ ଲକ୍ଷ Advance ଦେଲେ / THEY PAID 5 LAKH ADVANCE"),
 ("f_00135","3.8-5.3","Registry ଦିନ ଜଣାପଡ଼ିଲା / ON REGISTRY DAY THEY FOUND OUT"),
 ("f_00207","5.5-8.5","ଆଉ ଜଣଙ୍କ ନାଁରେ Register / THE GHOST PLOT APPEARS"),
 ("f_00300","8.9-10.7","ବିକାଳି ଅଧିକ ଟଙ୍କା ପାଇ / THE SELLER TOOK A BIGGER OFFER"),
 ("f_00366","10.9-12.8","ଲୁଚାଇ ଆଉ ଜଣଙ୍କୁ ବିକିଦେଇଥିଲେ / SOLD IT AGAIN IN SECRET"),
 ("f_00432","13.8-15.7","Plot ରେ ଦୁଇ କିଣାଳି / TWO BUYERS, ONE PLOT"),
 ("f_00504","16.0-17.5","ଜଣଙ୍କ ହାତରେ Agreement / ONE HOLDS AN AGREEMENT"),
 ("f_00561","17.9-19.5","ଆରଜଣଙ୍କ ହାତରେ Sale Deed / THE OTHER HOLDS A SALE DEED"),
 ("f_00630","19.9-21.0","ଆଉ ଜମି ତାଙ୍କର / AND THE LAND IS THEIRS"),
 ("f_00669","21.2-23.4","Registered Sale Deed / THE GHOST BURNS AWAY"),
 ("d_02460","23.9-26.0","କାରଣ Agreement ଆଉ Advance / AN AGREEMENT AND AN ADVANCE"),
 ("d_02690","26.2-27.5","ଆପଣଙ୍କୁ ମାଲିକ କରେନି / DO NOT MAKE YOU THE OWNER"),
 ("d_02900","28.5-29.3","ବାକି ରହିଲା— / WHAT IS LEFT IS"),
 ("d_03100","29.6-32.1","ବର୍ଷ ବର୍ଷର Case / YEARS OF CASE"),
 ("d_03320","32.5-33.8","ବଡ଼ Advance ଦେଲେ / IF YOU PAY A BIG ADVANCE"),
 ("d_03550","34.0-36.1","Register କରନ୍ତୁ / SHIELD 1: REGISTER THE AGREEMENT"),
 ("d_03860","37.7-39.4","ଆପଣଙ୍କ ଦାବି ଆଗରେ ରହିବ / YOUR CLAIM STAYS AHEAD"),
 ("d_04100","39.7-42.4","ନୂଆ EC ବାହାର କରନ୍ତୁ / SHIELD 2: A FRESH EC"),
 ("d_04390","42.6-45.5","ଆଗରୁ ବିକା ହୋଇଛି କି / THE OLD SALE SHOWS UP RED"),
 ("d_04750","45.8-48.2","Bank Transfer ରେ / SHIELD 3: IT LEAVES A TRACE"),
 ("d_04890","48.4-49.3","Cash ରେ ନୁହେଁ / CASH LEAVES NOTHING"),
 ("d_05200","49.7-52.3","ଫସିଛନ୍ତି କି? / THE THREE SHIELDS COME IN"),
 ("d_05460","53.7-56.0","ବନ୍ଧୁଙ୍କୁ ପଠାନ୍ତୁ / SEND IT TO A FRIEND"),
 ("d_05850","57.4-61.2","Follow କରନ୍ତୁ / END CARD, LOOPS TO FRAME 0")]
TW,TH=300,533; PAD=16; LAB=52; COLS=5
try: F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",15)
except Exception: F=ImageFont.load_default()
ims=[]
for name,tt,txt in BEATS:
    p=os.path.join(SD,name+".jpg")
    if not os.path.exists(p): print("missing",name); continue
    ims.append((Image.open(p).convert("RGB").resize((TW,TH)),tt,txt))
rows=(len(ims)+COLS-1)//COLS
CW,CH=TW+PAD*2,TH+LAB+PAD*2
sheet=Image.new("RGB",(CW*COLS,CH*rows),(14,11,9)); d=ImageDraw.Draw(sheet)
for i,(im,tt,txt) in enumerate(ims):
    x,y=(i%COLS)*CW+PAD,(i//COLS)*CH+PAD
    sheet.paste(im,(x,y))
    d.text((x,y+TH+8),"%d  %s s"%(i+1,tt),font=F,fill=(226,184,102))
    en=txt.split(" / ")[-1]
    d.text((x,y+TH+28),en[:46],font=F,fill=(176,166,150))
sheet.save(os.path.join(HERE,"storyboard.jpg"),quality=92)
print("storyboard.jpg",sheet.size,len(ims),"beats")
