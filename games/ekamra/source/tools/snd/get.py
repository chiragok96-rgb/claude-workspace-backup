import json,sys,subprocess,re
from concurrent.futures import ThreadPoolExecutor as T
I=json.load(open('cc0.json')); K='233127 233133 177253 410555 170015 420448 385913 200333 422854 353799 422758 413292 395357 346692 346694 346695 346299 214336 172000 271626 147898 148849 200318 248103 395207 415236 398737 399326 394071 414710 389609 414320 380803 244947 23640 360702 425824 417752 411526 173009 417995'.split()+[k for k,v in I.items() if 'tabla' in v[3] and 'Tabla' in v[1]]
def g(k):
    f=f'wav/{k}.wav'; import os
    if not os.path.exists(f): subprocess.run(['curl','-sfL','--retry','4',f'https://huggingface.co/datasets/Fhrozen/FSD50k/resolve/main/clips/{I[k][0]}/{k}.wav','-o',f])
    return k,os.path.exists(f) and os.path.getsize(f)
with T(5) as e: r=list(e.map(g,K))
print([k for k,s in r if not s]); print(sum(s or 0 for _,s in r)/1e6,'MB'); print({k:I[k][2] for k in K if 'Tabla' in I[k][1]})
