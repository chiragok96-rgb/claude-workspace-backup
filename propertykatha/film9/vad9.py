import numpy as np, subprocess, sys, os
FF='/home/user/tools/ffmpeg/bin/ffmpeg'
if not os.path.exists(FF): FF='ffmpeg'
w=subprocess.run([FF,'-v','error','-i','vo.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout
y=np.frombuffer(w,np.float32); h=160
e=np.sqrt(np.convolve(y**2,np.ones(h)/h,'same'))[::h]; db=20*np.log10(e+1e-9)
drop,GAP=float(sys.argv[1]),float(sys.argv[2])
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
np.save('ph.npy',np.array(m)); print('phrases',len(m))
prev=0
for k,(a,b) in enumerate(m,1):
    print('P%-2d %6.2f-%6.2f  len %5.2f  pause_before %5.2f'%(k,a,b,b-a,a-prev)); prev=b
