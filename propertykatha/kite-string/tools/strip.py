# python3 tools/strip.py <frames dir> out.jpg from to step cols : film frames as one contact sheet
import sys,os;from PIL import Image,ImageDraw
D,O,a,b,s,C=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:7]);C=int(C);T=[];t=a
while t<=b+1e-6:
    f=f'{D}/f_{round(t*30):05d}.jpg'
    if os.path.exists(f):T.append((t,f))
    t+=s
w=1920//C;h=w*16//9;o=Image.new('RGB',(C*w,-(-len(T)//C)*h));d=ImageDraw.Draw(o)
for i,(t,f) in enumerate(T):o.paste(Image.open(f).resize((w,h),1),(i%C*w,i//C*h));d.text((i%C*w+4,i//C*h+h-14),f'{t:.2f}',fill='#ff0')
o.save(O,quality=88);print(len(T))
