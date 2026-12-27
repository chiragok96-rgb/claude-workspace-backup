"""python3 grade.py out.cube : night grade. Violet/indigo -> peacock navy or dusty rose; skin, gold, red and green stay as they are."""
import sys,numpy as np,colorsys
N=65;o=open(sys.argv[1],'w');o.write(f"LUT_3D_SIZE {N}\n")
H=[0,195,222,245,258,274,288,302,322,345,360];T=[0,195,207,212,218,322,338,344,348,353,360];S=[1,1,1.05,.95,.62,.62,.92,1.08,1.08,1,1]
for b in range(N):
  for g in range(N):
    for r in range(N):
      R,G,B=r/(N-1),g/(N-1),b/(N-1);h,s,v=colorsys.rgb_to_hsv(R,G,B);d=h*360
      nh=np.interp(d,H,T)/360;ns=min(1,s*np.interp(d,H,S));y0=.2126*R+.7152*G+.0722*B
      q=np.array(colorsys.hsv_to_rgb(nh%1,ns,v));y1=q@[.2126,.7152,.0722]
      if y1>1e-6:
        k=(y0/y1)**.55;q=np.clip(q*k,0,1)
      o.write("%.5f %.5f %.5f\n"%tuple(q))
