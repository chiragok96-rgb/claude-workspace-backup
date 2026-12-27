# two boards (opening, Luniya): python3 make_two.py <stills dir> <lut.cube>
import sys,subprocess,io
from PIL import Image,ImageDraw,ImageFont
F,LUT=sys.argv[1:];W=620;H=W*16//9;G=34
f=lambda b,z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),z)
def board(out,title,S):
    o=Image.new('RGB',(G+len(S)*(W+G),120+H+190),'#0e2229');d=ImageDraw.Draw(o);d.text((G,36),title,font=f(1,46),fill='#fff3da')
    for k,(n,a,b) in enumerate(S):
        p=subprocess.run(['ffmpeg','-v','error','-i',f'{F}/s_{n}.jpg','-vf',f'format=gbrp,lut3d={LUT},scale={W}:-2:flags=lanczos','-f','image2pipe','-c:v','png','-'],capture_output=True,check=True).stdout
        x=G+k*(W+G);o.paste(Image.open(io.BytesIO(p)).convert('RGB').crop((0,0,W,H)),(x,120));y=120+H+18;d.text((x,y),a,font=f(1,32),fill='#ffc04a');y+=50;L=['']
        for q in b.split():
            if d.textlength((L[-1]+' '+q).strip(),font=f(0,27))>W:L.append(q)
            else:L[-1]=(L[-1]+' '+q).strip()
        for q in L:d.text((x,y),q,font=f(0,27),fill='#b9cdd0');y+=36
    o.save(out,quality=92)
board('v5/1_jadu_guni.jpg','1. Jadu guni',[('000.00','First frame','The eye lies in the blue lake. Nothing covers it.'),('000.34','0.3 s: the spell','From the top, her pupil turns into a black heart.'),('000.50','0.5 s: the magic','A heart of light opens over the whole town.')])
board('v5/2_luniya.jpg','2. Luniya otharu tora',[('004.92','Luniya: salt','Eyes open. Her lips sparkle and white salt heaps stand beside her.'),('005.75','otharu: sweetness','One golden drop of honey grows from her lips.'),('006.10','tora: eyes close','She closes her eyes as the drop falls and becomes the honey stream.')])
