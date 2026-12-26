import sys,glob; from PIL import Image, ImageDraw
d,out,cols=sys.argv[1],sys.argv[2],int(sys.argv[3]); lo,hi=(float(sys.argv[4]),float(sys.argv[5])) if len(sys.argv)>5 else (-1,999); fs=[f for f in sorted(glob.glob(d+'/t*.jpg')) if lo<=float(f.split('/t')[-1][:-4])<=hi]; W=int(1900/cols); H=int(W*16/9); im=Image.new('RGB',(W*cols,H*((len(fs)+cols-1)//cols)))
for i,f in enumerate(fs): a=Image.open(f).resize((W,H)); ImageDraw.Draw(a).text((8,8),f.split('/')[-1][1:-4],fill=(255,255,0),font_size=26); im.paste(a,(i%cols*W,i//cols*H))
im.save(out,quality=88); print(im.size,len(fs))
