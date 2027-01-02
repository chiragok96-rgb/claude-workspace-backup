# python3 retime.py : reads audio/lines.json + audio/vo.mp3 and writes film.json.
# L = [start,end] of each line. A = where each planned moment (a fraction of a line) falls on a spoken word, so scenes, captions, light and sound all follow the voice.
# audio/words.json holds the anchors: fraction -> second at which that word is spoken (voice/words.py prints the clock of every word).
import json,subprocess as sp,numpy as np
x=np.frombuffer(sp.run('ffmpeg -v error -i audio/vo.mp3 -ac 1 -ar 16000 -f f32le -'.split(),capture_output=True).stdout,np.float32);h=160
e=np.array([np.sqrt((x[i:i+320]**2).mean()) for i in range(0,len(x)-320,h)]);q=e<e.max()*.045;P=[];i=0
while i<len(q):
    j=i
    while j<len(q) and q[j]==q[i]:j+=1
    if q[i] and j-i>=9:P.append((round(i*.01+.01,2),round(j*.01+.01,2)))
    i=j
LN={i:(a,b) for i,a,b in json.load(open('audio/lines.json'))};inn=lambda a,b:[p for p in P if p[0]>a+.15 and p[1]<b-.1]
L=[list(LN['00a']),list(LN['00b'])]+[list(LN[f'{i:02d}']) for i in range(2,9)]+[[LN['09a'][0],LN['09b'][1]],list(LN['10'])]
W=json.load(open('audio/words.json'))                     # {"3":{"0.5":["e",1]}}
A={}
for k,w in W.items():
    a,b=L[int(k)];ps=inn(a,b);r=[(0.,a),(1.,b)]
    for u,m in w.items():r.append((float(u),m if not isinstance(m,list) else ps[m[1]-1][0 if m[0]=='s' else 1]))
    A[k]=sorted(r)
for i,(a,b) in enumerate(L):print(i,a,b,'pauses',inn(a,b))
end=L[10][1];T9=dict(A.get('9',[])).get(.5,sum(L[9])/2)
json.dump({'dur':round(end+1.69,2),'L':[[round(a,2),round(b,2)] for a,b in L],'A':A,'mute':[],'wide':[round(L[8][1]-.25,2),round(max(T9+.15,L[8][1]+3.0),2)],'nm':round(dict(A['10'])[.5]-L[10][0]-.74,2),'hn':.5,'fo':.8},open('film.json','w'))
