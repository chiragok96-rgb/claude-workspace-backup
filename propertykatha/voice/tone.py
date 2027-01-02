# python3 tone.py a.wav b.wav ...   tone of each reading: middle pitch, how much it moves, and the pitch every 6 s. Keep takes near 185-200 Hz that sit within about 10 Hz of each other.
import sys,numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
def pitch(x,sr=16000):
    P=[]
    for i in range(0,len(x)-640,160):
        w=x[i:i+640]
        if np.sqrt((w**2).mean())<.02:continue
        r=np.fft.irfft(np.abs(np.fft.rfft(w*np.hanning(640),2048))**2);k=45+int(np.argmax(r[45:230]))
        if r[k]>.45*r[0]:P.append(sr/k)
    return np.array(P) if P else np.array([1.])
for f in sys.argv[1:]:
    sr,x=wavfile.read(f);x=resample_poly(x/32768.,1,sr//16000);p=pitch(x);d=len(x)/16000
    print(f,'%.1f s, middle %.0f Hz, moves %.1f semitones, every 6 s:'%(d,np.median(p),(12*np.log2(p/np.median(p))).std()),[int(np.median(pitch(x[a*16000:(a+6)*16000]))) for a in range(0,max(1,int(d)-2),6)])
