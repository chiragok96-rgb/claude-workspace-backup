"""python3 tools/compare.py out.jpg "Title" img|caption|tag ...   tag: old / new / idea. One row of phone frames with captions."""
import sys
from PIL import Image,ImageDraw,ImageFont
out,title,items=sys.argv[1],sys.argv[2],[a.split('|') for a in sys.argv[3:]]
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
w,h,g=600,1067,36;W=len(items)*(w+g)+g;S=Image.new('RGB',(W,h+330),'#12151d');d=ImageDraw.Draw(S)
d.text((g,30),title,font=ImageFont.truetype(B,46),fill='#f6efe2')
C={'old':('#4a4f5c','BEFORE'),'new':('#1f8a5b','NEW'),'idea':('#b8761c','IDEA')}
for i,(p,c,t) in enumerate(items):
    x=g+i*(w+g);S.paste(Image.open(p).convert('RGB').resize((w,h),3),(x,110));col,lab=C[t];f=ImageFont.truetype(B,26);n=d.textlength(lab,font=f)
    d.rounded_rectangle((x+16,126,x+40+n,170),12,fill=col);d.text((x+28,132),lab,font=f,fill='white')
    f=ImageFont.truetype(R,27);line='';y=h+130
    for q in c.split():
        if d.textlength(line+' '+q,font=f)>w:d.text((x,y),line,font=f,fill='#e6e0d4');y+=37;line=q
        else:line=(line+' '+q).strip()
    d.text((x,y),line,font=f,fill='#e6e0d4')
S.save(out,quality=93);print(S.size)
