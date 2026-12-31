// Version 4, the opening: the whole fall fits into the bar of music before the first word, and the camera never stops after it.
// 0 - 0.7 the fall. "Pal bhar thahar jaao": we circle the two of them, letters rock in the wind, he takes her hand: stay.
// "Dil ye sambhal jaaye": her heart leaves her, flies round them, stumbles, is caught in their hands, and goes home; we follow it in.
import {THREE,V3,rng,lerp,clamp,ss,mat,reach,wpos} from './kit.js';import {at,halo} from './common.js';import {titanic} from './ship.js';import {sea} from './sea.js';import {T as TX,M} from './type.js';import {phys} from './dolls.js';
import {TK,ez,lin,mk,out3,inst,script,lightLine,zoomKeys} from './flow.js';import {bow,RZ,RY,CLK,HUSH,GG,GEM,INTO,smooth} from './a1.js';import {W,DUR} from './song.js';
import {MS,AF,RM,RI,rot,WM,WS,dialTex,shipTex,glowDisc,cloudField,AIR,HI,cv,px2d,HD,gutter} from './b1.js';
const PI=Math.PI,D=PI/180,BX=new THREE.BoxGeometry(1,1,1);
// ---- one camera from the sky to her heart: distance, compass, height angle, look height, zoom
const LD=cv([[-2.1,px2d(150)],[-1.1,px2d(152)],[-.7,px2d(166)],[-.35,px2d(212)],[0,px2d(330)],[.10,px2d(520)],[.17,620],[.23,330],[.29,170],[.35,86],[.41,46],[.47,27],[.54,17],[.62,11.8],[.70,9.5],[.80,8.3],[.95,7.6],[1.6,6.7],[2.6,6.05],[3.6,5.75],[4.4,5.55],[5.2,5.15],[6.1,4.5],[7.4,3.9],[8.6,3.8]],Math.log);
export const dist4=t=>Math.exp(LD(t));
const AZ=cv([[-2.1,-22],[-1,-4],[0,16],[.15,27],[.30,52],[.45,78],[.60,95],[.75,103],[.95,109],[2.0,123],[3.2,138.5],[4.4,153.5],[5.2,163.5],[6.1,173],[7.4,183],[8.6,186]]),
 EL=cv([[-2.1,85],[0,84.5],[.15,81],[.25,75],[.35,65],[.47,52],[.60,41],[.75,33.5],[1.0,28],[1.6,19.5],[2.6,8.5],[3.6,.5],[4.4,-2.5],[5.2,-1.5],[6.1,4],[7.4,10],[8.6,11]]),
 LY=cv([[-2.1,0],[.5,.05],[.8,.30],[1.6,.36],[2.6,.34],[3.6,.30],[4.4,.38],[5.2,.50],[6.1,.56],[7.4,.60],[8.6,.60]]);
