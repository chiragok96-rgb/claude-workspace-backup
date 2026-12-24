import sys,glob
from PIL import Image,ImageDraw
d,o,c,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);ids=sys.argv[5:]
f=[f'{d}/p{int(i):02d}.jpg' for i in ids] or sorted(glob.glob(d+'/p*.jpg'));h=w*16//9
S=Image.new('RGB',(c*w,-(-len(f)//c)*h))
for i,p in enumerate(f):
    im=Image.open(p).resize((w,h),1);ImageDraw.Draw(im).text((4,4),p[-6:-4],fill=(255,60,0));S.paste(im,(i%c*w,i//c*h))
S.save(o)
