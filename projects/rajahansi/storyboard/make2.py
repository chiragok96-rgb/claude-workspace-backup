# python3 -I storyboard/make.py STILLS_DIR LUT OUT_DIR
import sys,glob,subprocess,textwrap,pathlib
from PIL import Image,ImageDraw,ImageFont
D,L,O=sys.argv[1:4];fs=sorted(glob.glob(D+'/s_*.jpg'));R=str(pathlib.Path(__file__).resolve().parent.parent)
C=[("SE CHUNA LAGA","0.0 - 1.6 s","Real white chuna. A brass spatula writes it on a giant paan leaf.","Camera dips into the green leaf. The green becomes the shop board."),
("BANARASI PANA","1.6 - 2.9 s","Paint. The board of her paan stall is painted as he sings.","Scent smoke rises from the paan."),
("MAHAKA RE","2.9 - 5.2 s","The scent itself. Smoke writes it. MANA is the price tag on his heart.","He floats up and lands softly in his bed."),
("SAPANA RE AASI","5.2 - 7.7 s","Cloth and gold thread. Tiny she sews the word on his quilt.","The gold thread pulls up into moonlight."),
("JHARAKA RE JANHA","7.7 - 9.4 s","Moonlight shining through letters cut in the window wood.","The round moon becomes the round mirror."),
("NAKHARA","9.4 - 11.1 s","Her lipstick, on the mirror. The reflection winks.","The gold mirror ring drops and becomes the cage ring."),
("PHASEI","11.1 - 12.3 s","Gold bars. The letters slam down one by one and lock him in.","The cage melts into his red heart."),
("GHAILA","12.3 - 13.9 s","Red stitches on the bandage of his wounded heart.","The red heart shrinks to the red alta on her foot."),
("RAJAHANSI TA CHALI RE","13.9 - 16.5 s","Stone mosaic steps. Each word lights when she steps. Main hook.","Her last step leaves a spark."),
("NIA LAGI JAUCHI","16.5 - 18.4 s","Fire. NIA burns behind her, the rest glows as embers.","Sparks fly up and turn into white birds."),
("BANAHANSI TA RUPA RE","18.4 - 21.0 s","A flock of birds forms the word. The rest is woven on her pallu.","The flock melts into one white cloud."),
("MEGHA JHARI JAUCHI","21.0 - 23.0 s","The cloud is the word. Rain drops make the rest.","One drop lands on a paan leaf: back to picture 1.")]
W,H=760,1351;f=lambda n,s:ImageFont.truetype(f'{R}/fonts/{n}.ttf',s);fi,ft,fb,fs2=f('en',38),f('en',29),f('en',40),f('en',35)
assert len(fs)==len(C)
for k in range(3):
    P=40;B=390;im=Image.new('RGB',(2*(W+P)+P,2*(H+B+P)+P),'#14171c');d=ImageDraw.Draw(im)
    for n in range(4):
        i=k*4+n;x=P+n%2*(W+P);y=P+n//2*(H+B+P);t=f'{D}/_b{i}.png';subprocess.run(['ffmpeg','-v','error','-y','-i',fs[i],'-vf',f'format=gbrp,lut3d={L},scale={W}:{H}:flags=lanczos',t],check=True);im.paste(Image.open(t),(x,y))
        d.text((x+2,y+H+16),f'{i+1}. {C[i][0]}',font=fi,fill='#ffc85a');d.text((x+W-d.textlength(C[i][1],font=ft),y+H+24),C[i][1],font=ft,fill='#9aa3b2');yy=y+H+92
        for l in textwrap.wrap('Made of: '+C[i][2],36):d.text((x+2,yy),l,font=fb,fill='#f7f2e8');yy+=52
        yy+=12
        for l in textwrap.wrap('Then: '+C[i][3],43):d.text((x+2,yy),l,font=fs2,fill='#8fd0c4');yy+=45
    im.save(f'{O}/words_board_{k+1}.jpg',quality=92)
