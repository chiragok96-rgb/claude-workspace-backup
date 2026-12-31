import glob,cv2,numpy as np,sys
A='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/*/'
rows=[]
for n in sys.argv[2:]:
    fs=sorted(glob.glob(A+n+'/Textures/*')); h=[f for f in fs if 'head_color' in f.lower()][0]; b=[f for f in fs if 'body_color' in f.lower()][0]; r=[]
    for f in (h,b): r.append(cv2.resize(cv2.imread(f)[...,:3],(460,460),interpolation=cv2.INTER_AREA))
    cv2.putText(r[0],n,(6,20),0,.6,(0,255,255),2); rows.append(np.concatenate(r,0))
cv2.imwrite(sys.argv[1],np.concatenate(rows,1))
