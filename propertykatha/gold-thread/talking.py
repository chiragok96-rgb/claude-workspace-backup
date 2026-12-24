# Talking storyboard: stills timed to the voiceover with short dissolves (no zooms), + the voiceover
import json,subprocess,sys
from PIL import Image
vo,out=sys.argv[1],sys.argv[2];P=json.load(open('shots.json'));W,H,F=1080,1920,30;D=54.28
im=[Image.open(f'frames/p{p["id"]:02d}.jpg').convert('RGB').resize((W,H),Image.LANCZOS) for p in P]
st=[max(0,p['a']-.06) for p in P];st[0]=0
ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i',vo,'-af','loudnorm=I=-14:TP=-1.5:LRA=7','-ar','48000','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(D),'-movflags','+faststart',out],stdin=subprocess.PIPE)
raw=[i.tobytes() for i in im];X=.2
for n in range(int(D*F)):
    t=n/F;k=max(i for i,s in enumerate(st) if s<=t);q=(t-st[k])/X
    ff.stdin.write(raw[k] if q>=1 or k==0 else Image.blend(im[k-1],im[k],q).tobytes())
ff.stdin.close();sys.exit(ff.wait())
