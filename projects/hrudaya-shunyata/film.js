// HRUDAYARA EI SUNYATA - one place, one take: a giant heart standing in a still sea, and it is hollow.
// Nothing travels for decoration. The only thing that moves through the room is his question; it hits the back wall and the wall answers.
// Sea (z 104) > heart front opens > two-seat swing (z 5.5) > he asks (z -8) > lamp and shadows (z -8.6) > the wall (z -14) > back out the same way.
import {THREE,Bag,swarm,line,person,mat,glow,rng,ss,clamp,lerp,back,pchip,col} from './vox.js';
import {lake} from './water.js';
import {wall,herFace,hisFace,hand,question,days,shadows,Z0} from './wall.js';
const PI=Math.PI,TAU=PI*2;
export const DUR=23.93;
const RR=20,YC=12,inH=(x,y,z)=>{const X=x/RR,Y=(y-YC)/RR,Z=z/42,a=X*X+2.25*Z*Z+Y*Y-1;return a*a*a-2*X*X*Y*Y*Y-.1125*Z*Z*Y*Y*Y<0};
const TR=K=>{const T=K.map(k=>k[0]),c=[1,2,3,4].map(i=>pchip(T,K.map(k=>k[i])));return t=>{const q=clamp(t,T[0],T.at(-1));return c.map(f=>f(q))}};
const env=(t,a,b,c,d)=>ss(a,b,t)*(1-ss(c,d,t));
// ---- camera: one path, no cut
const KEYS=[
 {t:0,p:[0,8.4,122],l:[0,22.5,0]},{t:1.4,p:[0,8,114],l:[0,22,0]},{t:2.0,p:[0,6.4,58],l:[0,14,0]},{t:2.6,p:[0,2.9,15],l:[0,3.6,1]},{t:3.0,p:[.05,2.3,9.6],l:[.05,2.35,1]},{t:3.7,p:[.1,2.25,9.0],l:[.05,2.4,1]},{t:4.9,p:[.2,3.0,15.5],l:[.05,4.9,1]},
 {t:5.65,p:[.25,1.65,8.0],l:[.0,2.45,1]},{t:6.2,p:[.3,1.62,7.0],l:[.0,2.42,1]},{t:6.7,p:[.5,1.55,3.3],l:[-.12,2.3,-5]},{t:7.4,p:[.45,1.55,3.0],l:[-.1,2.4,-5]},
 {t:7.95,p:[.35,1.6,2.2],l:[-.55,1.97,-2.6]},{t:8.9,p:[.15,1.62,1.95],l:[-.55,1.95,-2.6]},{t:10.3,p:[-.1,1.66,1.5],l:[-.55,1.93,-2.6]},{t:11.05,p:[0,2.4,4.2],l:[0,3.75,-14]},
 {t:13.4,p:[-.12,2.35,3.8],l:[0,3.75,-14]},{t:15.4,p:[.1,2.3,3.3],l:[0,3.8,-14]},{t:16.5,p:[0,1.5,1.4],l:[0,4.7,-14]},{t:17.8,p:[0,1.55,2.8],l:[0,6.1,-14]},{t:18.9,p:[0,1.6,3.9],l:[0,6.7,-14]},{t:19.9,p:[0,1.6,3.4],l:[0,6.7,-14]},
 {t:20.5,p:[.1,1.6,3.8],l:[0,6.5,-14]},{t:21.3,p:[0,1.6,3.6],l:[0,6.6,-14]},{t:22.35,p:[0,1.75,4.2],l:[0,6.5,-14]},{t:22.9,p:[0,2.5,13],l:[0,4.6,-10]},{t:23.4,p:[0,5.4,56],l:[0,13,-4]},{t:23.93,p:[0,8.4,122],l:[0,22.5,0]}];
