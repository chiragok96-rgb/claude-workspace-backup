import glob,sys,os,numpy as np,cv2
from PIL import Image
A='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/*/'
for n in sys.argv[1:]:
    for f in sorted(glob.glob(A+n+'/Textures/*.tga')):
        k=os.path.basename(f)[:-4].lower()
        if 'specular' in k: continue
        o=f'pp/tx/{k}.png'
        if os.path.exists(o): continue
        im=Image.open(f); w,h=im.size; s=min(1,1024/max(w,h)); im=im.convert('RGBA' if 'opacity' in k else 'RGB'); im=im.resize((int(w*s),int(h*s)),Image.LANCZOS); im.save(o)
