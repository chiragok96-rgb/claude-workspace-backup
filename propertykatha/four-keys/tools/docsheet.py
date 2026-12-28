import sys
from PIL import Image
O=sys.argv[1];W=Image.new('RGB',(2000,1500),(110,120,110));x=0;D='assets/made/'
for n in ['deed','copy','patta','bookR','bookL']:
    a=Image.open(D+n+'.png').convert('RGBA').resize((390,550));W.paste(a,(x,0),a);x+=400
for i in range(14):
    a=Image.open(f'{D}cap{i}.png').convert('RGBA').resize((495,165));W.paste(a,((i%4)*500,560+(i//4)*170),a)
x=0
for n in ['end','follow','card1','card2','seal','board1','board2']:
    a=Image.open(D+n+'.png').convert('RGBA');k=250/a.height if a.height>300 else 90/a.height;a=a.resize((int(a.width*k),int(a.height*k)));W.paste(a,(x,1245),a);x+=a.width+5
W.save(O)