const D0=px2d(540),d1=7;
export const C4=t=>{const d=dist4(t),a=AZ(t)*D,e=EL(t)*D,k=Math.pow(clamp((d-d1)/(D0-d1)),1.25),w=clamp(1-(d-d1)/60),k1=1-Math.pow(clamp(1-(d-d1)/(D0-d1)),1.25),A=HD.map(v=>v*(1-k1));return{p:[A[0]-Math.sin(a)*Math.cos(e)*d,A[1]+Math.sin(e)*d,A[2]-Math.cos(a)*Math.cos(e)*d],l:[A[0]-.12*w,A[1]+LY(t)*w,A[2]-.10*w],f:46}};
const keys=(a,b,f)=>[...Array(Math.round((b-a)*60)+1)].map((_,i)=>{const t=a+i/60,c=C4(t);return[t,f(c.p),f(c.l),c.f]});
export const FALL4={a:.12,b:.215};
// ---- the sky: the clock on the sea, its hand is the ship
export const shipA4=cv([[-2.1,-190],[-1.4,-128],[-.8,-72],[-.35,-24],[0,14],[.10,25],[.2,30],[3,30]].map(([t,a])=>[t,a*D]));
export const sky4=(id,from,to)=>TK(id,from,to,[[from,AIR],[to,AIR]],keys(-1.95,.6,p=>rot(p,RI,MS)),s=>{const u=MS;
 const S=sea(s,{cell:.52,rough:1.0,deep:'#1a5a86',sun:[.35,.8,-.45],sunC:'#ffc67a',sunP:1.5,foam:dialTex(),rect:[0,0,WM*u,WM*u],lod:900,rad:900,mirror:.75,dial:{ship:shipTex(),size:WS*u}}).material?.uniforms;
 glowDisc(s,0,0,RM*u*1.12,'#ffa040',.95,.12);glowDisc(s,RM*u*.5,-RM*u*.75,RM*u*2.1,'#ff7a4a',.34,.14);
 const sh=titanic({lit:.6});sh.scale.setScalar(u);sh.position.y=.1;s.add(sh);
 // clouds: heaps we fall past before the first frame and after it; never over the clock
 const R=rng(41),L=[],ax=(y,t)=>{const c=rot(C4(t).p,RI,u),k=y/c[1];return[c[0]*k,c[2]*k]};
 for(let i=0;i<46;i++){const y=lerp(395,655,R()),a=i*2.39996+R()*.7,r=lerp(.285,.60,R())*(785-y),o=ax(y,-1);L.push([o[0]+Math.cos(a)*r*.80,y,o[1]+Math.sin(a)*r*1.12,r*lerp(.22,.33,R()),1])}
 for(let i=0;i<34;i++){const y=lerp(125,298,R()),a=i*2.39996+R()*.6,h=352-y,q=lerp(.37,.55,R()),o=ax(y,0);L.push([o[0]+Math.cos(a)*h*q*.62,y,o[1]+Math.sin(a)*h*q*1.02,h*lerp(.055,.095,R()),1])}
 cloudField(s,L);
 inst(s,new THREE.IcosahedronGeometry(1,1),new THREE.MeshBasicMaterial({color:new THREE.Color(1.5,1.35,1.2),transparent:true,opacity:.75,fog:false}),['#fff'],150,(i,t,O,q)=>{const c=s.userData.cp;if(!c)return false;const y=lerp(120,690,q[0]),d=c.y-y;if(d<34||d>150)return false;const a=q[1]*6.283,r=(.10+.42*q[2])*lerp(26,90,q[3]);O.position.set(c.x+Math.cos(a)*r,y,c.z+Math.sin(a)*r);O.scale.setScalar(.035+.055*q[4]*q[4])},{seed:4});
 return(t,cam)=>{s.userData.cp=cam.position;const A=shipA4(t);sh.rotation.y=PI-A;S.ga.value=-(PI-A);S.sw.value=-9;S.wv.value=1;S.mr.value=.12}
},{minSub:4,maxSub:t=>t>-.02?28:12,...(id==='sky'?{}:{tm:t=>t-DUR})});
// ---- a thing that travels with us, a little late, so that it stands in the air and is not stuck on the glass. tm = when it is seen squarely
const Q0=new THREE.Quaternion(),carry=(o,t,tm,d,lag=.12,turn=.55)=>{const a=at(C4(tm),540,960,d),b=at(C4(t),540,960,d);o.position.copy(b.p).lerp(a.p,lag);o.quaternion.copy(b.q).slerp(a.q,turn)};
const KP=d=>2*d*Math.tan(23*D)/1920;                                                  // size of one frame pixel at distance d
// ---- "Pal bhar / thahar jaao": ivory letters with a wine-red body, thrown up by the bow wave one after another, rocking on the wind
const wish=s=>{const d=5.0,k=KP(d),G=new THREE.Group();s.add(G);const q=(t,L)=>L.map(v=>t-.05+v),L=[['Pal bhar',540,440,215,820,[...q(W.pal,[0,.10,.20]),0,...q(W.bhar,[0,.12,.24,.36])]],['thahar jaao',540,648,186,900,[...q(W.thahar,[0,.09,.18,.28,.38,.48]),0,...q(W.jaao,[0,.07,.14,.21])]]];
 const face=phys({color:'#fff1dc',roughness:.42,clearcoat:.5,envMapIntensity:.45,emissive:'#ffdcae',emissiveIntensity:.03}),side=phys({color:'#7a0f2c',roughness:.4,clearcoat:.5,envMapIntensity:.5,emissive:'#4a0818',emissiveIntensity:.25});
 const B=L.map(([str,x,y,h,mw,at_],w)=>{const t0=at_[0],g=TX(G,str,{f:'gloock',face,side,plate:side,grow:.040,h:h*k,w:mw*k,d:.18,b:.03,gap:.045,t:t0,inDur:.5,at:at_,shadow:false},(x-540)*k,(960-y)*k,0),up=g.userData.up;delete g.userData.up;g.userData.probe.b=4.05;return{g,up,at_,t0,w}});
 return(t,cam)=>{G.visible=t>.55&&t<5.0;if(!G.visible)return;carry(G,t,2.5,d,.03,.42);
  for(const{g,up,at_,t0,w}of B){up(t);let n=0;for(const e of g.children){const i=e.userData.i,q=t-at_[i],u=clamp((q+.10)/.46),z=1-out3(u),ph=t*2.5-(e.position.x+g.position.x)*1.5;if(q<-.10){e.visible=false;continue}
   e.visible=true;const S=e.userData.k*Math.max(.001,Math.min(1,.15+1.1*out3(u*1.25)));e.scale.setScalar(S);
   e.position.x=e.userData.bx+z*(.75+.1*i);e.position.y=-z*1.15+Math.sin(u*PI)*.16+.030*Math.sin(ph)*u;e.position.z=z*.9;e.rotation.set(-.9*z,-1.5*z+.16*Math.sin(ph*.8+1),-.7*z+.045*Math.cos(ph));
   // the wind takes them along, towards the sky behind us
   const v=clamp((t-4.12-.03*i-.24*w)/.55),r=v*v;if(v>0){e.position.x-=r*(2.6+.5*n);e.position.y+=r*(1.5+.3*(i%3));e.position.z+=r*1.2;e.rotation.y+=r*2.2;e.rotation.z+=r*1.2;e.scale.multiplyScalar(1-.85*r);if(v>=1)e.visible=false}n++}}}};
