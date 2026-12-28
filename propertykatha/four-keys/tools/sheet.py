# python3 tools/sheet.py <dir> <out.jpg> [cols] [cell width]
import sys,glob
from PIL import Image,ImageDraw
F=sorted(glob.glob(sys.argv[1]+'/f_*.png'));n=int(sys.argv[3]) if len(sys.argv)>3 else 7;w=int(sys.argv[4]) if len(sys.argv)>4 else 270;h=w*16//9;W=Image.new('RGB',(n*w,((len(F)+n-1)//n)*h));d=ImageDraw.Draw(W)
for i,f in enumerate(F):W.paste(Image.open(f).convert('RGB').resize((w,h)),((i%n)*w,i//n*h));d.text(((i%n)*w+6,i//n*h+4),f'{int(f[-9:-4])/24:.2f}',fill='yellow')
W.save(sys.argv[2],quality=90)
