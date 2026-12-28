# python3 -I storyboard/make_v8.py STILLS_DIR LUT OUT_DIR
import sys,glob,subprocess,textwrap
from PIL import Image,ImageDraw,ImageFont
D,L,O=sys.argv[1:4];fs=sorted(glob.glob(D+'/s_*.jpg'));R=str(__import__('pathlib').Path(__file__).resolve().parent.parent)
C=[("Jadu guni","The magic town. The camera rises slowly, so the eye opens slowly."),("karidelu","We come out of the water: the town was in HER magic bowl. She stirs up a light and winks."),("kale mate haaye","She sends the light to him. It lifts him up. He is caught by her thread."),
("(music)","She runs off and pulls him along by the thread. The camera runs beside them."),("Luniya otharu tora","He reaches her face. One drop of honey falls from her lips."),("meetha jhari jae","The camera follows that drop. It becomes honey flowing down the steps to him."),
("Amba baula ra","The honey runs on to the mango tree, and the tree blooms."),("bashna, dehe boli jae","The blossom scent wraps her and reaches his nose."),("Mahani tu lageilu","He follows the scent into the lane. Lamps light up as she passes."),
("nisha ghari jae","He is love-drunk. The whole lane sways with him."),("Chagali ae aakhi tora","He falls down, so the camera falls too. He looks up: the house has eyes and winks with her."),("Kajala ra mota gara","She draws her kajal, thicker each time. The camera stays on her. No flying away."),
("Katha to koyili swara","The black kajal line becomes a branch. A koel sits on it. She sings, it answers."),("Kuhu kuhu gaere","The koel flies off. The camera follows the bird to the pond."),("kuni kuni","The bird leads us to her. Every tiny step lights a lamp."),
("(before Pahantiya)","First only she stands on top. The sky is empty."),("Pahantiya tara, mora haaye","The star rises behind her exactly on the word. Mora haaye is on the staircase."),("chun muni","Star sparks fall. Each one becomes a little girl who dances."),
("Haladi basanta, mora haaye","Yellow spring. The two look into the same magic bowl together."),("Loop","The camera goes into the bowl, and the film starts again.")]
W,H=600,1067;fb=ImageFont.truetype(R+'/fonts/en.ttf',34);fi=ImageFont.truetype(R+'/fonts/it.ttf',46)
def sheet(ix,cols,name):
    rows=(len(ix)+cols-1)//cols;P=26;B=212;im=Image.new('RGB',(cols*(W+P)+P,rows*(H+B+P)+P),'#14171c');d=ImageDraw.Draw(im)
    for n,i in enumerate(ix):
        x=P+n%cols*(W+P);y=P+n//cols*(H+B+P);t=f'{D}/_b{i}.png';subprocess.run(['ffmpeg','-v','error','-y','-i',fs[i],'-vf',f'format=gbrp,lut3d={L},scale={W}:{H}:flags=lanczos',t],check=True);im.paste(Image.open(t),(x,y))
        d.text((x+2,y+H+8),f'{i+1}. {C[i][0]}',font=fi,fill='#ffc85a');yy=y+H+66
        for l in textwrap.wrap(C[i][1],33):d.text((x+2,yy),l,font=fb,fill='#f2ede2');yy+=43
    im.save(f'{O}/{name}.jpg',quality=92)
assert len(fs)==len(C),len(fs)
sheet(range(0,6),3,'board_1');sheet(range(6,12),3,'board_2');sheet(range(12,20),4,'board_3')
