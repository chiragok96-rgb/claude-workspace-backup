// RAJAHANSI - one connected world, one camera, no cuts. Sets come from sets.js and stand side by side; the camera travels through them.
import {THREE,Bag,glow,gloss,mat,rng,swarm,clamp,lerp,house,blk,tree,PI,TAU,V,she,he,S0,S0L,lamp,fill,put,grp,orb,gold,heart,tubeG,leafG,sm,green,paan,flame,puff,inst,paint,fat,at,caps,mist,pts} from './kit.js';import ST,{LEAF,wood,G2} from './sets.js';
const DUR=23,PL=(x,y,z,c)=>new THREE.Plane(new THREE.Vector3(x,y,z),c),clip=(o,pl)=>o.traverse(q=>{for(const m of[].concat(q.material||[])){m.clippingPlanes=pl;m.clipShadows=true}});
const back=u=>{u=clamp(u);const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)},pop=(t,a,d=.22)=>t<a?0:back((t-a)/d),mix3=(a,b,u)=>a.map((q,i)=>lerp(q,b[i],u));
const curve=(K,t)=>{if(t<=K[0][0])return K[0].slice(1);for(let i=1;i<K.length;i++)if(t<=K[i][0]){const u=sm(0,1,(t-K[i-1][0])/(K[i][0]-K[i-1][0]));return mix3(K[i-1].slice(1),K[i].slice(1),u)}return K.at(-1).slice(1)};
let NOW=0;const blink=(t,s)=>{const d=((t+s)%2.7)-.1;return Math.abs(d)<.085?1-Math.abs(d)/.085:0};
// every figure stays alive: breath, sway on the beat, blinks. ud.mod(p,t) can change the pose
const BEAT=60/106,alive=(a,s=0)=>{const o=a.userData.pose;a.userData.pose=(_,p={})=>{const t=NOW,b=Math.sin(t/BEAT*PI+s),f={...(p.f||{})};if(!f.happy){const k=blink(t,s*1.7+.6);f.lidL=Math.max(f.lidL||0,k);f.lidR=Math.max(f.lidR||0,k)}let q={...p,f,tilt:(p.tilt||0)+.045*b,hipX:(p.hipX||0)+.014*b,headY:(p.headY||0)+.03*Math.sin(t*1.3+s)};if(a.userData.mod)q=a.userData.mod(q,t)||q;return o(t,q)};return a};

// ---------- where every set stands
const O={town:[0,0,0],s:[0,.45,0],bed:[6.2,4.0,-1.5],win:[6.2,6.6,-6.5],mir:[6.56,6.41,-11.3],cage:[13.2,6.41,-13.7],heart:[18.4,6.42,-13.7],steps:[25.0,5.01,-13.7],fire:[32.4,6.42,-13.7],sky:[32.4,15.0,-15],rain:[32.4,21.8,-15]};
const C=(t,o,p,l,fov=44,roll=0)=>({t,p:p.map((v,i)=>v+O[o][i]),l:l.map((v,i)=>v+O[o][i]),fov,roll});
const keys=[
 C(0,'s',[-2.6,27,15],[-.2,0,-2.4],50,.10),C(.16,'s',[-2.0,22.5,12.8],[-.15,0,-1.9],50,.07),C(.36,'s',[-.8,10.5,7.6],[-.05,.5,-.4],49,.03),C(.54,'s',[-.06,3.3,3.0],[0,.93,.42],47),C(.68,'s',[0,2.62,2.26],[0,1.02,.42],46),
 C(1.44,'s',[0,2.52,2.22],[0,1.0,.44],46),C(1.82,'s',[0,2.15,4.1],[0,.84,.72],45),C(2.18,'s',[0,1.62,6.2],[0,.88,.35],44),C(2.62,'s',[.02,1.70,6.6],[0,.96,.35],44),
 C(3.22,'s',[.12,3.0,8.7],[.03,2.88,.6],44),C(4.72,'s',[.20,3.1,8.4],[.12,3.0,.6],44),
 C(5.50,'bed',[0,6.0,5.3],[0,.2,.36],41),C(7.02,'bed',[.0,5.75,5.05],[0,.2,.36],41),
 C(7.74,'win',[-.22,1.58,6.3],[0,1.44,0],42),C(9.14,'win',[-.16,1.62,5.85],[.0,1.48,0],42),C(9.50,'win',[.08,1.84,1.5],[.2,1.86,-6],46),
 C(9.92,'mir',[0,1.86,4.40],[0,1.80,0],52),C(10.98,'mir',[.02,1.88,4.15],[0,1.82,0],52),
 C(11.40,'cage',[.0,1.95,6.9],[.05,1.45,0],44),C(12.10,'cage',[.12,1.95,6.6],[.07,1.47,0],44),
 C(12.46,'heart',[-.05,2.05,6.7],[0,1.76,0],44),C(13.56,'heart',[.08,2.05,6.4],[.02,1.78,0],44),
 C(14.06,'steps',[-.12,2.45,7.25],[-.06,1.52,0],42),C(16.34,'steps',[.10,2.5,6.85],[.05,1.46,0],42),
 C(16.76,'fire',[-.05,3.1,7.1],[0,.98,0],43),C(18.08,'fire',[.06,3.1,6.8],[0,1.02,0],43),
 C(18.66,'sky',[-.05,1.75,6.7],[0,1.98,0],44),C(20.86,'sky',[.10,1.9,6.35],[.0,2.02,0],44),
 C(21.20,'rain',[-.05,1.70,6.9],[0,1.86,0],44),C(22.50,'rain',[.04,1.75,6.5],[0,1.90,0],44),C(23.05,'rain',[.0,3.0,2.9],[0,3.12,0],46)];

