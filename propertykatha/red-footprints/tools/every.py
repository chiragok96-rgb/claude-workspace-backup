# python3 tools/every.py DIR from to step out.jpg [cols] [w] : contact sheet of a film's frames by seconds
import sys
from PIL import Image,ImageDraw
d,a,b,s,o=sys.argv[1],*map(float,sys.argv[2:5]),sys.argv[5];c=int(sys.argv[6]) if len(sys.argv)>6 else 10;w=int(sys.argv[7]) if len(sys.argv)>7 else 190;h=w*16//9;T=[];t=a
while t<b:T.append(t);t+=s
S=Image.new('RGB',(c*w,-(-len(T)//c)*h));D=ImageDraw.Draw(S)
for i,t in enumerate(T):x,y=i%c*w,i//c*h;S.paste(Image.open(f'{d}/f_{round(t*30):05d}.jpg').resize((w,h),1),(x,y));D.text((x+4,y+h-14),f'{t:.1f}',fill='white')
S.save(o,quality=86)
