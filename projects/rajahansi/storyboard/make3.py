# python3 -I storyboard/make3.py STILLS_DIR LUT OUT_DIR
import sys,glob,subprocess,textwrap,pathlib
from PIL import Image,ImageDraw,ImageFont
D,L,O=sys.argv[1:4];fs=sorted(glob.glob(D+'/s_*.jpg'));R=str(pathlib.Path(__file__).resolve().parent.parent)
C=[("The town from the air","before the voice","PLACE 1: HER STREET","The whole town at dusk. We glide down into her street."),
("SE CHUNA LAGA","0.7 - 1.6 s","PLACE 1: HER STREET","White chuna on the leaf. Same shot, camera eases back."),
("BANARASI PANA","1.6 - 2.9 s","PLACE 1: HER STREET","Her shop sign lights up, letter by letter."),
("MAHAKA RE, KINI NEI MANA","2.9 - 5.0 s","PLACE 1: HER STREET","Scent writes the word. The same sign flips to KINI NEI MANA."),
("RATI HELE, SAPANA RE AASI","5.2 - 7.4 s","PLACE 2: THE HOUSE","Windows of the town light up as RATI HELE. She sews the rest."),
("JHARAKA RE DEKHAUCHI JANHA","7.7 - 9.4 s","PLACE 2: THE HOUSE","Lamp-lit wood, stitched cloth, and the moon above her roof."),
("HO NAKHARA SE DEKHAI","9.5 - 11.0 s","PLACE 2: THE HOUSE","Bulb sign over her mirror, lipstick on the glass."),
("DELA JEBE PHASEI","11.2 - 12.2 s","PLACE 3: THE FAIR","A game stall at the night fair. Brass letters lock him in."),
("GHAILA MU HEI JAICHI","12.3 - 13.6 s","PLACE 3: THE FAIR","The next stall, a few steps away. Stitched on his heart."),
("RAJAHANSI TA CHALI RE","14.0 - 16.5 s","PLACE 4: THE RIVER STEPS","Each stair lights as she walks. The main hook, held long."),
("NIA LAGI JAUCHI","16.6 - 18.1 s","PLACE 4: THE RIVER STEPS","Same steps, lower down. Fire on the water, floating lamps."),
("BANAHANSI TA RUPA RE","18.6 - 21.0 s","PLACE 5: THE SKY","Every block is a small goose. The town glows below."),
("MEGHA JHARI JAUCHI","21.1 - 23.0 s","BACK TO PLACE 1","Rain on her street. Up into the cloud, and the film loops.")]
W,H=760,1351;f=lambda n,s:ImageFont.truetype(f'{R}/fonts/{n}.ttf',s);assert len(fs)==len(C)
def fit(d,t,w,s):
    while d.textlength(t,font=f('en',s))>w:s-=1
    return f('en',s)
for k,(a,b) in enumerate([(0,4),(4,8),(8,13)]):
    P=40;B=300;rows=(b-a+1)//2;im=Image.new('RGB',(2*(W+P)+P,rows*(H+B+P)+P),'#14171c');d=ImageDraw.Draw(im)
    for n,i in enumerate(range(a,b)):
        x=P+n%2*(W+P);y=P+n//2*(H+B+P);t=f'{D}/_b{i}.png';subprocess.run(['ffmpeg','-v','error','-y','-i',fs[i],'-vf',f'format=gbrp,lut3d={L},scale={W}:{H}:flags=lanczos',t],check=True);im.paste(Image.open(t),(x,y))
        d.text((x+2,y+H+14),C[i][2],font=f('en',27),fill='#8fd0c4');d.text((x+W-d.textlength(C[i][1],font=f('en',27)),y+H+14),C[i][1],font=f('en',27),fill='#9aa3b2');q=f'{i+1}. {C[i][0]}';d.text((x+2,y+H+56),q,font=fit(d,q,W-6,42),fill='#ffc85a');yy=y+H+122
        for l in textwrap.wrap(C[i][3],37):d.text((x+2,yy),l,font=f('en',38),fill='#f7f2e8');yy+=50
    if (b-a)%2:
        x=P+W+P+30;y=P+(rows-1)*(H+B+P)+160;d.text((x,y),'How it gets slower',font=f('en',58),fill='#ffc85a');y+=130
        for h,t in [('5 places, not 12','The old film had 12 places in 23 seconds, so the camera always rushed.'),('5 big moves, not 11','The rest are slow drifts inside the same place.'),('Words stay','A finished word stays in view while the next one is sung.'),('Always something alive','People, lamps, birds, smoke and water keep moving, so slow never feels empty.')]:
            d.text((x,y),h,font=f('en',44),fill='#8fd0c4');y+=62
            for l in textwrap.wrap(t,34):d.text((x,y),l,font=f('en',38),fill='#f7f2e8');y+=50
            y+=46
    im.save(f'{O}/dense_board_{k+1}.jpg',quality=91)
