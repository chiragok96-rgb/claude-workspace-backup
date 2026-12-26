import sys
from PIL import Image,ImageDraw
d,o,a,b,st,c=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:7]);c=int(c);T=[];t=a
while t<b:T.append(t);t+=st
w,h=184,327;S=Image.new('RGB',(c*w,-(-len(T)//c)*h))
for i,t in enumerate(T):
    try:im=Image.open(f'{d}/f_{round(t*30):05d}.jpg').resize((w,h),1)
    except Exception:continue
    ImageDraw.Draw(im).text((4,h-13),f'{t:.2f}',fill=(255,255,0));S.paste(im,(i%c*w,i//c*h))
S.save(o,quality=90)
