"""python3 tools/mix.py song.mp3 sfx.wav out.wav [gain_dB=2] [under_dB=9]   The song is untouched; the effects are turned down wherever they would come closer than under_dB to it."""
import numpy as np,subprocess,sys
from scipy.io import wavfile
from scipy.ndimage import gaussian_filter1d,minimum_filter1d
SR=48000
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
m,x=rd(sys.argv[1]),rd(sys.argv[2]);n=int(40.1667*SR);m=np.pad(m,((0,max(0,n-len(m))),(0,0)))[:n];x=x[:n]*10**((float(sys.argv[4]) if len(sys.argv)>4 else 2)/20);U=float(sys.argv[5]) if len(sys.argv)>5 else 9
h=480;k=n//h
e=lambda a,s:np.sqrt(gaussian_filter1d((a[:k*h]**2).mean(1).reshape(k,h).mean(1),s)+1e-10)
M=np.maximum(e(m,30),.03);X=e(x,7);g=np.minimum(1,M*10**(-U/20)/X);g=gaussian_filter1d(minimum_filter1d(g,9),4)
x=x*np.interp(np.arange(n)/h,np.arange(k)+.5,g)[:,None];y=m+x;pk=np.abs(y).max();print('song peak %.2f mix peak %.2f'%(np.abs(m).max(),pk))
d=[20*np.log10(np.sqrt((x[i:i+SR//2]**2).mean())/np.sqrt((m[i:i+SR//2]**2).mean())) for i in range(0,n-SR//2,SR//2)];print('effects under song, dB: median %.1f closest %.1f'%(np.median(d),max(d)))
wavfile.write(sys.argv[3],SR,(y/max(1,pk)).astype(np.float32))
