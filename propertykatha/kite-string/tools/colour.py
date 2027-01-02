# python3 tools/colour.py "FRAMES/*.jpg" ... : how rich is the picture? Owner approved level: chroma about .09, darks (p4) .30-.36, contrast (sd) .135-.15. Faded (rejected): .072 / .41 / .126. Too strong: above .095 / .156
import numpy as np,sys,glob
from PIL import Image
def m(f):
    c=np.asarray(Image.open(f).convert('RGB').resize((216,384)),float)/255;c=c[40:350].reshape(-1,3);l=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
    M1=np.array([[.4122214708,.5363325363,.0514459929],[.2119034982,.6806995451,.1073969566],[.0883024619,.2817188376,.6299787005]]);M2=np.array([[.2104542553,.7936177850,-.0040720468],[1.9779984951,-2.4285922050,.4505937099],[.0259040371,.7827717662,-.8086757660]])
    L,a,b=(np.cbrt(l@M1.T)@M2.T).T;C=np.hypot(a,b);return [C.mean(),np.percentile(C,90),np.percentile(L,4),np.percentile(L,50),np.percentile(L,96),L.std()]
for g in sys.argv[1:]:
    F=sorted(glob.glob(g));print('%-60s n%3d  chroma %.3f p90 %.3f | L p4 %.2f mid %.2f p96 %.2f sd %.3f'%((g[-60:],len(F))+tuple(np.mean([m(f) for f in F[::max(1,len(F)//24)]],0))))
