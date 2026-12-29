# python3 -I storyboard/make.py STILLS_DIR LUT OUT_DIR
import sys,glob,subprocess,textwrap,pathlib
from PIL import Image,ImageDraw,ImageFont
D,L,O=sys.argv[1:4];fs=sorted(glob.glob(D+'/s_*.jpg'));R=str(pathlib.Path(__file__).resolve().parent.parent)
C=[("Banarasi pana","0.0 - 2.9 s","She offers the paan straight to you. Chuna drips on the beat.","Golden scent rises from the paan."),
("Mahaka re","2.9 - 5.2 s","The scent lifts him off the ground and carries his heart to her.","He floats up and lands asleep in his cot."),
("Sapana re","5.2 - 7.7 s","He sleeps. She walks into his dream cloud.","The dream's glow becomes the moon."),
("Janha","7.7 - 9.4 s","She opens the window. She is prettier than the moon behind her.","The round moon becomes the round mirror."),
("Nakhara","9.4 - 11.1 s","She poses at the mirror. Her reflection winks at him.","The mirror's gold ring becomes the cage ring."),
("Phasei","11.1 - 12.3 s","Click! He is caught in a golden cage. She has the key.","The heart lock pops open into an arrow."),
("Ghaila","12.3 - 13.9 s","The love arrow hits. He falls back happily into flowers.","One petal floats down on to water."),
("Rajahansi ta chali","13.9 - 16.5 s","Main hook. She and the swan walk with the same sway.","She steps from the water on to the path."),
("Nia lagi jauchi","16.5 - 18.4 s","A fire flower opens at each step she takes. He melts.","Sparks fly up and turn into geese."),
("Banahansi ta rupa","18.4 - 21.0 s","Wild geese circle her in the sunset clouds.","The clouds under her turn grey and heavy."),
("Megha jhari jauchi","21.0 - 22.7 s","The clouds cannot hold back. Rain falls, both laugh.","We follow one rain drop down."),
("Loop","22.7 - 23.0 s","The drop lands on a paan leaf. Inside it, she holds the paan again.","We go into the drop: back to picture 1.")]
W,H=760,1351;f=lambda n,s:ImageFont.truetype(f'{R}/fonts/{n}.ttf',s);fi,ft,fb,fs2=f('it',66),f('en',34),f('en',40),f('en',35)
assert len(fs)==len(C)
for k in range(3):
    P=40;B=372;im=Image.new('RGB',(2*(W+P)+P,2*(H+B+P)+P),'#14171c');d=ImageDraw.Draw(im)
    for n in range(4):
        i=k*4+n;x=P+n%2*(W+P);y=P+n//2*(H+B+P);t=f'{D}/_b{i}.png';subprocess.run(['ffmpeg','-v','error','-y','-i',fs[i],'-vf',f'format=gbrp,lut3d={L},scale={W}:{H}:flags=lanczos',t],check=True);im.paste(Image.open(t),(x,y))
        d.text((x+2,y+H+6),f'{i+1}. {C[i][0]}',font=fi,fill='#ffc85a');d.text((x+W-d.textlength(C[i][1],font=ft),y+H+34),C[i][1],font=ft,fill='#9aa3b2');yy=y+H+98
        for l in textwrap.wrap(C[i][2],37):d.text((x+2,yy),l,font=fb,fill='#f7f2e8');yy+=52
        yy+=12
        for l in textwrap.wrap('Next: '+C[i][3],43):d.text((x+2,yy),l,font=fs2,fill='#8fd0c4');yy+=45
    im.save(f'{O}/board_{k+1}.jpg',quality=92)
