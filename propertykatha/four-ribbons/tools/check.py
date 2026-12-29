# python3 tools/check.py <frames dir> <sheet prefix>   jumps between frames, frozen moments, and contact sheets at 4 pictures a second
import sys,glob,numpy as np;from PIL import Image,ImageDraw
f=sorted(glob.glob(sys.argv[1]+'/f_*.jpg'));L=[np.asarray(Image.open(x).convert('RGB').resize((72,128)),float) for x in f];d=np.array([np.abs(b-a).mean() for a,b in zip(L,L[1:])]);n=len(d)
print(len(f),'jumps',[(round((i+1)/30,2),round(d[i],1)) for i in range(2,n-2) if d[i]>1.6*max(d[i-1],d[i+1],.9)],'frozen',[round(i/30,1) for i in range(0,n-15,15) if d[i:i+15].mean()<.12])
w,h=150,267
for p in range(0,(len(f)+479)//480):
    g=f[p*480:(p+1)*480:8];S=Image.new('RGB',(15*w,4*h))
    for i,x in enumerate(g):
        m=Image.open(x).resize((w,h));ImageDraw.Draw(m).text((4,h-13),'%.1f'%(int(x[-9:-4])/30),fill=(255,255,0));S.paste(m,(i%15*w,i//15*h))
    S.save(f'{sys.argv[2]}{p}.png')
