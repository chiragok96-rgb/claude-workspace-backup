# turns a render into a hand-drawn page: pencil lines, hatching, light watercolour washes on warm paper
import sys,numpy as np
from PIL import Image,ImageFilter
src,out=sys.argv[1:3];im=Image.open(src).convert('RGB').crop((60,60,1020,1340));W,H=im.size;im=im.resize((W*5//4,H*5//4),Image.LANCZOS);W,H=im.size
a=np.asarray(im,float)/255;rng=np.random.default_rng(4)
g=lambda x,r:np.asarray(Image.fromarray((np.clip(x,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r)),float)/255
L=a@[.3,.59,.11];bg=(a.min(2)>.93);bgm=g(bg.astype(float),3)
e=np.clip((g(L,3.2)-g(L,1.2))*9,0,1);e2=np.clip((g(L,7)-g(L,3))*5,0,1);ch=sum(np.clip(np.abs(g(a[...,i],3)-g(a[...,i],1.1))*5,0,1) for i in range(3))/3
ln=np.clip(e*1.15+e2*.55+ch*.5,0,1)
def wob(x,amp=2.2):
    n=lambda s:np.asarray(Image.fromarray((rng.random((H//s+2,W//s+2))*255).astype('uint8')).resize((W,H),Image.BICUBIC),float)/255-.5
    yy,xx=np.mgrid[0:H,0:W];return x[np.clip((yy+n(60)*amp*4).astype(int),0,H-1),np.clip((xx+n(60)*amp*4).astype(int),0,W-1)]
ln=wob(ln);yy,xx=np.mgrid[0:H,0:W]
grain=np.asarray(Image.fromarray((rng.random((H//2,W//2))*255).astype('uint8')).resize((W,H)),float)/255
dark=np.clip(1-g(L,5)-.1,0,1)*(1-bgm)
def hatch(ang,per,lo):
    u=(xx*np.cos(ang)+yy*np.sin(ang)+3*np.sin(yy/37)+2*np.sin(xx/23))/per;return np.clip(1.2-np.abs((u%1)-.5)*5,0,1)*np.clip((dark-lo)*2.4,0,.8)
hz=np.maximum(hatch(.8,8.5,.32),hatch(-.6,9.5,.58))
wash=np.stack([wob(g(a[...,i],7),3.5) for i in range(3)],2);wash=np.round(wash*9)/9*.55+wash*.45;wm=(1-wob(g(bg.astype(float),6),3.5))[...,None]*(.62+.3*wob(g(grain,14),2)[...,None])
paper=np.array([.965,.93,.86])*(1-.05*(grain-.5))[...,None]*(1-.05*g(grain,20))[...,None]
page=paper*(1-wm)+paper*np.clip(wash*1.12,0,1)*wm
ink=np.clip(ln*(.55+.75*grain)+hz*(.35+.5*grain),0,.93)[...,None];page=page*(1-ink)+np.array([.20,.14,.13])*ink
Image.fromarray((np.clip(page,0,1)*255).astype('uint8')).save(out,quality=92)
