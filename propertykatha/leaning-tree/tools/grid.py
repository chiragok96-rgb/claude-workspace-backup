# python3 tools/grid.py DIR out.jpg [columns] [width]
import sys,glob
from PIL import Image
f=sorted(glob.glob(sys.argv[1]+'/*.jpg'));c=int(sys.argv[3]) if len(sys.argv)>3 else 5;w=int(sys.argv[4]) if len(sys.argv)>4 else 324;h=w*16//9;r=-(-len(f)//c);s=Image.new('RGB',(c*w,r*h))
for i,x in enumerate(f):s.paste(Image.open(x).resize((w,h),1),(i%c*w,i//c*h))
s.save(sys.argv[2],quality=88)
