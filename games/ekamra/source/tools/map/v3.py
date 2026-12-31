import pickle,numpy as np; from PIL import Image,ImageDraw
G='/tmp/ekamra/geo/'; S=pickle.load(open(G+'stage3.pkl','rb')); S2=pickle.load(open(G+'stage2.pkl','rb'))
dR=S['dR'].astype(int); dP=S['dP'].astype(int); ao=S['ao0']/255.; im=np.zeros(dR.shape+(3,)); im[:]=(150,128,96); im=im*(1-S['veg'][...,None]/255*.6)+np.array([70,110,50])*(S['veg'][...,None]/255*.6)
im[dP<128]=(190,180,165); r=dR<128; im[r]=(92,92,96); im[r&(S['typ']>128)]=(150,146,138); im*=ao[...,None]**1.2
h=S['hb']; im[h>0]=(200,120,90); 
for a,(x0,z0,w,d,k) in {'a':(-620,560,840,840,1.25),'b':(-260,-1920,840,840,1.25)}.items():
    i,j=x0+1100,z0+2020; q=Image.fromarray(np.uint8(np.clip(im[j:j+d,i:i+w],0,255))).resize((int(w*k),int(d*k))); D=ImageDraw.Draw(q); T=lambda c:[((x-x0)*k,(z-z0)*k) for x,z in c]
    for w_ in S2['WP']: D.polygon(T(w_['g'].exterior.coords),fill=(60,110,150))
    for kk in S['KEEP']: D.polygon(T(kk['g'].exterior.coords),outline=(60,30,20))
    for l in S['WL']: D.line(T(l[0].coords),fill=(255,240,120))
    for t in S['TR']: x,z=T([(t[0],t[1])])[0]; s=t[3]*.22*k; D.ellipse((x-s,z-s,x+s,z+s),outline=[(0,255,120),(30,160,40),(0,90,20),(255,80,40),(120,200,60),(200,255,0)][t[2]])
    for t in S2['TP']: x,z=T([(t['x'],t['z'])])[0]; D.ellipse((x-5,z-5,x+5,z+5),fill=(255,0,200))
    D.polygon(T(S2['comp'].exterior.coords),outline=(255,0,0)); D.polygon(T(S['plaza'].exterior.coords),outline=(0,255,255)); 
    q.save(f'/tmp/ekamra/shots/w_{a}.png')
