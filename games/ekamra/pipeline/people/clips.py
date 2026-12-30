"""Motion clips (Rocketbox mocap, MIT) -> short loops. usage: python clips.py <anDir> <avDir> <out.bin> [extra.npz dir]"""
import numpy as np,json,sys,os,glob
AN,AV,OUT=sys.argv[1:4]; EX=sys.argv[4] if len(sys.argv)>4 else None
# name: (source, fps kept, loop seconds min..max or None for whole clip, looped)
C=dict(idle=('m_idle_neutral_01',15,(5,9),1),idle2=('m_idle_neutral_02',15,(6,11),1),look=('m_idle_look_around_01',15,None,1),wait=('m_idle_waiting_01',15,(8,14),1),nerv=('m_idle_nervous_01',15,(6,10),1),stretch=('m_idle_stretch_arms_01',15,None,0),scratch=('m_idle_scratch_head_01',15,None,0),
 talk=('m_gestic_talk_neutral_01',15,(8,14),1),talk2=('m_gestic_talk_excited_01',15,(8,13),1),talk3=('m_gestic_talk_relaxed_01',15,(8,13),1),angry=('m_gestic_talk_angry_01',15,(8,13),1),listen=('m_gestic_listen_neutral_01',15,(6,11),1),nod=('m_gestic_listen_accept_01',15,None,0),laugh=('m_gestic_laugh_loud',15,(5,9),1),shrug=('m_gestic_shrug_01',15,None,0),phone=('m_cell_phone_talk_01',15,(8,13),1),text=('m_cell_phone_textmessage',15,(6,11),1),
 sit=('m_sit_chair_idle_neutral_01',15,(7,12),1),sit2=('m_sit_chair_idle_relaxed_01',15,(7,12),1),crouch=('m_crouch_idle',15,(4,6.5),1),crouchtalk=('m_crouch_gestic',15,(6,10),1),drink=('m_drink_drinking',15,(8,14),1),news=('m_newspaper_hand_idle',15,(7,12),1),wave=('m_wave_01',15,None,0),clap=('m_claphands_01',15,(3,6),1),cheer=('m_cheer_01',15,(5,9),1),dance=('m_dancing_neutral',20,(8,13),1),dance2=('m_dancing_cool',20,(8,13),1),dance3=('m_dancing_silly',20,(8,13),1),work=('m_work_mid',15,(6,11),1),work2=('m_work_table',15,(6,11),1),photo=('m_take_picture',15,None,0),umb=('m_umbrella_idle_01',15,(6,10),1),
 walk=('m_walk_neutral_01',30,0,1),walk2=('m_walk_neutral_02',30,0,1),stroll=('m_walk_stroll_01',30,0,1),walkfast=('m_walk_fast_01',30,0,1),run=('m_run_neutral_01',30,0,1),sprint=('m_run_fast_01',30,0,1),jog=('m_run_slow_01',30,0,1),walkslow=('m_walk_slow_01',30,0,1),swagger=('m_walk_cool_01',30,0,1),drunk=('m_walk_drunk',30,0,1),
 fidle=('f_idle_neutral_01',15,(6,11),1),fidle2=('f_idle_neutral_03',15,(6,11),1),fhair=('f_idle_touch_hair_01',15,None,0),ftalk=('f_gestic_talk_neutral_01',15,(8,13),1),ftalk2=('f_gestic_talk_excited_01',15,(8,13),1),flisten=('f_gestic_listen_neutral_01',15,(6,11),1),flaugh=('f_gestic_laugh_low',15,(5,9),1),fbag=('f_hold_bag_idle_01',15,(6,11),1),fsit=('f_sit_chair_idle_neutral_01',15,(7,12),1),ftext=('f_cell_phone_textmessage',15,(6,11),1),fwork=('f_work_mid',15,(6,11),1),fdance=('f_dancing_affective',20,(8,14),1),fclap=('f_claphands_01',15,(4,7),1),fwave=('f_wave_01',15,None,0),fcrouch=('f_crouch_idle',15,(5,9),1),
 fwalk=('f_walk_neutral_01',30,0,1),fstroll=('f_walk_stroll_01',30,0,1),fslow=('f_walk_slow_01',30,0,1),frun=('f_run_neutral_01',30,0,1))
