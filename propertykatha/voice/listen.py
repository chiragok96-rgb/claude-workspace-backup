# python3 listen.py script.json takes_dir : for every take: words heard (Odia recogniser), voice match, pitch life (emotion), how the line ends (a question rises). First it checks the owner's samples themselves.
# Recogniser: https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12.tar.bz2 into ~/pk-sounds
import sys,glob,json,subprocess as sp,difflib,re,os,numpy as np,sherpa_onnx as so
H=os.path.dirname(os.path.abspath(__file__));V=os.environ.get('PK_VOICE',os.path.expanduser('~/pk-voice'));A=glob.glob(os.path.expanduser('~/pk-sounds/sherpa-onnx-omni*'))[0];R={k:v for k,v in json.load(open(H+'/refs.json')).items() if k!='_'}
L={f'{i:02d}':l for i,l in enumerate(json.load(open(sys.argv[1]))['lines'])}
asr=so.OfflineRecognizer.from_omnilingual_asr_ctc(model=A+'/model.int8.onnx',tokens=A+'/tokens.txt',num_threads=2)
ex=so.SpeakerEmbeddingExtractor(so.SpeakerEmbeddingExtractorConfig(model=V+'/speaker.onnx',num_threads=2))
ld=lambda f,a=0,b=9999:np.frombuffer(sp.run(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
def emb(x):s=ex.create_stream();s.accept_waveform(16000,x);s.input_finished();v=np.array(ex.compute(s));return v/np.linalg.norm(v)
smp=lambda r:ld(os.path.join(H,R[r]['file']),R[r]['from'],R[r]['to'])
real=[emb(smp(r)) for r in('ask','but','fact','advise','law','cta','warn')];C=np.mean(real,0);C/=np.linalg.norm(C)
def heard(x):s=asr.create_stream();s.accept_waveform(16000,x);asr.decode_stream(s);return s.result.text
def f0(x):
    h=160;w=1024;o=[];e=[]
    for i in range(0,len(x)-w,h):
        q=x[i:i+w]-x[i:i+w].mean();r=np.sqrt((q*q).mean());e.append(r)
        if r<.012:o.append(0);continue
        F=np.fft.rfft(q*np.hanning(w),2048);ac=np.fft.irfft(np.abs(F)**2);ac/=ac[0]+1e-9;k=np.argmax(ac[53:230])+53;o.append(16000/k if ac[k]>.35 else 0)
    return np.array(o),np.array(e)
def pros(x):
    p,e=f0(x);v=p[p>0]
    if len(v)<20:return 0,0,0
    st=12*np.log2(v/np.median(v));st=st[np.abs(st)<10];n=max(6,len(st)//6);return st.std(),np.percentile(st,95)-np.percentile(st,5),st[-n:].mean()
LT={'supreme':'ସୁପ୍ରିମ','court':'କୋର୍ଟ','gift':'ଗିଫ୍ଟ','challenge':'ଚ୍ୟାଲେଞ୍ଜ','video':'ଭିଡିଓ','share':'ସେୟାର','property':'ପ୍ରପର୍ଟି','katha':'କଥା','follow':'ଫଲୋ','12':'ବାର','2022':'ଦୁଇ ହଜାର ବାଇଶି'}
def nm(t):
    t=t.lower()
    for k,v in LT.items():t=t.replace(k,v)
    t=re.sub(r"[^\u0B00-\u0B7F]",'',t)
    for a,b in(('ଶ','ସ'),('ଷ','ସ'),('ଣ','ନ'),('ଳ','ଲ'),('ୟ','ଯ'),('ଜ','ଯ'),('ୱ','ବ'),('ଓ','ଅ'),('ୀ','ି'),('ୂ','ୁ'),('ଁ',''),('ଂ',''),('ଠ','ଥ'),('ଟ','ତ'),('ଡ଼','ର'),('ଡ','ଦ')):t=t.replace(a,b)
    return re.sub('[\u0B3E-\u0B4D\u0B56\u0B57\u0B3C]','',t)
if __name__=='__main__':
    print('the real samples:')
    for r in R:
        x=smp(r);p=pros(x);h=heard(x);w=difflib.SequenceMatcher(None,nm(R[r]['text']),nm(h),autojunk=False).ratio();print(f' {r:8s} life {p[0]:.1f} range {p[1]:.1f} end {p[2]:+.1f} words {w:.2f}',h,'' if w>.8 else '  <-- CHECK THE TEXT OF THIS SAMPLE')
    for f in sorted(glob.glob(sys.argv[2]+'/[0-9]*.wav')):
        b=os.path.basename(f);i=b.split('_')[0]
        if 'tmp' in b or i not in L:continue
        x=ld(f);h=heard(x);p=pros(x);print(f'{b:20s} {len(x)/16000:4.1f}s words {difflib.SequenceMatcher(None,nm(L[i]["text"]),nm(h),autojunk=False).ratio():.2f} voice {float(emb(x)@C):.2f} life {p[0]:.1f} range {p[1]:.1f} end {p[2]:+.1f} | {h}')
