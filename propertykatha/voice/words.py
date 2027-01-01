# word times from the recogniser's own token clock
import sys,json,os  # python3 words.py script.json vo.mp3 lines.json : the second at which every word is spoken (lines.json = [[id,start,end],...])
import listen as ev
x=ev.ld(sys.argv[2]);L=json.load(open(sys.argv[3]))
for i,a,b in L:
    s=ev.asr.create_stream();s.accept_waveform(16000,x[int((a-.05)*16000):int((b+.05)*16000)]);ev.asr.decode_stream(s);r=s.result;w=[];cur=''
    for t,k in zip(r.timestamps,r.tokens):
        if k.strip()=='' or k.startswith('▁') or k.startswith(' '):
            if cur:w.append((t0,cur));cur=''
            k=k.strip('▁ ')
            if not k:continue
        if not cur:t0=round(a-.05+t,2)
        cur+=k
    if cur:w.append((t0,cur))
    print(i,' '.join(f'{k}@{t}' for t,k in w))
