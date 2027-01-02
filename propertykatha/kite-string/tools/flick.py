# where does the picture flicker? second difference in time (a smooth move gives ~0, a flicker gives a zig-zag), per block
import numpy as np,sys
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
D=sys.argv[1];a,b=int(sys.argv[2]),int(sys.argv[3]);ld=lambda i:np.asarray(Image.open(f'{D}/f_{i:05d}.jpg').convert('L').resize((270,480),Image.BOX),np.float32)
with ThreadPoolExecutor(4) as p:X=np.stack(list(p.map(ld,range(a,b))))
d=np.diff(X,axis=0);z=np.where(d[1:]*d[:-1]<0,np.minimum(abs(d[1:]),abs(d[:-1])),0)   # goes up then down again
m=z.mean(0);g=m[:480,:270].reshape(48,10,27,10).mean((1,3))
print('mean zigzag',m.mean().round(3));i=np.argsort(g.ravel())[::-1][:14];print([(int(k//27*40),int(k%27*40),round(float(g.ravel()[k]),2)) for k in i],'(y,x in 1920x1080)')
print('global light zigzag',np.abs(np.diff(X.mean((1,2)),2)).mean().round(3))
im=np.clip(m*40,0,255).astype(np.uint8);Image.fromarray(im).resize((540,960)).save(D.rstrip('/')+f'_flick_{a}.png')
