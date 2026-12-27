import sys,glob,os
from PIL import Image,ImageDraw,ImageFont
S,M,O=sys.argv[1:4]
fp=lambda b,z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),z)
BG='#0e2229';CR='#fff3da';GO='#ffc04a';SO='#b9cdd0'
N=[('0.85','Jadu guni','You, magic girl','Aerial view: the title stands over the whole island'),('1.75','karidelu','you cast a spell','She draws a ring of light on the square'),('3.70','kale mate haaye','on me, oh!','The spell lifts him off the ground, things float too'),
('5.85','Luniya otharu tora','from your lovely lips','Close on her lips: one golden drop of honey'),('7.95','meetha jhari jae','sweetness drips down','Honey pours down the great steps, one word on each'),
('10.00','Amba baula ra','of mango blossom','Words hang on threads from a giant mango tree'),('12.30','bashna dehe boli jae','your body carries the scent','Blossoms spin off her and pull him in by the nose'),
('15.00','Mahani tu lageilu','you charmed me','Night. Her hand lights every lamp in the lane'),('16.90','nisha ghari jae','I am getting drunk on you','He sways, the houses sway, the lamps circle him'),
('19.00','Chagali ae aakhi','these naughty eyes','A house with two eyes; they dart just like hers'),('19.75','tora','of yours','She winks, and the house winks too'),
('20.85','Kajala ra','of kajal','The thick black line is drawn around her eyes'),('22.10','mota gara','the thick line','Camera flies up: the whole lake is her eye'),
('24.00','Katha to koyili swara','your talk is a koel\'s voice','Her voice leaves as rings, a koel listens beside her'),('25.80','Kuhu kuhu gaere','it sings kuhu kuhu','Koels answer from the tree tops, kuhu by kuhu'),
('27.60','kuni kuni (1, 2)','tiny, soft','Tiny steps on the water; each one lights a lamp'),('29.20','kuni kuni (3)','tiny, soft','Little ducklings hop behind her'),
('33.70','Pahantiya tara mora haaye','my star before dawn','She sits glowing inside the last star; he looks up'),('38.20','chun muni x 3','tiny little cutie','Each "chun muni" pops up one more tiny girl'),
('42.35','Haladi basanta mora haaye','my turmeric-yellow spring','Sunrise, yellow fields, turmeric in the air, together'),('43.88','(loop)','back to the start','Up into the sky: last picture = first picture')]
def im(t,w):
    i=Image.open('%s/s_%06.2f.jpg'%(S,float(t))).convert('RGB');return i.resize((w,w*16//9),Image.LANCZOS)
def wrap(d,t,f,w):
    L=[''];
    for x in t.split():
        if d.textlength((L[-1]+' '+x).strip(),font=f)>w:L.append(x)
        else:L[-1]=(L[-1]+' '+x).strip()
    return L
W=600;G=36
def page(items,title,out):
    c=len(items);H=W*16//9;o=Image.new('RGB',(G+c*(W+G),130+H+260),BG);d=ImageDraw.Draw(o);d.text((G,38),title,font=fp(1,44),fill=CR)
    for k,(t,l,m,s) in enumerate(items):
        x=G+k*(W+G);o.paste(im(t,W),(x,120));y=120+H+18
        for q in wrap(d,l,fp(1,34),W):d.text((x,y),q,font=fp(1,34),fill=GO);y+=42
        d.text((x,y),'"%s"'%m,font=fp(0,26),fill=CR);y+=40
        for q in wrap(d,s,fp(0,25),W):d.text((x,y),q,font=fp(0,25),fill=SO);y+=33
    o.save(f'{O}/{out}',quality=90)
pg=[(0,3,'1. The square: the spell'),(3,5,'2. The stepped well: honey'),(5,7,'3. The mango tree'),(7,9,'4. The lamp lane'),(9,13,'5. The house of eyes, and the lake of kajal'),(13,17,'6. The koel grove, and the tiny steps'),(17,21,'7. The star hill, the yellow fields, and home')]
A=[N[0:3]+N[3:5],N[5:9],N[9:13],N[13:17],N[17:21]];T=['Scenes 1-2: the spell, the honey','Scenes 3-4: the mango tree, the lamp lane','Scene 5: naughty eyes, thick kajal','Scenes 6-7: the koel, the tiny steps','Scenes 8-9: the dawn star, the yellow spring, and the loop']
for i,(a,t) in enumerate(zip(A,T)):page(a,t,f'{i+2:02d}_scenes.jpg')
i=Image.open(f'{M}').convert('RGB');i.save(f'{O}/01_whole_island.jpg',quality=92)
