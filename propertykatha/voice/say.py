# <VoiceStudio>/.venv/bin/python say.py script.json outdir [part/parts] : speaks every line of the script in Chirag's voice, several takes each. Finished takes are skipped, so it can be stopped and restarted.
# One process with 4 threads and bfloat16 takes about 30 s per take (before: 4-5 minutes). Do not run two.
# script.json: {"lines":[{"text":"...","pause":0.35,"ref":"steady"}],"seeds":[7,11,21]}
import sys,os,json,time,subprocess as sp
if os.path.isdir(os.path.expanduser('~/.cache/huggingface/hub/models--k2-fsa--OmniVoice')):os.environ.setdefault('HF_HUB_OFFLINE','1')   # model already here: no more web checks
H=os.path.dirname(os.path.abspath(__file__));VS=os.environ.get('VOICESTUDIO',os.path.expanduser('~/pk-voice/VoiceStudio'));sys.path.insert(0,VS)
import numpy as np,soundfile as sf,torch;torch.set_num_threads(int(os.environ.get('TH','4')))
S=json.load(open(sys.argv[1]));O=sys.argv[2];os.makedirs(O,exist_ok=True);k,n=map(int,(sys.argv[3] if len(sys.argv)>3 else '0/1').split('/'));R=json.load(open(H+'/refs.json'))
jobs=[(i,l,r,s) for s in S.get('seeds',[7,11,21]) for i,l in enumerate(S['lines']) for r in ([l['ref']] if isinstance(l.get('ref'),str) else l.get('ref') or ['steady'])];jobs=[j for q,j in enumerate(jobs) if q%n==k and not os.path.exists(f'{O}/{j[0]:02d}_{j[2]}_{j[3]}.wav')]
def ref(r):
    f=f'{O}/ref_{r}.wav';d=R[r]
    if not os.path.exists(f):sp.run(['ffmpeg','-v','error','-y','-i',os.path.join(H,d['file']),'-ss',str(d['from']),'-to',str(d['to']),'-ac','1','-ar','24000',f+f'.{k}.wav'],check=True);os.replace(f+f'.{k}.wav',f)
    return f,d['text']
if jobs:
    from omnivoice.models.omnivoice import OmniVoice
    m=OmniVoice.from_pretrained('k2-fsa/OmniVoice',device_map='cpu',dtype=torch.float32,allow_tokenizer_fallback=True)
    of=m.forward
    def fast(*a,**k_):   # half-precision maths: the processor's AMX unit makes this about 8 times faster, the result is the same
        with torch.autocast('cpu',dtype=torch.bfloat16):o=of(*a,**k_)
        o.logits=o.logits.float();return o
    m.forward=fast
    for i,l,r,s in jobs:
        t=time.time();a,x=ref(r);w=m.generate(text=l['text'],language='Odia',seed=s,num_step=32,guidance_scale=2.0,t_shift=.1,denoise=True,postprocess_output=True,layer_penalty_factor=5.0,position_temperature=5.0,class_temperature=0.0,ref_audio=a,ref_text=x)[0]
        w=np.asarray(w.detach().cpu()).squeeze();f=f'{O}/{i:02d}_{r}_{s}.wav';sf.write(f+'.tmp.wav',w,m.sampling_rate);os.replace(f+'.tmp.wav',f);print(f,round(len(w)/m.sampling_rate,1),'s made in',round(time.time()-t),'s',flush=True)
