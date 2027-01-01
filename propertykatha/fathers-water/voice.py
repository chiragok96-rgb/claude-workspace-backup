# python3 voice.py TAKES_DIR : joins the chosen takes into audio/vo.mp3 and writes the line times to audio/lines.json.
# Every take is trimmed, given the tone of the owner's own recording and the same loudness; the last line is the owner's real recording.
import json,sys,subprocess as sp,numpy as np
from scipy.signal import firwin2,fftconvolve,butter,sosfiltfilt
from scipy.io import wavfile
SR=48000;D=sys.argv[1];P=json.load(open('audio/picks.json'))      # [[id, file or [file,from,to], pause after], ...]
def ld(f,a=None,b=None):
    o=sp.run(['ffmpeg','-v','error']+(['-ss',str(a),'-to',str(b)] if a is not None else [])+['-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout;return np.frombuffer(o,np.float32).astype(float)
def env(x):w=int(.02*SR);return np.sqrt(np.convolve(x*x,np.ones(w)/w,'same'))
def trim(x):e=env(x);k=np.where(e>e.max()*.02)[0];a=max(0,k[0]-int(.03*SR));b=min(len(x),k[-1]+int(.10*SR));y=x[a:b].copy();n=int(.012*SR);y[:n]*=np.linspace(0,1,n);m=int(.06*SR);y[-m:]*=np.linspace(1,0,m);return y
def spec(x):
    e=env(x);x=x[e>np.percentile(e,40)];n=4096;f=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x,n)[::1024]*np.hanning(n),axis=1))**2;return f.mean(0)
fr=np.fft.rfftfreq(4096,1/SR);B=np.geomspace(90,10500,26)
def bands(s):return np.array([10*np.log10(s[(fr>=b/1.14)&(fr<=b*1.14)].mean()+1e-20) for b in B])
REF=bands(spec(ld('../leaning-tree/audio/vo.mp3')))
def level(x):e=env(x);return np.sqrt((x[e>e.max()*.12]**2).mean())
out=[];T=.15;L=[]
for i,f,gap in P:
    real=isinstance(f,list);x=trim(ld(*f) if real else ld(f'{D}/{f}'))
    if not real:
        b=bands(spec(x));g=REF-b;g-=g[6:18].mean();g=np.convolve(np.pad(g,2,'edge'),[.1,.2,.4,.2,.1],'valid').clip(-5,5);h=firwin2(1025,np.r_[0,B,11500,SR/2]/(SR/2),10**(np.r_[g[0],g,g[-1],g[-1]]/20));x=fftconvolve(x,h,'same')
    x=sosfiltfilt(butter(4,11200,'low',fs=SR,output='sos'),x);x*=.11/level(x)
    L.append([i,round(T,3),round(T+len(x)/SR,3)]);out.append((T,x));T+=len(x)/SR+gap
n=int((T+.3)*SR);y=np.zeros(n)
for t,x in out:a=int(t*SR);y[a:a+len(x)]+=x
y*=.89/np.abs(y).max();wavfile.write('audio/vo.wav',SR,y.astype(np.float32));sp.run('ffmpeg -v error -y -i audio/vo.wav -b:a 192k audio/vo.mp3',shell=True,check=True);json.dump(L,open('audio/lines.json','w'));print(L)
