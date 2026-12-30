"""Facade kit rendered in Blender (bpy): windows, doors, grilles, shop interiors. usage: 06_facade.py OUTDIR name..."""
import bpy,sys,math,random,os
OUT=sys.argv[1]; WANT=sys.argv[2:]
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=14; s.cycles.use_denoising=True; s.cycles.max_bounces=4; s.render.film_transparent=True; s.view_settings.view_transform='Standard'
    s.render.resolution_x=s.render.resolution_y=512; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; n=w.node_tree; bg=n.nodes['Background']; tc=n.nodes.new('ShaderNodeTexCoord'); sp=n.nodes.new('ShaderNodeSeparateXYZ'); mr=n.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; mr.inputs[2].default_value=1; mr.inputs[3].default_value=.55; mr.inputs[4].default_value=1.45
    n.links.new(tc.outputs['Generated'],sp.inputs[0]); n.links.new(sp.outputs[2],mr.inputs[0]); n.links.new(mr.outputs[0],bg.inputs[1]); bg.inputs[0].default_value=(1,1,1,1); return s
class K:   # x right, y up, z toward viewer
    def __init__(s): s.m={}
    def add(s,mt,V,F):
        v,f=s.m.setdefault(mt,([],[])); o=len(v); v+=V; f+=[tuple(o+i for i in q) for q in F]
    def box(s,mt,x0,y0,z0,x1,y1,z1):
        s.n=getattr(s,'n',0)+1; e=(s.n%11)*.0005; x0-=e*.4;x1+=e*.4;y0-=e*.3;y1+=e*.3;z1+=e   # no coplanar faces
        V=[(x,-z,y) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]; s.add(mt,V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
    def cyl(s,mt,x,y,z,r,h,ax='y',n=10,r2=None):
        r2=r if r2 is None else r2; V=[]
        for k,(t,rr) in enumerate(((0,r),(h,r2))):
            for i in range(n):
                a=2*math.pi*i/n; c,d=rr*math.cos(a),rr*math.sin(a); p={'y':(x+c,y+t,z+d),'x':(x+t,y+c,z+d),'z':(x+c,y+d,z+t)}[ax]; V.append((p[0],-p[2],p[1]))
        s.add(mt,V,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n)),tuple(range(n,2*n))])
    def rod(s,mt,a,b,r,z,n=6):
        L=math.dist(a,b) or 1e-6; dx,dy=(b[0]-a[0])/L,(b[1]-a[1])/L; V=[]
        for p in(a,b):
            for i in range(n):
                t=2*math.pi*i/n; o=r*math.cos(t); V.append((p[0]-dy*o,-(z+r*math.sin(t)),p[1]+dx*o))
        s.add(mt,V,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
    def ring(s,mt,x,y,R,r,z,n=28,a0=0,a1=2*math.pi):
        P=[(x+R*math.cos(a0+(a1-a0)*i/n),y+R*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
        for a,b in zip(P,P[1:]): s.rod(mt,a,b,r,z,5)
    def build(s):
        for (c,ro,me,em),(v,f) in s.m.items():
            me_=bpy.data.meshes.new('m'); me_.from_pydata(v,[],f); me_.update(); o=bpy.data.objects.new('o',me_); bpy.context.scene.collection.objects.link(o); m=bpy.data.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=ro; b.inputs['Metallic'].default_value=me
            if em: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=em
            me_.materials.append(m)
def M(r,g,b,ro=.7,me=0,em=0): return ((r,g,b),ro,me,em)
hexc=lambda h:tuple(((int(h[i:i+2],16)/255)**2.2) for i in(0,2,4))
R=random.Random(4)
FR=M(.62,.60,.56,.5); GL=M(.035,.045,.05,.08); GLF=M(.30,.34,.34,.45); IR=M(.14,.14,.14,.5); DK=M(.012,.011,.01,.9); WD=M(.50,.47,.43,.6); WD2=M(.38,.35,.32,.6); BR=M(.65,.45,.15,.3,1)
CUR=[M(*hexc(h),.9) for h in('b33a3a','d8c08a','3f6f8f','6d8f4e','c76b2e','8c4a7d')]
def curtain(k,x0,x1,y0,y1,z,m,amp=.02):
    n=26; V=[];F=[]
    for i in range(n+1):
        x=x0+(x1-x0)*i/n; zz=z+amp*math.sin(i*1.7)+amp*.5*math.sin(i*4.1); V+=[(x,-zz,y0),(x,-zz,y1)]
    k.add(m,V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)])
def frame(k,m,w,h,t=.07,z0=-.05,z1=.03): k.box(m,0,0,z0,t,h,z1);k.box(m,w-t,0,z0,w,h,z1);k.box(m,t,0,z0,w-t,t,z1);k.box(m,t,h-t,z0,w-t,h,z1)
def back(k,w,h,z=-.55): k.box(DK,-.1,-.1,z-.05,w+.1,h+.1,z)
def hbars(k,m,w,h,step,z,r=.006,t=.05,vert=False):
    n=int((h if not vert else w)/step)
    for i in range(1,n): 
        q=i*(h if not vert else w)/n; k.rod(m,(t,q),(w-t,q),r,z) if not vert else k.rod(m,(q,t),(q,h-t),r,z)
E={}
def el(name,size,alpha=False):
    def d(f): E[name]=(f,size,alpha); return f
    return d
@el('win_wood',(1.5,1.5))
def _(k):
    w=h=1.5; back(k,w,h); frame(k,FR,w,h,.07); curtain(k,.08,.9,.06,h-.06,-.22,CUR[1])
    for i in range(3):
        x=.07+i*(w-.14)/3; ww=(w-.14)/3; k.box(FR,x,.07,-.03,x+.045,h-.07,.012);k.box(FR,x+ww-.045,.07,-.03,x+ww,h-.07,.012)
        for y in(.07,.72,h-.115): k.box(FR,x,y,-.03,x+ww,y+.045,.012)
        for y0,y1 in((.115,.72),(.765,h-.115)): (k.box(GLF if (i==2) else GL,x+.045,y0,-.012,x+ww-.045,y1,-.006))
    hbars(k,IR,w,h,.14,.035); hbars(k,IR,w,h,.5,.04,.008,vert=True)
@el('win_shut',(1.3,1.5))
def _(k):
    w,h=1.3,1.5; back(k,w,h); frame(k,WD2,w,h,.075)
    for i in range(2):
        x=.075+i*(w-.15)/2; ww=(w-.15)/2-.006
        for j in range(4): k.box(WD,x+j*ww/4+.002,.08,-.03+.002*(j%2),x+(j+1)*ww/4-.002,h-.08,.0+.002*(j%2))
        for y in(.2,.72,1.24): k.box(WD2,x+.02,y,0,x+ww-.02,y+.075,.022)
        k.cyl(BR,x+(ww-.05 if i==0 else .05),.7,.02,.018,.03,'z')
    
@el('win_open',(1.5,1.5))
def _(k):
    w=h=1.5; back(k,w,h,-.9); frame(k,WD2,w,h,.075); k.box(M(.42,.45,.38),-.05,-.05,-.92,w,h,-.88); curtain(k,.08,.62,.08,h-.08,-.12,CUR[2],.03); curtain(k,1.1,1.42,.08,h-.08,-.12,CUR[2],.03); hbars(k,IR,w,h,.115,-.02,.007); hbars(k,IR,w,h,.45,-.015,.01,vert=True)
    for x0,x1 in((.02,.12),(w-.12,w-.02)): k.box(WD,x0,.06,.02,x1,h-.06,.09)
@el('win_alu',(1.8,1.35))
def _(k):
    w,h=1.8,1.35; AL=M(.55,.56,.57,.35,.6); back(k,w,h); frame(k,AL,w,h,.045)
    for i in range(3):
        x=.045+i*(w-.09)/3; ww=(w-.09)/3; z=-.02 if i%2 else 0
        frame_=[(x,.045,x+.04,h-.045),(x+ww-.04,.045,x+ww,h-.045),(x,.045,x+ww,.095),(x,h-.095,x+ww,h-.045)]
        for a in frame_: k.box(AL,a[0],a[1],z-.02,a[2],a[3],z+.01)
        k.box(M(.02,.05,.055,.05) if i<2 else M(.08,.085,.08,.9),x+.04,.09,z-.01,x+ww-.04,h-.09,z-.005)
    WI=M(.7,.7,.68,.5)
    hbars(k,WI,w,h,.17,.05,.006,.0)
    for i in range(1,6): k.rod(WI,(i*w/6,0),(i*w/6,h),.007,.055)
    for i in range(6): k.ring(WI,(i+.5)*w/6,h/2,.075,.006,.057,16)
@el('win_grill',(1.4,1.4))
def _(k):
    w=h=1.4; back(k,w,h); curtain(k,.05,w-.05,.05,h-.05,-.2,CUR[4]); frame(k,FR,w,h,.06); W_=M(.75,.74,.70,.5)
    for i in range(1,3): k.box(FR,i*w/3-.03,.06,-.03,i*w/3+.03,h-.06,.01)
    k.box(GL,.06,.06,-.02,w-.06,h-.06,-.015); n=5
    for i in range(n+1): k.rod(W_,(i*w/n,0),(i*w/n,h),.007,.05);k.rod(W_,(0,i*h/n),(w,i*h/n),.007,.05)
    for i in range(n):
        for j in range(n):
            c=((i+.5)*w/n,(j+.5)*h/n); q=w/n/2
            if (i+j)%2==0: [k.rod(W_,(c[0]+q*math.cos(a),c[1]+q*math.sin(a)),(c[0]+q*math.cos(a+math.pi/2),c[1]+q*math.sin(a+math.pi/2)),.005,.052) for a in(0,math.pi/2,math.pi,math.pi*1.5)]
            else: k.ring(W_,*c,q*.55,.005,.052,14)
@el('jali',(1.2,1.2))
def _(k):
    CC=M(.52,.50,.46,.9); n=4; s=1.2/n; k.box(DK,-.1,-.1,-.3,1.3,1.3,-.25)
    for i in range(n):
        for j in range(n):
            x,y=i*s,j*s; t=.035
            for a in((x,y,x+t,y+s),(x+s-t,y,x+s,y+s),(x,y,x+s,y+t),(x,y+s-t,x+s,y+s)): k.box(CC,a[0],a[1],-.12,a[2],a[3],0)
            c=(x+s/2,y+s/2)
            for a in range(4):
                an=a*math.pi/2+math.pi/4; k.rod(CC,(c[0]+.03*math.cos(an),c[1]+.03*math.sin(an)),(c[0]+s*.62*math.cos(an),c[1]+s*.62*math.sin(an)),.017,-.03)
            k.ring(CC,*c,s*.26,.017,-.03,18)
def door(k,ox,w,h,old=False):
    k.box(DK,ox,0,-.3,ox+w,h,-.2); f=.09
    k.box(WD2,ox,0,-.06,ox+f,h,.04);k.box(WD2,ox+w-f,0,-.06,ox+w,h,.04);k.box(WD2,ox,h-f-.02,-.06,ox+w,h,.045)
    if old:
        for i in range(2):
            x=ox+f+i*(w-2*f)/2; ww=(w-2*f)/2-.005; k.box(WD,x,.02,-.05,x+ww,h-f-.02,-.01)
            for j in range(4):
                y=.1+j*(h-.32)/4; hh=(h-.32)/4-.05; k.box(WD2,x+.05,y,-.01,x+ww-.05,y+hh,.012); k.box(WD,x+.085,y+.035,.0,x+ww-.085,y+hh-.035,.026)
                for a in(.05,ww-.05): [k.cyl(BR,x+a,y+b,.01,.013,.02,'z',8) for b in(0,hh)]
            k.ring(BR,x+(ww-.06 if i==0 else .06),h*.47,.045,.008,.035,16)
        for i in range(9): k.cyl(WD,ox+f+(i+.5)*(w-2*f)/9,h-.06,.04,.03,.012,'z',12)
    else:
        x,ww=ox+f,w-2*f; k.box(WD,x,.02,-.05,x+ww,h-f-.02,-.01)
        for (a,b,c,d) in((.1,.12,.9,.36),(.1,.42,.47,.66),(.53,.42,.9,.66),(.1,.71,.47,.95),(.53,.71,.9,.95)): k.box(WD2,x+a*ww,b*(h-.1),-.01,x+c*ww,d*(h-.1),.006); k.box(WD,x+a*ww+.03,b*(h-.1)+.03,0,x+c*ww-.03,d*(h-.1)-.03,.02)
        k.box(BR,x+ww-.09,h*.45,-.01,x+ww-.055,h*.45+.17,.03); k.cyl(BR,x+ww-.12,h*.47,.04,.012,.09,'x')
@el('doors',(2.1,2.1))
def _(k): door(k,0,1.05,2.1); door(k,1.05,1.05,2.1,True)
def spear(k,m,x,y0,y1,z=0,r=.009): k.rod(m,(x,y0),(x,y1),r,z); k.cyl(m,x,y1,z,.02,.05,'y',6,.002)
@el('gate',(3.0,1.8),True)
def _(k):
    P=M(.42,.42,.42,.5)
    for i in range(2):
        x=i*1.5; k.box(P,x+.01,.04,-.02,x+.05,1.62,.02);k.box(P,x+1.45,.04,-.02,x+1.49,1.62,.02)
        for y in(.04,.78,1.5): k.box(P,x+.01,y,-.018,x+1.49,y+.04,.018)
        k.box(P,x+.05,.08,-.005,x+1.45,.78,.004)
        for j in range(3): k.box(P,x+.12+j*.44,.16,0,x+.12+j*.44+.38,.70,.014)
        for j in range(1,11): spear(k,P,x+.05+j*1.4/11,.8,1.62)
        for j in range(5): k.ring(P,x+.05+(j*2+2)*1.4/11,1.17,.055,.007,.0,14)
    k.box(BR,1.44,.95,0,1.56,1.0,.04)
@el('collapse',(2.4,2.4),True)
def _(k):
    P=M(.40,.40,.40,.5); n=16
    for i in range(n+1): k.box(P,i*2.4/n-.012,.03,-.012,i*2.4/n+.012,2.37,.012)
    for r in range(3):
        y=.35+r*.72
        for i in range(n): k.rod(P,(i*2.4/n,y),((i+1)*2.4/n,y+.3),.008,.016);k.rod(P,(i*2.4/n,y+.3),((i+1)*2.4/n,y),.008,-.016)
    k.box(P,0,0,-.03,2.4,.04,.03);k.box(P,0,2.36,-.03,2.4,2.4,.03)
@el('grille_a',(1.2,1.2),True)
def _(k):
    P=M(.62,.62,.60,.5); n=4; s=1.2/n
    for i in range(n+1): k.rod(P,(i*s,-.1),(i*s,1.3),.009,0);k.rod(P,(-.1,i*s),(1.3,i*s),.009,0)
    for i in range(n):
        for j in range(n):
            c=((i+.5)*s,(j+.5)*s)
            if (i+j)%2: k.ring(P,*c,s*.36,.007,.004,18); k.rod(P,(c[0]-s/2,c[1]-s/2),(c[0]+s/2,c[1]+s/2),.006,.006);k.rod(P,(c[0]-s/2,c[1]+s/2),(c[0]+s/2,c[1]-s/2),.006,.006)
            else:
                for a in range(4): q=a*math.pi/2; k.ring(P,c[0]+s/2*math.cos(q+math.pi/4)*1.414,c[1]+s/2*math.sin(q+math.pi/4)*1.414,s/2,.007,.004,9,q+math.pi,q+math.pi*1.5)
@el('rail_a',(1.2,1.0),True)
def _(k):
    P=M(.55,.55,.54,.5); k.box(P,-.1,.94,-.03,1.3,.99,.03);k.box(P,-.1,.08,-.015,1.3,.105,.015);k.box(P,-.1,.70,-.012,1.3,.72,.012)
    for i in range(9): k.box(P,(i+.0)*.15-.007,.08,-.007,(i+0)*.15+.007,.95,.007)
    for i in range(8): k.ring(P,(i+.5)*.15,.83,.055,.006,0,14); k.ring(P,(i+.5)*.15,.40,.05,.005,0,12)
@el('rail_b',(1.2,1.0),True)
def _(k):   # RCC balusters
    C=M(.68,.67,.64,.85); k.box(C,-.1,.86,-.09,1.3,1.0,.09);k.box(C,-.1,0,-.09,1.3,.1,.09)
    for i in range(6):
        x=(i+.5)*.2
        for y,h,r,r2 in((.1,.06,.06,.06),(.16,.18,.035,.062),(.34,.16,.062,.03),(.50,.16,.03,.045),(.66,.1,.045,.03),(.76,.1,.055,.055)): k.cyl(C,x,y,0,r,h,'y',12,r2)
PAL=[M(*hexc(h),.55) for h in('d62828','f77f00','fcbf49','2a9d8f','1d4e89','e9c46a','ffffff','6a994e','c1121f','0077b6','ff006e','f4f1de','8338ec','3a5a40','ffb703','b5179e')]
def shelves(k,w,h,rows,fill,m=M(.45,.36,.27,.6),z=-.42,y0=.0):
    k.box(M(.55,.54,.48),-.1,-.1,z-.04,w+.1,h+.1,z); H=(h-y0)/rows
    for r in range(rows+1): k.box(m,0,y0+r*H-.012,z,w,y0+r*H+.012,-.03)
    for i in range(int(w/.75)+1): k.box(m,i*w/int(w/.75)-.012,y0,z,i*w/int(w/.75)+.012,h,-.03)
    for r in range(rows): fill(k,r,y0+r*H+.014,H-.04,w,z)
@el('shop_med',(3,2.4))
def _(k):
    def f(k,r,y,H,w,z):
        x=.02
        while x<w-.05:
            bw=R.uniform(.05,.13); c=R.choice(PAL+[PAL[6]]*8+[PAL[9]]*3); n=int(H/R.uniform(.035,.07)); hh=H*.92/max(1,n)
            for i in range(max(1,n-R.randint(0,2))): k.box(c if R.random()<.8 else R.choice(PAL),x,y+i*hh,z,x+bw-.006,y+(i+1)*hh-.003,-.16+R.uniform(-.03,.03))
            x+=bw
    shelves(k,3,2.4,8,f,M(.7,.69,.66,.5))
@el('shop_kirana',(3,2.4))
def _(k):
    def f(k,r,y,H,w,z):
        x=.03
        while x<w-.1:
            t=R.random(); c=R.choice(PAL)
            if t<.35: d=R.uniform(.09,.13); k.cyl(M(.62,.60,.52,.15) if R.random()<.5 else c,x+d/2,y,-.2,d/2,H*.75,'y',12); k.cyl(R.choice(PAL),x+d/2,y+H*.75,-.2,d/2*.95,.03,'y',12); x+=d+.012
            elif t<.75:
                bw=R.uniform(.09,.17)
                for i in range(R.randint(2,4)): k.box(c,x+R.uniform(0,.008),y+i*H*.24,z,x+bw-.01,y+(i+1)*H*.24-.006,-.15)
                x+=bw
            else: bw=.2; k.box(M(.55,.42,.25,.9),x,y,z,x+bw,y+H*.8,-.1); k.box(c,x+.03,y+H*.2,-.1,x+bw-.03,y+H*.6,-.097); x+=bw+.01
    shelves(k,3,2.4,6,f)
    for i in range(14):
        x=.1+i*.2; c=R.choice(PAL)
        for j in range(7): k.box(c if R.random()<.7 else R.choice(PAL),x,2.3-j*.12,.0+R.uniform(0,.02),x+.11,2.3-j*.12+.105,.02)
@el('shop_sweet',(3,2.4))
def _(k):
    k.box(M(.62,.55,.42),-.1,-.1,-.6,3.1,2.5,-.55); GLS=M(.5,.56,.56,.1); SW=[M(*hexc(h),.6) for h in('c98a3a','f2e6cf','8a4b1f','e8b04b','f7f0e0','b5651d','d9a441','6b3410','efe3b8')]
    k.box(M(.5,.5,.52,.3,.7),0,0,-.5,3,.12,0)
    for r in range(4):
        y=.12+r*.3; k.box(M(.6,.6,.62,.25,.8),0,y,-.5,3,y+.02,-.02)
        for i in range(5):
            x=.04+i*.59; c=R.choice(SW); k.box(M(.65,.65,.67,.25,.9),x,y+.02,-.4,x+.54,y+.05,-.05)
            for a in range(8):
                for b in range(3): (k.cyl(c,x+.035+a*.066,y+.05,-.1-b*.1,.03,.045+.03*(b==1),'y',10,.022) if r%2 else k.box(c,x+.012+a*.066,y+.05,-.12-b*.1,x+.068+a*.066,y+.085+.03*(b==1),-.06-b*.1))
    for x in(0,1.0,2.0,2.97): k.box(M(.6,.6,.6,.3,.8),x,.12,-.01,x+.03,1.34,.02)
    k.box(M(.6,.6,.6,.3,.8),0,1.32,-.5,3,1.36,.02)
    for i in range(9): x=.15+i*.32; k.cyl(R.choice([M(.65,.55,.25,.2),M(.7,.7,.68,.2),SW[2]]),x,1.36,-.25,.1,.22,'y',14); k.cyl(M(.7,.1,.08,.4),x,1.58,-.25,.1,.04,'y',14)
    for i in range(5): k.box(R.choice(PAL),.1+i*.6,1.85,-.54,.58+i*.6,2.3,-.52); k.box(PAL[6],.16+i*.6,1.98,-.52,.52+i*.6,2.06,-.515)
@el('shop_cloth',(3,2.4))
def _(k):
    SA=[M(*hexc(h),.85) for h in('9b1b30','f2c14e','0f4c5c','e36414','5f0f40','fb8b24','2d6a4f','d62246','4b1d3f','f7ede2','1b4965','bc3908','7b2cbf','ffffff','6b705c')]
    def f(k,r,y,H,w,z):
        x=.03
        while x<w-.2:
            bw=R.uniform(.24,.30); n=R.randint(7,10)
            for i in range(n): c=R.choice(SA); k.box(c,x+R.uniform(0,.012),y+i*H*.88/n,z,x+bw-R.uniform(.01,.02),y+(i+1)*H*.88/n-.004,-.1+R.uniform(-.02,.02)); (R.random()<.45) and k.box(M(.7,.5,.12,.4,.5),x+.02,y+i*H*.88/n+.006,-.1,x+bw-.03,y+i*H*.88/n+.014,-.075)
            x+=bw+.01
    shelves(k,3,2.4,5,f,M(.62,.52,.38,.5))
    for i in range(3): curtain(k,.15+i*1.05,.75+i*1.05,1.1,2.38,.02,SA[(i*4)%15],.012); k.box(M(.75,.55,.12,.4,.4),.15+i*1.05,1.12,.0,.75+i*1.05,1.24,.045)
@el('shop_mobile',(3,2.4))
def _(k):
    k.box(M(.70,.72,.75),-.1,-.1,-.5,3.1,2.5,-.45)
    for r in range(5):
        for i in range(12):
            x=.06+i*.245; y=.95+r*.28; k.box(R.choice(PAL),x,y,-.45,x+.2,y+.24,-.42); k.box(M(.02,.02,.025,.2),x+.055,y+.03,-.42,x+.145,y+.2,-.405); k.box(R.choice([PAL[9],PAL[3],PAL[11],PAL[15]]),x+.062,y+.045,-.405,x+.138,y+.185,-.402)
    k.box(M(.85,.86,.88,.2),0,0,-.3,3,.82,0); k.box(M(.05,.2,.55),0,.1,0,3,.5,.01); k.box(M(.4,.45,.47,.1),0,.8,-.32,3,.86,.02)
@el('shop_hard',(3,2.4))
def _(k):
    def f(k,r,y,H,w,z):
        x=.03
        while x<w-.15:
            if R.random()<.5: d=R.uniform(.13,.2); k.cyl(R.choice(PAL+[M(.7,.7,.7,.4,.6)]*4),x+d/2,y,-.2,d/2,H*.82,'y',14); k.cyl(M(.6,.6,.6,.3,.8),x+d/2,y+H*.82,-.2,d/2*.98,.012,'y',14); x+=d+.01
            else: bw=.22; k.box(M(.5,.38,.22,.9),x,y,z,x+bw,y+H*.7,-.12); k.box(R.choice(PAL),x+.02,y+.04,-.12,x+bw-.02,y+H*.4,-.117); x+=bw+.01
    shelves(k,3,2.4,5,f,M(.4,.4,.42,.5)); 
    for i in range(10): k.ring(M(*hexc(R.choice(['111111','2a9d8f','d62828','fcbf49'])),.5),.2+i*.29,2.15,.11,.022,.03,18)
@el('shop_books',(3,2.4))
def _(k):
    def f(k,r,y,H,w,z):
        x=.02
        while x<w-.03: bw=R.uniform(.015,.045); k.box(R.choice(PAL),x,y,z,x+bw-.002,y+H*R.uniform(.62,.95),-.18+R.uniform(-.03,.03)); x+=bw
    shelves(k,3,2.4,7,f)
@el('shop_salon',(3,2.4))
def _(k):
    k.box(M(.55,.68,.70),-.1,-.1,-.5,3.1,2.5,-.45)
    for i in range(2): x=.2+i*1.4; k.box(M(.25,.17,.1,.4),x,.95,-.45,x+1.2,2.1,-.42); k.box(M(.42,.48,.5,.05,.2),x+.05,1.0,-.42,x+1.15,2.05,-.41); k.box(M(.3,.2,.12,.4),x,.82,-.45,x+1.2,.9,-.12); [k.cyl(R.choice(PAL),x+.1+j*.1,.9,-.25,.022,R.uniform(.1,.2),'y',10) for j in range(11)]; k.box(M(.35,.03,.03,.4),x+.35,.45,-.2,x+.85,.58,.1); k.box(M(.35,.03,.03,.4),x+.35,.58,-.22,x+.85,1.15,-.12); k.cyl(M(.6,.6,.6,.3,.9),x+.6,0,0,.05,.45,'y')
@el('shop_hotel',(3,2.4))
def _(k):
    k.box(M(.60,.50,.32),-.1,-.1,-.9,3.1,2.5,-.85); k.box(M(.32,.30,.28,.7),0,0,-.6,1.7,.78,0); ST=M(.62,.62,.63,.28,.9)
    for x in(.35,1.1): k.cyl(ST,x,.78,-.3,.27,.13,'y',22,.32); k.cyl(M(.55,.33,.1,.4),x,.88,-.3,.27,.02,'y',22)
    for i in range(3): k.cyl(ST,2.0+i*.33,.8,-.3,.14,.32-.05*i,'y',18,.14)
    k.box(M(.35,.22,.12),1.75,0,-.55,3,.8,-.05); [k.cyl(ST,.1+i*.17,1.7,-.7,.075,.09+.02*(i%3),'y',14) for i in range(17)]; k.box(M(.4,.3,.2),0,1.66,-.85,3,1.69,-.55); k.box(PAL[8],.3,1.95,-.85,2.7,2.3,-.83); k.box(PAL[2],.4,2.05,-.83,2.6,2.2,-.825)
@el('goods',(1.6,1.2),True)
def _(k):
    for i in range(9):
        x=.03+i*.175; c=R.choice(PAL); n=R.randint(5,8); k.rod(IR,(x+.06,.0),(x+.06,1.2),.002,0)
        for j in range(n): q=c if R.random()<.75 else R.choice(PAL); k.box(q,x+R.uniform(-.006,.006),1.18-(j+1)*.145,-.01+R.uniform(0,.02),x+.125,1.18-j*.145-.01,.018); k.box(PAL[6],x+.03,1.18-(j+1)*.145+.05,.018,x+.095,1.18-(j+1)*.145+.08,.02)
@el('acbox',(1.0,1.0))
def _(k):   # top half: AC outdoor unit, bottom: meter boards
    W_=M(.68,.67,.62,.5); k.box(W_,0,.36,-.1,1,1,0); k.box(M(.05,.05,.05),.06,.42,-.05,.66,.95,.002)
    for i in range(7): k.ring(W_,.36,.685,.05+i*.036,.004,.012,30)
    for i in range(8): a=i*math.pi/4; k.rod(W_,(.36,.685),(.36+.27*math.cos(a),.685+.27*math.sin(a)),.004,.014)
    for i in range(12): k.box(M(.5,.5,.47),.72,.44+i*.042,0,.95,.462+i*.042,.01)
    k.box(M(.3,.31,.30,.6),0,0,-.1,.5,.34,0);k.box(M(.12,.12,.12,.2),.12,.14,0,.38,.28,.01);k.box(PAL[2],.05,.03,0,.2,.09,.006); k.box(M(.42,.40,.36),.5,0,-.1,1,.34,0); [k.box(M(.08,.08,.08),.56+i*.14,.08,0,.66+i*.14,.26,.03) for i in range(3)]
@el('clothes',(3,1.5),True)
def _(k):
    k.rod(M(.2,.3,.5),(-.1,1.42),(3.1,1.42),.006,0); x=.08
    for m,w,h in((CUR[0],.55,1.3),(M(.72,.70,.66),.42,.75),(M(*hexc('e07a1f'),.9),.3,1.05),(M(*hexc('3b6ea5'),.9),.45,.8),(M(*hexc('f2c14e'),.9),.5,1.25),(M(.75,.75,.74),.4,.7)): curtain(k,x,x+w-.04,1.44-h,1.44,.0,m,.022); x+=w
@el('far',(12,12))
def _(k):
    WHT=M(.80,.80,.80,.9); k.box(WHT,-1,-1,-.4,13,13,-.0); n=4; s=3.0
    for i in range(n):
        for j in range(n):
            x,y=i*s,j*s; t=(i*7+j*3)%5; w=1.4 if t!=2 else 1.0; h=1.3 if t!=2 else 2.1; y0=y+(.95 if t!=2 else .05); x0=x+(s-w)/2
            k.box(M(.05,.055,.06,.3) if t in(0,3) else M(.12,.15,.13) if t==1 else M(.16,.11,.08),x0,y0,0,x0+w,y0+h,.012); k.box(M(.45,.44,.42),x0+w/2-.03,y0,.01,x0+w/2+.03,y0+h,.03); k.box(M(.62,.61,.59),x0-.18,y0+h+.05,0,x0+w+.18,y0+h+.13,.5)
        k.box(M(.66,.65,.63),-1,(i+1)*s-.14,0,13,(i+1)*s+.02,.09)
for name in (WANT or E):
    f,(w,h),al=E[name]; s=reset(); k=K(); f(k); k.build(); cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=max(w,h) if w==h else w; co=bpy.data.objects.new('c',cam); s.collection.objects.link(co); s.camera=co; co.location=(w/2,-6,h/2); co.rotation_euler=(math.pi/2,0,0)
    s.render.resolution_x=512; s.render.resolution_y=int(512*h/w); s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.render.filepath=f'{OUT}/{name}.png'; s.cycles.use_adaptive_sampling=True
    bpy.ops.render.render(write_still=True)
