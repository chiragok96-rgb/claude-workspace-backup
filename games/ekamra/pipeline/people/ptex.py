"""People textures: Rocketbox (MIT) skin and faces graded to Odia skin tones, dark eyes, tilak, sindoor, alta. Everything painted by 3D position."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from plib import *; import texlib; from scipy.ndimage import gaussian_filter as gf
S=1024; lin=texlib.lin; srgb=texlib.srgb; TX=os.environ.get('TX','pp/tx')
sr=lambda r,g,b:lin(np.array([r,g,b])/255.)
TONE=dict(fair=sr(178,130,98),mid=sr(152,106,76),dark=sr(122,82,58),deep=sr(98,65,46))
CODE=dict(Medical_Female_01='f152',Business_Female_01='f014',Business_Female_04='f020',Female_Adult_03='f003',Female_Adult_08='f008',Female_Adult_05='f005',Female_Adult_07='f007',Female_Adult_14='f017',Sports_Female_01='f021',Business_Male_06='m025',Sports_Male_01='m021',Wood_Male_01='m110',Medical_Male_01='m152',Sports_Male_04='m026',Police_Male_01='m220',Male_Adult_14='m012',Medical_Male_03='m153',Male_Adult_03='m004',Male_Adult_15='m204',Male_Adult_17='m022',Male_Adult_20='m027',Male_Adult_09='m017',Male_Adult_02='m003')
from PIL import Image
def tex(k): return lin(np.asarray(Image.open(f'{TX}/{k}.png').convert('RGB')).astype('f4')/255)
lum=lambda a:a@np.array([.2126,.7152,.0722])
_n=np.random.default_rng(5).random((512,512))
def noise(u,v):
    u=np.mod(u,512);v=np.mod(v,512); return map_coordinates(_n,[v,u],order=1,mode='grid-wrap')
def marks(n):
    m=av(n)['head']; e=eyes(n)>.5; E=m.P[e]; ey=E[:,1].mean(); f=np.abs(m.P[:,0])<.012; q=m.P[f&(np.abs(m.P[:,1]-ey+.035)<.03)]; nose=q[q[:,2].argmax()]; return dict(ey=ey,ex=np.abs(E[:,0]).mean(),nose=nose,m=m)
def head(n,tone,look=''):
    """one face texture; look: words such as bindi sindoor kajal tilak tripundra moustache stubble grey"""
    a=tex(CODE[n]+'_head_color'); k=marks(n); m=k['m']; ey,nz=k['ey'],k['nose']; Q,on=uvmap(m,S,np.column_stack([m.P,m.N,eyes(n)])); P,N,E=Q[...,:3],Q[...,3:6],Q[...,6]>.5
    x,y,z=P[...,0],P[...,1],P[...,2]; face=on&~E&(z>nz[2]-.12); ck=face&(np.abs(x)>.018)&(np.abs(x)<.05)&(y<ey-.018)&(y>ey-.045)&(N[...,2]>.45); ref=np.median(a[ck],0); T=TONE[tone]
    r=np.clip(a/ref,1e-4,None); L=lum(r*ref)/lum(ref); hair=sst(.60,.30,L); o=T*r**np.array([1.02,1.08,1.12]); o*=(1-.55*hair)[...,None]; o=o*(1-hair[...,None]*.55)+lum(o)[...,None]*np.array([1.04,.98,.93])*hair[...,None]*.55
    sat=1-a.min(-1)/np.maximum(a.max(-1),1e-4); up=(y>ey+.03)|(np.abs(x)>.05); gr=sst(.46,.30,sat)*sst(.25,.5,L)*up*on; o=o*(1-gr[...,None])+a*np.array([.62,.60,.57])*gr[...,None]
    if 'grey' in look: g=hair*sst(ey+.0,ey+.03,y+np.abs(x)*.3)*on; g=g*.75*np.clip(.5+noise(x*9000,y*1500),0,1); o=o*(1-g[...,None])+np.array([.30,.29,.28])*g[...,None]*np.clip(.5+L[...,None]*2.5,0,1.6)
    # eyes: dark brown iris, slightly warm whites
    if E.any():
        fr=E&(N[...,2]>.2); yy,xx=np.nonzero(E); w=a[E]; d=lum(w); q=np.nonzero(E); cen=None
        U=m.U[eyes(n)>.5]; fz=m.P[eyes(n)>.5]; c=U[fz[:,2]>fz[:,2].max()-.0012].mean(0)*S; gy,gx=np.mgrid[0:S,0:S]; R=np.hypot(gx+.5-c[0],gy+.5-c[1]); near=R<S*.075; hw=lum(a)
        ri=S*.0178; ir=sst(ri*1.12,ri*.92,R); pu=sst(ri*.48,ri*.38,R); an=np.arctan2(gy-c[1],gx-c[0]); br=np.array([.085,.038,.016])*(.55+.9*noise(an*30+90,R*.35)[...,None]+.55*sst(ri*.3,ri*.95,R)[...,None])*(1-.75*sst(ri*.78,ri*1.0,R))[...,None]
        e=a*np.array([.80,.76,.70]); e=e*(1-ir[...,None])+br*ir[...,None]; e*=(1-.97*pu)[...,None]; e=np.where((np.hypot(gx-c[0]+ri*.42,gy-c[1]+ri*.42)<ri*.17)[...,None],.75,e); k2=(E|(near&(R<S*.06)))[...,None]; o=np.where(k2,e,o)
    ye=y-ey; wr=lambda c,m:o*(1-m[...,None])+np.asarray(c)*m[...,None]; fr=(N[...,2]>.15)&on&~E
    if 'kajal' in look:
        for sx in(-1,1): d=np.hypot((x-sx*k['ex'])/1.9,(ye+.001)); o=wr([.006,.005,.005],sst(.0105,.0065,d)*.72*fr*(d>.0035))
    if 'lip' in look: my=nz[1]-.0335; d=np.hypot(x/.026,(y-my)/.0095); o=o*(1+(np.array([1.25,.62,.62])-1)*(sst(1.15,.75,d)*fr)[...,None])
    if 'bindi' in look: o=wr([.42,.008,.012],sst(.0048,.0040,np.hypot(x,ye-.0215))*fr)
    if 'sindoor' in look: o=wr([.50,.025,.012],sst(.0040,.0018,np.abs(x))*sst(ey+.058,ey+.064,y)*sst(ey+.108,ey+.080,y)*(z>-.02 if n[-2]!='x' else 1)*on*.92)
    if 'tilak' in look: # sandal paste U with a red line
        d=np.abs(np.hypot(x,np.maximum(0,-(ye-.019)))-.0062); o=wr([.62,.50,.27],sst(.0026,.0014,d)*(ye>.006)*(ye<.058)*fr*.92); o=wr([.45,.03,.015],sst(.0018,.0010,np.abs(x))*(ye>.016)*(ye<.050)*fr)
    if 'tripundra' in look:
        for j in range(3): o=wr([.60,.57,.52],sst(.0027,.0015,np.abs(ye-.024-j*.0088-x*x*2.2))*sst(.037,.030,np.abs(x))*fr*(.55+.45*noise(x*7000,y*7000)))
        o=wr([.45,.02,.01],sst(.0046,.0036,np.hypot(x,ye-.012))*fr)
    if 'moustache' in look:
        my=nz[1]-.0205; ax=np.abs(x); c=my-.0025-ax*ax*9.; t=.0052*sst(.040,.020,ax)+.0012; d=np.abs(y-c)-t; g=sst(.0022,-.0012,d+(noise(x*9000,y*1700)-.5)*.0046)*sst(.0005,.0022,ax+.0009)*sst(.038,.032,ax)*fr; o=wr([.012,.009,.008],g*.93)
    if 'stubble' in look:
        g=sst(nz[1]-.012,nz[1]-.030,y-np.maximum(0,np.abs(x)-.03)*.9)*sst(ey-.150,ey-.120,y)*(N[...,1]>-.95)*on*(z>-.03); my=nz[1]-.0335; g*=1-sst(1.3,.9,np.hypot(x/.024,(y-my)/.0085)); g*=.34+.36*(noise(x*16000,y*16000)>.55); o=wr(T*np.array([.16,.17,.20]),np.clip(g,0,1)*.62)
    o=np.clip(o,0,1); return o,(P,N,on)
def body(n,tone,alta=False,paste=False):
    a=tex(CODE[n]+'_body_color'); m=av(n)['body']; Q,on=uvmap(m,S,np.column_stack([m.P,m.N])); P,N=Q[...,:3],Q[...,3:]; x,y,z=np.moveaxis(P,-1,0); t=on&(y>1.02)&(y<1.12)&(np.abs(x)<.09); ref=np.median(a[t],0); o=TONE[tone]*np.clip(a/ref,1e-4,None)**np.array([1.02,1.08,1.12]); wr=lambda c,m:o*(1-m[...,None])+np.asarray(c)*m[...,None]
    if alta: # red dye on the edge of the feet and the toes
        f=on&(y<.075); toe=z>P[f][:,2].max()-.040; g=np.maximum(sst(.024,.017,y+(noise(x*900,z*900)-.5)*.006),sst(.0,.012,z-P[f][:,2].max()+.045)*sst(.05,.04,y)); o=wr([.42,.018,.022],g*f*.86)
    if paste:
        for yb in(1.27,1.285,1.30):
            o=wr([.56,.50,.40],sst(.0045,.0025,np.abs(y-yb-x*x*.2))*sst(.075,.055,np.abs(x))*(N[...,2]>.2)*on*(.4+.6*noise(x*5000,y*5000)))
    return np.clip(o,0,1),(P,N,on)
if __name__=='__main__':
    import cv2; from concurrent.futures import ProcessPoolExecutor as X
    L=[('Medical_Female_01','mid','bindi sindoor kajal lip'),('Business_Female_01','dark','bindi kajal'),('Business_Female_04','fair','bindi sindoor kajal lip'),('Female_Adult_08','fair','bindi kajal'),('Female_Adult_03','mid','bindi kajal'),('Business_Male_06','mid','moustache stubble'),('Sports_Male_01','dark','tripundra'),('Wood_Male_01','dark',''),('Medical_Male_01','mid','moustache'),('Sports_Male_04','mid','stubble moustache'),('Police_Male_01','dark',''),('Male_Adult_14','dark','tilak moustache'),('Medical_Male_03','mid','grey'),('Male_Adult_03','dark','grey tilak'),('Male_Adult_15','dark','')]
    with X(4) as ex: r=list(ex.map(head,*zip(*L))); f=ex.submit(body,'Sports_Female_01','mid',True); g=ex.submit(body,'Sports_Male_01','dark',False,True); r+=[f.result(),g.result()]
    im=[cv2.resize((srgb(o)*255).astype('u1')[...,::-1],(460,460),interpolation=cv2.INTER_AREA) for o,_ in r]; im+= [np.zeros_like(im[0])]*(-len(im)%6); cv2.imwrite(sys.argv[1],np.concatenate([np.concatenate(im[i:i+6],1) for i in range(0,len(im),6)],0))