// ---------- light and sky travel with the camera
const E=(t,k,o={})=>{const q=typeof k==='number'?ST.takes[k]:k,L=q.look;return{t,top:q.sky.top,mid:q.sky.mid,low:q.sky.low,midAt:q.sky.midAt||.3,stars:q.sky.stars||0,fog:q.fog[0],near:q.fog[1],far:q.fog[2],sun:q.sun.color,sunP:q.sun.power,dir:q.sun.dir,amb:q.ambient[0],ground:q.ambient[1],ambP:q.ambient[2],size:q.sun.size,bloom:L.bloom,exp:L.exposure,sat:L.sat,con:L.contrast,vig:L.vig,...o}};
const AIR=E(0,1,{top:'#1a2450',mid:'#6a4468',low:'#d8845a',fog:'#6a4a6a',near:26,far:78,sunP:2.3,ambP:1.0,size:26,dir:[-.6,.75,.45]});
const env=[AIR,{...AIR,t:.22},E(.66,1,{sunP:1.7,size:7,near:16,far:60,dir:[-.6,.75,.45],ambP:.9,bloom:.4}),E(1.5,1,{sunP:1.8,size:7,near:16,far:60,dir:[-.6,.7,.6],ambP:.85,bloom:.4}),E(2.6,1,{near:16,far:60}),E(3.3,2,{near:16,far:60,size:8}),E(4.8,2,{near:16,far:60,size:8}),E(5.5,3),E(7.1,3),E(7.74,4,{sunP:1.4}),E(9.1,4,{sunP:1.4}),E(9.9,5),E(11.0,5),E(11.4,6),E(12.12,6),E(12.45,7),E(13.6,7),E(14.05,8),E(16.35,8),E(16.75,9),E(18.1,9),E(18.65,10),E(20.88,10),E(21.2,11),E(22.74,11),{...AIR,t:23.0},{...AIR,t:23.2}];

// ---------- the town seen from the air, and the paan stall
function town(g){const b=new Bag(1,blk()),l=new Bag(2,glow()),R=rng(77);
  for(let x=-22;x<=22;x++)for(let z=-7;z<=16;z++)b.add(x*1.5,-.15,z*1.5+3,1.5,.3,1.5,Math.abs(x)<3&&z>-6||z===1||z===-3?['#8a5f58','#7e5550','#946a60'][(R()*3)|0]:['#4a5a44','#425240','#546448'][(R()*3)|0]);
  const spots=[[-7,1],[-13,2],[-7,8],[-14,9],[-8,15],[7.5,9],[14,8],[8,15.5],[15,1],[21,3],[-20,3],[-21,11],[21,12],[14,16],[-15,16.5],[-7.5,-4.6],[-14,-4.6],[14.5,-4.8],[21,-4.6],[-21,-4.8]];for(const[x,z]of spots)house(b,l,R,x+(R()-.5),0,z,4+((R()*2)|0),3.6+R(),3.4+R()*2.4,{lit:1.0,flat:R()<.45});
  for(const[x,z]of[[-4,5],[4.6,5.5],[-10.6,5],[10.8,5],[-4.2,12],[4.4,13],[17.6,6],[-17.5,7]])tree(b,R,x,0,z,1.8,1.3,[['#c86a86','#d8809a','#b85a78'],['#c8862e','#d69a44','#b87624']][(R()*2)|0]);
  for(const x of[-2.6,2.6])for(let i=0;i<7;i++){b.add(x,.7,-1+i*2.2,.10,1.4,.10,'#4a2a1e');l.add(x,1.5,-1+i*2.2,.22,.26,.22,'#ffc060',{g:1.7})}
  // the river with floating lamps
  for(let i=0;i<150;i++)l.add((R()-.5)*60,.0,-13-R()*22,.16,.10,.16,'#ffb040',{g:1.9});for(let i=0;i<5;i++){const x=-18+i*9+R()*3,z=-17-R()*10;b.add(x,.15,z,2.4,.3,.7,'#5a3422');b.add(x,.55,z,1.0,.5,.6,'#b84a3a');l.add(x+1.1,.6,z,.14,.2,.14,'#ffd070',{g:1.8})}
  g.add(b.build(),l.build(false));const w=put(g,new THREE.PlaneGeometry(120,46),gloss({color:'#183a5c',roughness:.18,clearcoat:1,envMapIntensity:.35}),0,-.12,-34,1,[-PI/2,0,0]);w.castShadow=false;return null}

function stall(s){const g=new Bag(1,blk()),l=new Bag(2,glow()),R=rng(6),w1='#5a2c1c',w2='#6e3a24';
  for(let x=-7;x<=7;x++)for(let y=-5;y<3;y++)g.add(x*.25,.10+y*.25,.68,.25,.25,1.0,[w1,w2,'#64331f'][(R()*3)|0]);g.add(0,.80,.64,3.9,.10,1.22,'#8a4a28');g.add(0,.86,1.24,3.9,.05,.05,'#d9a03c');
  for(const x of[-1.45,1.45])g.add(x,1.9,1.10,.12,2.2,.12,w1);for(let i=-8;i<=8;i++){const c=i&1?'#e9d9bc':'#8f1f30';g.add(i*.22,3.02,.62,.22,.12,1.7,c);g.add(i*.22,2.90,1.46,.22,.24,.05,c)}
  for(let i=0;i<6;i++)for(let x=-14;x<=14;x++)g.add(x,-.4+i*.35-.35*0,-6-i*.8,1,.7,1,['#8a5a5a','#7c4f52','#966464'][(R()*3)|0]);for(const[x,h,c]of[[-5.2,4,'#a04a4a'],[-2.4,3,'#b8703c'],[2.8,3.4,'#a04a4a'],[5.6,4.4,'#b8703c']]){for(let i=0;i<h*2;i++){const w=2.0*(1-i/(h*2))+.25;g.add(x,1.9+i*.5,-11,w,.5,w,c)}l.add(x,2.1+h,-11,.16,.4,.16,'#ffe08a')}
  for(let i=0;i<44;i++)l.add((R()-.5)*24,-.02+((R()*6)|0)*.35,-5.4-R()*4,.07,.12,.07,'#ffb850',{g:1.8});for(const x of[-1.12,1.12])l.add(x,2.50,1.25,.13,.20,.13,'#ffc860',{g:1.6});s.add(g.build(),l.build(false));
  const lf=leafG(.35);for(let i=0;i<13;i++)put(s,lf,green(i&1?'#22703a':'#2f8a44'),-1.44+i*.24,2.72,1.50,[.11,.15,.12],[0,0,PI+(i&1?.12:-.12)]);
  const br=gold();for(const[x,k,c]of[[-1.02,.15,'#fffdf6'],[1.02,.15,'#a81c28']]){put(s,new THREE.SphereGeometry(1,32,16,0,TAU,PI*.5,PI*.5),br,x,1.03,.80,[k*1.3,k,k*1.3]);put(s,S0,gloss({color:c,roughness:.3}),x,1.02,.80,[k*1.15,k*.42,k*1.15])}
  fill(s,-.2,2.2,3.2,2.6);const la=lamp(s,0,2.5,1.0,'#ffb860',4,5);lamp(s,0,.9,2.2,'#ffd090',1.6,2.4);
  // the painted board, and blank covers that are wiped away as each word is sung
  const bd=ST.takes[1],tmp=new THREE.Group();return{la,br}}

