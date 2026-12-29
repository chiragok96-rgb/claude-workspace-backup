# Small corrections applied in memory when the film is rendered (render.py calls apply before the first frame).
import bpy,numpy as np
def curves(o):
    a=o.animation_data.action
    return [f for y in a.layers for s in y.strips for cb in s.channelbags for f in cb.fcurves]
def sample(o,path,i,a,b,fn):
    "rewrite one channel between frames a and b (film frames, from 0) with fn(frame, old value)"
    c=[f for f in curves(o) if f.data_path==path and f.array_index==i]
    old=[c[0].evaluate(f+1) if c else getattr(o,path)[i] for f in range(a-1,b+2)]
    for f,v in zip(range(a-1,b+2),old):
        w=fn(f,v) if a<=f<=b else v;x=list(getattr(o,path));x[i]=w;setattr(o,path,x);o.keyframe_insert(path,index=i,frame=f+1)
    for c in curves(o):
        if c.data_path==path and c.array_index==i:
            for k in c.keyframe_points:
                if a<=k.co[0]<=b+1:k.interpolation='LINEAR'
            c.update()
def ss(x):x=min(max(x,0),1);return x*x*(3-2*x)
def apply(J,rng):
    D=bpy.data.objects
    # the seller has left the picture: his shadow walks off the locks instead of being switched off
    s=[o for o in D if o.type=='ARMATURE' and 'seller' in o.name][0]
    sample(s,'location',0,132,158,lambda f,v:v-1.75*ss((f-132)/27))
    # grain lies in a jar only once the first grains have landed: a small mound that spreads to the glass
    par=D['gref'].parent;near=lambda n,x:[o for o in D if o.name.split('.')[0]==n and o.parent==par and abs(o.location.x-x)<.01]
    x0=max(abs(o.location.x) for o in D if o.name.split('.')[0]=='tp')
    for key,x,on,land,join in(('s1',-x0,735,741,755),('s2',x0,786,791,805)):
        ks=J[key][0];lv=lambda f:float(np.interp(f/24,[a for a,_ in ks],[b for _,b in ks]));g=lambda f:max((f-land)/(join-land),0)
        new=lambda f:lv(join)*g(f)**1.0 if f<join else lv(f);rad=lambda f:.0001 if f<=land else .28+.72*ss(g(f)*1.7)
        cy=[o for o in near('gr',x) if o.location.z<J['JZ']+.02][0]
        tp=[o for o in near('tp',x)];tp=min(tp,key=lambda o:[c.evaluate(1000) for c in curves(o) if c.data_path=='location' and c.array_index==2][0])
        for i in(0,1):sample(cy,'scale',i,on-3,join,lambda f,v:rad(f));sample(tp,'scale',i,on-3,join,lambda f,v:rad(f))
        sample(cy,'scale',2,on-3,join,lambda f,v:max(new(f)*J['F'],.0001));sample(tp,'location',2,on-3,join,lambda f,v:J['JZ']+.010+new(f)*J['F'])
        J[key][0]=[[0,0]]+[[f/24,new(f)] for f in range(land,join+1)]+[k for k in ks if k[0]*24>join]
        print('FIX',key,cy.name,tp.name,[round(new(f),3) for f in(land,land+5,join)],round(lv(join),3))
    if rng and max(rng)<294:                                   # the opening was filmed before the hut had its shutters
        for o in D:
            if o.name.split('.')[0] in('wf','ws','wl','sill'):o.hide_render=True