const CT=KEYS.map(k=>k.t),cf=(q,i)=>pchip(CT,KEYS.map(k=>k[q][i])),cp=[0,1,2].map(i=>cf('p',i)),cl=[0,1,2].map(i=>cf('l',i));
// a word fixed in the world, laid out for the camera at time `at`: d = distance, fy = height in frame (-1..1), w = share of the frame width it may fill
function W(words,{at,d,fx=0,fy=.46,w=.78,h=.075,...o}){const c=new THREE.PerspectiveCamera(46,.5625);c.position.set(...cp.map(f=>f(at)));c.lookAt(...cl.map(f=>f(at)));const H=Math.tan(23*PI/180)*d,g=line(words,{size:h*2*H,maxW:w*2*H*.5625,lit:.8,shadow:false,outDur:.45,gap:.3,lead:1.45,...o});
  g.position.set(fx*H*.5625,fy*H,-d).applyQuaternion(c.quaternion).add(c.position);g.quaternion.copy(c.quaternion);if(o.lock){g.lock=1;g.off=new THREE.Vector3(fx*H*.5625,fy*H,-d)}return g}
const IV='#fff1dc',GO='#ffc45a',RE='#ff3b4e';
const DUSK={top:'#1f5563',mid:'#d98f7e',low:'#ffd9a6',midAt:.16,stars:0,fog:'#f0b794',near:70,far:420,sun:'#ffd2a0',sunP:3.3,amb:'#e9c3b8',ground:'#7c4a4a',ambP:1.35,dir:[-.45,.5,.8],size:46,bloom:.42,exp:1.18,sat:1.08};
const HOLLOW={...DUSK,near:26,far:190,fog:'#a86a62',sun:'#ffcfa6',sunP:2.6,amb:'#c48f94',ground:'#4a2029',ambP:1.25,dir:[-.35,.42,.85],size:15,bloom:.5,exp:1.12};
const LISTEN={...HOLLOW,sun:'#ffd9ae',sunP:2.5,dir:[.4,.55,.8],size:14,ambP:1.15};
const LAMP={...HOLLOW,fog:'#3a1418',near:14,far:90,sun:'#ffb070',sunP:.35,amb:'#8c4c4a',ground:'#3a141a',ambP:.55,bloom:.6,exp:1.15,size:14};
const ECHO={...HOLLOW,fog:'#2b1a22',near:18,far:110,sun:'#bfe3e0',sunP:.55,amb:'#7f8f96',ground:'#35161d',ambP:.75,dir:[-.5,.9,.6],bloom:.5,exp:1.15,size:18};
const E=(t,o)=>({t,...o});
export default {dur:23.93,scripts:['or'],minSub:3,takes:[{from:0,to:30,sky:{top:'#335',mid:'#99a',low:'#fdb',stars:.01},fog:['#fff',10,100],sun:{dir:[1,1,1],color:'#fff',power:3,size:20,at:t=>t<2||t>23?[0,16,0]:t<6.4?[0,1.5,1]:t<10.6?[-.4,1.5,-2.5]:[0,2,-7]},ambient:['#fff','#888',1.5],
 env:[E(0,DUSK),E(1.5,DUSK),E(2.7,HOLLOW),E(5.5,HOLLOW),E(6.75,LISTEN),E(10.3,LISTEN),E(11,LAMP),E(15.7,LAMP),E(16.7,ECHO),E(22.3,ECHO),E(23.3,DUSK),E(24,DUSK)],
 keys:KEYS,build(s){const add=(o,...p)=>{if(p.length)o.position.set(...p);s.add(o);return o};
  // ---- the heart: two block layers, outside rose red, inside dark wine; the front falls open
  const G=.8,cut=7,cells=[],K=(i,j,k)=>i+','+j+','+k,at=(i,j,k)=>inH((i+.5)*G,(j+.5)*G,(k+.5)*G),R=rng(12);
  const crx=y=>Math.sin(y*.9)*.9+Math.sin(y*.37+1)*1.5+(Math.floor(y/2.4)%2?.8:-.8);
  const outer=new Bag(3,mat({roughness:.62})),inner=new Bag(4),front=[];const c0=new THREE.Color;
  for(let i=-32;i<32;i++)for(let j=-2;j<48;j++)for(let k=-37;k<37;k++){if(!at(i,j,k))continue;const x=(i+.5)*G,y=(j+.5)*G,z=(k+.5)*G;
    let L=0;for(let n=1;n<=4&&!L;n++)if(!at(i+n,j,k)||!at(i-n,j,k)||!at(i,j+n,k)||!at(i,j-n,k)||!at(i,j,k+n)||!at(i,j,k-n))L=n;if(!L)continue;const rim=z>cut-1.7&&z<cut;if(L>2&&!rim)continue;
    const u=clamp(y/36),a=new THREE.Color('#8e1230').lerp(c0.set('#e23148'),ss(0,.6,u)).lerp(c0.set('#ff8a74'),ss(.62,1.05,u)*.7);
    if(z>cut){const cr=Math.abs(x-crx(y))<.55&&L===1;front.push([x,y,z,cr?new THREE.Color('#ffb43c').multiplyScalar(2.6):a.multiplyScalar(.9+R()*.2),Math.hypot(x-crx(y),(y-13)*.55),R(),R(),R()]);continue}
    if(L===1)outer.add(x,y,z,G,G,G,'#'+a.getHexString(),{j:.09});else inner.add(x,y,z,G,G,G,rim&&L>=4?'#e9a24a':L===3?'#a02a3a':(R()<.5?'#5a1b29':'#4b1624'),{j:.14,g:rim&&L>=4?1.25:1})}
  const heart=new THREE.Group();heart.add(outer.build(),inner.build());s.add(heart);
  let camZ=0;
  const op=t=>t<12?ss(1.5,2.75,t):1-ss(22.95,23.85,t);
  const fr=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1),mat({roughness:.62}),front.length),O=new THREE.Object3D;front.forEach((f,i)=>fr.setColorAt(i,f[3]));fr.frustumCulled=false;fr.castShadow=false;heart.add(fr);
  const frUp=t=>{const e=op(t);fr.visible=e<.999;if(!fr.visible)return;front.forEach(([x,y,z,,d,r1,r2,r3],i)=>{const q=clamp(e*2.1-d*.045-r1*.12),v=q*q*(3-2*q);O.position.set(x+(x*.75+(r2-.5)*14)*v,y+(r3-.35)*9*v-v*v*10,z+(10+r1*22)*v);O.rotation.set(v*r2*5,v*r3*5,v*r1*4);O.scale.setScalar(G*Math.max(0,1-v*1.02));O.updateMatrix();fr.setMatrixAt(i,O.matrix)});fr.instanceMatrix.needsUpdate=true};
  // ---- sea, far land, sky
  const sea=lake(420,s);sea.userData.U.deep.value.set('#2d5a5e');add(sea,0,-.35,0);
  const far=new Bag(8);const r8=rng(8);for(let i=0;i<120;i++){const a=PI*(.02+.96*r8()),d=250+r8()*90,h=3+r8()*r8()*20*(1-.7*Math.sin(a));far.add(Math.cos(a)*d,h/2-.4,-Math.sin(a)*d,14+r8()*26,h,14,'#b9817a')}
  for(let q=0;q<11;q++){const a=PI*(.06+.88*(q+.5)/11),d=300,y=52+r8()*70;for(let i=0;i<9;i++)far.add(Math.cos(a)*d+(r8()-.5)*62,y+(r8()-.5)*5,-Math.sin(a)*d,12+r8()*26,3+r8()*4,9,'#ffe3c8',{j:.03})}add(far.build(false));
  // ---- floor of the hollow heart: an old stone ghat, wet at the edge
  const fl=new Bag(6,mat({roughness:.7}));for(let x=-8;x<=8;x++)for(let z=-14;z<=11;z++){const e=(x/7.4)**2+((z+1.5)/11.6)**2;if(e>1.12)continue;const o=e>.82?.22:0;fl.add(x,-.3-o+(r8()-.5)*.03,z,.985,.6,.985,['#8d5b57','#7c4d4c','#9b6a60'][(r8()*3)|0],{j:.1})}add(fl.build());
  const pe=new Bag(9);for(let i=0;i<70;i++){const a=r8()*TAU,q=.8+r8()*4.6;pe.add(Math.cos(a)*q,.02,1+Math.sin(a)*q*.8,.1,.03,.14,['#c3142b','#e8a13a','#fff1dc'][(r8()*3)|0],{ry:r8()*6})}add(pe.build());
  // ---- a swing made for two
  const SZ=1,sw=add(new THREE.Group(),0,30,SZ),b=new Bag(5);b.add(0,-29.36,0,2.7,.12,.8,'#8a4b2c');b.add(0,-29.29,0,2.5,.04,.66,'#a65f38');for(const q of[-1,1]){b.add(q*1.3,-29.32,0,.1,.2,.86,'#e9b04a',{g:1.3});for(let i=0;i<150;i++)b.add(q*1.24,-29.1+i*.2,0,i%2?.05:.1,.17,i%2?.1:.05,'#d9a24a',{g:1.2});for(let i=0;i<26;i++)b.add(q*1.24+(i%2?.05:-.05),-28.7+i*.16,.04,.17,.15,.17,i%3?'#fff4e2':'#e8622e',{ry:i,rx:i*.7})}
  sw.add(b.build());
  const swing=t=>Math.sin(t*1.95)*.5*(1-.35*ss(6.3,9,t));
  // ---- the two of them (new faces, new clothes)
  const he=add(person({top:'#1f4a52',sleeve:'#1f4a52',low:'#efe3cd',skin:'#a5673e',beard:1,stole:'#c9973f',scarf:0,shoe:'#5c3524',seed:7}));
  const she=add(person({girl:1,skin:'#c98c62',top:'#b3142c',sleeve:'#b3142c',skirt:'#f6ead6',low:'#f6ead6',trim:'#c3142b',sash:'#f6ead6',scarf:'#f6ead6',bareArm:1,bangle:'#c3142b',neck:1,bindi:1,flower:'#ffffff',alta:'#c3142b',shoe:'#c98c62',seed:5}));
  const cut0=new THREE.Plane(new THREE.Vector3(-1,0,0),0);she.traverse(o=>{if(o.isMesh)for(const m of[].concat(o.material)){m.clippingPlanes=[cut0];m.clipShadows=true}});
  // she is there (1) or gone (0): the sweep runs left<-right and the blocks she was made of blow away
  const here=t=>t<8?1-ss(3.0,4.15,t):t<13?ss(10.75,11.35,t):1-ss(15.85,16.55,t);
  const SHE=t=>t<8?[.62,.52,SZ+swing(t),0]:[.84,0,-6,-PI/2+.3],HE=TR([[0,-.62,.52,SZ,0],[6.0,-.62,.52,SZ,0],[6.3,-.6,.02,.1,.5],[6.55,-.56,0,-1.0,1.12],[7.5,-.56,0,-1.1,1.12],[7.95,-.55,0,-2.6,.55],[8.2,-.55,0,-2.7,.3],[10.35,-.55,0,-2.7,.3],[10.6,-.7,0,-4.0,2.7],[11.0,-.84,0,-6,PI/2-.3],[15.9,-.84,0,-6,PI/2-.3],[16.6,-.1,0,-6.4,PI-.1],[17.6,0,0,-6.6,PI],[24,0,0,-6.6,PI]]);
  const dust=add(swarm(900,['#fff4e2','#f6ead6','#ffe0b0','#c3142b','#ffd98a'],(i,t,O,r)=>{const h=here(t);if(h<=0&&!(t<6.2||(t>16&&t<18)))return false;if(h>=1)return false;const P=SHE(t<8?3.5:12),sit=t<8,y0=r[1]*(sit?1.35:1.85)+(sit?.12:0),x0=(r[0]-.5)*(.95-.25*y0/1.9),rise=t>8&&t<13;
     const g=(.5-x0)/1.0,T0=rise?lerp(10.78,11.3,1-g):t<8?lerp(3.05,4.1,g):lerp(15.88,16.5,g),q=rise?(T0-t)/.75:(t-T0)/1.7;if(q<=0||q>=1)return false;const k=q*q*.6+q*.4;
     O.position.set(P[0]+x0+k*(1.5+r[2]*2.4)+Math.sin(q*7+r[3]*9)*.16*q,P[1]+y0+k*(.5+r[3]*2.3),P[2]+(r[4]-.5)*.4+k*(r[2]-.6)*2.2);O.rotation.set(q*r[2]*9,q*r[3]*9,0);O.scale.setScalar((.05+.055*r[4])*(1-q)**.6)},{seed:21,m:mat({emissive:'#5a4632',emissiveIntensity:.5})}));
  add(swarm(170,['#ffe9c0','#fff6e4'],(i,t,O,r)=>{const y=(r[1]*9+t*.12*(r[3]-.3)+9)%9;const mz=-13+r[2]*18;if(mz>camZ-4)return false;O.position.set((r[0]-.5)*9+Math.sin(t*.5+r[2]*9)*.3,y,mz);O.scale.setScalar(t>2.3&&t<23.2?.018+.022*r[4]:0)},{seed:31,m:glow()}));
  // ---- his question: rings of sound. Out to the wall when he asks, back into his ear when he listens
  const NR=64,ring=(n,f)=>{const g=glow();g.transparent=true;return add(swarm(NR*n,['#ffe2ab','#ffd07a','#fff3da'],(i,t,O)=>{const q=f((i/NR)|0,t);if(!q)return false;const a=(i%NR)/NR*TAU,ca=Math.cos(a)*q.r,sa=Math.sin(a)*q.r;O.position.copy(q.p).addScaledVector(q.u,ca).addScaledVector(q.v,sa);O.lookAt(q.p);O.scale.set(q.s,q.s,Math.min(q.s*1.0,.2))},{seed:41,m:g}))};
  const basis=(a,b)=>{const d=b.clone().sub(a).normalize(),u=new THREE.Vector3(0,1,0).cross(d).normalize();return{d,u,v:d.clone().cross(u)}};
  const M0=new THREE.Vector3(-.2,1.4,-.92),WC=new THREE.Vector3(0,5.0,Z0+.9),B1=basis(M0,WC);
  ring(6,(n,t)=>{const q=(t-6.4-n*.12)/.75;if(q<=0||q>=1)return;return{p:M0.clone().lerp(WC,q),r:.07+q*q*1.2+q*1.1,s:.022+.08*q*(1-q*.5),u:B1.u,v:B1.v}});
  const EAR=new THREE.Vector3(-.22,1.45,-2.62),FR=new THREE.Vector3(1.0,2.0,-1.6),B2=basis(FR,EAR);
  ring(7,(n,t)=>{const q=(t-8.72-n*.24)/1.15;if(q<=0||q>=1||t>10.6)return;return{p:FR.clone().lerp(EAR,q),r:.62*(1-q)**.9+.05,s:.028*(1-ss(10.25,10.55,t))*(1-q*.45)*Math.min(1,q*7),u:B2.u,v:B2.v}});
  // ---- the lamp, and one rose between them
  const lampL=new THREE.PointLight('#ff9a48',0,40,1),dia=new Bag(14);dia.add(0,.06,0,.5,.12,.5,'#a8532e');dia.add(0,.16,0,.62,.1,.62,'#c26a3a');dia.add(0,.2,0,.44,.05,.44,'#3a1a12');add(dia.build(),0,.0,-3.4);add(lampL,0,1.0,-3.1);
  const lampOn=t=>env(t,10.55,11.1,15.7,16.2);
  add(swarm(16,['#ffb13d','#ffe08a','#ff7a2a'],(i,t,O,r)=>{const a=lampOn(t);if(a<=0)return false;const q=(r[0]+t*1.9)%1;O.position.set(Math.sin(t*9+r[1]*9)*.03+(r[1]-.5)*.12*(1-q),.26+q*.42*a,-3.4+(r[2]-.5)*.1*(1-q));O.scale.setScalar(.14*(1-q)*a)},{seed:51,m:glow(),gain:2}));
  const face=new THREE.PointLight('#ffe9d0',0,40,1),moon=new THREE.PointLight('#8fd0cf',0,46,1);add(face,-4.6,12.5,-8.6);add(moon,5.5,6,-9);
  const rose=add(new THREE.Group()),rb=new Bag(15);rb.add(0,-.2,0,.035,.5,.035,'#3f7a3a');rb.add(.07,-.18,0,.13,.03,.07,'#4e9447',{rz:.5});rose.add(rb.build());
  const PT=26,pet=add(swarm(PT,['#d3162e','#b3102a','#ee3346'],(i,t,O,r)=>{if(t<11.2||t>16.4)return false;const g=ss(11.2,11.55,t),a=i*2.4,q=.03+.115*Math.sqrt(i/PT),T0=14.85+r[0]*.55,f=Math.max(0,t-T0);const y=rose.position.y+.13-(i/PT)*.09;O.position.set(rose.position.x+Math.cos(a)*q+Math.sin(f*5+r[1]*9)*.16*Math.min(1,f*2)+(r[2]-.5)*f*.7,Math.max(.03,y-f*.75-f*f*.7),rose.position.z+Math.sin(a)*q+(r[3]-.4)*f*.6);O.rotation.set(f*r[1]*7,a,.4-i*.02+f*3*r[2]);O.scale.set(.085*g,.075*g,.05*g)},{seed:61,shadow:true}));
  // ---- the wall that answers
  const inW=(x,y,z)=>inH(x,Math.max(y,1.6),z),wl=add(wall(inW)),P={her:[0,.55,1].map(herFace),him:[0,.55,1].map(hisFace),hand:hand(),q:question(),days:days(0),today:days(1)},shad=shadows();
  const wb=new Bag(18);for(let x=-20;x<20;x+=.8)for(let y=0;y<32;y+=.8)if((Math.abs(x+.4)>5.7||y>15.8)&&inH(x+.4,Math.max(y+.4,1.6),Z0))wb.add(x+.4,y+.4,Z0-.7,.8,.8,1.6+r8()*.3,['#6b2430','#571a28','#7a2d35'][(r8()*3)|0],{j:.12});add(wb.build());
  const talk=t=>{const v=(a,b)=>env(t,a,a+.14,b-.25,b);return Math.max(v(17.95,18.3)*.6,v(18.25,18.72)*.8,v(18.86,19.65),v(20.28,21.1),v(21.6,22.9))};
  // ---- words
  const wd=[W([['ହୃଦୟର',.16]],{at:.9,d:50,fy:.48,h:.074,color:RE,out:1.42,edge:'#fff0dc',lit:.5}),
   W([['ଏଇ',1.6]],{at:2.2,d:6,fy:.48,h:.066,color:IV,out:2.24,exit:'rise',outDur:.3,lock:1}),
   W([['ଶୂନ୍ୟତାକୁ',2.42]],{at:3.6,d:7.2,lock:1,fy:.49,h:.06,color:IV,out:4.45,exit:'wind',outDur:.8,inDur:.5}),
   W([['ଆଜି',5.72]],{at:6.0,d:6,lock:1,fy:.45,h:.08,color:GO,out:6.1,outDur:.3,exit:'rise'}),
   W([['ପଚାରି',6.36]],{at:7.0,d:7,fy:.46,h:.075,color:IV,out:7.45,exit:'burst'}),
   W([['ମୁଁ',7.66],['ଯେବେ',7.92]],{at:8.5,d:4.9,fy:.47,h:.06,color:IV,out:8.85,exit:'rise'}),
   W([['ଶୁଣେ',9.02]],{at:9.7,d:4.6,fy:.46,h:.078,color:GO,out:10.4,exit:'rise'}),
   W([['ପ୍ରତାରଣା',11.16]],{at:11.8,d:15,fy:.47,h:.072,color:RE,out:12.14,outDur:.36,exit:'fall',edge:'#ffe7c8'}),
   W([['କିଏ',12.46],['କାହାକୁ',13.48,{color:GO}]],{at:13.6,d:15,fy:.47,h:.07,color:IV,out:14.6,exit:'burst'}),
   W([['ଦେଇଛି',14.8]],{at:15.2,d:14.6,fy:.47,h:.075,color:RE,out:15.85,exit:'fall',edge:'#ffe7c8'}),
   ...[[0,11,.075],[.2,12.5,.062],[.4,13.0,.048],[.6,13.6,.036]].map(([q,d,h],i)=>W([['ପ୍ରତିଧ୍ୱନି',16.6+q]],{at:17.0,d:[8.5,10.5,12,13.2][i],fy:.46-[0,.19,.34,.46][i],h,color:['#fff1dc','#ffd9a0','#d99a72','#a35f58'][i],lit:[.8,.6,.4,.25][i],out:17.42+q*.2,outDur:.35,exit:'rise'})),
   W([['କହେ',17.94]],{at:18.4,d:8.2,fy:-.38,h:.066,color:IV,out:18.7,exit:'burst'}),
   W([['ତୁମେ',18.82]],{at:19.4,d:8,fy:-.38,h:.085,color:GO,out:20.0,exit:'burst'}),W([['ତୁମେ',20.24]],{at:20.8,d:8,fy:-.38,h:.085,color:IV,out:21.35,exit:'burst'}),W([['ତୁମେ',21.58]],{at:22.0,d:8,fy:-.38,h:.095,color:RE,out:22.75,exit:'rise',edge:'#ffe7c8'})];wd.forEach(g=>add(g));
  // ---- poses
  const mix=(a,b,u)=>{const o={...b};for(const k of['armL','armR'])if(a[k]&&b[k])o[k]=a[k].map((v,i)=>lerp(v,b[k][i],u));for(const k of['headX','headY','lean','tilt','wind','kneel'])o[k]=lerp(a[k]||0,b[k]||0,u);return o};
  const PS=L=>t=>{let i=L.length-1;while(i>0&&t<L[i][0])i--;const a=L[i][1](t),w=L[i][2]??.3;return i&&t<L[i][0]+w?mix(L[i-1][1](t),a,ss(0,1,(t-L[i][0])/w)):a};
  const rest={armL:[-.25,.12,.35],armR:[-.25,.12,.35]};
  const heP=PS([[0,t=>({sit:1,face:'sad',armL:[-.55,.1,.5],armR:[-.7,.25,.4],headY:.75*ss(2.6,3.2,t),headX:.05+.3*ss(4.2,5,t)-.3*ss(5.5,5.85,t)})],
    [6.12,t=>({walk:t*9,amp:1,armL:[-.6,.4,.6],armR:[.4,.4,.6],face:'sad'}),.2],[6.42,t=>({armL:[-2.05,-.42,1.35],armR:[-2.05,-.42,1.35],lean:.16*env(t,6.4,6.6,7.2,7.5),headX:-.22,face:t>6.42&&t<7.3?'shout':'sad'}),.22],
    [7.5,t=>({armR:[-.72,-.42,1.6],armL:[-.15,.12,.3],headX:.02,face:'sad'}),.4],[8.75,t=>({armR:[-2.35,.62,2.05],armL:[-.2,.12,.35],tilt:-.15,headY:-.05,headX:.03,face:t>9.05&&t<10.3?'shut':'sad'}),.4],
    [10.35,t=>({walk:t<10.95?t*9:null,armL:[-1.3,-.05,.35],armR:[-.2,.15,.3],face:'sad'}),.5],[14.75,()=>({armL:[-1.15,.05,.35],armR:[-.2,.15,.3],headX:.18,face:'sad'}),.4],
    [15.95,()=>({...rest,face:'sad',headX:.2}),.6],[16.6,()=>({...rest,headX:-.3})],[18.7,()=>({armL:[-.4,.35,.6],armR:[-.4,.35,.6],headX:-.42,lean:-.08})],[21.6,t=>({kneel:ss(21.6,22.3,t),armL:[-.2,.2,.3],armR:[-.2,.2,.3],headX:-.3}),.5]]);
  const sheP=PS([[0,t=>({sit:1,armL:[-.6,.15,.45],armR:[-.6,.1,.5],headY:-.75,headX:-.02,wind:.5})],[10,t=>({armR:[-1.3,-.05,.35],armL:[-.2,.15,.3],headX:.02,wind:.4})],[14.75,()=>({armR:[-1.15,.05,.35],armL:[-.2,.15,.3],headX:.2,wind:.4}),.4]]);
  return (t,cam)=>{camZ=cam.position.z;for(const g of wd)if(g.lock){g.position.copy(g.off).applyQuaternion(cam.quaternion).add(cam.position);g.quaternion.copy(cam.quaternion)}
   const bt=(q=>Math.exp(-q*8)*Math.sin(Math.min(q*14,PI))+.6*(q>.22?Math.exp(-(q-.22)*9)*Math.sin(Math.min((q-.22)*14,PI)):0))((t%.73+.73)%.73),far1=t<2.4||t>22.9;heart.scale.setScalar(1+(far1?.045*bt*(t<2.4?1-ss(1.5,2.2,t):ss(23,23.6,t)):0));frUp(t);
   sw.rotation.x=swing(t)/-29;sw.rotation.z=.006*ss(3.1,4.2,t);
   const hp=HE(t),rd=1-ss(6.0,6.2,t);hp[2]+=swing(t)*rd;hp[1]+=0;he.position.set(hp[0],hp[1]-(t<5.9?.0:0),hp[2]);he.rotation.set(0,hp[3],0);he.userData.pose(t,heP(t));
   const sp=SHE(t),h=here(t);she.visible=h>0&&(t<5||t>10);she.position.set(sp[0],sp[1],sp[2]);she.rotation.set(0,sp[3],0);she.userData.pose(t,sheP(t));cut0.constant=h>=1?1e3:sp[0]+lerp(-.62,.62,h);
   lampL.intensity=lampOn(t)*17*(1+.05*Math.sin(t*17)+.04*Math.sin(t*29));
   const fa=env(t,17.7,18.5,22.7,23.2);face.intensity=fa*19;moon.intensity=5*env(t,16.3,17,22.7,23.2)+0;
   rose.position.set(0,1.4,-5.83);rose.visible=t>11.2&&t<16.3;rose.scale.setScalar(ss(11.2,11.5,t)*(1-ss(15.9,16.2,t)));
   // wall program
   const dl=ss(11.35,11.8,t),ang=t<12.4?0:pchip([12.4,12.75,13.35,13.8,14.55,14.95],[0,PI/2,PI/2,-PI/2,-PI/2,-TAU])(Math.min(t,14.95)),k3=talk(t),fi=k3<.33?0:k3<.75?1:2;
   const dy=1-ss(6.22,6.6,t),pics=[[P.days,ss(4.6,5.5,t)*dy,.45,.6],[P.today,ss(5.72,5.95,t)*dy,1.1,0],[P.q,env(t,6.95,7.25,7.6,8.0),.9,.2],[P.her[t<20.2?fi:0],env(t,17.6,18.35,19.98,20.35),2.6,.5],[P.hand,env(t,20.0,20.42,21.3,21.65),2.3,.5],[P.him[t<21.5?0:fi],env(t,21.32,21.75,29,30),2.6,.5]].filter(q=>q[1]>0);
   const rings=[];for(let n=0;n<6;n++){const q=t-7.1-n*.13;if(q>0&&q<1.3)rings.push([q*62,.5*(1-q/1.3)])}for(let n=0;n<8;n++){const q=t-16.45-n*.2;if(q>0&&q<1.7)rings.push([q*48,.85*(1-q/1.7)*(1-ss(17.25,17.7,t))])}for(const a of[18.82,20.24,21.58]){const q=t-a;if(q>0&&q<1)rings.push([q*95,.45*(1-q)])}
   wl.userData.set({pics,rings,cy:t<12?42:t<17.75?42:72,shade:lampOn(t)>0?shad({a:lampOn(t),dag:dl,ang,drop:ss(14.75,15.1,t),apart:ss(15,15.7,t)}):null,crack:ss(14.95,15.45,t),cg:lerp(1,.35,ss(16,17,t))});
  }}}]};
