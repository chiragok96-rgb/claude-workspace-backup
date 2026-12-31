import json,sys,os,time,torch,numpy as np,soundfile as sf
sys.path.insert(0,'/tmp/ekamra/voice/VoiceStudio')
from omnivoice.models.omnivoice import OmniVoice
torch.set_num_threads(int(os.environ.get('NT','3')))
L=json.load(open('lines.json')); L['z3'][1]='ତିନି, ଦୁଇ, ଏକ, ଯାଅ!'; os.makedirs('out',exist_ok=True); os.makedirs('ref',exist_ok=True)
V={'r':'male, young adult, moderate pitch','p':'male, elderly, low pitch','m':'female, middle-aged, moderate pitch','b':'male, young adult, high pitch','o':'female, elderly, moderate pitch','w':'female, young adult, moderate pitch','c':'male, middle-aged, moderate pitch','t':'male, middle-aged, very low pitch','g':'male, young adult, low pitch','th':'male, teenager, moderate pitch','x':'male, middle-aged, low pitch','h1':'male, middle-aged, low pitch','h2':'male, young adult, moderate pitch','h3':'male, elderly, moderate pitch','w1':'female, middle-aged, low pitch','w2':'female, young adult, high pitch','w3':'female, elderly, low pitch','po':'male, middle-aged, very low pitch'}
# a neutral sentence gives each person one steady voice, all their lines are then spoken in it
R='ନମସ୍କାର, ମୁଁ ଏଇ ସହରର ଲୋକ। ଆଜି ସକାଳେ ବଜାର ଯାଇଥିଲି, ବହୁତ ଭିଡ଼ ଥିଲା।'
def who(k,s):
    n=int(''.join(c for c in k if c.isdigit()) or 0)
    if k[:2]=='hm': return ['h1','h2','h3'][n%3]
    if k[:2]=='hw': return ['w1','w2','w3'][n%3]
    if k[:2]=='po': return 'po'
    if k in('tx1','tx3'): return 'h2'
    if k in('tx2','tx4'): return 'w1'
    return s
m=OmniVoice.from_pretrained('k2-fsa/OmniVoice',device_map='cpu',dtype=torch.float32,allow_tokenizer_fallback=True); sr=m.sampling_rate; print('loaded',sr,flush=True)
def go(**k): return m.generate(language='Odia',num_step=int(os.environ.get('ST','28')),guidance_scale=2.0,t_shift=.1,denoise=True,postprocess_output=True,layer_penalty_factor=5.0,position_temperature=5.0,class_temperature=0.0,**k)[0]
def save(f,a): a=np.asarray(a.detach().cpu() if hasattr(a,'detach') else a).squeeze(); sf.write(f,a,sr); return len(a)/sr
todo=[(k,v) for k,v in L.items() if not sys.argv[1:] or k in sys.argv[1:]]; take=os.environ.get('TAKE','a')
for k,(s,t,e) in todo:
    f=f'out/{k}_{take}.wav'
    if os.path.exists(f): continue
    w=who(k,s); rf=f'ref/{w}.wav'; t0=time.time(); torch.manual_seed(abs(hash((k,take)))%99999)
    if not os.path.exists(rf): torch.manual_seed(7); print('ref',w,round(save(rf,go(text=R,instruct=V[w])),1),round(time.time()-t0,1),flush=True)
    d=save(f,go(text=t,ref_audio=rf,ref_text=R)); print(k,w,round(d,2),round(time.time()-t0,1),flush=True)
