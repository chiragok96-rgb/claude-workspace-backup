import sys,os
from PIL import Image,ImageDraw
G=[int(x) for a in sys.argv[2:] for x in (range(*map(int,a.split(':'))) if ':' in a else [a])]
c=14; w=140; h=249; S=Image.new('RGB',(c*w,-(-len(G)//c)*h))
for i,f in enumerate(G):
    p='/home/user/konark/film_frames/f_%05d.png'%f
    if os.path.exists(p):
        im=Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS); ImageDraw.Draw(im).text((4,4),str(f),fill=(255,0,0)); S.paste(im,(i%c*w,i//c*h))
S.save(sys.argv[1],quality=91)