def sgn(Q):
    for i in range(1,len(Q)): d=(Q[i]*Q[i-1]).sum(-1)<0; Q[i][d]*=-1
    return Q
nz=lambda q:q/np.linalg.norm(q,axis=-1,keepdims=True)
B=[];off=0;js={}
def put(n,Q,T,fps,loop,spd=0,extra=None):
    global off
    q=np.round(nz(Q)*32767).astype('<i2').tobytes(); t=np.ascontiguousarray(T.astype('<f4')).tobytes(); js[n]=dict(n=len(Q),fps=fps,loop=int(loop),v=round(float(spd),3),q=off,t=off+len(q),**(extra or {})); B.extend([q,t]); off+=len(q)+len(t)
for n,(s,fps,L,loop) in C.items():
    z=np.load(f'{AN}/{s}.npz'); Q=sgn(z['Q'].astype(float)); T=z['T'].astype(float); st=30//fps if fps!=20 else 1.5; N=len(Q)
    if L==0:
        v=(T[-1,2]-T[0,2])/((N-1)/30); T=T.copy(); T[:,2]-=np.linspace(0,1,N)*(T[-1,2]-T[0,2])+T[0,2]; put(n,Q[:-1],T[:-1],30,1,v); continue
    ix=np.arange(0,N,st).astype(int); Q=Q[ix]; T=T[ix]; N=len(Q)
    if L is None: put(n,Q,T,fps,0); continue
    a,b=int(L[0]*fps),min(int(L[1]*fps),N-fps-4); best=(1e9,0,N-1); k=int(fps*.5)
    for i in range(2,max(3,N-a-k-1)):
        for j in range(i+a,min(i+b,N-k-1)): 
            if j-i<a: continue
            d=1-np.abs((Q[i]*Q[j]).sum(-1)); e=d.sum()+np.abs(T[i]-T[j]).sum()*2+ (1-np.abs((nz(Q[i+2]-Q[i]+1e-6)*nz(Q[j+2]-Q[j]+1e-6)).sum(-1))).mean()*.02
            if e<best[0]: best=(e,i,j)
    e,i,j=best; q=Q[i:j].copy(); t=T[i:j].copy(); 
    for m in range(k): # ease the end into the frames that lead up to the start
        w=(m+1)/(k+1); w=w*w*(3-2*w); u=max(i-k+m,0); r=len(q)-k+m; qa=Q[u]*np.where((Q[u]*q[r]).sum(-1,keepdims=True)<0,-1,1); q[r]=nz(q[r]*(1-w)+qa*w); t[r]=t[r]*(1-w)+T[u]*w
    put(n,q,t,fps,1); js[n]['e']=round(float(e),4)
if EX:
    for f in sorted(glob.glob(EX+'/*.npz')): z=np.load(f); put(os.path.basename(f)[:-4],sgn(z['Q'].astype(float)),z['T'],int(z['fps']),int(z['loop']),float(z['v']) if 'v' in z else 0)
rigs={}
for k,n in(('Sports_Female_01','F'),('Sports_Male_01','M')): z=np.load(f'{AV}/{k}.npz'); rigs[k]=dict(q=[round(float(x),5) for x in z['bq'].ravel()],p=[round(float(x),5) for x in z['bp'].ravel()],par=[int(x) for x in z['par']])
open(OUT,'wb').write(b''.join(B)); json.dump(dict(clips=js,rigs=rigs),open(OUT+'.json','w')); print(len(js),'clips',sum(c['n'] for c in js.values()),'frames',off/1e6,'MB'); print({k:(v['n'],v.get('e',v['v'])) for k,v in js.items()})