// ---- the heart. HP(t) = where it is, HS(t) = how big
const G0=V3(...GEM),PALM=V3(.0,RY+1.035,RZ+.53);
export const HP=(()=>{const w=t=>{const u=clamp((t-4.56)/1.50);return u};
 const loop=t=>{const u=w(t),a=(180+4+ (360)*(1-Math.pow(1-u,1.25))*1)*D,r=lerp(.18,1.0,ss(0,.16,u))*lerp(1,.62,ss(.86,1,u)),h=.06+.78*Math.pow(Math.sin(PI*Math.min(1,u*1.05)),1.3)+.10*Math.sin(u*17)*ss(.1,.3,u);return V3(-Math.sin(a)*r,G0.y+h*ss(0,.12,u),RZ-Math.cos(a)*r)};
 return t=>{if(t<4.56)return G0.clone();const L=loop(t),q=clamp((t-5.92)/.44),b=t>6.36?.10*Math.abs(Math.sin((t-6.36)*8.5))*Math.exp(-(t-6.36)*4.2):0,P=PALM.clone().add(V3(0,.055+b+.012*Math.sin(t*3),0));
  // it stumbles: two short falls before the hands have it
  let p=L.lerp(P,q*q*(3-2*q));p.y+=.15*Math.sin(q*PI*2.0)*(1-q)*Math.min(1,q*4);const v=ez((t-7.46)/.40);return p.lerp(G0,v)}})();
