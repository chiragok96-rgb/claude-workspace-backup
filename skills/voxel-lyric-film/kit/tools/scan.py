"""python3 scan.py framesdir -> frame jumps (pops), blank or frozen stretches. Judge each jump: whip = fine, lone spike = pop."""
import sys,glob,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
f=sorted(glob.glob(sys.argv[1]+"/f_*.jpg"))
def L(p):
    i=Image.open(p); i.draft("RGB",(135,240)); return np.asarray(i.convert("RGB").resize((54,96)),np.float32)
with ThreadPoolExecutor(8) as e: A=np.stack(list(e.map(L,f)))
d=np.abs(np.diff(A,axis=0)).mean((1,2,3))
for i in range(1,len(d)-1):
    m=max(d[i-1],d[i+1])
    if d[i]>14 and d[i]>2.2*m: print(f"POP?  frame {i+1}  t={(i+1)/30:.2f}  diff {d[i]:.0f} vs neighbours {m:.0f}")
s=A.std((1,2)).max(1)
b=np.where(s<6)[0]
if len(b): print("BLANK frames (over 3 in a row is too long, even in a flash):", b.tolist())
fz=d<.15
for i in range(len(fz)-14):
    if fz[i:i+15].all(): print(f"FROZEN from t={i/30:.2f}"); break
print(f"{len(f)} frames, mean motion {d.mean():.1f}, still {np.mean(d<1):.0%}, fast {np.mean(d>12):.0%}   (references: mean 8-12, still 2-6%, fast 23-39%)")
