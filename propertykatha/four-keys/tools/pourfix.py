# python3 tools/pourfix.py   run after film.py: every falling grain leaves from the lowest point of the pot's mouth at that moment
import bpy,numpy as np,pickle,math,os
from mathutils import Vector as V
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));bpy.ops.wm.open_mainfile(filepath=H+'/assets/film.blend');sc=bpy.context.scene;g=bpy.data.objects['gref'].matrix_world.copy();gi=g.inverted();S=pickle.load(open(H+'/assets/streams.pkl','rb'))
def lip(o,f):
    sc.frame_set(f+1);m=gi@bpy.data.objects[o].matrix_world;return min((m@V((.037*math.cos(i*math.pi/36),.037*math.sin(i*math.pi/36),.041)) for i in range(72)),key=lambda p:p.z)
for s in S:
    if s['name'] not in('s1','s2','s3','s4'):continue
    o,x=('lotaR',-.185) if s['name']=='s1' else('lotaL',.185);a,b={'s1':(30.62,31.6),'s2':(32.72,33.8),'s3':(33.8,35.03),'s4':(38.46,40.42)}[s['name']]
    te=s['te'];te=a+(te-te.min())/(te.max()-te.min())*(b-a);F=range(int(a*24)-1,int(b*24)+3);L=np.array([lip(o,f) for f in F]);T=np.array([f/24 for f in F]);P=np.stack([np.interp(te,T,L[:,k]) for k in range(3)],1)
    r=np.random.default_rng(ord(s['name'][1]));n=s['n'];sg=-1. if x<0 else 1.
    q=P+np.stack([r.normal(0,.003,n),r.normal(0,.0085,n),abs(r.normal(0,.004,n))],1)
    v=np.stack([(-sg*.10-(q[:,0]-x-sg*.034)*.5)*r.uniform(.8,1.3,n)+r.normal(0,.012,n),-q[:,1]*.5+r.normal(0,.018,n),-.12+r.normal(0,.03,n)],1)
    R=np.array(g.to_3x3());s['te']=te;s['p']=q@R.T+np.array(g.translation);s['v']=v@R.T
pickle.dump(S,open(H+'/assets/streams.pkl','wb'));print('POURFIX')