const SETS=[];const set=(o,t0,t1,build)=>SETS.push({o,t0,t1,build});
set('town',-1,5.6,town);
set('s',-1,5.7,s=>{const {br}=stall(s),a=alive(she());a.position.set(0,.30,-.26);s.add(a);
  // the leaf on her counter
  const LG=grp(s,0,.868,.60),k0=.345;LG.scale.setScalar(k0);const L=grp(LG,0,0,-.10);L.rotation.set(-PI/2,0,PI-.06);L.scale.set(1.86,1.80,.42);put(L,leafG(.16),gloss({map:LEAF,roughness:.34,clearcoat:.9,clearcoatRoughness:.2,side:2,envMapIntensity:.5}));const vn=gloss({color:'#6fbf62',roughness:.35,envMapIntensity:.4}),zz=(x,y)=>.16*x*x-.10*y*y+.004;put(L,tubeG([...Array(9)].map((_,i)=>{const y=-.72+i*.2;return V(0,y,zz(0,y))}),.010),vn);for(const sd of[-1,1])for(let i=0;i<5;i++){const y0=-.62+i*.28;put(L,tubeG([0,.33,.66,1].map(u=>{const x=sd*u*(.60-.10*i),y=y0+u*.30;return V(x,y,zz(x,y))}),.0045),vn)}put(L,tubeG([V(0,-.72,-.04),V(.04,-.95,-.02),V(.12,-1.12,.1)],.020),vn);
  const lime=()=>gloss({color:'#fffdf4',roughness:.28,clearcoat:.8,envMapIntensity:.35,emissive:'#fff',emissiveIntensity:.16}),W=[['SE',.72,0,-.86,.66,.92],['CHUNA',2.24,0,-.06,.96,1.24],['LAGA',1.56,0,.70,1.28,1.50]].map(([w,wd,x,z,t0,t1])=>{const o=at(LG,fat(w,{w:wd,depth:.02,bev:.085,m:lime(),track:.085}),x,.05,z,[-PI/2,0,0]),pl=PL(-1,0,0,-9);clip(o,[pl]);return{o,pl,x0:(x-wd/2-.08)*k0,x1:(x+wd/2+.08)*k0,z:(z-.25)*k0+.60,t0,t1}});
  const SP=put(s,new THREE.CylinderGeometry(.011,.013,1,14),br),tip=put(s,S0,br,0,0,0,[.030,.010,.022]),dab=put(s,S0,lime(),0,0,0,[.026,.014,.022]),tp=t=>{let q=[-.12,.40];for(let i=0;i<3;i++){const w=W[i];if(t>=w.t1){q=[w.x1,w.z];continue}const p0=i?[W[i-1].x1,W[i-1].z]:[-.05,.36],ts=i?W[i-1].t1:.2;if(t>=w.t0)return[lerp(w.x0,w.x1,sm(0,1,(t-w.t0)/(w.t1-w.t0))),w.z,0];const u=sm(0,1,(t-ts)/(w.t0-ts));return[lerp(p0[0],w.x0,u),lerp(p0[1],w.z,u),Math.sin(u*PI)*.10]}return[...q,sm(1.52,1.72,t)*.5]};
  // board
  const mkB=t=>{const c=paint(2048,1000,(g,W,H)=>{const R=rng(9);let q=g.createLinearGradient(0,0,0,H);q.addColorStop(0,'#1d6b38');q.addColorStop(1,'#0d4022');g.fillStyle=q;g.fillRect(0,0,W,H);const rr=(m,lw,c)=>{g.strokeStyle=c;g.lineWidth=lw;g.beginPath();g.roundRect(m,m,W-2*m,H-2*m,50);g.stroke()};rr(36,18,'#d9a840');rr(66,5,'#c2402f');const pw=(w,y,px,sp)=>{for(let i=22;i>0;i--)caps(g,w,W/2+i*.9,y+i,px,{fill:i>18?'#04211d':'#a32a1c',sp});caps(g,w,W/2,y,px,{fill:'#f8e8c4',stroke:'#f8e8c4',lw:10,sp})};if(t){pw('BANARASI',480,350,14);pw('PANA',850,330,40)}
    for(const sd of[-1,1]){g.save();g.translate(W/2+sd*690,740);g.scale(sd,1);g.rotate(-.2);g.fillStyle='#7cc46c';g.beginPath();g.moveTo(-120,0);g.bezierCurveTo(-60,-130,110,-110,170,0);g.bezierCurveTo(110,110,-60,130,-120,0);g.fill();g.strokeStyle='#0e4a40';g.lineWidth=7;g.beginPath();g.moveTo(-120,0);g.lineTo(150,0);for(const u of[-60,0,60]){g.moveTo(u,0);g.lineTo(u+46,-56);g.moveTo(u,0);g.lineTo(u+46,56)}g.stroke();g.restore()}for(let i=0;i<1500;i++){g.fillStyle='rgba(8,40,34,'+R()*.35+')';g.fillRect(R()*W,R()*H,2+R()*26,1+R()*2)}});return gloss({map:c,roughness:.45,clearcoat:.35,envMapIntensity:.25})};
  put(s,new THREE.BoxGeometry(2.14,1.04,.05),gloss({color:'#0a3a30',roughness:.5}),0,.24,1.22);put(s,new THREE.PlaneGeometry(2.12,1.02),mkB(0),0,.24,1.248);const b1=mkB(1),b2=b1.clone(),e1=PL(-1,0,0,-9),e2=PL(-1,0,0,-9);b1.clippingPlanes=[e1,PL(0,1,0,-.685)];b2.clippingPlanes=[e2,PL(0,-1,0,.685)];for(const m of[b1,b2])put(s,new THREE.PlaneGeometry(2.12,1.02),m,0,.24,1.2505).castShadow=false;for(const x of[-1.02,1.02])for(const y of[-.22,.70])put(s,S0,br,x,y,1.255,.018);
  const PN=paan(s,0,1.24,.62,.17,[-.25,0,.06]),tray=put(s,new THREE.CylinderGeometry(.24,.20,.03,48),br,0,1.04,.60);
  const h0=[[.24,.12,.18],[.13,.10,.46],{dir:[-.5,.25,.8],palm:[0,1,.1]}],vq=new THREE.Vector3,vt=new THREE.Vector3,up=V(0,1,0);
  a.userData.mod=(p,t)=>{const w=1-sm(1.55,1.95,t),q=tp(t);return{...p,lean:lerp(.10,.30,w),headX:lerp(.02,-.06,w),tilt:p.tilt+.08,f:{...p.f,smile:1,brow:.3,gy:-.55*w,gx:q[0]*1.2*w},armR:[[.24,.12,.18],[lerp(.13,.12+q[0]*.45,w),lerp(.10,.15+(q[2]||0)*.4,w),lerp(.46,.40+(q[1]-.4)*.3,w)],w>.5?{dir:[-.1,-.35,.8]}:h0[2]],armL:[[.24,.12,.18],[lerp(.13,.20,w),lerp(.10,.06,w),lerp(.46,.34,w)],w>.5?{dir:[0,-.2,.8]}:h0[2]],tail:.7}};
  return t=>{a.userData.pose(t,{});s.updateMatrixWorld(true);for(const w of W){const u=(t-w.t0)/(w.t1-w.t0);w.o.visible=u>0;w.pl.constant=lerp(w.x0,w.x1,sm(0,1,u))}
    const q=tp(t),hd=a.userData.mod({tilt:0,f:{}},t).armR[1];vq.set(hd[0],hd[1]-.01,hd[2]+.03);a.userData.parts.body.localToWorld(vq);vq.y-=O.s[1];vt.set(q[0]+.015,.90+(q[2]||0),q[1]+.03);const on=t<1.95;for(const m of[SP,tip,dab])m.visible=on;tip.position.copy(vt);dab.position.copy(vt).setY(vt.y+.004);const d=vq.clone().sub(vt),n=d.length();SP.position.copy(vt).addScaledVector(d,.56);SP.scale.set(1,n*1.12,1);SP.quaternion.setFromUnitVectors(up,d.divideScalar(n));
    e1.constant=lerp(-1.05,1.08,clamp((t-1.56)/.50));e2.constant=lerp(-.62,.66,clamp((t-2.12)/.30));
    // the leaf folds into the paan
    const f=sm(1.98,2.30,t);LG.visible=f<1;LG.scale.set(k0*(1-f*.72),k0*(1+f*1.2),k0*(1-f*.70));LG.rotation.z=f*1.1;LG.position.set(0,.868+f*.34,.60);const p=pop(t,2.20,.26);PN.visible=tray.visible=p>.01;PN.scale.setScalar(.17*Math.max(.01,p));tray.scale.setScalar(Math.max(.01,Math.min(1,p)));const by=.012*Math.sin(t*5);PN.position.y=1.24+by;tray.position.y=1.04+by}});

