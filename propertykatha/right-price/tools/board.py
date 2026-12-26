# python3 tools/board.py <stills dir> out.jpg   the storyboard sheet: one still per moment, with time and action under it
import sys,glob;from PIL import Image,ImageDraw,ImageFont
L=[("0:00","Land lifted out of the ground","The family's plot rises from an empty pit"),("0:06","Is this amount right?","The father looks at the few coins he got"),("0:12","10 becomes 42.4 lakh","1 coin = 1 lakh, so the pile is true to scale"),("0:18","Five things to check","Five iron tags drop onto the award paper"),("0:22","1. Market value","The land is weighed: 10 lakh"),("0:28","2. Multiplier","Far from town, the pile doubles: 20 lakh"),("0:32","3. Assets","House, well and trees get their tags"),("0:38","4. 100% solatium","The same pile comes through the arch: 40" if 'paper' in sys.argv[2].lower() else "The same pile steps out of the mirror: 40"),("0:42","5. 12% every year","The hand turns twice: 42.4 lakh"),("0:47","Comment CHECKLIST","All five ticks land, then the word to write"),("0:53","The whole world in one circle","Every place seen together, chain closed"),("0:55","Follow","The land is home again, all five tags gold")]
F=sorted(glob.glob(sys.argv[1]+'/*.jpg'));assert len(F)==len(L)
import subprocess
ft=lambda n:subprocess.run(['fc-match','-f','%{file}',n],capture_output=True,text=True).stdout
B=ImageFont.truetype(ft('DejaVu Serif:bold'),27);T=ImageFont.truetype(ft('DejaVu Sans'),20)
w,h,g,tx=540,960,30,112;o=Image.new('RGB',(4*w+5*g,3*(h+tx)+4*g),'#f3e8d2');d=ImageDraw.Draw(o)
for i,(f,(t,a,b)) in enumerate(zip(F,L)):
    x=g+i%4*(w+g);y=g+i//4*(h+tx+g);o.paste(Image.open(f).resize((w,h),1),(x,y));d.text((x,y+h+14),t,font=B,fill='#a8481f');d.text((x+86,y+h+14),a,font=B,fill='#38190f');d.text((x,y+h+58),b,font=T,fill='#6b4630')
    assert d.textlength(a,B)+86<w+g and d.textlength(b,T)<w+g,(a,b)
o.save(sys.argv[2],quality=91)
