# sh tools/sh.sh <dir> <cols> <times...> : quick stills on 4 workers and one contact sheet <dir>/b.jpg
D=$1;C=$2;shift 2;rm -f $D/s_*.jpg;timeout 112 node shoot.mjs --f paper --k ${K:-.45} --s ${SS:-3} --j 4 --o $D $* 2>&1 | grep -v "[0-9]s$"
python3 - $D $C <<'P'
import sys,glob;from PIL import Image,ImageDraw
D,C=sys.argv[1],int(sys.argv[2]);F=sorted(glob.glob(D+'/s_*.jpg'));w=1920//C;h=w*16//9;o=Image.new('RGB',(C*w,-(-len(F)//C)*h));d=ImageDraw.Draw(o)
for i,f in enumerate(F):o.paste(Image.open(f).resize((w,h),1),(i%C*w,i//C*h));d.text((i%C*w+4,i//C*h+h-14),f[-9:-4],fill='#ff0')
o.save(D+'/b.jpg',quality=90);print(len(F))
P
