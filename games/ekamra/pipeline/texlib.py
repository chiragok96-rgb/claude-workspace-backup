"""Shared texture helpers: colour grading, gamma-correct mips, ETC2 arrays with a small header (gzip)."""
import numpy as np,etcpak,gzip,struct,json
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
srgb=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.clip(a,1e-9,None)**(1/2.4)-.055)
def load(p,size,mode='RGB'):
    im=Image.open(p)
    if mode=='H':
        a=np.asarray(im).astype('f4'); a=a if a.ndim==2 else a[...,0]; lo,hi=np.percentile(a,(1,99)); a=np.clip((a-lo)/max(hi-lo,1e-6),0,1); return np.asarray(Image.fromarray(a).resize((size,size),Image.BOX if size<a.shape[0] else Image.BICUBIC))
    return np.asarray(im.convert(mode).resize((size,size),Image.LANCZOS)).astype('f4')/255
def grade(rgb,mean,sat=1.,con=1.,ao=None,flat=0.):
    """linear-space recolour: keeps the photo's detail, moves its average to `mean`"""
    from scipy.ndimage import gaussian_filter
    a=lin(rgb); L=a@np.array([.2126,.7152,.0722]); m=L.mean()
    if flat: b=gaussian_filter(L,a.shape[0]*.12,mode='wrap'); a=a*((1-flat)+flat*m/np.maximum(b,1e-3))[...,None]; L=a@np.array([.2126,.7152,.0722]); m=L.mean()
    d=(np.maximum(L,1e-4)/m)**con; ch=a/np.maximum(L,1e-4)[...,None]; cm=(a.mean((0,1))/m); ch=(ch/cm-1)*sat+1; mean=np.array(mean,'f4')
    o=np.clip(mean*ch*d[...,None],0,1)
    if ao is not None: o=o*(ao[...,None]**.7)
    return o
def mips(rgbl,a,cut=False):
    out=[];n=rgbl.shape[0]; cov=(a>.5).mean() if cut else None; h,w=rgbl.shape[:2]
    while True:
        al=a
        if cut and out:
            lo,hi=.2,6.
            for _ in range(12):
                k=(lo+hi)/2; (lo,hi)=(k,hi) if (np.clip(a*k,0,1)>.5).mean()<cov else (lo,k)
            al=np.clip(a*k,0,1)
        out.append(np.dstack([srgb(np.clip(rgbl,0,1)),al]))
        if min(rgbl.shape[:2])<=4: break
        f=lambda q:q.reshape(q.shape[0]//2,2,q.shape[1]//2,2,*q.shape[2:]).mean((1,3))
        if cut: W=a[...,None]+.02; rgbl=f(rgbl*W)/f(W); a=f(a)
        else: rgbl,a=f(rgbl),f(a)
    return out
def enc(img,alpha=True):
    b=np.ascontiguousarray((np.clip(img,0,1)*255+.5).astype('u1')); h,w=b.shape[:2]; b=b[...,[2,1,0,3]] if BGR else b; b=np.ascontiguousarray(b)
    return etcpak.compress_to_etc2_rgba(b.tobytes(),w,h) if alpha else etcpak.compress_to_etc2(b.tobytes(),w,h)
BGR=False
def pack(layers,path,alpha=True,cuts=()):
    """layers: list of (linear rgb HxWx3, a HxW). One file: 'EKT1', json header, then every mip with all layers contiguous."""
    M=list(ThreadPoolExecutor(8).map(lambda q:mips(q[1][0],q[1][1],q[0] in cuts),enumerate(layers))); lv=len(M[0]); B=[];hd=dict(w=layers[0][0].shape[1],h=layers[0][0].shape[0],n=len(layers),a=int(alpha),m=[])
    for l in range(lv):
        d=b''.join(ThreadPoolExecutor(8).map(lambda m:enc(m[l],alpha),M)); hd['m'].append(len(d)); B.append(d)
    j=json.dumps(hd).encode(); j+=b' '*(-len(j)%4); raw=b'EKT1'+struct.pack('<I',len(j))+j+b''.join(B); open(path,'wb').write(gzip.compress(raw,9)); return len(raw)
