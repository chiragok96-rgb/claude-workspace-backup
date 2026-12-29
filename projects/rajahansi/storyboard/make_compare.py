# python3 -I storyboard/make_compare.py OLD_DIR NEW_DIR LUT OUT.jpg : floating words against words made from the scene
import sys,subprocess,pathlib
from PIL import Image,ImageDraw,ImageFont
A,B,L,O=sys.argv[1:5];R=str(pathlib.Path(__file__).resolve().parent.parent);f=lambda n,s:ImageFont.truetype(f'{R}/fonts/{n}.ttf',s)
T=[('000.50','Hand-painted shop sign'),('004.50','Lipstick on the mirror'),('006.50','Planted in flowers'),('010.50','Made of cloud and rain drops')];W,H,P,G=640,1138,36,96
for k in range(2):
    im=Image.new('RGB',(2*W+3*P,2*(H+G)+P+90),'#14171c');d=ImageDraw.Draw(im)
    for j,(t,c) in enumerate((('Before',f('en',50)),('After',f('en',50)))):d.text((P+j*(W+P),22),t,font=c,fill='#9aa3b2' if j==0 else '#ffc85a')
    for n in range(2):
        q,cap=T[k*2+n];y=100+n*(H+G)
        for j,D in enumerate((A,B)):
            o=f'{B}/_c.png';subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/s_{q}.jpg','-vf',f'format=gbrp,lut3d={L},scale={W}:{H}:flags=lanczos',o],check=True);im.paste(Image.open(o),(P+j*(W+P),y))
        d.text((P,y+H+16),'Floating words, same style',font=f('en',36),fill='#9aa3b2');d.text((P*2+W,y+H+16),cap,font=f('en',36),fill='#f7f2e8')
    im.save(O.replace('.jpg',f'_{k+1}.jpg'),quality=92)