const HS=t=>mk(t,[[4.50,.03],[4.82,.150],[5.95,.150],[6.4,.104],[7.42,.104],[7.86,.040]]);
const BT=[W.dil,W.ye,6.28,7.10],pulse=t=>BT.reduce((v,x)=>v+(t>x?Math.exp(-(t-x)*6)+.6*Math.exp(-Math.max(0,t-x-.17)*8)*(t>x+.17):0),0);
const heartG=(()=>{const N=72,Mm=18,p=[],ix=[];for(let j=0;j<=Mm;j++){const v=j/Mm*PI,z=Math.cos(v),q=Math.sin(v);for(let i=0;i<=N;i++){const a=i/N*2*PI,x=Math.pow(Math.sin(a),3),y=(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a))/16;p.push(x*Math.pow(q,.9),(y+.10)*Math.pow(q,.9)-.02,z*.46);if(j&&i){const k=j*(N+1)+i;ix.push(k-N-2,k-N-1,k-1,k-1,k-N-1,k)}}}const G=new THREE.BufferGeometry;G.setAttribute('position',new THREE.Float32BufferAttribute(p,3));G.setIndex(ix);G.computeVertexNormals();return G})();
const heart=s=>{const TV='varying vec3 n,e,o_;varying vec2 u_;void main(){u_=uv;vec4 w=modelMatrix*vec4(position,1.);n=normalize(mat3(modelMatrix)*normal);e=normalize(cameraPosition-w.xyz);o_=position;gl_Position=projectionMatrix*viewMatrix*w;}';
 const HU={pl:{value:0},t:{value:0}},h=new THREE.Mesh(heartG,new THREE.ShaderMaterial({side:2,uniforms:HU,vertexShader:TV,fragmentShader:'uniform float pl,t;varying vec3 n,e,o_;void main(){vec3 N=normalize(n);if(dot(N,e)<0.)N=-N;float c=max(dot(N,e),0.),f=1.-c;vec3 R=reflect(-e,N);vec3 k=mix(vec3(.05,.22,.95),vec3(.16,.62,1.5),.5+.5*o_.y);k*=.75+.65*pl;k+=vec3(.55,.85,1.5)*pow(f,2.2)*1.25;k+=vec3(.9,1.1,1.5)*exp(-dot(o_.xy,o_.xy)*3.2)*(.16+.45*pl);k+=vec3(1.7)*smoothstep(.93,.985,dot(R,normalize(vec3(-.45,.75,.55))))+vec3(1.3,.8,.6)*.8*smoothstep(.88,.98,dot(R,normalize(vec3(.8,.1,.4))));gl_FragColor=vec4(k,1.);}'}));h.renderOrder=7;s.add(h);const hh=halo(s,0,0,0,1,'#4a9cff',0);
 // the line of light it leaves behind
 const ta=4.56,tb=6.40,N=260,P=[...Array(N+1)].map((_,i)=>HP(ta+(tb-ta)*i/N)),len=[0];for(let i=1;i<=N;i++)len.push(len[i-1]+P[i].distanceTo(P[i-1]));const Ln=len[N],crv=new THREE.CatmullRomCurve3(P,false,'centripetal');crv.arcLengthDivisions=900;const cu=t=>{const x=clamp((t-ta)/(tb-ta))*N,i=Math.min(N-1,x|0);return lerp(len[i],len[i+1],x-i)/Ln};
 const TU={h:{value:0},l:{value:0},t:{value:0}},tube=(r,core)=>{const m=new THREE.Mesh(new THREE.TubeGeometry(crv,420,r,14,false),new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:TU,vertexShader:TV,fragmentShader:`uniform float h,l,t;varying vec3 n,e,o_;varying vec2 u_;void main(){float a=step(u_.x,h)*smoothstep(l,h+.0001,u_.x);if(a<=.002)discard;float c=max(dot(normalize(n),e),0.);${core?'vec3 k=mix(vec3(.30,.66,1.6),vec3(1.1,1.25,1.5),pow(a,3.))*(.5+.8*a);gl_FragColor=vec4(k,a*smoothstep(.0,.5,c));':'gl_FragColor=vec4(vec3(.16,.46,1.5)*pow(c,3.2)*a*a*.85,a);'}}`}));m.renderOrder=5;m.frustumCulled=false;s.add(m);return m},t1=tube(.016,1),t2=tube(.085,0);
 // sparks it loses on the way
 inst(s,new THREE.IcosahedronGeometry(1,1),new THREE.MeshBasicMaterial({color:new THREE.Color(1.0,1.5,2.4),transparent:true,opacity:.9,fog:false}),['#fff'],170,(i,t,O,q)=>{const b=4.62+1.85*q[0],a=t-b;if(a<0||a>1.05)return false;const c=HP(b),g=a*a*.55;O.position.set(c.x+(q[1]-.5)*(.12+1.0*a),c.y+(q[2]-.5)*(.12+.8*a)-g+.15*a,c.z+(q[3]-.5)*(.12+1.0*a));O.scale.setScalar((.005+.013*q[4]*q[4])*(1-a/1.05))},{seed:21});
 // the words, written by the same light, above them
 const d=4.0,k=KP(d),G=new THREE.Group();s.add(G);const out=[],wr=(str,x0,y,z,t0,t1)=>{const S=script(str,.085),Pp=[];for(const q0 of S.S){const q=smooth(q0);q.forEach((v,j)=>{const p=on=>Pp.push({p:V3((x0+v[0]*z-540)*k,(960-y+v[1]*z)*k,0),w:k*6.0,on});if(!j)p(0);p(1);if(j===q.length-1)p(0)})}const m=lightLine(G,Pp,V3(0,0,1),{gold:[.16,.46,1.5],hot:[.90,.98,1.25],gain:1.25});m.renderOrder=9;out.push(t=>{const u=clamp((t-t0)/(t1-t0));m.visible=u>0;m.userData.U.t.value=t;m.userData.U.h.value=m.userData.L*(u>=1?1.6:u);m.userData.U.l.value=-1+(m.userData.L+1.6)*ez((t-7.62)/.34)});const o=new THREE.Object3D;o.position.set((x0+S.w*z/2-540)*k,(960-y)*k,0);o.userData={t:t0,w:S.w*z*k,probe:{str,a:t1,b:7.6,h:.7*z*k}};G.add(o)};
 const z=190,wd=q=>script(q,.085).w*z,g=70,X1=540-(wd('dil')+g+wd('ye'))/2;wr('dil',X1,392,z,W.dil-.03,W.dil+.46);wr('ye',X1+wd('dil')+g,392,z,W.ye-.03,W.ye+.36);wr('sambhal',540-wd('sambhal')/2,566,z,W.sambhal-.03,W.sambhal+.92);wr('jaaye',540-wd('jaaye')/2,728,z,W.jaaye-.26,W.jaaye+.08);
 const pv=V3();return t=>{G.visible=t>4.4&&t<8.1;if(G.visible){carry(G,t,6.0,d,.05,.40);out.forEach(f=>f(t))}
  const p=HP(t),v=HP(t+.03).sub(HP(t-.03)),pl=pulse(t);h.visible=t>4.50&&t<7.88;if(h.visible){HU.pl.value=Math.min(1.2,pl);HU.t.value=t;h.position.copy(p);h.scale.setScalar(HS(t)*(1+.13*Math.min(1.2,pl)));const fly=clamp(v.length()/.10)*(1-ss(6.1,6.4,t)),c=C4(t).p;h.lookAt(c[0],lerp(c[1],p.y,.6),c[2]);h.rotateZ(clamp(-(v.x*Math.cos(AZ(t)*D)*-1+v.z*Math.sin(AZ(t)*D))*4,-.55,.55)*fly+.10*Math.sin(t*9)*(1-ss(6.4,7.0,t)));h.rotateY(.35*Math.sin(t*2.2))}
  hh.position.copy(p);hh.scale.setScalar(HS(t)*lerp(6.4,8.0,Math.min(1,pl)));hh.material.opacity=h.visible?(.30+.30*Math.min(1,pl)):0;hh.visible=h.visible;
  const hd=cu(t);TU.h.value=hd;TU.l.value=t>tb?lerp(cu(tb-.62),1.001,clamp((t-tb)/.55)):cu(t-.62)-.002;t1.visible=t2.visible=t>ta&&t<tb+.55}};
