"""Cloud layers from CC0 panoramas: R coverage, G light/shade detail. usage: 09_sky.py SKYDIR OUT"""
import sys,numpy as np; from PIL import Image; from scipy.ndimage import gaussian_filter as G,percentile_filter,zoom
S,OUT=sys.argv[1:3]
def cov(n,thr):
    a=np.asarray(Image.open(f'{S}/{n}.png').convert('RGB')).astype('f4')/255; a=a[:1024]   # upper half
    sat=1-a.min(2)/np.maximum(a.max(2),1e-3); L=a@np.array([.3,.59,.11]); 
    el=sat[:, :]; base=np.percentile(zoom(sat,(1/8,1/16),order=1),92,axis=1); base=np.interp(np.arange(1024),np.arange(len(base))*8+4,np.convolve(np.pad(base,6,mode='edge'),np.ones(13)/13,'valid'))
    c=np.clip((base[:,None]-sat)/np.maximum(base[:,None]*thr,.03),0,1); v=np.linspace(1,0,1024)[:,None]; c*=np.clip((.985-0)*1,0,1); m=G(L,40); d=np.clip(.5+(L-m)*1.5+ (m-m.mean())*.35,0,1)
    return c,d
c,d=cov('kloofendal_48d_partly_cloudy_puresky',.85); c2,d2=cov('table_mountain_2_puresky',.9)
o=np.dstack([c,d,c2]); im=Image.fromarray((np.clip(o,0,1)*255).astype('u1')).resize((2048,512),Image.LANCZOS); im.save(f'{OUT}/clouds.webp',quality=86,method=6); im.save(S+'/../shots/clouds.png'); print(im.size)
