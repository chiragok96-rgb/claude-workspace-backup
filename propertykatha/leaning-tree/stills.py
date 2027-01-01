# python3 stills.py OUT [k] [line:frac ...]  quick look at chosen moments, written as line:fraction of the voice
import json,sys,subprocess as sp
L=json.load(open('film.json'))['L'];o=sys.argv[1];k=sys.argv[2];T=[]
for a in sys.argv[3:]:i,u=a.split(':');T.append(f"{L[int(i)][0]+(L[int(i)][1]-L[int(i)][0])*float(u):.2f}")
sp.run(['node','shoot.mjs','--f','3d','--k',k,'--s','2','--r','1','--j','2','--sm','1024','--o',o]+T)
