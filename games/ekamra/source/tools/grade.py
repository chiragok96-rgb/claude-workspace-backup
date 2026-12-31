import cv2,numpy as np,os
O='/home/user/claude-workspace-backup/games/ekamra/web/art'; os.makedirs(O,exist_ok=True)
for s,d,q in(('p1','wide',80),('p2','tall',80)):
    a=cv2.imread(f'shots/{s}_a.png').astype(np.float32)/255; l=a.mean(2,keepdims=True); a=np.clip((a-.5)*1.12+.5,0,1); a=np.clip(l+(a-l)*1.22,0,1); w=np.clip(l*1.4-.2,0,1); a=a*(1+(np.array([.90,1.0,1.08],np.float32)-1)*w); b=cv2.GaussianBlur(np.clip(a-.72,0,1),(0,0),30); a=np.clip(1-(1-a)*(1-b*.8),0,1); a=np.clip(a+(a-cv2.GaussianBlur(a,(0,0),1.2))*.5,0,1)
    cv2.imwrite(f'{O}/{d}.webp',(a*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,q]); print(d,os.path.getsize(f'{O}/{d}.webp')//1000,'kB')
