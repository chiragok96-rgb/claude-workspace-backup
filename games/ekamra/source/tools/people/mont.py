import sys,glob,os
from PIL import Image,ImageDraw
out,cell,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sys.argv[4:]
R=-(-len(fs)//cols); im=Image.new('RGB',(cols*cell,R*cell),(120,125,130)); d=ImageDraw.Draw(im)
for i,f in enumerate(fs):
    a=Image.open(f).convert('RGBA'); a.thumbnail((cell,cell)); x,y=i%cols*cell,i//cols*cell; im.paste(a,(x,y),a); d.text((x+3,y+3),os.path.basename(f)[:-4].replace('_Adult_','').replace('Professions',''),fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0))
im.save(out)
