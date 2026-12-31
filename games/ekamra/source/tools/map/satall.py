import sys; sys.path.insert(0,'/tmp/ekamra'); from sat_get import sat; import cv2,numpy as np,time
t=time.time(); rows=[]
for z in range(-2020,1940,660): im=sat(-1100,z,1100,z+660,.25,19); rows.append(im); print(z,im.shape,round(time.time()-t),float(im.mean()),flush=True)
M=np.vstack(rows); np.save('sat/all25.npy',M); cv2.imwrite('sat/all_small.jpg',cv2.resize(M,None,fx=.1,fy=.1,interpolation=cv2.INTER_AREA))
