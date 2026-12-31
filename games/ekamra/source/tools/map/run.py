import torch,numpy as np,cv2,sys,time
from transformers import UperNetForSemanticSegmentation
S='/tmp/ekamra/'; m=UperNetForSemanticSegmentation.from_pretrained(S+'seg/m').eval(); torch.set_num_threads(int(sys.argv[3]) if len(sys.argv)>3 else 4)
M=np.load(S+'sat/all25.npy',mmap_mode='r'); H,W=M.shape[:2]; k,n=int(sys.argv[1]),int(sys.argv[2]); T=512; ST=int(__import__("os").environ.get("ST","352"))
ys=list(range(0,H-T,ST))+[H-T]; xs=list(range(0,W-T,ST))+[W-T]; J=[(y,x) for y in ys for x in xs][k::n]
if len(sys.argv)>4: a=list(map(int,sys.argv[4].split(','))); J=[(y,x) for y in range(a[1],a[3],ST) for x in range(a[0],a[2],ST)]
P=np.zeros((8,H,W),np.float16) if n==1 else None; w1=np.hanning(T+2)[1:-1]**.7+.02; w=np.outer(w1,w1).astype('f4'); out=[]; t=time.time()
mean=np.array([.485,.456,.406],'f4');std=np.array([.229,.224,.225],'f4')
with torch.inference_mode():
    for i in range(0,len(J),4):
        b=J[i:i+4]; x=np.stack([(M[y:y+T,x_:x_+T,::-1].astype('f4')/255-mean)/std for y,x_ in b]).transpose(0,3,1,2); p=m(pixel_values=torch.from_numpy(x.copy())).logits.softmax(1).numpy()
        for (y,x_),q in zip(b,p): out.append((y,x_,np.uint8(q*255)))
        if i%40==0: print(i,len(J),round(time.time()-t),flush=True)
import pickle; pickle.dump(out,open(S+f'seg/p{k}.pkl','wb'))