// scent: the smoke leaves the paan, climbs past the roof and writes the word; he is lifted by it
const HIMK=[[2.5,-3.0,.7,1.5],[3.0,-2.1,1.4,1.5],[3.6,-1.22,2.12,1.5],[4.2,-1.12,2.26,1.5],[4.72,-1.02,2.36,1.5]];
let FLY;set('s',2.35,5.75,s=>{const R=rng(3),cu=new THREE.CatmullRomCurve3([V(0,1.36,.72),V(.42,1.85,1.35),V(.10,2.5,1.85),V(.9,2.95,1.9),V(1.62,3.5,1.6),V(.2,4.05,1.3),V(-1.45,4.15,1.1),V(-1.38,4.6,1.02)]),N=2600,sp=[];for(let i=0;i<N;i++){const u=i/N,p=cu.getPoint(u),w=.015+u*.05;sp.push([p.x+(R()-.5)*w*2,p.y+(R()-.5)*w,p.z+(R()-.5)*w])}const s1=mist(s,sp,.14,'#ffb98a',.15),s2=mist(s,sp.filter((_,i)=>i%3==0),.05,'#fff0d0',.4);
  const mk=(w,W,x,y,st)=>{const Q=pts(w,'en',st,5,.9),k=W/Q.w,L=Q.map(([X,Y,a])=>[x+X*k,y+Y*k+.04*Math.sin(X*2.2),1.0+(a-.5)*.08]);const m=[mist(s,L,.10,'#ffcf9a',.22),mist(s,L.filter((_,i)=>i%3==0),.045,'#fff0d0',.5)],wp=[];L.forEach(([X,Y],i)=>{if(i%9)return;for(let j=1;j<7;j++)wp.push([X+Math.sin(j*.8+X*3)*.03*j,Y+j*.05+.04,.98])});m.push(mist(s,wp,.15,'#ff9a8a',.05));const pl=PL(-1,0,0,-9);m.forEach(q=>q.material.clippingPlanes=[pl]);return{m,pl,x0:x-W/2-.1,x1:x+W/2+.1}};const w0=mk('TA',.58,0,4.98,.034),w1=mk('MAHAKA RE',2.75,.02,4.38,.020);
  const h=alive(he(),1.1);s.add(h);FLY=h;const H=grp(s),ht=heart(H,0,0,0,.24,[0,.1,-.12]);const tg=n=>paint(900,620,(g,W,Y)=>{g.fillStyle='#efdcb4';g.beginPath();g.moveTo(130,20);g.lineTo(W-130,20);g.lineTo(W-20,130);g.lineTo(W-20,Y-20);g.lineTo(20,Y-20);g.lineTo(20,130);g.closePath();g.fill();g.strokeStyle='#a8322a';g.lineWidth=9;g.stroke();g.fillStyle='#5a2c1c';g.beginPath();g.arc(W/2,78,26,0,7);g.fill();if(n>0)caps(g,'KINI NEI',W/2,265,150,{fill:'#4a2418',sp:6});if(n>1)caps(g,'MANA',W/2,535,285,{fill:'#a8221c',sp:12})}),TX=[tg(1),tg(2)],K=grp(H,0,-.70,.12),tm=new THREE.MeshStandardMaterial({map:TX[0],transparent:true,alphaTest:.5,roughness:.8,side:2,emissive:'#fff',emissiveMap:TX[0],emissiveIntensity:.18});put(K,new THREE.PlaneGeometry(1.10,.757),tm);put(H,tubeG([V(0,-.40,.13),V(.03,-.30,.16),V(0,-.20,.10)],.008),gold());
  const qa=new THREE.Quaternion,qb=new THREE.Quaternion,eu=new THREE.Euler;h.userData.mod=p=>({...p,headX:-.22,f:{happy:1,smile:1},armR:[[.28,.26,.10],[.36,.30,.26],{dir:[.5,.2,.6]}],armL:[[.28,.26,.10],[.36,.30,.26],{dir:[.5,.2,.6]}]});
  return t=>{const c=Math.floor(N*clamp((t-2.5)/.72));s1.geometry.setDrawRange(0,c);s2.geometry.setDrawRange(0,c/3|0);const fade=1-sm(4.7,5.3,t);s1.material.opacity=.15*fade;s2.material.opacity=.4*fade;s1.position.x=s2.position.x=.02*Math.sin(t*2.1);
    for(const[w,a,b]of[[w0,2.94,3.10],[w1,3.18,3.80]]){w.pl.constant=lerp(w.x0,w.x1,clamp((t-a)/(b-a)));w.m.forEach((m,i)=>{m.position.y=.02*Math.sin(t*1.7+i)+sm(4.8,5.5,t)*.5;m.material.opacity=[.22,.5,.05][i]*fade})}
    // he floats up, then across the lane into his bed on the terrace
    const p=curve(HIMK,t),bob=.05*Math.sin(t*3.2);const end=[O.bed[0]-.02,O.bed[1]+.10-O.s[1],O.bed[2]+.62],u=sm(4.72,5.40,t);const q0=[p[0],p[1]+bob,p[2]];h.position.set(lerp(t>4.72?-1.02:q0[0],end[0],u),lerp(t>4.72?2.36:q0[1],end[1],u)+Math.sin(u*PI)*1.3,lerp(1.5,end[2],u));qa.setFromEuler(eu.set(-.1,.6,-.50+.06*Math.sin(t*2)));qb.setFromEuler(eu.set(-PI/2+.10,0,0));h.quaternion.slerpQuaternions(qa,qb,u);h.scale.setScalar(lerp(1.0,1.28,u));h.visible=t<5.40;h.userData.pose(t,{});
    const o=pop(t,3.84,.3),d=sm(4.78,5.25,t);H.visible=o>.01&&d<1;const hs=.05*Math.max(0,Math.sin((t-.3)/BEAT*TAU));H.position.set(lerp(lerp(-.9,.60,Math.min(1,o)),0,d),lerp(lerp(2.9,3.66,o),1.5,d)+.03*Math.sin(t*2.6),lerp(1.75,.9,d));H.scale.setScalar(Math.max(.01,o*(1-d*.9)));ht.scale.setScalar(.24*(1+hs));K.rotation.z=.10*Math.sin(t*3);const n=t<4.40?0:1;tm.map=tm.emissiveMap=TX[n];K.scale.setScalar(1+.18*(n?Math.max(0,1-(t-4.40)/.18):0))}});

