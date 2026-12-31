# puts the twelve pictures of the board together: new stills, frames of the finished film, and the way into the clock
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
S,O=sys.argv[1:3];st=lambda t:Image.open(f'{S}/sb/s_{t:06.2f}.jpg').convert('RGB');fr=lambda f:Image.open(f'{S}/kp/{f:05d}.jpg').convert('RGB')
out={1:st(2),3:st(22),4:fr(215),5:fr(375),6:fr(700),7:st(32),8:st(42),9:st(52),10:st(62),11:fr(1280)}
# the dive: speed towards the two of them
a=st(12);W,H=a.size;cx,cy=530,1265;acc=np.zeros((H,W,3));N=90
for i in range(N):
    k=1+.15*i/N;w,h=W/k,H/k;x,y=cx-cx/k,cy-cy/k;acc+=np.asarray(a.resize((W,H),Image.BICUBIC,box=(x,y,x+w,y+h)),float)
b=acc/N;yy,xx=np.mgrid[0:H,0:W];m=np.clip((np.hypot(xx-cx,(yy-cy)*.9)-150)/420,0,1)[...,None];out[2]=Image.fromarray((np.asarray(a,float)*(1-m)+b*m).astype('uint8'))
# into the clock on the staircase: the first picture of the film is already inside
c=fr(1316);X,Y,R=604,781,411;k=R*1.01/483;s=st(72);s=s.resize((int(W*k),int(H*k)),Image.LANCZOS);L=Image.new('RGB',c.size);L.paste(s,(int(X-540*k),int(Y-972*k)))
mk=Image.new('L',(W*2,H*2));ImageDraw.Draw(mk).ellipse([(X-R)*2,(Y-R)*2,(X+R)*2,(Y+R)*2],fill=255);mk=mk.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
sh=np.asarray(L,float);d=np.hypot(xx-X,yy-Y)/R;sh*=(1-.45*np.clip((d-.86)/.14,0,1))[...,None];L=Image.fromarray(np.clip(sh,0,255).astype('uint8'));out[12]=Image.composite(L,c,mk)
for n,p in out.items():p.save(f'{O}/{n:02d}.jpg',quality=91)
