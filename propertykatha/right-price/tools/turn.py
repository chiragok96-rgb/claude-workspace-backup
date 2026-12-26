# python3 tools/turn.py <3d dir> <paper dir> <out dir> f0 f1 T0 T1   one world changing its material: 3D before T0, paper after T1, a torn paper edge travelling over the land between
import sys,os,shutil,json,numpy as np;from PIL import Image;from multiprocessing import Pool
from scipy.ndimage import gaussian_filter as G
A,B,O=sys.argv[1:4];f0,f1=int(sys.argv[4]),int(sys.argv[5]);T0,T1=float(sys.argv[6]),float(sys.argv[7]);os.makedirs(O,exist_ok=True)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
rg=np.random.default_rng(3)
def one(i):
    t=i/30;a=f'{A}/f_{i:05d}.jpg';b=f'{B}/f_{i:05d}.jpg';o=f'{O}/f_{i:05d}.jpg'
    cp=b.replace('.jpg','_cap.png')
    if t<=T0 or t>=T1:
        f=a if t<=T0 else b;kp=f.replace('.jpg','_cap.png')
        if not os.path.exists(kp):return shutil.copy(f,o)
        q=Image.open(f).convert('RGB');k=Image.open(kp);q.paste(k,(0,0),k);return q.save(o,quality=95)
    x=np.asarray(Image.open(a),float);y=np.asarray(Image.open(b),float);m=np.asarray(Image.open(a.replace('.jpg','.png')).convert('RGB'),float);H,W=m.shape[:2]
    d=(m[...,0]+m[...,1]/255)/255*40;sky=(m[...,0]>254)&(m[...,1]>254);v=np.linspace(1,0,H)[:,None]
    cx,cy=json.load(open(a.replace('.jpg','.json')));X=(np.arange(W)[None,:]-cx*W)/H;Y=(np.arange(H)[:,None]-cy*H)/H;r=np.hypot(X,Y*.92);th=np.arctan2(Y,X)
    wt=G((~sky).astype(float),W*.02);d=G(np.where(sky,0,d),W*.02)/np.maximum(wt,1e-3);d=np.where(sky,10.5,np.minimum(d,10.5))      # how far that bit of the world really is
    d=.30*d+.70*14*r;d=d*(1.045-.085*np.sqrt(np.abs(np.cos(th*9))+.02))                                         # plus how far it looks, with the arches' scallops
    u=(t-T0)/(T1-T0);F=-.4+24*u**1.7;z=np.maximum(.12,.030*F+.12)                                               # front, and the width of each paper layer
    e=F-d;aa=np.maximum(.03,.004*np.maximum(d,1));c=x
    sh=np.exp(-np.maximum(-e,0)/np.minimum(.9*z+.08,.32))*(e<0)*np.where(sky,.2,.34);c=c*(1-sh[...,None])                                     # the sheet's shadow falls on the 3D land ahead of it
    fib=1+.022*(G(np.random.default_rng(9).standard_normal((H,W)),.7)*2.2).clip(-1,1)
    for j,col in enumerate([(158,52,28),(226,164,58),(246,232,204)]):                                           # stacked paper: laterite, gold, ivory
        q=e-j*z;al=ss(0,1,q/aa*.5+.5);k=fib*(1-.30*np.exp(-np.maximum(z-q,0)/(.35*z))*(q<z));c=c*(1-al[...,None])+np.array(col,float)*k[...,None]*al[...,None]
    q=e-3*z;al=ss(0,1,q/aa*.5+.5);c=c*(1-al[...,None])+y*al[...,None]
    k=np.asarray(Image.open(cp),float)[...,3]/255;gl=np.clip(G(k,W*.011)*2.6,0,1)*.9*ss(4.6,6.1,F)*(1-ss(17,20,F));c=c*(1-gl[...,None])+np.array([244,228,198.])*gl[...,None]   # light behind the words while the petals pass
    q=Image.fromarray(c.clip(0,255).astype(np.uint8));k=Image.open(cp);q.paste(k,(0,0),k);q.save(o,quality=95)
if __name__=='__main__':
    with Pool(4) as p:p.map(one,range(f0,f1))
