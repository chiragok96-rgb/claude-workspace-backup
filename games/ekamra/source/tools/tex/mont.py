import sys
from PIL import Image,ImageDraw
n=sys.argv[2].split(); c=int(sys.argv[3]); s=int(sys.argv[4]); r=(len(n)+c-1)//c; M=Image.new('RGB',(c*s,r*(s+14)),'white'); d=ImageDraw.Draw(M)
for i,x in enumerate(n):
    try: im=Image.open(f'src/{x}_diff.jpg').convert('RGB').resize((s,s),Image.LANCZOS)
    except Exception as e: continue
    M.paste(im,(i%c*s,i//c*(s+14))); d.text((i%c*s+3,i//c*(s+14)+s+1),x,fill='black')
M.save(sys.argv[1],quality=88)
