# python3 sarvam.py lines.json OUTDIR voice [voice ...]   Odia narration through Sarvam.
# Names with a style, such as prasanta_or_documentary, are the native Odia voices of bulbul:v4-flash (Rs 20 per 10,000 characters); plain names, such as shubh, are bulbul:v3 (Rs 30).
# Native Odia voices: prasanta_or_documentary debasish_or_narration soumya_or_stories barsha_or_stories manas_or_customer ashis_or_customer ipsita_or_customer snigdha_or_customer subhashree_or_customer jyotirmayee_or_edtech niranjan_or_companion rashmita_or_companion
# The key is added by the cloud network proxy: never write it here.
# lines.json = [{"t":"text","pace":.95,"temp":.7,"gap":.45}, ...]  -> OUTDIR/<voice>/NN.wav, OUTDIR/<voice>.mp3 (lines joined, -16 LUFS) and the cost in rupees
# Existing lines are kept, so a second run costs nothing. Delete one NN.wav to make only that line again.
import sys,os,json,base64,subprocess as sp,urllib.request,io,numpy as np
from concurrent.futures import ThreadPoolExecutor
from scipy.io import wavfile
SR=48000;L=json.load(open(sys.argv[1]));O=sys.argv[2];V=sys.argv[3:];used=[0];N=lambda v:'_' in v
def one(a):
    v,i=a;f=f'{O}/{v}/{i:02d}.wav'
    if os.path.exists(f):return
    q=L[i];b=json.dumps({'text':q['t'],'target_language_code':'od-IN','speaker':v,'model':'bulbul:v4-flash' if N(v) else 'bulbul:v3','pace':q.get('pace',1.),'temperature':q.get('temp',.6),'speech_sample_rate':SR}).encode()
    try:j=json.load(urllib.request.urlopen(urllib.request.Request('https://api.sarvam.ai/text-to-speech',b,{'content-type':'application/json'}),timeout=60))
    except urllib.error.HTTPError as e:print(v,i,e.code,e.read()[:300].decode());return
    open(f,'wb').write(base64.b64decode(j['audios'][0]));used[0]+=len(q['t'])*(20 if N(v) else 30)/1e4
for v in V:os.makedirs(f'{O}/{v}',exist_ok=True)
with ThreadPoolExecutor(4) as p:list(p.map(one,[(v,i) for v in V for i in range(len(L))]))
for v in V:
    out=[]
    for i,q in enumerate(L):
        sr,x=wavfile.read(f'{O}/{v}/{i:02d}.wav');x=x.astype(float)/32768;e=np.abs(x);k=np.where(e>.012)[0];x=x[max(0,k[0]-int(.03*sr)):k[-1]+int(.10*sr)];out+=[x,np.zeros(int(q.get('gap',.45)*sr))]
    wavfile.write(f'{O}/{v}.wav',sr,(np.concatenate(out)*32767).astype(np.int16));sp.run(['ffmpeg','-v','error','-y','-i',f'{O}/{v}.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-b:a','192k',f'{O}/{v}.mp3'],check=True);print(v,'%.1f s'%(sum(map(len,out))/sr))
print('cost Rs %.2f'%used[0])
