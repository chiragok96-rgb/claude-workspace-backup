# v.sh prefix "q" shots...   -> composite shots/prefix.jpg
P=$1; Q=$2; shift 2; cd /tmp/ekamra; timeout 110 node shot.mjs ${PAGE:-view.html} shots/$P "$@" --q "$Q" 2>&1 | grep -v "CON \[\|CON THREE.Unif\|Performance" | cut -c1-${CUT:-260}
venv/bin/python - $P "$@" <<'PY'
import sys; from PIL import Image
S='/tmp/ekamra/shots/'; p=sys.argv[1]; f=[a.split(':')[0] for a in sys.argv[2:]]; I=[Image.open(f'{S}{p}_{n}.png').convert('RGB') for n in f]; w,h=I[0].size; c=2 if len(I)>1 else 1
if w<h: c=min(4,len(I))
r=(len(I)+c-1)//c; M=Image.new('RGB',(c*w,r*h))
for i,m in enumerate(I): M.paste(m,(i%c*w,i//c*h))
k=min(1,1900/M.size[0]); M.resize((int(M.size[0]*k),int(M.size[1]*k)),Image.LANCZOS).save(f'{S}{p}.jpg',quality=90)
PY
