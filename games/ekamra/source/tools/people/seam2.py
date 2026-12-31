import numpy as np
from scipy.spatial import cKDTree
def ld(n):
    z=np.load(f'pp/av/{n}.npz'); V=z['V']; p=np.zeros((V.max()+1,3)); p[V]=z['P']; M=np.repeat(z['M'],3); part=np.zeros(len(p),int); part[V]=M; return p,part
for base,o in (('Sports_Female_01',['Medical_Female_01','Business_Female_01','Business_Female_04','Female_Adult_03','Female_Adult_08','Female_Adult_07','Female_Adult_05','Female_Adult_14']),('Sports_Male_01',['Business_Male_06','Male_Adult_15','Male_Adult_17','Male_Adult_03','Medical_Male_01','Wood_Male_01','Sports_Male_04','Police_Male_01','Male_Adult_14','Medical_Male_03'])):
    B,_=ld(base); t=cKDTree(B)
    for n in o:
        p,k=ld(n); d,_=t.query(p); r=[]
        for y0 in np.arange(1.36,1.62,.02):
            s=(p[:,1]>y0)&(p[:,1]<y0+.02)&(np.abs(p[:,0])<.09); r.append('%.1f/%d'%(np.median(d[s])*1000 if s.any() else -1,s.sum()))
        print(n.ljust(20),' '.join(r))
