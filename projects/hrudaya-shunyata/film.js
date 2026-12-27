// HRUDAYARA EI SUNYATA - one place, one take: a giant heart stands in a still sea, and it is hollow. Inside: a mirror pool, a swing for two, one man.
// His voice is the only thing that travels. It lights the lamps, comes back as an echo, and the echo is her - nearer with every "tume" - until he touches her.
import {THREE,Bag,swarm,line,mat,glow,rng,ss,clamp,lerp,back,pchip,col} from './vox.js';
import {lake} from './water.js';
import {wall,shadows,Z0,C as CW} from './wall.js';import {toy,HER,HIM} from './people.js';
const PI=Math.PI,TAU=PI*2;
export const DUR=23.93;
const RR=20,YC=12,inH=(x,y,z)=>{const X=x/RR,Y=(y-YC)/RR,Z=z/42,a=X*X+2.25*Z*Z+Y*Y-1;return a*a*a-2*X*X*Y*Y*Y-.1125*Z*Z*Y*Y*Y<0};
const TR=K=>{const T=K.map(k=>k[0]),c=[1,2,3,4].map(i=>pchip(T,K.map(k=>k[i])));return t=>{const q=clamp(t,T[0],T.at(-1));return c.map(f=>f(q))}};
const env=(t,a,b,c,d)=>ss(a,b,t)*(1-ss(c,d,t));
// ---- camera: one path, no cut
const KEYS=[
 {t:0,p:[0,8.4,122],l:[0,25.5,0]},{t:1.4,p:[0,8,114],l:[0,24.5,0]},{t:2.0,p:[0,6.4,58],l:[0,14,0]},{t:2.6,p:[0,2.7,13],l:[0,3.2,1]},{t:3.0,p:[.05,2.0,7.6],l:[.03,2.2,1]},{t:3.75,p:[.1,1.95,7.0],l:[.03,2.2,1]},{t:4.55,p:[.15,2.2,8.7],l:[.04,3.0,1]},{t:5.15,p:[.2,2.7,12.2],l:[.05,4.1,1]},
 {t:5.75,p:[.35,1.75,8.2],l:[-.05,2.3,1]},{t:6.2,p:[.5,1.65,6.4],l:[-.1,2.2,.5]},{t:6.75,p:[1.15,1.6,3.3],l:[-.12,2.05,-3.4]},{t:7.4,p:[1.1,1.6,3.05],l:[-.14,2.08,-3.4]},
 {t:8.0,p:[.62,1.55,1.05],l:[-.47,1.82,-2.6]},{t:8.9,p:[.35,1.55,.75],l:[-.45,1.82,-2.6]},{t:10.3,p:[.05,1.57,.35],l:[-.45,1.82,-2.6]},{t:11.05,p:[0,2.3,2.7],l:[0,3.7,-14]},
 {t:13.4,p:[-.12,2.25,2.4],l:[0,3.7,-14]},{t:15.6,p:[.1,2.2,2.0],l:[0,3.75,-14]},{t:16.7,p:[.35,1.9,1.6],l:[.05,3.6,-14]},{t:18.2,p:[.4,1.85,.9],l:[.05,3.2,-14]},{t:19.6,p:[.4,1.8,-.2],l:[.08,2.9,-14]},{t:20.9,p:[.55,1.72,-1.5],l:[.0,2.5,-14]},
 {t:21.6,p:[3.7,1.5,-4.9],l:[-.5,1.78,-6.15]},{t:22.6,p:[3.45,1.5,-5.5],l:[-.5,1.78,-6.15]},{t:23.0,p:[1.9,2.6,9],l:[0,4.2,-6]},{t:23.45,p:[0,5.4,58],l:[0,13.5,-3]},{t:23.93,p:[0,8.4,122],l:[0,25.5,0]}];
const CT=KEYS.map(k=>k.t),cf=(q,i)=>pchip(CT,KEYS.map(k=>k[q][i])),cp=[0,1,2].map(i=>cf('p',i)),cl=[0,1,2].map(i=>cf('l',i));
// how high up the wall the crack may climb: it always ends below the words
const textFoot=t=>{const u=clamp(t,15,20.9),p=cp.map(f=>f(u)),l=cl.map(f=>f(u)),d=Math.hypot(l[0]-p[0],l[2]-p[2]),a=Math.atan2(l[1]-p[1],d)+Math.atan(Math.tan(23*PI/180)*.24);return(p[1]+Math.tan(a)*(p[2]-Z0))/CW};
// a word fixed in the world, laid out for the camera at time `at`: d = distance, fy = height in frame (-1..1), w = share of the frame width it may fill
function W(words,{at,d,fx=0,fy=.46,w=.78,h=.075,...o}){const c=new THREE.PerspectiveCamera(46,.5625);c.position.set(...cp.map(f=>f(at)));c.lookAt(...cl.map(f=>f(at)));const H=Math.tan(23*PI/180)*d,g=line(words,{size:h*2*H,maxW:w*2*H*.5625,lit:.75,shadow:false,outDur:.45,gap:.34,lead:1.45,rows:46,edge:null,depth:5,...o});
  g.position.set(fx*H*.5625,fy*H,-d).applyQuaternion(c.quaternion).add(c.position);g.quaternion.copy(c.quaternion);if(o.lock){g.lock=1;g.off=new THREE.Vector3(fx*H*.5625,fy*H,-d)}return g}
