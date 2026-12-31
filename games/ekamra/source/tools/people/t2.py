import sys,time; sys.path.insert(0,'/home/user/claude-workspace-backup/games/ekamra/pipeline/people'); from plib import *
t=time.time(); a=av('Sports_Female_01'); m=cat([a['body'],a['head']]); n=Near(m); print(len(n.P),time.time()-t); s=SDF(m,near=n); print(s.n,time.time()-t)
for nm,(x,sd) in dict(F=(m,s)).items():
    for y in (0.05,.08,.2,.3,.47,.6,.75,.8,.85,.9,.95,1.0,1.05,1.1,1.15,1.2,1.25,1.3,1.35,1.4,1.45):
        g=np.stack(np.meshgrid(np.arange(-.45,.45,.006),[y],np.arange(-.3,.3,.006),indexing='ij'),-1)[:,0]; k=sd(g)<0; q=g[k]
        tor=q[np.abs(q[:,0])<.24] if y>1.0 else q; print(nm,y,'x %.3f..%.3f z %.3f..%.3f'%(tor[:,0].min(),tor[:,0].max(),tor[:,2].min(),tor[:,2].max()),'front z at x=0 %s'%(np.round([q[np.abs(q[:,0])<.01][:,2].max(),q[np.abs(q[:,0])<.01][:,2].min()],3) if (np.abs(q[:,0])<.01).any() else '-'))
a=av('Sports_Male_01'); m=cat([a['body'],a['head']]); s=SDF(m)
for y in (0.05,.08,.2,.3,.47,.6,.75,.8,.85,.9,.95,1.0,1.05,1.1,1.15,1.2,1.25,1.3,1.35,1.4,1.45,1.5):
    g=np.stack(np.meshgrid(np.arange(-.45,.45,.006),[y],np.arange(-.3,.3,.006),indexing='ij'),-1)[:,0]; k=s(g)<0; q=g[k]; tor=q[np.abs(q[:,0])<.27] if y>1.0 else q; print('M',y,'x %.3f..%.3f z %.3f..%.3f'%(tor[:,0].min(),tor[:,0].max(),tor[:,2].min(),tor[:,2].max()),'front z at x=0 %s'%(np.round([q[np.abs(q[:,0])<.01][:,2].max(),q[np.abs(q[:,0])<.01][:,2].min()],3) if (np.abs(q[:,0])<.01).any() else '-'))
print(time.time()-t); print(rig('Sports_Female_01')[1].round(3)); print(rig('Sports_Male_01')[1].round(3)); print(rig('Sports_Female_01')[2])
