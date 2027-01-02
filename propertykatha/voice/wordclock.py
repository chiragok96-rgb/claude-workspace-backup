# python3 wordclock.py vo.mp3 lines.json : the second at which every word is spoken (lines.json = [[id,start,end],...]). Needs only the Odia recogniser (see listen.py for its address) in ~/pk-sounds, no cloned voice.
import sys,json,glob,os,subprocess as sp,numpy as np,sherpa_onnx as so
A=glob.glob(os.path.expanduser('~/pk-sounds/sherpa-onnx-omni*'))[0];asr=so.OfflineRecognizer.from_omnilingual_asr_ctc(model=A+'/model.int8.onnx',tokens=A+'/tokens.txt',num_threads=4)
x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
for i,a,b in json.load(open(sys.argv[2])):
    s=asr.create_stream();s.accept_waveform(16000,x[int(max(0,a-.05)*16000):int((b+.05)*16000)]);asr.decode_stream(s);r=s.result;w=[];cur=''
    for t,k in zip(r.timestamps,r.tokens):
        if k.strip()=='' or k.startswith('▁') or k.startswith(' '):
            if cur:w.append((t0,cur));cur=''
            k=k.strip('▁ ')
            if not k:continue
        if not cur:t0=round(a-.05+t,2)
        cur+=k
    if cur:w.append((t0,cur))
    print(i,' '.join(f'{k}@{t}' for t,k in w))