const IV='#fff4e6',GO='#ffcf7d',RO='#ff9aa8';
const DUSK={top:'#3f8794',mid:'#f0b3a4',low:'#ffe6c4',midAt:.17,stars:0,fog:'#f8cbb4',near:80,far:460,sun:'#ffdcb4',sunP:3.2,amb:'#ffe0d8',ground:'#a8696b',ambP:1.55,dir:[-.45,.5,.8],size:46,bloom:.42,exp:1.12,sat:1.06};
const HOLLOW={...DUSK,near:22,far:120,fog:'#eba79c',sun:'#ffe2c2',sunP:2.5,amb:'#ffd3cd',ground:'#a45f66',ambP:1.55,dir:[-.4,.5,.85],size:15,bloom:.5,exp:1.04};
const LISTEN={...HOLLOW,sunP:2.4,dir:[.55,.5,.8],size:12};
const LAMP={...HOLLOW,fog:'#7a3a3c',near:16,far:80,sun:'#ffc79a',sunP:.45,amb:'#d99a90',ground:'#6a343a',ambP:.62,bloom:.62,exp:1.08,size:14};
const ECHO={...HOLLOW,fog:'#8a5664',near:14,far:70,sun:'#ffd2c0',sunP:1.0,amb:'#e6b4bd',ground:'#8a5060',ambP:1.05,dir:[.6,.7,.75],bloom:.75,exp:1.1,size:14};
const E=(t,o)=>({t,...o});
export default {dur:23.93,scripts:['or'],minSub:3,takes:[{from:0,to:30,sky:{top:'#335',mid:'#99a',low:'#fdb',stars:.01},fog:['#fff',10,100],sun:{dir:[1,1,1],color:'#fff',power:3,size:20,at:t=>t<2||t>23?[0,16,0]:t<6.4?[0,1.5,1]:t<10.6?[-.4,1.5,-2.5]:[0,2,-6]},ambient:['#fff','#888',1.5],
 env:[E(0,DUSK),E(1.5,DUSK),E(2.7,HOLLOW),E(5.5,HOLLOW),E(6.75,LISTEN),E(10.3,LISTEN),E(11,LAMP),E(15.7,LAMP),E(16.7,ECHO),E(22.6,ECHO),E(23.35,DUSK),E(24,DUSK)],
 keys:KEYS,build(s){const add=(o,...p)=>{if(p.length)o.position.set(...p);s.add(o);return o};
  // ---- the heart: two block layers, outside rose red, inside dark wine; the front falls open
  const G=.8,cut=7,cells=[],K=(i,j,k)=>i+','+j+','+k,at=(i,j,k)=>inH((i+.5)*G,(j+.5)*G,(k+.5)*G),R=rng(12);
  const crx=y=>Math.sin(y*.9)*.9+Math.sin(y*.37+1)*1.5+(Math.floor(y/2.4)%2?.8:-.8);
  const outer=new Bag(3,mat({roughness:.62})),inner=new Bag(4),front=[];const c0=new THREE.Color;
  for(let i=-32;i<32;i++)for(let j=-2;j<48;j++)for(let k=-37;k<37;k++){if(!at(i,j,k))continue;const x=(i+.5)*G,y=(j+.5)*G,z=(k+.5)*G;
    let L=0;for(let n=1;n<=4&&!L;n++)if(!at(i+n,j,k)||!at(i-n,j,k)||!at(i,j+n,k)||!at(i,j-n,k)||!at(i,j,k+n)||!at(i,j,k-n))L=n;if(!L)continue;const rim=z>cut-1.7&&z<cut;if(L>2&&!rim)continue;
    const u=clamp(y/36),a=new THREE.Color('#c02545').lerp(c0.set('#ee4a60'),ss(0,.55,u)).lerp(c0.set('#ff9d8c'),ss(.55,1.05,u)*.8);
    if(z>cut){const cr=Math.abs(x-crx(y))<.55&&L===1;front.push([x,y,z,cr?new THREE.Color('#ffb43c').multiplyScalar(2.6):a.multiplyScalar(.9+R()*.2),Math.hypot(x-crx(y),(y-13)*.55),R(),R(),R()]);continue}
    if(L===1)outer.add(x,y,z,G,G,G,'#'+a.getHexString(),{j:.09});else inner.add(x,y,z,G,G,G,rim&&L>=4?'#f2b65e':L===3?'#d8606a':(R()<.5?'#e2989a':'#dc8f93'),{j:.04,g:rim&&L>=4?1.25:1})}
  const heart=new THREE.Group();heart.add(outer.build(),inner.build());s.add(heart);
  let camZ=0;
  const op=t=>t<12?ss(1.5,2.75,t):1-ss(22.95,23.85,t);
  const fr=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1),mat({roughness:.62}),front.length),O=new THREE.Object3D;front.forEach((f,i)=>fr.setColorAt(i,f[3]));fr.frustumCulled=false;fr.castShadow=false;heart.add(fr);
  const frUp=t=>{const e=op(t);fr.visible=e<.999;if(!fr.visible)return;front.forEach(([x,y,z,,d,r1,r2,r3],i)=>{const q=clamp(e*2.1-d*.045-r1*.12),v=q*q*(3-2*q);O.position.set(x+(x*.75+(r2-.5)*14)*v,y+(r3-.35)*9*v-v*v*10,z+(10+r1*22)*v);O.rotation.set(v*r2*5,v*r3*5,v*r1*4);O.scale.setScalar(G*Math.max(0,1-v*1.02));O.updateMatrix();fr.setMatrixAt(i,O.matrix)});fr.instanceMatrix.needsUpdate=true};
  // ---- sea, far land, sky
  const sea=lake(420,s);sea.userData.U.deep.value.set('#5a9aa0');add(sea,0,-.35,0);
  const far=new Bag(8);const r8=rng(8);for(let i=0;i<120;i++){const a=PI*(.02+.96*r8()),d=250+r8()*90,h=3+r8()*r8()*20*(1-.7*Math.sin(a));far.add(Math.cos(a)*d,h/2-.4,-Math.sin(a)*d,14+r8()*26,h,14,'#b9817a')}
  for(let q=0;q<11;q++){const a=PI*(.06+.88*(q+.5)/11),d=300,y=52+r8()*70;for(let i=0;i<9;i++)far.add(Math.cos(a)*d+(r8()-.5)*62,y+(r8()-.5)*5,-Math.sin(a)*d,12+r8()*26,3+r8()*4,9,'#ffe3c8',{j:.03})}add(far.build(false));
  // ---- inside: a mirror pool, two round ghats of pale stone and a path between them; lotuses, floating lamps, strings of flowers from the roof
  const dry=(x,z,m=0)=>Math.hypot(x,z-1)<2.8+m||Math.hypot(x,z+5.8)<2.05+m||(Math.abs(x)<.8+m&&z<0&&z>-5),fl=new Bag(6,mat({roughness:.55}));
  for(let x=-4;x<=4;x+=.5)for(let z=-9;z<=5;z+=.5){if(!dry(x,z))continue;const e=!dry(x,z,-.45);fl.add(x,-.3-(e?.13:0),z,.488,.6,.488,e?'#e9b98f':['#f3d9c6','#ecccb8','#f7e2d1'][(r8()*3)|0],{j:.04})}add(fl.build());
  const pool=[];for(let i=0;pool.length<96&&i<900;i++){const x=(r8()-.5)*17,z=-13+r8()*20;if(dry(x,z,.55)||Math.abs(x)<.9&&z<-8||pool.some(q=>Math.hypot(q[0]-x,q[1]-z)<.95))continue;pool.push([x,z,r8(),r8()])}
  const lo=new Bag(9,mat({roughness:.6})),lamps=[];pool.forEach(([x,z,a,b],i)=>{if(i%5<2){for(let q=0;q<4;q++)lo.add(x+Math.cos(q*1.57+a)*.17,-.325,z+Math.sin(q*1.57+a)*.17,.34,.03,.34,'#6f9f86',{ry:a+q*1.57});const s=.8+b*.5;for(let k=0;k<3;k++)for(let q=0;q<8-k*2;q++){const g=q/(8-k*2)*TAU+k*.4+a,d=(.2-k*.06)*s;lo.add(x+Math.cos(g)*d,-.26+k*.055,z+Math.sin(g)*d,.09*s,.17*s,.045*s,['#ffb3bf','#ffc9d0','#fff0ee'][k],{ry:-g+PI/2,rx:.75-k*.28,j:.04})}lo.add(x,-.16,z,.08,.08,.08,'#ffd884')}else{lo.add(x,-.3,z,.3,.08,.3,'#c9794f',{ry:a});lo.add(x,-.25,z,.36,.05,.36,'#e39a68',{ry:a});lamps.push([x,z,a])}});add(lo.build());
  const vine=new Bag(16,mat({roughness:.7}));for(let i=0;i<46;i++){const a=r8()*TAU,q=3.2+r8()*9.5,x=Math.cos(a)*q,z=-3+Math.sin(a)*q*1.1;if(Math.abs(x)<2.6||z<-12.8||z>8)continue;let y=(x<0&&z<0?8.5:4.6)+r8()*7+Math.max(0,4-Math.abs(x))*.8;const c=r8();for(;y<27&&inH(x*1.1,y+1,z*1.05);y+=.27)vine.add(x+Math.sin(y*2+a)*.03,y,z,.15,.15,.15,(y*9|0)%7===0?'#ffd18a':c<.45?'#ffe9e6':c<.8?'#ff9fae':'#ffc6b0',{ry:y*3,rx:y*2,j:.05})}add(vine.build(false));
  const pe=new Bag(9);for(let i=0;i<46;i++){const a=r8()*TAU,q=.6+r8()*2.5;pe.add(Math.cos(a)*q,.02,1+Math.sin(a)*q,.1,.02,.13,['#ff8fa2','#ffd9d6','#fff4ea'][(r8()*3)|0],{ry:r8()*6})}add(pe.build());
  // ---- a swing made for two
  const SZ=1,sw=add(new THREE.Group(),0,30,SZ),b=new Bag(5);b.add(0,-29.36,0,2.7,.12,.8,'#b9764c');b.add(0,-29.29,0,2.5,.04,.66,'#d39365');for(const q of[-1,1]){b.add(q*1.3,-29.32,0,.1,.2,.86,'#e9b04a',{g:1.3});for(let i=0;i<150;i++)b.add(q*1.24,-29.1+i*.2,0,i%2?.05:.1,.17,i%2?.1:.05,'#d9a24a',{g:1.2});for(let i=0;i<34;i++)b.add(q*1.24+(i%2?.05:-.05),-28.7+i*.16,.04,.14,.13,.14,i%3?'#fff4ea':'#ff93a4',{ry:i,rx:i*.7})}
  sw.add(b.build());
  const swing=t=>Math.sin(t*1.95)*.5*(1-.35*ss(6.3,9,t));
  // ---- the two of them (new faces, new clothes)
  const he=add(toy(HIM)),she=add(toy(HER)),mats=g=>{const S=new Set;g.traverse(o=>{if(o.isMesh)for(const m of[].concat(o.material))S.add(m)});return[...S]};
  const cut0=new THREE.Plane(new THREE.Vector3(-1,0,0),0);for(const m of mats(she)){m.clippingPlanes=[cut0];m.clipShadows=true}
  // the echo: her, three times, made of light. She has no reflection in the water (layer 1); he does.
  const EC=[{t:18.8,out:20.12,p:[.42,-.3,-12.3]},{t:20.2,out:21.35,p:[.36,-.3,-9.5]},{t:21.3,out:22.42,p:[-.5,0,-6.55]}].map((e,i)=>{const g=add(toy({...HER,seed:5+i*2}));e.g=g;e.c=new THREE.Plane(new THREE.Vector3(0,-1,0),0);g.traverse(o=>o.layers.set(1));for(const m of mats(g)){m.clippingPlanes=[e.c];if(!m.emissiveMap&&m.map)m.emissiveMap=m.map;m.emissive.set(m.map?'#ffffff':m.color);m.emissiveIntensity=[.36,.3,.14][i]}g.position.set(...e.p);g.scale.setScalar(1);return e});
  // she is there (1) or gone (0): the sweep runs left<-right and the blocks she was made of blow away
  const here=t=>t<8?1-ss(3.0,4.15,t):t<13?ss(10.75,11.35,t):1-ss(15.85,16.55,t);
  const SHE=t=>t<8?[.6,.6,SZ+swing(t),-.12]:[.82,0,-6,-PI/2+.42],HE=TR([[0,-.6,.6,SZ,.12],[6.0,-.6,.6,SZ,.12],[6.3,-.55,.02,.1,.5],[6.6,-.52,0,-1.0,1.3],[7.5,-.52,0,-1.1,1.3],[7.95,-.5,0,-2.6,.6],[8.2,-.5,0,-2.7,.42],[10.35,-.5,0,-2.7,.42],[10.6,-.65,0,-4.0,2.7],[11.0,-.82,0,-6,PI/2-.42],[15.9,-.82,0,-6,PI/2-.42],[16.6,-.62,0,-5.4,2.75],[18.8,-.55,0,-5.2,2.95],[20.9,-.52,0,-5.35,3.05],[21.5,-.5,0,-5.74,PI-.5],[24,-.5,0,-5.74,PI-.5]]);
  const PC=['#ff9fb0','#ffc4cb','#fff1ec','#ff8094','#ffe2c4'],petal=(O,q,r)=>{O.rotation.set(q*r[2]*9+r[0]*6,q*r[3]*9+r[1]*6,q*4);O.scale.set(.1,.022,.075).multiplyScalar((.75+.6*r[4])*Math.min(1,(1-q)*2.2))};
  const dust=add(swarm(620,PC,(i,t,O,r)=>{const h=here(t);if(h<=0&&!(t<6.2||(t>16&&t<18.6)))return false;if(h>=1)return false;const P=SHE(t<8?3.5:12),sit=t<8,y0=r[1]*(sit?1.3:1.8)+(sit?.05:0),x0=(r[0]-.5)*(y0<.8&&!sit?.8:.62),rise=t>8&&t<13;
     const g=(.5-x0)/1.0,T0=rise?lerp(10.78,11.3,1-g):t<8?lerp(3.05,4.1,g):lerp(15.88,16.5,g),q=rise?(T0-t)/.75:(t-T0)/2.1;if(q<=0||q>=1)return false;const k=q*q*.6+q*.4;
     O.position.set(P[0]+x0+k*(1.3+r[2]*2.6)+Math.sin(q*7+r[3]*9)*.2*q,P[1]+y0+k*(.6+r[3]*2.6),P[2]+(r[4]-.5)*.4+k*(r[2]-.6)*2.2);petal(O,q,r)},{seed:21,m:mat({emissive:'#a05a5a',emissiveIntensity:.35})}));
  // the echo gathers out of petals and goes back into them; the last one flies apart from where he touches her
  add(swarm(1500,PC,(i,t,O,r)=>{const e=EC[i%3],n=i%3,y0=r[1]*1.85,x0=(r[0]-.5)*(y0<.8?.85:.62),a=(t-(e.t-.28+y0*.2))/.4;let q;if(a<1){q=1-(a+.9)/1.9;if(q<=0||q>=1||t<e.t-.75)return false;const g=r[2]*TAU+q*4,d=q*(.7+r[3]*1.1);O.position.set(e.p[0]+x0+Math.cos(g)*d,e.p[1]+y0*(1-q*.8),e.p[2]+Math.sin(g)*d)}
     else{const hd=n===2?Math.hypot(y0-1.15,x0+.1)*.22:y0*.12;q=(t-e.out-hd)/(n===2?1.5:.95);if(q<=0||q>=1)return false;const k=1-(1-q)**2;if(n===2)O.position.set(e.p[0]+(r[3]-.4)*2.6*k,e.p[1]+y0+k*(.4+r[4]*2.2)+(x0*.6),e.p[2]-k*(.3+r[2]*2.6));else O.position.set(e.p[0]+x0+(r[2]-.5)*1.9*k,e.p[1]+y0+k*(.3+r[3]*1.3),e.p[2]+k*(r[4]*1.9))}petal(O,q,r)},{seed:23,m:mat({emissive:'#ff9c9c',emissiveIntensity:.55})}));
  add(swarm(420,['#ffe0a0','#fff0cc','#ffcf80'],(i,t,O,r)=>{const y=(r[1]*9+t*.12*(r[3]-.3)+9)%9;const mz=-13+r[2]*18;if(mz>camZ-4||t>20.8&&t<22.9)return false;O.position.set((r[0]-.5)*9+Math.sin(t*.5+r[2]*9)*.3,y,mz);O.scale.setScalar(t>2.3&&t<23.2&&(i<150||t>16.2)?(.012+.016*r[4])*(i<150?1:1.5*ss(16.2,17.4,t)*(.65+.35*Math.sin(t*3+i))):0)},{seed:31,m:glow()}));
  // ---- his question: rings of sound. Out to the wall when he asks, back into his ear when he listens
  const NR=64,ring=(n,f)=>{const g=glow();g.transparent=true;return add(swarm(NR*n,['#ffe2ab','#ffd07a','#fff3da'],(i,t,O)=>{const q=f((i/NR)|0,t);if(!q)return false;const a=(i%NR)/NR*TAU,ca=Math.cos(a)*q.r,sa=Math.sin(a)*q.r;O.position.copy(q.p).addScaledVector(q.u,ca).addScaledVector(q.v,sa);O.lookAt(q.p);O.scale.set(q.s,q.s,Math.min(q.s*1.0,.2))},{seed:41,m:g}))};
  const basis=(a,b)=>{const d=b.clone().sub(a).normalize(),u=new THREE.Vector3(0,1,0).cross(d).normalize();return{d,u,v:d.clone().cross(u)}};
  const M0=new THREE.Vector3(-.12,1.34,-.95),WC=new THREE.Vector3(.5,2.3,Z0+.9),B1=basis(M0,WC);
  ring(6,(n,t)=>{const q=(t-6.4-n*.12)/.75;if(q<=0||q>=1)return;return{p:M0.clone().lerp(WC,q),r:.07+q*q*1.2+q*1.1,s:.022+.08*q*(1-q*.5),u:B1.u,v:B1.v}});
  const EAR=new THREE.Vector3(-.1,1.46,-2.72),FR=new THREE.Vector3(.95,1.95,-1.75),B2=basis(FR,EAR);
  ring(7,(n,t)=>{const q=(t-8.72-n*.24)/1.15;if(q<=0||q>=1||t>10.6)return;return{p:FR.clone().lerp(EAR,q),r:.62*(1-q)**.9+.05,s:.028*(1-ss(10.25,10.55,t))*(1-q*.45)*Math.min(1,q*7),u:B2.u,v:B2.v}});
  // ---- the lamp, and one rose between them
  const lampL=new THREE.PointLight('#ff9a48',0,40,1),dia=new Bag(14);dia.add(0,.05,0,.3,.1,.3,'#c9794f');dia.add(0,.12,0,.42,.07,.42,'#e39a68');dia.add(0,.15,0,.3,.04,.3,'#8a4a30');add(dia.build(),0,.0,-3.9);add(lampL,0,.9,-3.6);
  const lampOn=t=>env(t,10.55,11.1,15.7,16.2);
  add(swarm(16,['#ffb13d','#ffe08a','#ff7a2a'],(i,t,O,r)=>{const a=lampOn(t);if(a<=0)return false;const q=(r[0]+t*1.9)%1;O.position.set(Math.sin(t*9+r[1]*9)*.03+(r[1]-.5)*.12*(1-q),.2+q*.34*a,-3.9+(r[2]-.5)*.1*(1-q));O.scale.setScalar(.1*(1-q)*a)},{seed:51,m:glow(),gain:2}));
  // floating lamps: his voice lights them as it passes
  add(swarm(lamps.length*4,['#ffd98a','#ffb95e'],(i,t,O,r)=>{const[x,z,a]=lamps[(i/4)|0],T0=6.55+Math.hypot(x+.1,z+1)*.085,u=ss(T0,T0+.35,t)*(1-ss(22.9,23.4,t));if(u<=0)return false;const q=(r[0]+t*(1+r[1]*.4))%1;O.position.set(x+(r[2]-.5)*.05,-.2+q*.19,z+(r[3]-.5)*.05);O.rotation.set(0,a,0);O.scale.setScalar(.1*(1-q*.8)*u*(t>16.4&&t<22.9?1.15:.9))},{seed:52,m:glow(),gain:1.7}));
  const herL=new THREE.PointLight('#ffc2bd',0,14,1.4),fill=new THREE.PointLight('#ffd9c4',0,20,1.2);add(herL);add(fill);
  const rose=add(new THREE.Group()),rb=new Bag(15);rb.add(0,-.2,0,.03,.44,.03,'#5b9457');rb.add(.07,-.18,0,.13,.03,.07,'#4e9447',{rz:.5});rose.add(rb.build());
  const PT=26,pet=add(swarm(PT,['#d3162e','#b3102a','#ee3346'],(i,t,O,r)=>{if(t<11.2||t>16.4)return false;const g=ss(11.2,11.55,t),a=i*2.4,q=.03+.115*Math.sqrt(i/PT),T0=14.85+r[0]*.55,f=Math.max(0,t-T0);const y=rose.position.y+.13-(i/PT)*.09;O.position.set(rose.position.x+Math.cos(a)*q+Math.sin(f*5+r[1]*9)*.16*Math.min(1,f*2)+(r[2]-.5)*f*.7,Math.max(.03,y-f*.75-f*f*.7),rose.position.z+Math.sin(a)*q+(r[3]-.4)*f*.6);O.rotation.set(f*r[1]*7,a,.4-i*.02+f*3*r[2]);O.scale.set(.085*g,.075*g,.05*g)},{seed:61,shadow:true}));
  // ---- the wall that answers
  const inW=(x,y,z)=>inH(x,Math.max(y,1.6),z),wl=add(wall(inW)),shad=shadows();
  const wb=new Bag(18);for(let x=-20;x<20;x+=.8)for(let y=0;y<32;y+=.8)if((Math.abs(x+.4)>5.7||y>15.8)&&inH(x+.4,Math.max(y+.4,1.6),Z0))wb.add(x+.4,y+.4,Z0-.7,.8,.8,1.6+r8()*.3,['#e2989a','#dc8f93','#e7a3a1'][(r8()*3)|0],{j:.03});add(wb.build());
  // ---- words
  const top={fy:.52,lock:1},wd=[W([['ହୃଦୟର',.16],['ଏଇ',1.56,{color:GO}]],{...top,at:.9,d:6,h:.062,color:IV,out:2.2,exit:'rise',outDur:.35}),
   W([['ଶୂନ୍ୟତାକୁ',2.42]],{...top,at:3.6,d:5.4,h:.072,color:IV,out:4.5,exit:'rise',outDur:.35,inDur:.5}),
   W([['ଆଜି',5.72],['ପଚାରି',6.36,{color:GO}]],{...top,at:6.6,d:3.2,h:.062,color:IV,out:7.42,exit:'rise',outDur:.35}),
   W([['ମୁଁ',7.66],['ଯେବେ',7.92],['ଶୁଣେ',9.02,{color:GO}]],{...top,at:8.6,d:2.6,h:.058,color:IV,out:10.3,exit:'rise'}),
   W([['ପ୍ରତାରଣା',11.16]],{...top,at:11.8,d:6,h:.07,color:RO,out:12.12,exit:'rise',outDur:.34}),
   W([['କିଏ',12.46],['କାହାକୁ',13.48],['ଦେଇଛି',14.8,{color:RO}]],{...top,at:13.6,d:6,h:.057,color:IV,out:15.85,exit:'fall'}),
   W([['ପ୍ରତିଧ୍ୱନି',16.6],['କହେ',17.94]],{...top,at:17.4,d:5.5,h:.06,color:IV,out:18.55,exit:'rise',outDur:.35}),
   ...[[18.82,20.0,.056],[20.24,21.3,.068],[21.58,22.6,.08]].map(([a,b,h])=>W([['ତୁମେ',a]],{...top,at:19.4,d:2.7,h,color:a>21?GO:IV,out:b,exit:'rise',outDur:.4}))];wd.forEach(g=>add(g));
  // ---- poses
  const mix=(a,b,u)=>{const o={...b};for(const k of['armL','armR'])if(a[k]&&b[k])o[k]=a[k].map((v,i)=>lerp(v,b[k][i],u));for(const k of['headX','headY','lean','tilt','wind','kneel'])o[k]=lerp(a[k]||0,b[k]||0,u);return o};
  const PS=L=>t=>{let i=L.length-1;while(i>0&&t<L[i][0])i--;const a=L[i][1](t),w=L[i][2]??.3;return i&&t<L[i][0]+w?mix(L[i-1][1](t),a,ss(0,1,(t-L[i][0])/w)):a};
  const rest={armL:[-.15,.14,.25],armR:[-.15,.14,.25]};
  const heP=PS([[0,t=>({sit:1,face:t<2.95?'smile':'sad',armL:[-.75,.1,.55],armR:[-.75,.15,.5],headY:.5*ss(2.6,3.1,t),headX:.02+.3*ss(4.3,5.1,t)-.3*ss(5.5,5.9,t)})],
    [6.12,t=>({walk:t*9,amp:.8,armL:[-.5,.3,.6],armR:[.3,.3,.6],face:'sad'}),.2],[6.42,t=>({armL:[-1.75,-.22,1.35],armR:[-1.75,-.22,1.35],lean:.14*env(t,6.4,6.6,7.2,7.5),headX:-.12,face:t>6.42&&t<7.3?'shout':'sad'}),.22],
    [7.5,t=>({armR:[-.62,-.42,1.7],armL:[-.12,.12,.25],headX:.02,face:'sad'}),.4],[8.75,t=>({armR:[-2.0,.62,1.95],armL:[-.15,.12,.3],tilt:-.14,headY:-.05,headX:.02,face:t>9.0&&t<10.3?'shut':'sad'}),.4],
    [10.35,t=>({walk:t<10.95?t*9:null,armL:[-1.25,-.05,.3],armR:[-.15,.15,.3],face:'open'}),.5],[14.75,()=>({armL:[-1.05,.05,.3],armR:[-.15,.15,.3],headX:.15,face:'sad'}),.4],
    [15.95,()=>({...rest,face:'sad',headX:.12}),.6],[18.7,t=>({armR:[-.5*ss(19,20.8,t),.12,.3],armL:[-.15,.14,.25],headX:-.05,face:'open'})],[21.2,t=>({armL:[-1.92*ss(21.55,22.1,t),-.42,.05],armR:[-.15,.14,.25],headX:-.04,face:t>22.75?'sad':'smile'}),.5]]);
  const sheP=PS([[0,t=>({sit:1,face:'smile',armL:[-.75,.15,.5],armR:[-.75,.1,.55],headY:-.45,wind:.4})],[10,t=>({armR:[-1.25,-.05,.3],armL:[-.15,.15,.25],face:'open',wind:.35})],[14.75,()=>({armR:[-1.05,.05,.3],armL:[-.15,.15,.25],headX:.16,face:'sad',wind:.35}),.4]]);
  return (t,cam)=>{camZ=cam.position.z;for(const g of wd)if(g.lock){g.position.copy(g.off).applyQuaternion(cam.quaternion).add(cam.position);g.quaternion.copy(cam.quaternion)}
   const bt=(q=>Math.exp(-q*8)*Math.sin(Math.min(q*14,PI))+.6*(q>.22?Math.exp(-(q-.22)*9)*Math.sin(Math.min((q-.22)*14,PI)):0))((t%.73+.73)%.73),far1=t<2.4||t>22.9;heart.scale.setScalar(1+(far1?.045*bt*(t<2.4?1-ss(1.5,2.2,t):ss(23,23.6,t)):0));frUp(t);
   sw.rotation.x=swing(t)/-29;sw.rotation.z=.006*ss(3.1,4.2,t);
   const hp=HE(t),rd=1-ss(6.0,6.2,t);hp[2]+=swing(t)*rd;hp[1]+=0;he.position.set(hp[0],hp[1]-(t<5.9?.0:0),hp[2]);he.rotation.set(0,hp[3],0);he.userData.pose(t,heP(t));
   const sp=SHE(t),h=here(t);she.visible=h>0&&(t<5||t>10);she.position.set(sp[0],sp[1],sp[2]);she.rotation.set(0,sp[3],0);she.userData.pose(t,sheP(t));cut0.constant=h>=1?1e3:sp[0]+lerp(-.62,.62,h);
   lampL.intensity=lampOn(t)*8*(1+.05*Math.sin(t*17)+.04*Math.sin(t*29));
   rose.visible=t>11.2&&t<16.3;rose.position.set(0,1.18,-5.72);rose.scale.setScalar(ss(11.2,11.5,t)*(1-ss(15.9,16.2,t)));
   cam.layers.enable(1);let hl=0;EC.forEach((e,n)=>{const a=ss(e.t-.3,e.t+.3,t),b=t>e.out?clamp((t-e.out)/(n===2?.5:.35)):0;e.g.visible=a>0&&b<1;if(!e.g.visible)return;e.c.constant=b>0?e.p[1]+2.1*(1-b)+.0:a>=1?1e3:e.p[1]+2.1*a;const fl=n<2?Math.sin(t*1.6+n)*.03:0;e.g.position.y=e.p[1]+fl;e.g.rotation.y=n===2?.5:-.05;const q=a*(1-b);if(q>hl){hl=q;herL.position.set(e.p[0]+(n===2?1.5:.5),e.p[1]+1.9,e.p[2]+(n===2?.5:1.7))}
    e.g.userData.pose(t,{face:n===2&&t<22.2?'smile':n===2?'open':'smile',wind:.6,armL:[-.2-.0*n,.35,.2],armR:n===2?[-1.1*ss(21.7,22.3,t),.0,.35]:[-.5-.5*ss(e.t+.2,e.t+.8,t),.15,.3]})});herL.intensity=hl*.75;fill.position.set(1.9,2.4,t>21?-5:.5);fill.intensity=1.5*env(t,20.9,21.5,22.6,22.9)+2.2*env(t,6.5,7,10.3,10.8);
   sea.userData.U.rp.value.set(t<12?-.1:t<20?.4:.36,t<12?-1:t<20?-12.3:-9.5,0,0);sea.userData.U.pulse.value=1.0*env(t,6.5,6.8,7.6,8.8)+1.2*env(t,16.4,16.9,21,21.6);
   const dl=ss(11.55,11.95,t),ang=t<12.4?0:pchip([12.4,12.75,13.35,13.8,14.55,14.95],[0,PI/2,PI/2,-PI/2,-PI/2,-TAU])(Math.min(t,14.95));
   const rings=[];for(let n=0;n<6;n++){const q=t-7.1-n*.13;if(q>0&&q<1.3)rings.push([q*62,.32*(1-q/1.3)])}for(let n=0;n<10;n++){const q=t-16.45-n*.28;if(q>0&&q<1.9)rings.push([q*44,.42*(1-q/1.9)])}
   wl.userData.set({top:textFoot(t),pics:[],rings,cy:28,shade:lampOn(t)>0?shad({a:lampOn(t),dag:dl,ang,drop:ss(14.75,15.1,t),apart:ss(15,15.7,t)}):null,crack:ss(14.95,15.45,t),cg:lerp(1,.8,ss(16,17,t)),cw:lerp(2.3,1.25,ss(16,17,t))});
  }}}]};
