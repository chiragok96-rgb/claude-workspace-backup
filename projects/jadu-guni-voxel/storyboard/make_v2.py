# storyboard v2: python3 make_v2.py <stills dir> <old frames dir> <lut.cube> <out dir>
import sys,subprocess,io
from PIL import Image,ImageDraw,ImageFont
S,OLD,LUT,O=sys.argv[1:5]
fp=lambda b,z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),z)
BG='#0e2229';CR='#fff3da';GO='#ffc04a';SO='#b9cdd0';RD='#ff8d7a';GR='#8fe0a8'
def load(p,w):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'format=gbrp,lut3d={LUT}:interp=tetrahedral,scale={w}:-2:flags=lanczos','-f','image2pipe','-c:v','png','-'],capture_output=True,check=True).stdout
    return Image.open(io.BytesIO(b)).convert('RGB')
new=lambda t,w:load(f'{S}/s_{float(t):06.2f}.jpg',w)
def text(d,x,y,t,f,c,w,lh):
    L=['']
    for q in t.split():
        if d.textlength((L[-1]+' '+q).strip(),font=f)>w:L.append(q)
        else:L[-1]=(L[-1]+' '+q).strip()
    for q in L:d.text((x,y),q,font=f,fill=c);y+=lh
    return y
W=480;H=W*16//9;G=30
def pairs(items,title,out):
    PW=2*W+12;o=Image.new('RGB',(G+len(items)*(PW+G+14),130+H+250),BG);d=ImageDraw.Draw(o);d.text((G,36),title,font=fp(1,42),fill=CR)
    for k,(old,nw,name,why,fix) in enumerate(items):
        x=G+k*(PW+G+14);a=load(f'{OLD}/o_{old}.jpg',W);b=new(nw,W);o.paste(a,(x,120));o.paste(b,(x+W+12,120))
        for q,l,c in((x,'BEFORE',RD),(x+W+12,'NOW',GR)):d.rectangle((q+10,130+H-62,q+24+d.textlength(l,font=fp(1,26)),130+H-22),fill=BG);d.text((q+17,130+H-57),l,font=fp(1,26),fill=c)
        y=120+H+16;d.text((x,y),name,font=fp(1,32),fill=GO);y=text(d,x,y+44,why,fp(0,24),RD,PW,31);text(d,x,y+4,fix,fp(0,24),GR,PW,31)
    o.save(f'{O}/{out}',quality=90)
def page(items,title,out):
    o=Image.new('RGB',(G+len(items)*(W+G),130+H+250),BG);d=ImageDraw.Draw(o);d.text((G,36),title,font=fp(1,42),fill=CR)
    for k,(t,l,m,s) in enumerate(items):
        x=G+k*(W+G);o.paste(new(t,W),(x,120));y=text(d,x,120+H+16,l,fp(1,30),GO,W,38);y=text(d,x,y+2,f'"{m}"',fp(0,24),CR,W,31);text(d,x,y+4,s,fp(0,23),SO,W,30)
    o.save(f'{O}/{out}',quality=90)
pairs([('0.30','0','Jadu guni','A nice town, but no magic in it.','She towers over her toy town with a spell ring round it, then shrinks down into it.'),
 ('5.95','5.95','Luniya otharu tora','Tiny lips, and the drop had no link to them.','Fuller glossy lips: salt sparkles on them first, then a honey drop falls from them.'),
 ('7.95','7.95','Meetha jhari jae','Loose yellow bits made it messy.','Only smooth glossy honey, with light sliding down it.')],'Your points, 1 to 3','01_your_points.jpg')
pairs([('10.05','10.05','Amba baula ra','Random cubes; you could not tell it was blossom.','Real cone-shaped mango blossom. It falls on "baula" and has settled by "bashna".'),
 ('22.00','22.0','Kajala ra mota gara','The words covered the eye.','Written flat in black kajal on the white of the eye, following its curve.'),
 ('41.30','41.3','Haladi basanta','26 yellow birds on yellow flowers: unreadable.','One clear bird on empty sky, then its mate joins it.')],'Your points, 4 to 6','02_your_points.jpg')
page([('24.1','Katha to koyili swara','your talk is a koel\'s voice','"swara" now lies on the grass, so it no longer covers her'),('24.8','Kuhu','first call','Close on one koel, singing'),('25.4','kuhu','second call','The camera eases back: another koel answers'),('26.05','gaere','it sings','Back once more: the whole grove, and the two of them listening')],'Your point 7: every "kuhu", one step back','03_kuhu_zoom_out.jpg')
page([('0','Jadu guni','enchantress','First frame: she holds a spell over the whole town'),('0.8','(the dive)','into the town','She shrinks down into her own town as we fly in'),('1.75','karidelu','you cast it','She draws the ring of light'),('3.6','kale mate haaye','on me, oh!','The spell lifts him off the ground')],'Scene 1: the magic','04_scene.jpg')
page([('5.05','Luniya','salty','Salt sparkles on her lips'),('5.95','otharu tora','from your lips','One honey drop falls'),('7.95','meetha jhari jae','sweetness drips down','It becomes a river of honey'),('10.05','Amba baula ra','of mango blossom','Blossom lets go of the tree'),('11.95','bashna dehe boli jae','your body carries the scent','One thin ribbon of scent goes to his nose')],'Scenes 2-3: lips, honey, mango blossom','05_scene.jpg')
page([('14.95','Mahani tu lageilu','you charmed me','Her hand lights the lane; the word is light on the road'),('16.9','nisha ghari jae','I am getting drunk on you','Heart eyes, drool, everything sways'),('19.0','Chagali ae aakhi','these naughty eyes','The house looks around like her'),('19.75','tora','yours','Both wink'),('20.85','Kajala ra','of kajal','Kajal is drawn on the upper lid')],'Scenes 4-5: the lamp lane, the naughty eyes','06_scene.jpg')
page([('22.0','mota gara','the thick line','The lake is her eye'),('27.6','kuni kuni','tiny, soft','Tiny steps, each lights a lamp'),('29.2','kuni kuni','tiny, soft','Ducklings follow'),('33.7','Pahantiya tara mora haaye','my star before dawn','She glows inside the last star'),('38.2','chun muni x 3','little cutie','One more tiny girl each time')],'Scenes 5-8: kajal lake, tiny steps, dawn star','07_scene.jpg')
page([('40.4','Haladi','golden-yellow','The bird flies in across clear sky'),('41.3','basanta','the bird','It lands on its own name'),('42.6','mora haaye','mine, oh!','Its mate joins: two birds, two lovers'),('43.86','(loop)','back to the start','She rises over the town again: last frame = first frame')],'Scene 9: the golden bird, and home','08_scene.jpg')
