# pc.py <frames dir> <out.png> <cols> <width> [ids...]  contact sheet of storyboard panels
import sys,os
from PIL import Image
d,o,c,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);ids=[int(i) for i in sys.argv[5:]] or range(1,37);h=w*16//9;ids=list(ids)
S=Image.new('RGB',(c*w,-(-len(ids)//c)*h))
for i,n in enumerate(ids):
    f=f'{d}/p{n:02d}.jpg'
    if os.path.exists(f):S.paste(Image.open(f).resize((w,h),1),(i%c*w,i//c*h))
S.save(o)
