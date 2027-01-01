# python3 pick.py script.json takes_dir out.mp3 : tests every take, keeps the best one for each line, joins them, writes out.mp3 + out.json (exact time of every line).
# Tests: 1 the right words (speech-to-text against the script)  2 it is Chirag's voice (speaker match with real recordings)  3 a natural speaking pace.
import sys,os,json,glob,subprocess as sp,difflib,numpy as np,sherpa_onnx as so
H=os.path.dirname(os.path.abspath(__file__));V=os.environ.get('PK_VOICE',os.path.expanduser('~/pk-voice'));A=os.environ.get('PK_ASR',os.path.expanduser('~/pk-sounds/sherpa-onnx-whisper-turbo'));SR=48000
S=json.load(open(sys.argv[1]));D=sys.argv[2];OUT=sys.argv[3] if len(sys.argv)>3 else None;R=json.load(open(H+'/refs.json'))
ld=lambda f,sr,a=0,b=9999,af='anull':np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-ss',str(a),'-to',str(b),'-af',af,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
ex=so.SpeakerEmbeddingExtractor(so.SpeakerEmbeddingExtractorConfig(model=V+'/speaker.onnx',num_threads=2))
def emb(x):s=ex.create_stream();s.accept_waveform(16000,x);s.input_finished();v=np.array(ex.compute(s));return v/np.linalg.norm(v)
real=[emb(ld(os.path.join(H,r['file']),16000,r['from'],r['to'])) for k,r in R.items() if k!='_'];C=np.mean(real,0);C/=np.linalg.norm(C)
g=lambda n:glob.glob(f'{A}/*{n}*.onnx')[0]
asr=so.OfflineRecognizer.from_whisper(encoder=g('encoder'),decoder=g('decoder'),tokens=glob.glob(A+'/*tokens.txt')[0],language='hi',num_threads=3)
DV={0x5C:0x21,0x5D:0x22,0x71:0x35,0x5F:0x2F,0x33:0x32,0x2C:0x2C}   # letters Hindi writes differently
def norm(t):   # Odia -> the Hindi letters the recogniser writes, vowels length and signs ignored
    o=''
    for c in t:
        n=ord(c)
        if 0x0B00<=n<0x0B80:n=n-0x0B00;n=DV.get(n,n);c=chr(0x0900+n)
        for b_ in (0x0A80,0x0980,0x0A00):   # the recogniser sometimes answers in Gujarati, Bengali or Gurmukhi letters: same sounds, same table
            if b_<=n<b_+0x80:c=chr(0x0900+n-b_)
        if '\u0904'<=c<='\u0939' or c.isalpha() and c.isascii():o+={'श':'स','ष':'स','ण':'न','ळ':'ल','य':'ज','व':'ब','ई':'इ','ऊ':'उ'}.get(c,c.lower())
    return o
def heard(x):s=asr.create_stream();s.set_option('max_tokens_per_second','25');s.accept_waveform(16000,x);asr.decode_stream(s);return s.result.text
def trim(x,sr):
    h=int(.01*sr);e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);on=np.where(e>max(.006,e.max()*.03))[0];return x[max(0,on[0]*h-int(.03*sr)):min(len(x),(on[-1]+1)*h+int(.09*sr))]
best=[];ok=True
ONLY=[int(q) for q in os.environ.get('ONLY','').split(',') if q]
for i,l in enumerate(S['lines']):
    if ONLY and i not in ONLY:continue
    T=[]
    for f in sorted(glob.glob(f'{D}/{i:02d}_*_*.wav')):
        x=trim(ld(f,16000),16000);h=heard(x);w=difflib.SequenceMatcher(None,norm(l['text']),norm(h),autojunk=False).ratio();s=float(emb(x)@C);T.append((w,s,len(x)/16000,f,h))
    if not T:print('line',i,'has no take yet');ok=False;continue
    md=np.median([t[2] for t in T]);sc=lambda t:min(t[0],.85)*1.0+t[1]*1.0-abs(t[2]/md-1)*.6;T.sort(key=sc,reverse=True);best.append((i,T[0]))
    print(f'\nline {i}: {l["text"]}')
    for t in T:print(('  KEEP ' if t is T[0] else '       ')+f'words {t[0]:.2f}  voice {t[1]:.2f}  {t[2]:.1f}s  {os.path.basename(t[3])}  heard: {t[4]}')
    if T[0][0]<.60 or T[0][1]<.70:print('  !! listen to this line, or make more takes')
if OUT and ok:
    y=np.zeros(int(.12*SR));tm=[];act=lambda x:np.sqrt((x[np.abs(x)>.02]**2).mean())
    for i,t in best:
        x=trim(ld(t[3],SR),SR).astype(float);x*=.14/act(x)*1.15;n=int(.012*SR);x[:n]*=np.linspace(0,1,n);x[-n*3:]*=np.linspace(1,0,n*3);tm.append({'line':i,'from':round(len(y)/SR,2),'to':round((len(y)+len(x))/SR,2),'text':S['lines'][i]['text']});y=np.concatenate([y,x,np.zeros(int(S['lines'][i].get('pause',.35)*SR))])
    sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','256k',OUT],input=np.clip(y,-1,1).astype(np.float32).tobytes(),check=True);json.dump(tm,open(os.path.splitext(OUT)[0]+'.json','w'),ensure_ascii=False,indent=1);print('\nwrote',OUT,round(len(y)/SR,1),'s')
