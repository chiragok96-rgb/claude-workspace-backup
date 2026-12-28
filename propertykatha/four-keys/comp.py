# python3 comp.py <frames dir> <out dir> [jobs] [w]    finishing: full-HD upscale, light grade and grain, captions written in from left to right, end card.  Resumes.
import sys,os,glob,json,numpy as np
from PIL import Image,ImageFilter
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__));J=json.load(open(H+'/film.json'));C=J['caps'];FPS=J['fps'];MD=H+'/assets/made/';W_=int(sys.argv[4]) if len(sys.argv)>4 else 1080;K=W_/1080;W,Hh=W_,round(1920*K);_c={}
sm=lambda a,b,t:(lambda u:u*u*(3-2*u))(max(0.,min(1.,(t-a)/(b-a))))
def im(n,s=1.):
    if (n,s) not in _c:i=Image.open(MD+n+'.png').convert('RGBA');i=i.resize((max(1,round(i.width*K*s)),max(1,round(i.height*K*s))),Image.LANCZOS);a=np.asarray(i,np.float32)/255;_c[n,s]=(a[...,:3],a[...,3:]);
    return _c[n,s]
def put(F,rgb,al,x,y):
    h,w=al.shape[:2];x,y=round(x),round(y);y0,y1,x0,x1=max(0,y),min(F.shape[0],y+h),max(0,x),min(F.shape[1],x+w);a=al[y0-y:y1-y,x0-x:x1-x];F[y0:y1,x0:x1]=F[y0:y1,x0:x1]*(1-a)+rgb[y0-y:y1-y,x0-x:x1-x]*a
def shade(F,cy,hh,k):
    y=np.arange(F.shape[0])/K;u=np.clip(1-y/(cy+hh*1.7),0,1);F*=1-(u*u*(3-2*u))[:,None,None]*k
def shade_low(F,cy,hh,k):
    y=np.arange(F.shape[0])/K;u=np.clip((y-(cy-hh*1.7))/(hh*1.7),0,1);F*=1-(u*u*(3-2*u))[:,None,None]*k
def one(q):
    f,o=q
    if os.path.exists(o):return
    n=int(f[-9:-4]);t=n/FPS;I=Image.open(f).convert('RGB').resize((W,Hh),Image.LANCZOS);I=I.filter(ImageFilter.UnsharpMask(1.4*K,55,2));F=np.asarray(I,np.float32)/255
    yy,xx=np.mgrid[0:Hh,0:W];r=((xx/W-.5)**2*.9+(yy/Hh-.5)**2*1.1);F=F*(1-.42*np.clip(r-.10,0,1))[...,None];F=np.clip(F,0,1);L=F.mean(2,keepdims=True);F=L+(F-L)*1.06;F=F*np.array([1.012,1.,.985]);F=F+.035*np.sin(2*np.pi*(F-.0))*-.5
    g=np.random.default_rng(n).normal(0,1,(Hh,W,1)).astype(np.float32);F=F+g*.0085
    for i,c in enumerate(C):
        a,b=c['t']
        if a-.05<=t<=b:
            rgb,al=im(f'cap{i}');u=1. if a==0 else sm(a,a+c.get('r',.42),t);v=1-sm(b-.28,b,t);w=al.shape[1];x=np.arange(w)/w;m=np.clip((u*1.25-x)/.22,0,1) if u<1 else np.ones(w);y=c.get('y',222);(shade if y<900 else shade_low)(F,y+165,175,(.42 if 'k' not in c else c['k'])*min(u,v));put(F,rgb,al*m[None,:,None]*v,0,(y+10*(1-u)-8*(1-v))*K)
    if t>54.7:
        u=sm(54.7,55.5,t);shade(F,430,330,.40*u);q=.84;rgb,al=im('end',q);put(F,rgb,al*u,(W-al.shape[1])/2,(252+16*(1-u))*K);u=sm(55.7,56.3,t);p=.69*(1+.018*np.sin(max(0,t-56.4)*3.2) if t>56.4 else 1.);rgb,al=im('follow',round(p,3));put(F,rgb,al*u,(W-al.shape[1])/2,(652+14*(1-u))*K-al.shape[0]/2)   # logo and button sit in the open sky, clear of people and palm
    Image.fromarray((np.clip(F,0,1)*255+.5).astype(np.uint8)).save(o+'.tmp','JPEG',quality=96,subsampling=0);os.replace(o+'.tmp',o)
if __name__=='__main__':
    D,O=sys.argv[1:3];os.makedirs(O,exist_ok=True);Q=[(f,f'{O}/f_{f[-9:-4]}.jpg') for f in sorted(glob.glob(D+'/f_*.png'))]
    with Pool(int(sys.argv[3]) if len(sys.argv)>3 else 3) as p:list(p.imap_unordered(one,Q,8))
    print('COMP',len(Q))
