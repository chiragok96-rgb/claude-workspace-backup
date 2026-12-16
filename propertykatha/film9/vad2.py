import numpy as np, subprocess, sys, os
FF='/home/user/tools/ffmpeg/bin/ffmpeg'
if not os.path.exists(FF): FF='ffmpeg'
w=subprocess.run([FF,'-v','error','-i','vo.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout
y=np.frombuffer(w,np.float32); h=160
e=np.sqrt(np.convolve(y**2,np.ones(h)/h,'same'))[::h]; db=20*np.log10(e+1e-9)
print('db max %.1f  median %.1f  p10 %.1f'%(db.max(),np.median(db),np.percentile(db,10)))
for drop in (22,26,30,34):
  for GAP in (.14,.20,.26):
    thr=db.max()-drop; on=db>thr; segs=[];i=0;n=len(on)
    while i<n:
        if on[i]:
            j=i
            while j<n and on[j]: j+=1
            segs.append([i/100,j/100]); i=j
        else: i+=1
    m=[]
    for a,b in segs:
        if m and a-m[-1][1]<GAP: m[-1][1]=b
        else: m.append([a,b])
    m=[s for s in m if s[1]-s[0]>.18]
    print('drop %d gap %.2f -> %d phrases'%(drop,GAP,len(m)))