// bed on the terrace
set('bed',4.4,8.1,s=>{const up=ST.takes[3].build(s),{a,b,q0,qw,RH,ND,hy}=s.userData.h,[X,Y,Z]=O.bed;alive(a,.4);alive(b,2);const ez=PL(0,0,1,9);clip(q0,[ez]);const P=[[5.80,6.18,-1.22,1.22,-9,.72],[6.22,6.46,-.62,.62,.72,1.22],[6.72,7.06,-1.0,1.05,1.22,9]].map(([t0,t1,x0,x1,z0,z1],i)=>{const pl=PL(-1,0,0,0);clip(qw[i],[pl,PL(0,0,1,-(Z+z0)),PL(0,0,-1,Z+z1)]);return{pl,t0,t1,x0,x1,z:[.42,.98,1.62][i]}});
  a.userData.mod=(p,t)=>({...p,headX:-.14,f:{...p.f,smile:1,gx:-.3}});const th=G2('#ffd27a',1.1);
  return t=>{up(t);b.visible=t>=5.40;RH[0].visible=t>5.26;RH[1].visible=t>5.52;RH[0].scale.setScalar(RH[0].userData.k*Math.max(.01,pop(t,5.26)));RH[1].scale.setScalar(RH[1].userData.k*Math.max(.01,pop(t,5.52)));const z=lerp(1.10,-9,0);ez.constant=-(Z+lerp(2.45,-1.2,sm(5.28,5.72,t)));
    let nx=-1.2,nz=.42;P.forEach((p,i)=>{const u=clamp((t-p.t0)/(p.t1-p.t0));p.pl.constant=X+lerp(p.x0-.12,p.x1+.12,u);qw[i].visible=u>0;if(u>0){nx=lerp(p.x0,p.x1,u);nz=p.z}else if(i&&t>P[i-1].t1){const v=sm(P[i-1].t1,p.t0,t);nx=lerp(P[i-1].x1,p.x0,v);nz=lerp(P[i-1].z,p.z,v)}else if(!i){nx=p.x0}});
    ND.visible=t>5.7;ND.position.set(nx-.54,.03*Math.abs(Math.sin(t*22)),nz-1.72);
    // she walks along the quilt behind her needle
    const ax=clamp(nx+.42,-1.0,1.12),az=nz+.10;a.position.set(lerp(1.15,ax,sm(5.6,5.8,t)),hy(ax,az)+.02,az);a.visible=t>5.3;a.scale.setScalar(.52*Math.max(.01,pop(t,5.45,.3)))}});

