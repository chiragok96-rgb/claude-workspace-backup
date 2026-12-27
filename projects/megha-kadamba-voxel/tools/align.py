"""python3 align.py stem0.wav lyrics.txt MODELDIR  -> start-end second of every lyric word (forced alignment; works for Odia).
lyrics.txt: exactly what is sung, repeats included. MODELDIR: k2-fsa/sherpa-onnx release asr-models/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12.tar.bz2
Long held vowels (O O O) are not found: read them from the pitch steps of stem0.wav (librosa.pyin)."""
import onnxruntime as ort,numpy as np,subprocess,glob,sys
M=sys.argv[3].rstrip('/')+'/';tok={}
for l in open(M+'tokens.txt',encoding='utf8'):
    l=l.rstrip('\n');k,_,v=l.rpartition(' ');tok[k if k else ' ']=int(v)
inv={v:k for k,v in tok.items()}
s=ort.InferenceSession(M+'model.int8.onnx');print([(i.name,i.shape,i.type) for i in s.get_inputs()],[(o.name,o.shape) for o in s.get_outputs()],s.get_modelmeta().custom_metadata_map)
f=sys.argv[1];r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
x=np.frombuffer(r,np.float32).copy();x=(x-x.mean())/(x.std()+1e-6)
P=s.run(None,{s.get_inputs()[0].name:x[None]})[0][0];P=P-np.logaddexp.reduce(P,1,keepdims=True)
fr=len(x)/16000/len(P);print(P.shape,fr)
g=P.argmax(1);out=[];p=-1
for i,k in enumerate(g):
    if k!=p and k!=0: out.append((round(i*fr,2),inv[int(k)]))
    p=k
print(''.join(c for _,c in out))
W=open(sys.argv[2],encoding='utf8').read().split()
T=[];own=[]
for i,w in enumerate(W):
    for c in w:
        if c in tok:T.append(tok[c]);own.append(i)
        else:print('missing',c.encode('unicode_escape'))
    if ' ' in tok and i<len(W)-1:T.append(tok[' ']);own.append(-1)
S=len(T);L=2*S+1;y=[0]*L;y[1::2]=T
D=np.full((len(P),L),-1e9);B=np.zeros((len(P),L),int);D[0,0]=P[0,0];D[0,1]=P[0,y[1]]
for t in range(1,len(P)):
    for j in range(L):
        c=[(D[t-1,j],0)]
        if j:c.append((D[t-1,j-1],1))
        if j>1 and y[j] and y[j]!=y[j-2]:c.append((D[t-1,j-2],2))
        m=max(c);D[t,j]=m[0]+P[t,y[j]];B[t,j]=m[1]
j=L-1 if D[-1,L-1]>D[-1,L-2] else L-2;path=[0]*len(P)
for t in range(len(P)-1,-1,-1):path[t]=j;j-=B[t,j]
for i,w in enumerate(W):
    ts=[t for t in range(len(P)) if path[t]%2 and own[path[t]//2]==i];pr=np.mean([np.exp(P[t,y[path[t]]]) for t in ts])
    print(f'{w}\t{ts[0]*fr:.2f}-{ts[-1]*fr+fr:.2f}\tp={pr:.2f}')
