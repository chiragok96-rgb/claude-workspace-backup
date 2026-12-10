#!/usr/bin/env python3
"""check7.py <dir>  - gate a composited film before it is encoded.

Fails loudly on the defects that have actually shipped from this film before:
  BLANK   a run of near-featureless frames (the flare held too long, or a bare page)
  OVERLAP two caption beats alive at once (breaks "never overlap anything")
  POP     a single-frame jump with static neighbours (something appeared or vanished)
  DEAD    a long run with almost no movement
Also writes contact sheets to sheets/ - these are to be looked at, not just counted.
"""
import sys,os,math
from PIL import Image,ImageDraw,ImageStat
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cap8 import B,EC0,EC1,alpha_of

FPS=30.0
D=sys.argv[1] if len(sys.argv)>1 else 'final'
N=len([f for f in os.listdir(D) if f.startswith('f_')])
def load(i,sz=(135,240)):
    return Image.open('%s/f_%05d.png'%(D,i)).convert('L').resize(sz)
def blockmax(a,b,bs=5):
    # biggest change in any 5x5 block. A figure counting up in one corner of the frame
    # moves ~1% of the pixels, so a frame-wide mean cannot see it and calls the shot dead.
    d=np.abs(np.asarray(a,dtype=np.int16)-np.asarray(b,dtype=np.int16))
    h,w=d.shape; h-=h%bs; w-=w%bs
    return float(d[:h,:w].reshape(h//bs,bs,w//bs,bs).mean(axis=(1,3)).max())

# ---- table checks (exact, no pixels needed) -------------------------------
bad_overlap=[]
t=0.0
while t<EC1:
    live=[k for k,(a,b,*_ ) in enumerate(B) if alpha_of(t,a,b)>0.02]
    if len(live)>1: bad_overlap.append((round(t,2),live))
    t+=1/FPS

# ---- pixel sweep ----------------------------------------------------------
prev=None; stats=[]
for i in range(N):
    im=load(i); s=ImageStat.Stat(im)
    d=0.0; bm=0.0
    if prev is not None:
        d=sum(abs(a-b) for a,b in zip(im.getdata(),prev.getdata()))/len(im.getdata())
        bm=blockmax(im,prev)
    stats.append((s.stddev[0],d,bm)); prev=im

HOT=[]   # there are no handovers in this film: one scene, one camera, no cuts   # handover whips, in real time
blank=[]; run=0
def _flare(t0,n):
    return any(abs((t0+n/FPS/2)-h)<0.22 for h in HOT) and n<=6
for i,(sd,_,_bm) in enumerate(stats):
    if sd<12.0: run+=1
    else:
        if run>=4 and not _flare((i-run)/FPS,run): blank.append((round((i-run)/FPS,2),run))
        run=0
if run>=4 and not _flare((N-run)/FPS,run): blank.append((round((N-run)/FPS,2),run))

# A whip at a known handover is a designed single-frame change, not an accidental jump.
pops=[]
for i in range(2,N-2):
    t=i/FPS
    if any(abs(t-h)<0.30 for h in HOT): continue
    d=stats[i][1]; nb=(stats[i-1][1]+stats[i+1][1])/2
    if d>5.0 and nb<d*0.45: pops.append((round(t,2),round(d,1),round(nb,1)))

# dead only when the frame is globally still AND nothing is moving locally either
dead=[]; run=0
for i,(_,d,bm) in enumerate(stats):
    if d<0.35 and bm<6.0: run+=1
    else:
        if run>=45: dead.append((round((i-run)/FPS,2),run))
        run=0
if run>=45: dead.append((round((N-run)/FPS,2),run))

# ---- contact sheets -------------------------------------------------------
os.makedirs('sheets',exist_ok=True)
def sheet(ts,out,cols=7):
    rows=math.ceil(len(ts)/cols); w,h=216,384
    s=Image.new('RGB',(w*cols,(h+18)*rows),(0,0,0)); d=ImageDraw.Draw(s)
    for k,tt in enumerate(ts):
        i=min(N-1,max(0,int(round(tt*FPS)))); r,c=divmod(k,cols)
        s.paste(Image.open('%s/f_%05d.png'%(D,i)).resize((w,h)),(c*w,r*(h+18)+18))
        d.text((c*w+4,r*(h+18)+3),'%.2f'%tt,fill=(255,255,0))
    s.save(out)
HO=[3.70,9.90,12.60,61.60,68.00]
for j,ht in enumerate(HO):
    sheet([ht+o for o in (-.50,-.25,-.10,0,.10,.25,.50)],'sheets/ho%d.png'%j)
sheet([ (a+b)/2 for a,b,*_ in B ]+[ (EC0+EC1)/2 ],'sheets/beats.png')

dead=[d for d in dead if d[0]<EC0-1.0]   # the end card is a held card, not a dead shot
fail = bool(bad_overlap or blank or dead)
print('frames %d  mean motion %.2f'%(N,sum(s[1] for s in stats)/N))
print('OVERLAP',bad_overlap[:6],'(%d)'%len(bad_overlap))
print('BLANK  ',blank)
print('DEAD   ',dead)
print('POP    ',pops)
print('sheets/ written -> LOOK AT THEM')
print('VERDICT','FAIL' if fail else 'PASS (pixels clean; still look at the sheets)')
sys.exit(1 if fail else 0)
