# python3 -I storyboard/make4.py MAIN_DIR STRIP_DIR LUT OUT_DIR   (stills of film3.js, see README "Third film")
import sys,glob,subprocess,textwrap,pathlib,io
from PIL import Image,ImageDraw,ImageFont
M,Q,L,O=sys.argv[1:5];R=str(pathlib.Path(__file__).resolve().parent.parent)
num=lambda p:float(pathlib.Path(p).stem.split('_')[1].replace('s',''))
ms=sorted(glob.glob(M+'/s_*.jpg'));qs=sorted(glob.glob(Q+'/s_*.jpg'));assert len(ms)==12 and len(qs)==20,(len(ms),len(qs))
F=lambda s:ImageFont.truetype(f'{R}/fonts/en.ttf',s)
def pic(p,W,H):return Image.open(io.BytesIO(subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'format=gbrp,lut3d={L},scale={W}:{H}:flags=lanczos','-f','image2pipe','-c:v','png','-'],check=True,capture_output=True).stdout)).convert('RGB')
C=[("SE CHUNA LAGA","0.7 - 1.6 s","Same opening. White chuna written on the leaf."),
("BANARASI PANA","1.6 - 2.9 s","Her shop sign lights up, letter by letter."),
("TA MAHAKA RE, KINI NEI MANA","2.9 - 4.9 s","The scent circles him. He floats in it, dreaming and drooling."),
("RATI HELE, SAPANA RE AASI","5.2 - 7.4 s","She only stands and looks at him. The words sew themselves."),
("JHARAKA RE DEKHAUCHI JANHA","7.7 - 9.2 s","Only her in the window. No second doll behind."),
("HO NAKHARA SE DEKHAI","9.5 - 11.0 s","She walks in to her mirror and winks."),
("DELA JEBE PHASEI","11.2 - 12.0 s","Only the cage, him, her and the open sky."),
("GHAILA MU HEI JAICHI","12.3 - 13.6 s","The arrow stays in the front, top of the heart."),
("RAJAHANSI TA CHALI RE","14.0 - 16.5 s","Clean palace stairs. She never stops walking."),
("NIA LAGI JAUCHI","16.6 - 18.1 s","Fire rises behind her while she still walks."),
("BANAHANSI TA RUPA RE","18.6 - 21.0 s","She flies. Hundreds of birds make the word."),
("MEGHA JHARI JAUCHI","21.1 - 22.5 s","The birds turn into the cloud, and it rains.")]
W,H=600,1067;P=36;B=230
def fit(d,t,w,s):
    while d.textlength(t,font=F(s))>w:s-=1
    return F(s)
for k in range(2):
    im=Image.new('RGB',(3*(W+P)+P,2*(H+B+P)+P),'#14171c');d=ImageDraw.Draw(im)
    for n in range(6):
        i=k*6+n;x=P+n%3*(W+P);y=P+n//3*(H+B+P);im.paste(pic(ms[i],W,H),(x,y))
        q=f'{i+1}. {C[i][0]}';d.text((x,y+H+16),q,font=fit(d,q,W,36),fill='#ffc85a');d.text((x,y+H+66),C[i][1],font=F(25),fill='#8fd0c4');yy=y+H+106
        for l in textwrap.wrap(C[i][2],34):d.text((x,yy),l,font=F(32),fill='#f7f2e8');yy+=42
    im.save(f'{O}/elegant_board_{k+1}.jpg',quality=91)
N=[("A. The arrow","It flies through the middle, the camera goes with it, and it lands on the heart."),
("B. The walk and the fire","One step on every beat. She keeps coming down while NIA burns behind her."),
("C. From fire to sky","The camera only rises. She flies in with the birds. No cloud."),
("D. The loop","The camera falls with the rain onto the town. The last picture is the first picture.")]
w,h=372,661;G=14;T=150
im=Image.new('RGB',(5*w+4*G+2*P,4*(h+T+P)+P),'#14171c');d=ImageDraw.Draw(im)
for r in range(4):
    y=P+r*(h+T+P);d.text((P,y),N[r][0],font=F(46),fill='#ffc85a');d.text((P,y+68),N[r][1],font=fit(d,N[r][1],5*w+4*G,36),fill='#f7f2e8')
    for c in range(5):im.paste(pic(qs[r*5+c],w,h),(P+c*(w+G),y+T-14))
im.save(f'{O}/elegant_board_3.jpg',quality=91)