// her window
set('win',6.6,9.98,s=>{const up=ST.takes[4].build(s),{f1,f2,f3}=s.userData.h,a=alive(s.children.find(o=>o.userData.pose),.9);f3.position.set(0,.70,.70);const mo=s.children.find(o=>o.isMesh&&o.material.isMeshBasicMaterial&&o.geometry.type==='SphereGeometry');mo.visible=false;
  const wm=gloss({map:wood(400,900,'#6a3422','#42200f'),roughness:.5,clearcoat:.4,envMapIntensity:.3}),SH=[-1,1].map(d=>{const p=grp(s,d*.63,1.58,.30),m=put(p,new THREE.BoxGeometry(.61,1.62,.05),wm,-d*.305,0,0);for(const y of[-.4,.4])put(p,new THREE.BoxGeometry(.38,.50,.03),gold(),-d*.305,y,.025);return p}),f=[[f2,7.76,8.26],[f3,8.36,8.84],[f1,8.92,9.16]].map(([o,t0,t1])=>{const pl=PL(-1,0,0,0);clip(o,[pl]);const w=o.userData.w;return{o,pl,t0,t1,w}});
  const g=new Bag(1,blk());g.add(0,-1.9,-.1,7.2,2.2,.6,'#a8805f');s.add(g.build());
  return t=>{up(t);a.position.x=.02-1.35*sm(9.12,9.44,t);a.visible=t<9.5;const o=sm(7.62,8.12,t);SH.forEach((p,i)=>p.rotation.y=(i?1:-1)*o*1.95);for(const q of f){const u=clamp((t-q.t0)/(q.t1-q.t0));q.o.visible=u>0;q.pl.constant=O.win[0]-q.w/2-.04+(q.w+.1)*u}}});

// the moon behind her is really her round mirror: we go through the window to it
set('mir',7.2,11.75,s=>{const up=ST.takes[5].build(s),{Q,r,a,LK,K,mx,my}=s.userData.h,[X,Y]=O.mir;alive(a,.2);alive(r,.2);const mo=new THREE.Color('#ffedc0').multiplyScalar(1.12),mv=Q.material.color.clone(),px=PL(-1,0,0,X+.80);clip(r,[PL(0,1,0,-(Y+1.17)),px]);const ry=r.position.y;{const l=new Bag(2,glow());for(const sd of[-1,1])for(let i=0;i<9;i++)l.add(sd*2.57,3.0+.28*Math.pow((i%4-2)/2,2),-1+i*.5,.06,.11,.09,'#ffb850',{g:1.7});for(let i=0;i<7;i++)l.add(2.72,.6+i*.55,3.33,.10,.12,.06,'#ffb850',{g:1.7});s.add(l.build(false))}const W=[[9.50,9.68,-.62,-.28],[10.03,10.44,-.66,.62],[10.50,11.0,-.44,.42]].map(([t0,t1,x0,x1],i)=>{const pl=PL(-1,0,0,0);LK[i].material.clippingPlanes=[pl];return{pl,t0,t1,x0,x1}});
  r.userData.mod=(p,t)=>{const w=sm(10.62,10.74,t)*(1-sm(11.2,11.3,t));return{...p,f:{...p.f,lidR:Math.max(blink(t,.94),w),smile:1,open:.45*sm(9.5,9.55,t)*(1-sm(9.66,9.75,t))}}};
  return t=>{up(t);Q.material.color.copy(mo).lerp(mv,sm(9.42,9.86,t));const e=sm(9.36,9.90,t);a.position.x=lerp(2.5,.80,e);r.position.x=mx-.10;r.position.y=ry-1.55*(1-sm(9.40,9.84,t));r.visible=t>9.3;let y=1.62,x=mx+.55;W.forEach((w,i)=>{const u=clamp((t-w.t0)/(w.t1-w.t0));LK[i].visible=u>0;w.pl.constant=X+mx+lerp(w.x0,w.x1,u);if(u>0&&u<1){x=mx+lerp(w.x0,w.x1,u);y=[1.96,1.66,1.46][i]+.03*Math.sin(t*40)}});const on=t>9.45&&t<11.02;K.position.set(x+.05,y-.02,-.32);K.visible=on;K.rotation.set(1.9,0,-.5)}});

// cage: the letters fall as bars
set('cage',10.7,12.7,s=>{const up=ST.takes[6].build(s),{F,PL:pl,b,a,K}=s.userData.h;alive(a,.5);alive(b,1.4);const e=PL(-1,0,0,0),x=O.cage[0]-.16;pl.material.clippingPlanes=[e];const u0=pl.clone();u0.material=gloss({color:'#7a1628',roughness:.35});u0.position.copy(pl.position);
  const T0=11.74,ky=K.position.y;b.userData.mod=(p,t)=>{const k=sm(T0,T0+.12,t);return{...p,f:{...p.f,open:.35*k,smile:lerp(1,.6,k),brow:k,sad:.5*k,pup:lerp(1,1.12,k),gx:.4}}};
  return t=>{up(t);e.constant=x+lerp(-.80,.80,t<11.46?.52*clamp((t-11.17)/.26):.52+.48*clamp((t-11.47)/.24));F.userData.L.forEach((q,i)=>{const u=clamp((t-T0-i*.055)/.10);q.visible=u>0;q.position.y=(1-u*u)*3.2/F.scale.y*.9});b.position.y=.76+.05*Math.exp(-Math.max(0,t-12.05)*9)*Math.sin(Math.max(0,t-12.05)*30);K.position.y=ky+.02*Math.sin(t*6);K.rotation.z=.35+.15*Math.sin(t*5)}});

// heart: an arrow flies ahead of us and hits
set('heart',11.8,14.4,s=>{const up=ST.takes[7].build(s),{H,BD,P,A,b,SG}=s.userData.h,X=O.heart[0];alive(b,.7);const hit=12.30,ax=A.position.clone(),pls=BD.map((q,i)=>{const p=PL(i===1?1:-1,0,0,0);q.material.clippingPlanes=[p];return p}),dir=V(Math.cos(-.42),Math.sin(-.42),0);
  // alta footprints lead from here to the palace steps
  const al=gloss({color:'#d81a38',roughness:.3,emissive:'#d81a38',emissiveIntensity:.25}),FT=[];for(let i=0;i<13;i++){const u=i/12,f=grp(s,.7+u*5.3,.012,lerp(1.3,-.55,sm(.2,1,u))+(i&1?.14:-.14));f.rotation.y=PI/2;put(f,S0L,al,0,0,.05,[.045,.006,.05]);put(f,S0L,al,0,0,-.05,[.032,.006,.036]);for(let j=0;j<5;j++)put(f,S0L,al,-.034+j*.017,0,.115-Math.abs(j-1.5)*.006,[.009,.006,.011]);FT.push(f)}
  b.userData.mod=(p,t)=>({...p,tilt:p.tilt+.05*Math.sin(t*5)});
  return t=>{up(t);const u=clamp((t-12.0)/(hit-12.0)),d=(1-u)*7.5;A.position.set(ax.x-dir.x*d,ax.y-dir.y*d*.35,0);const q=Math.max(0,t-hit),j=q?Math.exp(-q*6)*Math.sin(q*32):0;H.scale.setScalar(1+.07*j+.03*Math.max(0,Math.sin(t/BEAT*TAU))*sm(12.8,13,t));H.rotation.z=.05-.05*j;b.position.y=2.18+.10*Math.abs(j);
    pls.forEach((p,i)=>{const[t0,t1]=[[12.30,12.42],[12.34,12.46],[12.36,12.68]][i],v=clamp((t-t0)/(t1-t0));BD[i].visible=v>0;p.constant=i===1?-(X+lerp(1.3,-1.3,v)):X+lerp(-1.3,1.3,v)});const k=pop(t,12.76,.24);P.visible=k>.01;P.scale.setScalar(Math.max(.01,k));SG.rotation.y=t*3.2;SG.visible=t>hit;SG.scale.setScalar(Math.max(.01,pop(t,hit,.3)));FT.forEach((f,i)=>{const v=pop(t,13.34+i*.055,.12);f.visible=v>.01;f.scale.setScalar(1.7*Math.max(.01,v))})}});

