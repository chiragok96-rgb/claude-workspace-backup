// Version 6, the opening: the clock on the sea again. On "bhar" we fall out of the clock, round the bow and down to the two of them;
// on "thahar" the world stops but the camera glides on round them, and sinks without a pause into the scene of her heart (c1.js).
import {THREE,V3,rng,lerp,clamp,ss} from './kit.js';import {titanic} from './ship.js';import {ez,inst} from './flow.js';import {bow,RZ,RY,CLK,HUSH} from './a1.js';
import {sky,rot,WM,WS,dialTex,shipTex,glowDisc,HI,cv,px2d,HD,gutter,words,dropM,RM,RI,LDb,AZb,ELb} from './b1.js';
import {C4,wt4,setCam,pose4,heart4,DIVE4,LD4,AZ4,EL4,LY4,HP} from './c1.js';
const PI=Math.PI,D=PI/180,D0=px2d(540),d1=7.46;
// the fall is version 3's own, at version 3's times; only while "bhar" is sung do we lean forward a little sooner
const tw=cv([[-2,-2],[1.50,1.50],[1.70,1.735],[1.90,1.945],[2.05,2.085],[2.20,2.23],[2.38,2.40],[2.60,2.61],[2.80,2.80],[3.2,3.1]]);
export const FALL6={a:1.99,b:2.09};
export const sky6=(id,from,to)=>sky(id,from,to,{tw});
// the landing never quite ends: compass, height and distance creep on through the stop, then sink to her heart
const J0=2.70,J1=5.45,cvA=(f,L,g,J=J0)=>{const K=[];for(let t=1.6;t<=J+1e-6;t+=.05)K.push([t,f(tw(t))]);K.push(...L);for(let t=J1;t<=8.6;t+=.05)K.push([t,g(t)]);return cv(K)};
const LD=cvA(LDb,[[2.85,Math.log(7.74)],[3.1,Math.log(7.42)],[3.6,Math.log(7.12)],[4.1,Math.log(6.75)],[4.6,Math.log(6.1)],[5.0,Math.log(5.45)]],LD4),
 AZ=cvA(AZb,[[2.85,140.9],[3.1,142.2],[3.6,144.4],[4.1,147],[4.6,150.8],[5.0,155.5]],AZ4),
 EL=cvA(ELb,[[2.56,37.5],[2.70,32],[2.85,29.6],[3.1,28.6],[3.6,27.8],[4.05,26.6],[4.4,20.5],[4.75,10.5],[5.1,1.8]],EL4,2.42),
 M=cv([[0,0],[3.5,0],[4.05,.10],[4.6,.62],[5.0,.93],[5.3,1],[9,1]]);
export const C6=t=>{if(t>J1)return C4(t);const d=Math.exp(LD(t)),a=AZ(t)*D,e=EL(t)*D,k=Math.pow(clamp(1-(d-d1)/(D0-d1)),1.25),A=HD.map(v=>v*k),w=clamp(1-(d-d1)/70),m=M(t),o=[lerp(1.35,-.12,m)*w,lerp(-.12,LY4(t),m)*w,lerp(-1.75,-.10,m)*w];
 return{p:[A[0]-Math.sin(a)*Math.cos(e)*d,A[1]+Math.sin(e)*d,A[2]-Math.cos(a)*Math.cos(e)*d],l:A.map((v,i)=>v+o[i]),f:lerp(lerp(46,47,w),46,m)}};
