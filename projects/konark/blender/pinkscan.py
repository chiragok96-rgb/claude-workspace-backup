# which fetched frames were rendered without their textures (magenta)?
import os,sys,numpy as np; from PIL import Image
d=sys.argv[1]; bad=[]
for f in sorted(x for x in os.listdir(d) if x.startswith('f_')):
    a=np.asarray(Image.open(d+'/'+f).convert('RGB').resize((54,96)),float); r,g,b=a[...,0],a[...,1],a[...,2]
    if ((r>g*1.35)&(b>g*1.25)&(r>60)).mean()>.06: bad.append(int(f[2:7]))
print(len(bad),'magenta frames; blocks',sorted({x//2*2 for x in bad})[:3],'...'); R=[]
for x in bad:
    if R and x-R[-1][1]<=1: R[-1][1]=x
    else: R.append([x,x])
print(R)