// steps
set('steps',13.3,17.1,s=>{const up=ST.takes[8].build(s),{LIT,a,b,top,rh,td}=s.userData.h,X=O.steps[0];alive(a,.3);const W=[[14.05,15.05,-1.32,1.32],[15.42,16.44,-1.40,1.40]].map(([t0,t1,x0,x1],i)=>{const p=PL(-1,0,0,0);LIT[i].material.clippingPlanes=[p];return{p,t0,t1,x0,x1}}),lp=lamp(s,0,top-.2,.9,'#ffd080',.01,2.6);
  a.userData.mod=(p,t)=>({...p,walk:(t-13.6)/BEAT*PI,amp:t<16.4?1.15:.4,tilt:.05*Math.sin((t-13.6)/BEAT*PI),hipX:.05*Math.sin((t-13.6)/BEAT*PI)});const bz=b.position.clone();
  return t=>{up(t);const pz=t<15.2?lerp(-2.3,-.10,sm(13.5,15.1,t)):lerp(-.10,.42,sm(15.3,15.62,t)),dy=-rh*sm(15.40,15.62,t);a.position.set(-.42,top+.03+dy,pz);b.position.set(.68,top,lerp(-2.6,-.26,sm(13.5,15.3,t)));b.rotation.z=.07*Math.sin((t-13.6)/BEAT*PI);b.rotation.y=-.30+.08*Math.sin(t*2.2);b.position.y=top+.02*Math.abs(Math.sin((t-13.6)/BEAT*PI));
    W.forEach((w,i)=>{const u=clamp((t-w.t0)/(w.t1-w.t0));LIT[i].visible=u>0;w.p.constant=X+lerp(w.x0,w.x1,u);if(u>0&&u<1){lp.position.set(lerp(w.x0,w.x1,u),top-rh*(i+.4),.62+i*td);lp.intensity=2.4}})}});

// fire: a line of fire runs ahead of us and lights the word
set('fire',16.0,19.0,s=>{const up=ST.takes[9].build(s),{F,FL,EM,a}=s.userData.h,X=O.fire[0];alive(a,.1);const p=PL(-1,0,0,0);FL.forEach(m=>m.material.clippingPlanes=[p]);const em=F.userData.L.map(k=>{k.material=k.material.clone();return k.material}),ep=PL(-1,0,0,0);EM[0].material.clippingPlanes=[ep];
  const TR=[];for(let i=0;i<16;i++){const u=i/15,f=flame(s,lerp(-7.2,-1.0,u),.0,lerp(.9,-.9,u),.5);TR.push([f,16.26+u*.32])}a.userData.mod=(q,t)=>({...q,walk:(t-16.4)/BEAT*PI});
  return t=>{up(t);a.position.z=lerp(-.35,.25,sm(16.5,18.2,t));const x=t<16.55?-9:lerp(-1.2,1.25,clamp((t-16.55)/.30));p.constant=X+x;em.forEach((m,i)=>m.emissiveIntensity=.04+1.46*sm(0,.12,t-16.57-i*.10)*(1+.10*Math.sin(t*23+i*2)));FL.forEach((m,i)=>{const k=(1+.16*Math.sin(t*(17+i*5)+i*2)+.10*Math.sin(t*(29+i*3)+i))*Math.min(1.25,1.6-.6*clamp((t-16.6)/.4))*(1+sm(17.9,18.4,t)*.5);m.scale.y=k;m.position.y=(1-k)*2.05});
    TR.forEach(([f,q],i)=>{const v=pop(t,q,.12)*(1-.55*sm(q+.25,q+.8,t));f.visible=v>.01;f.scale.setScalar(.6*Math.max(.01,v)*(1+.15*Math.sin(t*24+i*2)))});const l=1.16;ep.constant=X+(t<17.40?lerp(-l,-.10,clamp((t-16.90)/.36)):lerp(-.10,l,clamp((t-17.44)/.62)));EM[0].visible=t>16.88}});

