# opening board: python3 opening.py <frames dir at 30 fps> <lut.cube> <out.jpg>
import sys,subprocess,io
from PIL import Image,ImageDraw,ImageFont
F,LUT,O=sys.argv[1:];W=430;H=W*16//9;G=26
f=lambda b,z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),z)
S=[(0,'High above','The whole island is dark under her spell. Its lake is her burning eye'),(5,'The drop','The camera falls towards the eye'),(11,'The eye narrows','Dark lids squeeze it to a burning slit'),(14,'The spell','It snaps open and magic bursts out'),(21,'Night turns to gold','The wave runs through the town, a spark flies out'),(30,'The dive','We chase the spark over the gate'),(40,'karidelu','She draws the ring where it landed')]
o=Image.new('RGB',(G+len(S)*(W+G),110+H+190),'#0e2229');d=ImageDraw.Draw(o);d.text((G,32),'Jadu guni: the opening, second by second',font=f(1,40),fill='#fff3da')
for k,(n,a,b) in enumerate(S):
    p=subprocess.run(['ffmpeg','-v','error','-i',f'{F}/f_{n:05d}.jpg','-vf',f'format=gbrp,lut3d={LUT},scale={W}:-2:flags=lanczos','-f','image2pipe','-c:v','png','-'],capture_output=True,check=True).stdout
    x=G+k*(W+G);o.paste(Image.open(io.BytesIO(p)).convert('RGB'),(x,106));y=106+H+14;d.text((x,y),f'{n/30:.1f} s   {a}',font=f(1,26),fill='#ffc04a');y+=40;L=['']
    for q in b.split():
        if d.textlength((L[-1]+' '+q).strip(),font=f(0,22))>W:L.append(q)
        else:L[-1]=(L[-1]+' '+q).strip()
    for q in L:d.text((x,y),q,font=f(0,22),fill='#b9cdd0');y+=29
o.save(O,quality=92)
