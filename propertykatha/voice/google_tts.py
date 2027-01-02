# python3 google_tts.py blocks.json OUTDIR KEYHEADERFILE voice [voice ...]   Odia narration through Google Gemini speech. KEYHEADERFILE holds "x-goog-api-key: KEY" and stays outside the repo.
# blocks.json = [{"t":"text","gap":.3}], optional "style" per block. Style goes only in speechMetadata (written before the text, it is read aloud). Free key: 3 requests a minute, 10 a day, so choose voices before testing. 2,150 voices at v1beta/voices (302 Indian, 2 Bengali, none Odia); ids with a dash, such as bn-in-podcaster-1, work too.
import warnings;warnings.filterwarnings('ignore')
import sys,os,json,base64,subprocess as sp,urllib.request,numpy as np
from concurrent.futures import ThreadPoolExecutor
from scipy.io import wavfile
M='gemini-3.8-flash-tts';L=json.load(open(sys.argv[1]));O=sys.argv[2];K=open(sys.argv[3]).read().split(': ',1)[1].strip();V=sys.argv[4:]
ST='sincere, warm Odia storyteller from Odisha talking to their own people; expressive, medium-high pitch, real concern in the voice, natural everyday speech; steady, slightly brisk pace' # a low, calm style drops the voice to about 113 Hz; the owner's own recordings sit near 187
def one(a):
    v,i=a;f=f'{O}/{v}/{i:02d}.wav';q=L[i]
    if os.path.exists(f):return
    b=json.dumps({'contents':[{'parts':[{'text':q['t'],'speechMetadata':{'style':q.get('style',ST)}}]}],'generationConfig':{'responseModalities':['AUDIO'],'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':v if '-' in v else v.capitalize()}}}}}).encode()
    try:j=json.load(urllib.request.urlopen(urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{M}:generateContent',b,{'content-type':'application/json','x-goog-api-key':K}),timeout=90))
    except urllib.error.HTTPError as e:print(v,i,e.code,e.read()[:500].decode());return
    try:p=j['candidates'][0]['content']['parts'][0]['inlineData']
    except Exception:print(v,i,str(j)[:400]);return
    d=base64.b64decode(p['data']);print(v,i,p['mimeType'],j.get('usageMetadata',{}).get('candidatesTokenCount'))
    if d[:4]==b'RIFF':open(f,'wb').write(d)
    else:wavfile.write(f,int(p['mimeType'].split('rate=')[1].split(';')[0]) if 'rate=' in p['mimeType'] else 24000,np.frombuffer(d,'<i2'))
for v in V:os.makedirs(f'{O}/{v}',exist_ok=True)
with ThreadPoolExecutor(3) as p:list(p.map(one,[(v,i) for v in V for i in range(len(L))]))
for v in V:
    if not all(os.path.exists(f'{O}/{v}/{i:02d}.wav') for i in range(len(L))):continue
    out=[]
    for i,q in enumerate(L):
        sr,x=wavfile.read(f'{O}/{v}/{i:02d}.wav');x=x/32768.;e=np.where(np.abs(x)>.012)[0];out+=[x[max(0,e[0]-int(.03*sr)):e[-1]+int(.1*sr)],np.zeros(int(q.get('gap',.3)*sr))]
    y=np.concatenate(out);wavfile.write(f'{O}/{v}.wav',sr,(y*32767).astype(np.int16));sp.run(['ffmpeg','-v','error','-y','-i',f'{O}/{v}.wav','-af','aresample=48000,loudnorm=I=-16:TP=-1.5','-ar','48000','-b:a','192k',f'{O}/{v}.mp3'],check=True);print(v,'%.1f s'%(len(y)/sr))
