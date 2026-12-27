# storyboard v3: python3 make_v3.py <stills dir> <old frames dir> <lut.cube> <out dir>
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
        x=G+k*(W+G);o.paste(new(t,W),(x,120));y=text(d,x,120+H+16,l,fp(1,30),GO,W,38);y=text(d,x,y+2,m,fp(0,24),CR,W,31);text(d,x,y+4,s,fp(0,23),SO,W,30)
    o.save(f'{O}/{out}',quality=90)

page([('0','Jadu guni','enchantress','The earlier town view. The title is now big solid letters on a lit sign over the gate'),('1.75','karidelu','you cast it','She draws the ring of light'),('2.9','kale mate','did it to me','Words stand on hanging swings'),('3.6','haaye','oh!','The word itself lifts him off the ground')],'1. The magic','01_magic.jpg')
page([('5.0','Luniya','','Earlier face and lips, back as they were. Letters stand on a wooden shelf'),('5.95','otharu tora','from your lips','The honey drop falls'),('7.95','Meetha jhari jae','sweetness drips down','Earlier honey steps, with fewer loose bits'),('10.05','Amba baula ra','of mango blossom','Earlier tree; words stand on hanging beams'),('11.95','bashna dehe boli jae','your body carries the scent','The look you liked, now used across the film')],'2. Lips, honey, mango blossom','02_lips_honey_mango.jpg')
page([('14.95','Mahani tu lageilu','you charmed me','The word leans up from the road, in front of them'),('16.9','nisha ghari jae','I am getting drunk on you','Heart eyes, drool, everything sways'),('19.0','Chagali ae aakhi','these naughty eyes','The house itself has eyes'),('19.75','tora','yours','She winks, the house winks'),('20.85','Kajala ra','of kajal','Kajal goes on her lids')],'3. The lamp lane and the naughty eyes','03_lane_eyes.jpg')
page([('21.4','Kajala ra','the thick line of kajal','Solid gold letters built into the thick upper kajal line'),('22.0','mota gara','','Solid white letters in the lower line. Eye stays fully clear'),('24.1','Katha to koyili swara','your talk is a koel\'s voice','Words on swings; "swara" stands on the grass')],'4. The kajal lake and her voice','04_kajal_voice.jpg')
page([('24.8','Kuhu','first call','Close on one koel; the word stands on a branch'),('25.4','kuhu','second call','Camera eases back: another answers'),('26.05','gaere','it sings','Back again: the whole grove')],'5. Kuhu kuhu: one step back each time','05_kuhu.jpg')
page([('27.6','kuni kuni','tiny, soft','Tiny steps light the lamps'),('29.2','kuni kuni','tiny, soft','Ducklings follow; words stand on little docks'),('33.7','Pahantiya tara mora haaye','my star before dawn','She glows inside the last star'),('38.2','chun muni x 3','little cutie','One more tiny girl each time')],'6. Tiny steps, dawn star, chun muni','06_steps_star.jpg')
page([('40.5','Haladi','','Earlier composition, small girls gone, sky clear'),('41.4','basanta','','Two birds sit on their own name; one comes to their hands'),('42.6','mora haaye','mine, oh!','Words stand on the ground in front of them'),('43.86','(loop)','back to the start','Last frame = first frame')],'7. The golden bird, and home','07_haladi_basanta.jpg')
