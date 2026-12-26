# strip.py <frames_dir> <fps> <t0> <t1> <n> <out.jpg> [cols]  evenly spaced frames, to judge motion
import sys,os; from PIL import Image,ImageDraw
d,fps,a,b,n,o=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6]; c=int(sys.argv[7]) if len(sys.argv)>7 else 12
w,h=190,338; S=Image.new('RGB',(w*c,h*((n+c-1)//c)))
for i in range(n):
    f=int(round((a+(b-a)*i/(n-1))*fps)); p='%s/f_%05d.png'%(d,f)
    if not os.path.exists(p): continue
    m=Image.open(p).convert('RGB').resize((w,h)); ImageDraw.Draw(m).text((4,4),'%.2f'%(f/fps),fill=(255,255,0)); S.paste(m,(i%c*w,i//c*h))
S.save(o,quality=85)
