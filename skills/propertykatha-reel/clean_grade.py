# lut.py OUT.cube strength : soft "clean" grade in OKLab: calmer teal, sage greens, softer reds, gentle lift
import numpy as np,sys
k=float(sys.argv[2]) if len(sys.argv)>2 else 1;n=49
g=np.linspace(0,1,n);b,gg,r=np.meshgrid(g,g,g,indexing='ij');c=np.stack([r,gg,b],-1).reshape(-1,3)
lin=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
M1=np.array([[.4122214708,.5363325363,.0514459929],[.2119034982,.6806995451,.1073969566],[.0883024619,.2817188376,.6299787005]]);M2=np.array([[.2104542553,.7936177850,-.0040720468],[1.9779984951,-2.4285922050,.4505937099],[.0259040371,.7827717662,-.8086757660]])
lab=np.cbrt(lin@M1.T)@M2.T;L,a,bb=lab.T;C=np.hypot(a,bb);h=np.degrees(np.arctan2(bb,a))%360
bump=lambda c0,w:np.exp(-(((h-c0+180)%360-180)/w)**2)
teal,green,red,org=bump(195,38),bump(122,28),bump(30,24),bump(68,22);m=np.clip(C/.05,0,1)
cs=1-k*(.40*teal+.24*green+.13*red+.10*org)-k*.03;L2=L+k*m*(.15*teal*np.clip((.72-L)/.45,0,1)*np.clip(L/.3,0,1)+.03*green*np.clip((.7-L)/.5,0,1))
L2=L2+k*.022*(1-L2)**3+k*.045*np.sin(np.pi*np.clip(L2,0,1))            # open the shadows a little
h2=np.radians(h+k*m*(14*teal*0+5*green*-1+8*teal));C2=C*cs
lab2=np.stack([L2,C2*np.cos(h2),C2*np.sin(h2)],-1);l=(lab2@np.linalg.inv(M2).T)**3@np.linalg.inv(M1).T;l=np.clip(l,0,1);o=np.where(l<=.0031308,l*12.92,1.055*l**(1/2.4)-.055)
open(sys.argv[1],'w').write(f'LUT_3D_SIZE {n}\n'+'\n'.join('%.5f %.5f %.5f'%tuple(x) for x in np.clip(o,0,1)))
