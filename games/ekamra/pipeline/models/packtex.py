# packtex.py <pngDir> <out.bin> <size> <alpha 0|1> [cut:]names...
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np; from PIL import Image; import texlib
d,out,size,al,*names=sys.argv[1:]; size=int(size); L=[]; cuts=[]
for i,n in enumerate(names):
    if n.startswith('cut:'): cuts.append(i); n=n[4:]
    im=np.asarray(Image.open(f'{d}/{n}.png').convert('RGBA')).astype('f4')/255; rgb,a=texlib.lin(im[...,:3]),im[...,3]
    k=im.shape[0]//size
    if k>1:
        f=lambda q:q.reshape(size,k,size,k,*q.shape[2:]).mean((1,3)); W=(a[...,None]+.02) if al=='1' and i in cuts else np.ones_like(a[...,None]); rgb=f(rgb*W)/f(W); a=f(a)
    L.append((rgb,a))
print(texlib.pack(L,out,alpha=al=='1',cuts=cuts)/1e6,'raw MB',os.path.getsize(out)/1e6,'gz MB')
