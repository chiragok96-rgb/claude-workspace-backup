import sys,glob
from PIL import Image,ImageDraw
out,cols,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); fs=sys.argv[5:]
W=Image.new('RGB',(cols*w,-(-len(fs)//cols)*h))
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB'); im.thumbnail((w,h)); W.paste(im,(i%cols*w,i//cols*h)); ImageDraw.Draw(W).text((i%cols*w+4,i//cols*h+4),f.split('/')[-1][:20],fill=(255,255,0),stroke_width=1,stroke_fill=(0,0,0))
W.save(out,quality=88)
