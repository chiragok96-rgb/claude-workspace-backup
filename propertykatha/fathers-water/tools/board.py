# python3 tools/board.py <stills dir> out.jpg   the storyboard sheet: one still per moment, with time and action under it
import sys,glob,subprocess;from PIL import Image,ImageDraw,ImageFont
L=[("0:00","One land, four owners","Each owner holds one ribbon to it"),("0:02","One of them sells","He hands his red ribbon to the buyer"),("0:05","Whole owner now?","A gold crown floats down to the buyer"),("0:08","NO!","Ribbons snap tight, the crown flies off"),("0:09","Section 44","The law opens as a pop-up book"),("0:13","No consent","One signed. Three places are still empty"),("0:16","Only his own share","Only the red quarter lifts out"),("0:19","Check 3 things","Three lanterns light up one by one"),("0:26","1. Certified copy","The office seal lands on the sale deed"),("0:29","2. Does it match?","Owns 1/4, but the deed says 1/2"),("0:37","3. Sold too much?","The extra 1/4 burns red, all are shocked"),("0:41","Meet a property lawyer","Sale deed and patta go on the desk"),("0:49","The whole world, one circle","Every place, joined by the four ribbons"),("0:53","Gliding back home","The camera flies into the first arch"),("0:54","Follow","The four ribbons tie into one bow")]
F=sorted(glob.glob(sys.argv[1]+'/*.jpg'));assert len(F)==len(L),len(F)
ft=lambda n:subprocess.run(['fc-match','-f','%{file}',n],capture_output=True,text=True).stdout
B=ImageFont.truetype(ft('DejaVu Serif:bold'),25);T=ImageFont.truetype(ft('DejaVu Sans'),21)
w,h,g,tx=540,960,30,108;o=Image.new('RGB',(5*w+6*g,3*(h+tx)+4*g),'#f6ead0');d=ImageDraw.Draw(o)
for i,(f,(t,a,b)) in enumerate(zip(F,L)):
    x=g+i%5*(w+g);y=g+i//5*(h+tx+g);o.paste(Image.open(f).resize((w,h),1),(x,y));d.text((x,y+h+14),t,font=B,fill='#b8371c');d.text((x+82,y+h+14),a,font=B,fill='#38190f');d.text((x,y+h+56),b,font=T,fill='#6b4630')
    assert d.textlength(a,B)+82<w+g and d.textlength(b,T)<w+g,(a,b)
o.save(sys.argv[2],quality=90)
