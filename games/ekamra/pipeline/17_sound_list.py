"""Collects effects, music and voices into web/snd and writes list.json.  usage: python 17_sound_list.py <effects dir> <voice mp3 dir> <web/snd>"""
import sys,os,glob,json,shutil,subprocess
E,V,O=sys.argv[1:4]; os.makedirs(O+'/vo',exist_ok=True); R=[('r1','ରସରକେଲି ଢୋଲ','Sambalpuri dhol and muhuri'),('r2','ସଞ୍ଜ ଆଳାପ','Evening flute and mardala'),('r3','ସହର ଛନ୍ଦ','Town beat')]
dur=lambda f:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
for f in glob.glob(E+'/*.mp3'): shutil.copy(f,O)
for f in glob.glob(V+'/*.mp3'): shutil.copy(f,O+'/vo')
fx=sorted(os.path.basename(f)[:-4] for f in glob.glob(E+'/*.mp3')); fx=[n for n in fx if n!='theme' and n not in [r[0] for r in R]]
vo={os.path.basename(f)[:-4]:round(dur(f),2) for f in sorted(glob.glob(O+'/vo/*.mp3'))}
json.dump(dict(fx=fx,vo=vo,radio=[dict(f=a,o=b,e=c) for a,b,c in R]),open(O+'/list.json','w'),ensure_ascii=False,separators=(',',':')); print(len(fx),len(vo),sum(os.path.getsize(f) for f in glob.glob(O+'/**/*.mp3',recursive=True))/1e6,'MB')
