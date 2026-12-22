import sys,glob
from PIL import Image,ImageDraw
d,o,c=sys.argv[1],sys.argv[2],int(sys.argv[3]);lo=float(sys.argv[4]) if len(sys.argv)>4 else -1;hi=float(sys.argv[5]) if len(sys.argv)>5 else 999
f=[x for x in sorted(glob.glob(d+'/s_*.jpg')) if lo<=float(x[-9:-4].strip('_'))<=hi];w=230;h=409
S=Image.new('RGB',(c*w,-(-len(f)//c)*h))
for i,x in enumerate(f):
    im=Image.open(x).resize((w,h),1);ImageDraw.Draw(im).text((6,h-16),x[-9:-4],fill=(255,255,0));S.paste(im,(i%c*w,i//c*h))
S.save(o);print(len(f),S.size)
