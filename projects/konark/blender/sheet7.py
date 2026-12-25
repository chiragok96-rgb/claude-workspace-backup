import sys,glob,os
from PIL import Image,ImageDraw
ids=sys.argv[1:] or sorted(os.path.basename(f)[3:5] for f in glob.glob('/home/user/konark/out_v7/sb_*.jpg'))
n=min(5,len(ids));w=1900//n if n>=4 else 480;h=w*16//9;r=(len(ids)+n-1)//n
W=Image.new('RGB',(n*w,r*h))
for i,k in enumerate(ids):
    m=Image.open(f'/home/user/konark/out_v7/sb_{k}.jpg').resize((w,h));ImageDraw.Draw(m).text((8,8),k,fill='white');W.paste(m,(i%n*w,i//n*h))
W.save('/home/user/konark/out_v7/sheet.jpg',quality=88)