// ---- the two of them. arms wide and laughing; he takes her hand; then four hands hold the heart
const pose=(a,b,w,t)=>{const fl=Math.sin(t*2.1)*.05,st=ez((t-2.28)/.62),cu=ez((t-5.70)/.52),hm=ez((t-7.46)/.40),up=1-ez((t-.5)/1.2);
 const L=(p,q,k)=>p.map((v,i)=>lerp(v,q[i],k)),sw=Math.sin(t*1.35);
 a.userData.pose(t,{face:t<2.1?'happy':t<3.4?'shy':t<4.5?'happy':t<5.0?'open':t<6.2?'open':t<7.6?'smile':'shy',armL:L([.12,1.50+fl,.1],[-.9,.15,.9],cu),armR:L([.05,1.62+fl,.05],[-.9,.15,.9],cu),tilt:.05*sw+lerp(0,-.10,st)*(1-cu),wind:1.2+.25*Math.sin(t*3.1),headY:lerp(lerp(-.10,-.42,st),0,cu)+.10*Math.sin(t*2.4)*ss(4.6,4.9,t)*(1-cu),headX:lerp(lerp(-.20*up-.06,-.06,st),.20,cu),twist:.07*sw});
 b.userData.pose(t,{face:t<2.3?'happy':t<4.5?'smile':t<6.2?'open':'smile',armL:[-.8,.1,1.2],armR:[-.8,.1,1.2],tilt:.10+.03*sw,headX:lerp(-.06,.12,cu),headY:lerp(.10,.40,st)*(1-cu*.5),lean:.05,wind:.9,twist:.06*sw});
 a.userData.veil??=(()=>{const L=[];a.traverse(m=>{if(m.isMesh&&m.geometry.type==='PlaneGeometry'&&m.material.transparent&&m.material.side===2&&m.material.opacity===.78)L.push(m)});return L})();for(const m of a.userData.veil){m.material.opacity=.78*(1-cu);m.visible=cu<.99}
 a.updateWorldMatrix(true,true);b.updateWorldMatrix(true,true);
 if(cu>0){const p=PALM.clone().lerp(G0,hm*.55),z=.012*Math.sin(t*3),X=i=>a.userData.arms[i].h.getWorldPosition(V3()).x,m=X(1)<X(0)?1:0;reach(a,m,V3(p.x-.088,p.y-.145+z,p.z+.075),cu);reach(a,1-m,V3(p.x+.088,p.y-.145+z,p.z+.075),cu);a.updateWorldMatrix(true,true)}
 const ws=[a.localToWorld(V3(-.16,.74,.10)),a.localToWorld(V3(.20,.74,-.02))],h1=a.userData.hand[1].getWorldPosition(V3()),h0=a.userData.hand[0].getWorldPosition(V3());
 b.userData.near=[h0,h1];const dd=b.position.x<a.position.x;
 // her hand on his side: out on the wind first, later under the heart
 const side=h0.x<h1.x?h0:h1,T1=side.clone().add(V3(0,-.03,-.09)).lerp(V3(PALM.x-.15,PALM.y-.235,PALM.z+.03),cu);
 reach(b,1,ws[0].lerp(T1,Math.max(st,cu)),1);reach(b,0,ws[1],1)};
