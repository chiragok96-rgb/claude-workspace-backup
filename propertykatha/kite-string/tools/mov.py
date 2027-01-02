# python3 tools/mov.py DIR out.png cols f1 f2 ... : a sheet of film frames by number (motion checks)
import sys
from PIL import Image,ImageDraw
d,o,c=sys.argv[1],sys.argv[2],int(sys.argv[3]);F=[int(x) for x in sys.argv[4:]];w,h=216,384;S=Image.new('RGB',(c*w,-(-len(F)//c)*h))
for i,f in enumerate(F):
    try:im=Image.open(d+'/f_%05d.jpg'%f).resize((w,h),1)
    except OSError:continue
    ImageDraw.Draw(im).text((4,h-14),'%d %.2f'%(f,f/30),fill=(255,255,0));S.paste(im,(i%c*w,i//c*h))
S.save(o)