// sparks rise and become birds
set('sky',17.7,21.8,s=>{const up=ST.takes[10].build(s),{BR,GR,SR,a}=s.userData.h,X=O.sky[0];alive(a,.6);const M=new THREE.Object3D,R=rng(12),B=BR.map(([m,L])=>[m,L.map(q=>({q,s:[(R()-.5)*3.4,-4.5-R()*5,(R()-.2)*2.5],d:R(),w:R()*6}))]),pl=PL(-1,0,0,0);SR.material.clippingPlanes=[pl];const wm=new THREE.Color,sp=s.add(swarm(150,['#ffb040','#ff6a20','#ffe08a'],(i,t,o,r)=>{const y=((r[1]*9+t*5)%9);o.position.set((r[0]-.5)*3.4,-8+y,(r[2]-.6)*2);o.scale.setScalar((.010+.018*r[3])*(1-y/9)*2)},{m:glow(),gain:1.5}));
  return t=>{up(t);GR.position.set(lerp(-1.6,0,sm(18.2,19.1,t)),lerp(-3.6,0,sm(18.1,19.0,t))+.07*Math.sin(t*2.6)+sm(20.7,21.4,t)*3.4,0);GR.rotation.z=.04*Math.sin(t*2.1);GR.rotation.x=0;B.forEach(([m,L],k)=>{const t0=k?18.98:18.52;L.forEach(({q,s,d,w},i)=>{const f=clamp((q[0]+1.25)/2.5),u=sm(0,1,(t-t0+.36-f*.42-d*.06)/.42),fl=.62+.38*Math.sin(t*15+w),bx=.012*Math.sin(t*2+w),o=sm(20.75,21.2,t-d*.15);M.position.set(lerp(s[0],q[0],u)+bx,lerp(s[1],q[1],u)+Math.sin(u*PI)*.4+o*3.2,lerp(s[2],q[2],u));M.rotation.set(...q[4]);const z=q[3]*lerp(.55,1,u);M.scale.set(z,z*fl*1.1,z);M.updateMatrix();m.setMatrixAt(i,M.matrix)});m.instanceMatrix.needsUpdate=true;m.material.color.set('#fffaf0')});pl.constant=X+GR.position.x+(t<20.2?lerp(-1.3,-.62,clamp((t-19.90)/.22)):lerp(-.62,1.4,clamp((t-20.22)/.72)))}});

// the cloud rains
set('rain',20.4,24,s=>{const up=ST.takes[11].build(s),{CL,DR}=s.userData.h,Y=O.rain[1];const ps=s.children.filter(o=>o.userData.pose);ps.forEach((p,i)=>alive(p,i*1.3));const pl=PL(0,1,0,0),px=PL(-1,0,0,0);DR.flat().flat().forEach(m=>m.material.clippingPlanes=[pl,px]);const c=CL[0],M=new THREE.Matrix4,o=new THREE.Object3D,n=c.count,B=[];const R=rng(5);for(let i=0;i<n;i++){c.getMatrixAt(i,M);const p=new THREE.Vector3,q=new THREE.Quaternion,k=new THREE.Vector3;M.decompose(p,q,k);B.push([p,k.x,R()])}
  puff(s,0,-.75,.2,2.0,17,31,'#cfd8e4','#4a6a88',.14);puff(s,-3.2,-.9,-2.5,1.8,13,33,'#b8c4d4','#4a6a88',.14);puff(s,3.2,-1.0,-2.5,1.8,13,35,'#b8c4d4','#4a6a88',.14);puff(s,0,-1.2,-9,4.2,19,37,'#a8b6c8','#3a5a78',.14);puff(s,-7,-.4,-13,3.4,13,38,'#9aa8bc','#3a5a78',.14);puff(s,7,-.6,-13,3.4,13,39,'#9aa8bc','#3a5a78',.14);
  return t=>{up(t);B.forEach(([p,k,r],i)=>{const f=clamp((p.x+1.1)/2.2),u=back((t-20.92-f*.20-r*.05)/.22);o.position.set(p.x,p.y+(1-clamp(u))*.35,p.z);o.scale.setScalar(k*Math.max(.001,t<20.92+f*.2+r*.05?.001:u));o.updateMatrix();c.setMatrixAt(i,o.matrix)});c.instanceMatrix.needsUpdate=true;
    const j=t<21.92,a=j?clamp((t-21.40)/.36):clamp((t-21.95)/.6);px.constant=O.rain[0]+(j?lerp(-1.06,-.14,a):lerp(-.14,1.06,a));pl.constant=-(Y+2.0);DR.flat().flat().forEach(m=>m.visible=t>21.38)}});

// one garden terrace joins the cage, the heart, the palace steps and the fire
set('cage',10.6,18.9,s=>{const g=new Bag(1,blk()),l=new Bag(2,glow()),R=rng(90),sx=O.steps[0]-O.cage[0];for(let x=-5;x<=30;x++)for(let z=-26;z<=8;z++){if(Math.abs(x-sx)<2.8&&z>-2)continue;g.add(x,-.62,z,1,1,1,['#54344a','#4c2f44','#5c3a50'][(R()*3)|0])}
  for(const x of[2.7,8.4,16.2,22.6]){g.add(x,.45,-3.2,.42,1.1,.42,'#5a3a4a');g.add(x,1.05,-3.2,.56,.12,.56,'#c89a4a');l.add(x,1.30,-3.2,.24,.36,.24,'#ffb850',{g:1.5});g.add(x,1.54,-3.2,.34,.10,.34,'#c89a4a')}g.add(sx,-1.62,4,7,.2,14,'#3a2a44');s.add(g.build(),l.build(false));return null});

const film={dur:23,scripts:['en'],minSub:3,maxSub:11,takes:[{from:0,to:23.02,...ST.takes[1],sun:{...ST.takes[1].sun},cam:0,env,keys,build(s){
  const L=SETS.map(q=>{const g=new THREE.Group();g.position.set(...O[q.o]);s.add(g);g.updateMatrixWorld(true);const up=q.build(g);g.updateMatrixWorld(true);return{...q,g,up}});
  // cloud that closes at the end and opens at the start, so the film loops
  const VE=new THREE.Group(),R=rng(9),vm=new THREE.MeshPhysicalMaterial({color:'#f4f6fc',roughness:.8,emissive:'#c8d0e4',emissiveIntensity:.55});vm.fog=false;s.add(VE);const vb=[];for(let k=0;k<3;k++)for(let i=0;i<13;i++){const a=i/13*TAU+k*.24,m=put(VE,S0,vm);m.castShadow=m.receiveShadow=false;vb.push([m,a,k,R()])}
  return(t,cam)=>{NOW=t;for(const q of L){q.g.visible=t>=q.t0&&t<q.t1;if(q.g.visible&&q.up)q.up(t)}
    const c=t<11?sm(-.09,.32,t):1-sm(22.62,23.0,t)*.93;VE.visible=c<.999;if(VE.visible){VE.position.copy(cam.position);VE.quaternion.copy(cam.quaternion);for(const[m,a,k,r]of vb){const q=(c*2.1+.10)*(1+k*.55)+r*.12;m.position.set(Math.cos(a)*q*.72,Math.sin(a)*q*1.15,-1.9-k*.22);m.scale.setScalar(.46+.18*r+k*.12)}}}}}]};
delete film.takes[0].cam;film.takes[0].from=0;film.takes[0].to=23.02;
export default film;
