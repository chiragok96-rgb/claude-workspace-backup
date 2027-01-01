# python3 voice_in.py <owner's recording> : audio/vo.mp3 (-16 LUFS kept as given) with "B N S" -> "B N S S" before section 152, made from the owner's own S
import subprocess as sp,sys,numpy as np
SR=48000;y=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
A,B=35.398,35.700;X=int(.010*SR)
def zc(t):i=int(t*SR);w=y[i-120:i+120];return i-120+int(np.argmin(np.abs(w)))
a,b=zc(A),zc(B);s=y[a-X:b].copy();s*=np.linspace(.97,.90,len(s))
out=np.concatenate([y[:b-X],y[b-X:b]*np.linspace(1,0,X)+s[:X]*np.linspace(0,1,X),s[X:],y[b:]])
# soften the second join
j=b-X+len(s);k=96;out[j-k:j]*=np.linspace(1,.2,k);out[j:j+k]*=np.linspace(.2,1,k)
print('added',(len(out)-len(y))/SR,'s at',B)
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','256k','audio/vo.mp3'],input=out.astype(np.float32).tobytes())