setCam(C6);
// the bow wave: a few fans of water beside the bow. They live in the world's own time, so on "thahar" they hang in the air and on "dil" they fall
const spray=s=>{const R=rng(12),P=[];[[1,-1.6,2.6,7.4],[1,-.5,2.0,8.4],[1,.6,1.5,7.6],[1,-2.9,2.9,6.6],[-1,-.9,2.0,5.0],[-1,.5,1.5,5.4]].forEach(([sd,z,vx,vy])=>{const a0=2.02+.10*R();for(let i=0;i<58;i++){const u=i/57,k=.45+.6*Math.sqrt(R());P.push({p:V3(sd*(1.5-.25*z),RY-.75,RZ+.4+z+(R()-.5)*.3),v:V3(sd*vx*(.55+.8*R())*k,vy*k*(.92+.16*R()),(u-.5)*3.2*k),t:a0+.16*R(),r:.010+.030*R()*R()*R()+.008*R()})}});
 inst(s,new THREE.IcosahedronGeometry(1,2),dropM(),['#fff'],P.length,(i,t,O)=>{const o=P[i],a=wt4(t)-o.t;if(a<=0||a>1.5)return false;O.position.copy(o.p).addScaledVector(o.v,a);O.position.y-=4.6*a*a;if(O.position.y<RY-3)return false;O.scale.setScalar(o.r*Math.min(1,a*8)*(1-ss(.9,1.4,a)))})};
const keys=(a,b)=>[...Array(Math.round((b-a)*60)+1)].map((_,i)=>{const t=a+i/60,c=C6(t);return[t,c.p,c.l,c.f]});
export const front6=bow('bow',1.4,9,{wt:wt4,envs:[[1.5,HI],[2.08,HI],[2.47,CLK],[4.0,CLK],[5.3,HUSH],[9,HUSH]],pose:pose4,heart:heart4,sea:{foam:dialTex(),rect:[0,0,WM,WM],dial:{ship:shipTex(),size:WS,a:RI,b:0}},
 keys:[...keys(1.5,7.45),...DIVE4],x:{minSub:t=>t<2.6?6:4,maxSub:t=>t<2.85?28:t<7.4?10:14},
 after:(t,cam,{J,jh,jl,rw,pl})=>{J.U.zs.value=lerp(J.U.zs.value,1,ss(8.245,8.412,t));const p=HP(t);if(t>4.5&&t<7.86){jh.position.copy(p);jh.material.opacity*=.25;jl.position.copy(p).add(V3(cam.position.x-p.x,0,cam.position.z-p.z).setLength(.42).add(V3(0,.22,0)));jl.intensity=lerp(lerp(.5,1.5,ss(4.6,5.1,t))+lerp(.5,1.6,ss(4.6,5.1,t))*Math.min(1.2,pl),.55+.5*Math.min(1.2,pl),ss(5.8,6.3,t));jl.distance=4.2}rw.visible=false},
 build:(s,{S})=>{const U=S.userData.U,far=titanic({from:-134.5,to:-70.01,lit:.6,stay:0}),g1=glowDisc(s,0,0,RM*1.12,'#ffa040',.95,.35),g2=glowDisc(s,...(p=>[p[0],p[2]])(rot([RM*.5,0,-RM*.75],-RI,1)),RM*2.1,'#ff7a4a',.34,.4),gt=gutter(s);words(s,C6(3.8));spray(s);s.add(far);
  const c0=new THREE.Color('#1a5a86'),c1=new THREE.Color('#1b4680'),c2=new THREE.Color('#34507e'),A0=119*D,v0=V3(...rot([.35,.8,-.45],-RI,1)),v1=V3(.8,.35,.5).normalize(),v2=V3(Math.sin(A0),.10,Math.cos(A0)).normalize(),fl=new THREE.PointLight('#ffe0cc',0,11,1.3);s.add(fl);
  return t=>{const q=tw(t),a=ss(2.04,2.33,q),b=ss(4.1,5.2,t);U.sw.value=9;U.fo.value=1-ss(2.21,2.44,q);U.deep.value.copy(c0).lerp(c1,a).lerp(c2,b);U.sd.value.copy(v0).lerp(v1,a).lerp(v2,b).normalize();U.sp.value=lerp(lerp(1.5,4,a),5,b);U.ld.value=lerp(230,46,ss(2.09,2.37,q));U.mr.value=lerp(.75,.9,a);
   const g=1-ss(2.09,2.31,q);g1(g);g2(g);far.visible=t<3.4;gt.visible=true;fl.intensity=lerp(3,1.5,ss(4,5,t))*ss(2.1,2.5,t)*(1-ss(4.2,5.2,t));const c=C6(t).p;fl.position.set(lerp(HD[0],c[0],.6),RY+2.4,lerp(HD[2],c[2],.6))}}});
