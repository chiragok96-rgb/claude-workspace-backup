import sys,json,glob,os,re,torch,soundfile as sf,torchaudio
from difflib import SequenceMatcher
from transformers import Wav2Vec2ForCTC,AutoProcessor
torch.set_num_threads(int(os.environ.get('NT','2'))); M='facebook/mms-1b-all'
P=AutoProcessor.from_pretrained(M,target_lang='ory'); m=Wav2Vec2ForCTC.from_pretrained(M,target_lang='ory',ignore_mismatched_sizes=True).eval(); P.tokenizer.set_target_lang('ory'); m.load_adapter('ory')
L={l['id']:l for l in json.load(open('lines.json'))} if isinstance(json.load(open('lines.json')),list) else json.load(open('lines.json')); N=lambda s:re.sub(r'[^\u0B00-\u0B7F]','',s); R=json.load(open('asr.json')) if os.path.exists('asr.json') else {}
for f in sorted(glob.glob('out/*.wav')):
    k=os.path.basename(f)[:-4]
    if k in R: continue
    a,sr=sf.read(f,dtype='float32'); x=torchaudio.functional.resample(torch.tensor(a if a.ndim==1 else a.mean(1)),sr,16000)
    with torch.no_grad(): h=P.decode(m(**P(x.numpy(),sampling_rate=16000,return_tensors='pt')).logits.argmax(-1)[0])
    l=L[k.split('_')[0]]; t=l if isinstance(l,str) else l.get('o') or l.get('text') if isinstance(l,dict) else l[1]; s=SequenceMatcher(None,N(t),N(h)).ratio(); R[k]=[round(s,2),round(len(a)/sr,2),h]; print(k,round(s,2),round(len(a)/sr,2),t,'=>',h,flush=True); json.dump(R,open('asr.json','w'),ensure_ascii=False)