const c5=C4(7.50),DIVE4=zoomKeys({t:7.50,A:GEM,r:c5.p.map((v,i)=>v-GEM[i]),l:c5.l,f:46,lk:k=>Math.pow(k,.9)},{t:INTO.b,A:GEM,r:GG.p.map((v,i)=>v-GEM[i]),l:GEM,f:48},22,u=>ez(Math.pow(u,1.10))).concat([[9,GG.p,GG.l,48]]);
export const front4=bow('bow',-.2,9,{wt:t=>t,envs:[[.10,HI],[.24,HI],[.55,CLK],[3.8,CLK],[5.3,HUSH],[9,HUSH]],pose,heart,sea:{foam:dialTex(),rect:[0,0,WM,WM],dial:{ship:shipTex(),size:WS,a:RI,b:0}},
 keys:[...keys(-.05,7.45,p=>p),...DIVE4],x:{minSub:t=>t<.85?6:4,maxSub:t=>t<.85?28:t<7.4?10:14},
 after:(t,cam,{jh,jl,rw,RU,pl})=>{const p=HP(t);if(t>4.5&&t<7.86){jh.position.copy(p);jh.material.opacity*=.25;jl.position.copy(p).add(V3(cam.position.x-p.x,0,cam.position.z-p.z).setLength(.42).add(V3(0,.22,0)));jl.intensity=lerp(1.5+1.6*Math.min(1.2,pl),.55+.5*Math.min(1.2,pl),ss(5.8,6.3,t));jl.distance=4.2}rw.visible=false},
 build:(s,{S,fill})=>{const U=S.userData.U,far=titanic({from:-134.5,to:-70.01,lit:.6,stay:0}),g1=glowDisc(s,0,0,RM*1.12,'#ffa040',.95,.35),g2=glowDisc(s,...(p=>[p[0],p[2]])(rot([RM*.5,0,-RM*.75],-RI,1)),RM*2.1,'#ff7a4a',.34,.4),gt=gutter(s),w=wish(s);s.add(far);
  const c0=new THREE.Color('#1a5a86'),c1=new THREE.Color('#1b4680'),c2=new THREE.Color('#34507e'),A0=119*D,v0=V3(...rot([.35,.8,-.45],-RI,1)),v1=V3(.8,.35,.5).normalize(),v2=V3(Math.sin(A0),.10,Math.cos(A0)).normalize(),fl=new THREE.PointLight('#ffe0cc',0,11,1.3);s.add(fl);
  return(t,cam)=>{const a=ss(.18,.46,t),b=ss(1.2,3.0,t);U.sw.value=-9;U.wv.value=1-ss(.30,.60,t);U.fo.value=1-ss(.33,.56,t);U.deep.value.copy(c0).lerp(c1,a).lerp(c2,b);U.sd.value.copy(v0).lerp(v1,a).lerp(v2,b).normalize();U.sp.value=lerp(lerp(1.5,4,a),5,b);U.ld.value=lerp(230,46,ss(.20,.50,t));U.mr.value=lerp(.12,.9,ss(.2,.6,t));
   const g=1-ss(.20,.44,t);g1(g);g2(g);far.visible=t<1.6;gt.visible=true;fl.intensity=8*ss(.40,.70,t)*(1-ss(4.2,5.2,t));const c=C4(t).p;fl.position.set(lerp(HD[0],c[0],.6),RY+2.4,lerp(HD[2],c[2],.6));w(t,cam)}}});
