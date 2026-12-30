"""Facade kit + jhoti/chita wall art -> facade.bin (RGBA array 512), signs.bin"""
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from texlib import *
from PIL import ImageDraw,ImageFilter; import math,random
F,OUT=sys.argv[1:3]; N='win_wood win_shut win_open win_alu win_grill jali doors gate collapse grille_a rail_a rail_b shop_med shop_kirana shop_sweet shop_cloth shop_mobile shop_hard shop_books shop_salon shop_hotel goods acbox clothes far chita'.split()
def chita():
    s=1024; im=Image.new('L',(s,s),0); d=ImageDraw.Draw(im); R=random.Random(5)
    def stalk(x,y,h,lean):
        P=[(x+lean*(t/20)**2*h*.5,y-h*t/20) for t in range(21)]; d.line(P,fill=255,width=7)
        for i in range(6,21):
            for sd in(-1,1): X,Y=P[i]; a=-math.pi/2+sd*(.75)+lean*.3; d.ellipse([X+22*math.cos(a)-7,Y+22*math.sin(a)-11,X+22*math.cos(a)+7,Y+22*math.sin(a)+11],fill=255)
        for sd in(-1,1): d.line([(x,y),(x+sd*30,y-h*.2),(x+sd*55,y-h*.18)],fill=255,width=6)
    def lotus(cx,cy,r,n=8):
        for ring,(rr,w) in enumerate(((1,.36),(.62,.30))):
            for i in range(n):
                a=2*math.pi*(i+ring*.5)/n; tip=(cx+r*rr*math.cos(a),cy+r*rr*math.sin(a)); L=[(cx+r*rr*.55*math.cos(a+q),cy+r*rr*.55*math.sin(a+q)) for q in(-w,w)]; d.line([(cx+r*.18*math.cos(a),cy+r*.18*math.sin(a)),L[0],tip,L[1],(cx+r*.18*math.cos(a),cy+r*.18*math.sin(a))],fill=255,width=6,joint='curve')
        d.ellipse([cx-r*.16,cy-r*.16,cx+r*.16,cy+r*.16],outline=255,width=6)
    for i in range(6): stalk(90+i*170,560,330+R.uniform(-30,30),(-1)**i*.5)
    for x,y in((70,130),(955,130),(512,110)): lotus(x if x!=70 else 100,y,86 if x!=512 else 100)
    for i in range(33): x=i*32; d.ellipse([x-6,604,x+6,616],fill=255); d.arc([x-16,625,x+16,657],180,360,fill=255,width=6)
    lotus(512,820,150,12); 
    for sx in(190,834):
        lotus(sx,820,95)
    for i in range(33): x=i*32; d.arc([x-16,970,x+16,1002],0,180,fill=255,width=6)
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(1.6)).resize((512,512),Image.LANCZOS)).astype('f4')/255; rng=np.random.default_rng(3); n=np.asarray(Image.fromarray((rng.random((64,64))*255).astype('u1')).resize((512,512),Image.BICUBIC)).astype('f4')/255; return np.ones((512,512,3),'f4')*.86,np.clip(a*(.55+.75*n),0,1)
def L(n):
    if n=='chita': return chita()
    a=np.asarray(Image.open(f'{F}/{n}.png').convert('RGBA').resize((512,512),Image.LANCZOS)).astype('f4')/255; c=lin(a[...,:3]); al=a[...,3]
    if al.min()<.9:   # bleed colour into the holes so that mips stay clean
        from scipy.ndimage import distance_transform_edt as E; i=E(al<.6,return_distances=False,return_indices=True); c=c[i[0],i[1]]
    else: al=np.ones_like(al)
    return c.astype('f4'),al
Q=[L(n) for n in N]; cut=[i for i,n in enumerate(N) if n in('gate','collapse','grille_a','rail_a','rail_b','goods','clothes')]
print('facade',pack(Q,f'{OUT}/facade.bin',True,cut)>>10); s=np.asarray(Image.open(f'{F}/signs.png').convert('RGB')).astype('f4')/255; print('signs',pack([(lin(s).astype('f4')*.82,np.ones(s.shape[:2],'f4'))],f'{OUT}/signs.bin',False)>>10)
b=Image.fromarray((np.dstack([Q[-1][0]*0+.4,Q[-1][1]*0+1])*255).astype('u1')); w=Image.fromarray((Q[-1][1]*255).astype('u1')); w.save(F+'/../shots/chita.png')
