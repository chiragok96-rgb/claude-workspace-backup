# python3 cartesia.py blocks.json OUTDIR name [name ...]   Odia narration through Cartesia (sonic-3.6, language "or"). The key is added by the cloud network proxy: never write it here.
# blocks.json = [{"t":"text","speed":1.0,"gap":.3}, ...] -> OUTDIR/<name>/NN.wav and OUTDIR/<name>.mp3 (-16 LUFS). 1 credit per character; the free plan has 20,000 a month (about 33 full readings). Make one reading in one voice; do not waste credits.
import sys,os,json,subprocess as sp,urllib.request,numpy as np
from concurrent.futures import ThreadPoolExecutor
from scipy.io import wavfile
ID={'sarthak':'998c6d1b-0bd0-4d27-bce7-ed030e3c9e6c','akash':'cc71692b-f326-499b-8f8f-90a415b4d3fb','debashish':'29fae03b-356a-4c74-9441-c5341d5557d4','geeta':'3cd7da94-509d-4a2a-b0f0-67fd39fe4e8e','barsha':'6726f351-819a-4a2d-9749-097a261d314a',
    'rohan':'4877b818-c7fe-4c89-b1cf-eadf8e23da72','sebastian':'b7187e84-fe22-4344-ba4a-bc013fcb533e','henry':'87286a8d-7ea7-4235-a41a-dd9fa6630feb'} # the first five are native Odia; rohan is a Hindi voice, sebastian German and henry English, all able to read Odia
L=json.load(open(sys.argv[1]));O=sys.argv[2];V=sys.argv[3:];used=[0]
def one(a):
    v,i=a;f=f'{O}/{v}/{i:02d}.wav';q=L[i]
    if os.path.exists(f):return
    b=json.dumps({'model_id':'sonic-3.6','transcript':q['t'],'voice':{'mode':'id','id':ID[v]},'language':'or','generation_config':{'speed':q.get('speed',1.)},'output_format':{'container':'wav','encoding':'pcm_s16le','sample_rate':48000}}).encode()
    try:d=urllib.request.urlopen(urllib.request.Request('https://api.cartesia.ai/tts/bytes',b,{'content-type':'application/json','Cartesia-Version':'2026-03-01'}),timeout=60).read()
    except urllib.error.HTTPError as e:print(v,i,e.code,e.read()[:300].decode());return
    open(f,'wb').write(d);used[0]+=len(q['t'])
for v in V:os.makedirs(f'{O}/{v}',exist_ok=True)
with ThreadPoolExecutor(2) as p:list(p.map(one,[(v,i) for v in V for i in range(len(L))]))
for v in V:
    out=[]
    for i,q in enumerate(L):
        d=open(f'{O}/{v}/{i:02d}.wav','rb').read();k=d.index(b'data')+8;sr=int.from_bytes(d[24:28],'little');x=np.frombuffer(d[k:k+(len(d)-k)//2*2],'<i2')/32768.;e=np.where(np.abs(x)>.012)[0];out+=[x[max(0,e[0]-int(.03*sr)):e[-1]+int(.1*sr)],np.zeros(int(q.get('gap',.3)*sr))]
    y=np.concatenate(out);wavfile.write(f'{O}/{v}.wav',sr,(y*32767).astype(np.int16));sp.run(['ffmpeg','-v','error','-y','-i',f'{O}/{v}.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-b:a','192k',f'{O}/{v}.mp3'],check=True);print(v,'%.1f s'%(len(y)/sr))
print('credits used',used[0])
