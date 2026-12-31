// Where every stop stands on the island, the one camera path past all of them, the light through the day, and the land itself.
import * as THREE from 'three';import * as K from './kit.js';import * as R from './real.js';import {nz} from './panels.js';import {C,sheet,thread} from './cut.js';import {ridge} from './cut.js';import {FJ} from './film.js';import {clamp,lerp,ss,rng} from './lib.js';
export const R0=18;const RAD=Math.PI/180;
// i: scene, a: degrees round the island, k: which of its camera keys are used, v: when it is on the ground, y, z: offsets, tilt: big sheets lean up towards us like boards
const z=t=>t+FJ.dl,W0=FJ.wide[0],W1=FJ.wide[1];
const BASE=[
 {i:1,a:0,k:[-1,10.2],v:[-1,14]},
 {i:2,a:38,k:[10.9,16.3],v:[6,21]},
 {i:3,a:76,k:[17.2,24.1],v:[13,28]},
 {i:4,a:114,k:[25.0,30.1],v:[20,35]},
 {i:5,a:152,k:[31.2,34.5],v:[27,39]},
 {i:6,a:191,k:[35.3,43.1],v:[31,48]},
 {i:7,a:233,k:[44.2,53.5],v:[39,58]},
 {i:8,a:276,k:[54.4,z(65.1)],v:[49,z(70)]},
 {i:9,a:318,k:[z(66.3),z(72)],v:[z(61),z(77)]},
 {i:10,a:360,k:[z(78.6),99],v:[W1-1,99]}];
const PAPER=Object.fromEntries([1,2,3,4,5,6,7,8,9,10].map(i=>[i,{prune:14}]));
// only the deep outer cliff, for the wide view
export function skirt(m){const p=m.geometry.attributes.position,x=m.geometry.index,K=[];for(let i=0;i<x.count;i+=3){const t=[x.getX(i),x.getX(i+1),x.getX(i+2)];if(t.some(j=>Math.max(Math.abs(p.getX(j)),Math.abs(p.getZ(j)))>26.9))K.push(...t)}m.geometry.setIndex(K);m.frustumCulled=false;return m}
export function route(film,SC){const stops=BASE.map(b=>{const d={...b,...(film==='paper'?PAPER[b.i]:{})};const M=new THREE.Matrix4().makeRotationY(d.a*RAD),T=new THREE.Matrix4().makeTranslation(d.x||0,d.y||0,R0+(d.z||0));M.multiply(T);if(d.tilt)M.multiply(new THREE.Matrix4().makeRotationX(d.tilt*RAD));d.M=M;d.all=d.i!==1;if(d.tilt)d.legs=1;return d});
 const keys=[];const cy=(v,M,a0)=>{const q=new THREE.Vector3(...v).applyMatrix4(M);let a=Math.atan2(q.x,q.z);while(a<a0-Math.PI)a+=2*Math.PI;while(a>a0+Math.PI)a-=2*Math.PI;return [a,Math.hypot(q.x,q.z),q.y]};
 for(const d of stops){const s=SC[d.i-1];for(const q of s.keys)if(q.t>=d.k[0]-1e-6&&q.t<=d.k[1]+1e-6)keys.push({t:q.t,p:cy(q.p,d.M,d.a*RAD),q:cy(q.q,d.M,d.a*RAD),f:cy(q.f,d.M,d.a*RAD),ap:q.ap,fov:q.fov,sy:q.sy,s:d.i});
  if(d.h){const o=keys.filter(k=>k.s===d.i).pop();keys.push({...o,t:d.h,p:[o.p[0]+.01,o.p[1]-.5,o.p[2]-.2]})}
  const own=keys.filter(k=>k.s===d.i);if(own.length===1&&d.k[1]-own[0].t>.5){const o=own[0];keys.push({...o,t:d.k[1],p:[o.p[0]+.03,o.p[1]-.4,o.p[2]-.1]})}
  if(!keys.some(k=>k.s===d.i))throw new Error('no camera keys for stop '+d.i)}
 // the reveal: up and away until the whole island is one piece of land, then down to the home we began with
 const E=360*RAD;keys.push({t:W0+1.5,p:[E-.12,86,66],q:[E-.04,1.5,-2],f:[E,16,0],ap:.05,fov:46,sy:.035},{t:W1-.7,p:[E+.03,84,65],q:[E,1.5,-2],f:[E,16,0],ap:.05,fov:46,sy:.035});
 keys.sort((a,b)=>a.t-b.t);return {stops,keys}}
// ---- light: one day, one evening, one new morning
const P3={day:{sky:['#f9cf82','#ffdf9e','#f8cc86','#ecb068'],key:'#ffd092',ki:4.7,kp:[-8,6.5,5],fill:'#ffd9b0',fi:.28,ei:.3,dome:1.2,dc:'#ffe6c8',exp:.84,sat:1.02,fog:'#eadfc0',scr:0,vig:.12,bloom:.2},
 eve:{sky:['#b8602f','#e08a45','#a8472a','#3a140e'],key:'#ffbf80',ki:3.0,kp:[-7,6,6.5],fill:'#c98a68',fi:.34,ei:.27,dome:.62,dc:'#ffb98a',exp:1.0,sat:1.03,fog:'#9a4a2a',scr:.55,vig:.4,bloom:.3},
 red:{sky:['#7a1c0c','#c8451c','#7a1a0c','#280804'],key:'#ff9a5a',ki:3.2,kp:[-6,7,8],fill:'#c05030',fi:.3,ei:.2,dome:.4,dc:'#ff9a70',exp:1.0,sat:1.08,fog:'#8a2c14',scr:.6,vig:.45,bloom:.34}};
const DAY={...P3.day,sky:['#f8d894','#ffe9b8','#f7e2b0','#e9cf98'],key:'#ffe0ae',ki:3.7,ei:.55,exp:1.03,sat:1.16,fog:'#f2dfb0',dome:1.15,scr:0,vig:.08,bloom:.16};
const PP={day:DAY,no:{...DAY,sky:['#ef9a4a','#c9502a','#7e2616','#4a140c'],key:'#ffd09a',ki:3.4,ei:.45,dome:.75,fill:'#ff9a6a',fog:'#b8603a',vig:.28,bloom:.2},dusk:{...DAY,sky:['#f3b567','#dd8f52','#a8714c','#80553a'],key:'#ffce94',ki:3.0,ei:.42,dome:.70,fog:'#c98a58',vig:.24,bloom:.24,exp:.92},wide:{...DAY,sky:['#f0e2ba','#f2e3bb','#efdcae','#e6cc96'],fog:'#ecdcb0',ki:4.1,vig:.10},dawn:{...DAY,sky:['#ffeab0','#ffe6a8','#f9d592','#efc27a'],ki:3.9,exp:.88}};
const TL=[[-1,'day'],[6.6,'day'],[6.85,'no'],[7.9,'no'],[8.7,'day'],[10.3,'day'],[11.1,'dusk'],[16.4,'dusk'],[17.2,'day'],[W0,'day'],[W0+1.2,'wide'],[W1-.8,'wide'],[W1+.8,'dawn'],[199,'dawn']];
const cc=new Map(),col=c=>{if(!cc.has(c))cc.set(c,new THREE.Color(c));return cc.get(c)};
export function light(film,t){const X=film==='paper'?PP:P3;let i=0;while(i<TL.length-2&&t>=TL[i+1][0])i++;const i0=i;const A=X[TL[i][1]],B=X[TL[i+1][1]],w=ss(TL[i][0],TL[i+1][0],t),n=k=>lerp(A[k],B[k],w),c=(a,b)=>col(a).clone().lerp(col(b),w);const o={};for(const k of ['ki','fi','ei','dome','exp','sat','scr','vig','bloom'])o[k]=n(k);for(const k of ['key','fill','dc','fog'])o[k]=c(A[k],B[k]);o.kp=A.kp.map((v,i)=>lerp(v,B.kp[i],w));o.sky=A.sky.map((v,i)=>c(v,B.sky[i]).multiplyScalar(lerp(1.1,1.1,w)));if(film!=='paper')o.scr=Math.max(o.scr,.42*ss(3.1,3.7,t)*(1-ss(9.4,9.9,t)),.42*ss(21.9,22.4,t)*(1-ss(37.4,38,t)));return o}
// ---- the land. h(x,z) is its height; gorges are cut where the bridges stand
const loc=(x,z,a)=>{const c=Math.cos(a*RAD),s=Math.sin(a*RAD);return [x*c-z*s,x*s+z*c-R0]};
export function height(x,z,hill=1){const r=Math.hypot(x,z),a=Math.atan2(x,z);let y=.05*(nz(x*.8+9,z*.8+9,3)-.5)+hill*3.0*ss(12.6,5.5,r)*(.75+.7*nz(x*.16+20,z*.16+20,3));const e=25.0+.9*Math.sin(a*5+1)+1.3*(nz(Math.cos(a)*3+7,Math.sin(a)*3+7,3)-.5);y-=9*ss(e,e+1.5,r)+ss(e-1.2,e,r)*.25+Math.max(0,r-e-1.5)*5;
 return y}
export function ground(film,RT,SH){if(film==='paper'){const G=SH.ground(height,R0,{skirt});posts(G,RT);return G}const G=new THREE.Group();const dirt=BASE.map(b=>b.a);const mix=(x,z)=>{let m=-.1;for(const a of dirt){const [u,v]=loc(x,z,a);m=Math.max(m,1.15*Math.exp(-(u*u/5+(v-1.2)**2/6)))}const r=Math.hypot(x,z);const h=height(x,z);if(h<-.35)return 1.9+.5*Math.sin(h*4+nz(x,z,2)*3);return Math.max(m,.75*Math.exp(-((r-20.6)**2)/.9))};const T=R.terrain(height,{w:54,d:54,n:420,mix}),far0=skirt(R.terrain(height,{w:84,d:84,n:260,mix}));G.add(T,far0);
 const sec=[],NS=12;for(let s=0;s<NS;s++){const F=R.forest(52,r=>{const a=(s+r())/NS*6.283,q=3+r()*10.6,x=Math.sin(a)*q,z=Math.cos(a)*q,h=height(x,z);return h<-.5?null:[x,h-.06,z]},{s:.85,seed:s+5}),
 L=R.grass(1250,r=>{const a=(s+r())/NS*6.283,q=14+r()*11,x=Math.sin(a)*q,z=Math.cos(a)*q,h=height(x,z);if(h<-.3||h>.2)return null;for(const b of dirt){const [u,v]=loc(x,z,b);if(u*u/4.4+(v-1)**2/5<1)return null}return [x,h-.01,z]},{h:.12,seed:s+3});const L2=R.grass(420,r=>{const a=(s+r())/NS*6.283,q=22.5+r()*2.2,x=Math.sin(a)*q,z=Math.cos(a)*q,h=height(x,z);return h<-.3?null:[x,h-.01,z]},{h:.30,seed:s+40});L.add(L2);sec.push([(s+.5)/NS*6.283,F,L]);G.add(F,L)}G.traverse(o=>{if(o===T||o===far0)o.castShadow=false});
 // the gold thread lies along the road all the way round
 posts(G,RT);G.add(marigolds(-14,100));
 const gchain=()=>new THREE.Group();const pts=[];for(let d=0;d<=366;d+=2.5){const q=21.6+.28*Math.sin(d*.13),x=Math.sin(d*RAD)*q,z=Math.cos(d*RAD)*q;let h=height(x,z);pts.push([x,(h<-.4?-.02:h)+.05,z])}G.add(gchain(pts,.034));const big=gchain(pts.map(([x,y,z])=>[x*1.07,y+.08,z*1.07]),.13,{L:1.5});big.visible=false;G.add(big);
 const cl=[];const rr=rng(4);for(let i=0;i<44;i++){const a=rr()*6.283,q=26+rr()*15,c=R.cloud(1.6+rr()*2.4,i+3);c.position.set(Math.sin(a)*q,-6.5-rr()*3,Math.cos(a)*q);c.rotation.y=rr()*6;cl.push([c,c.position.clone(),rr()*6]);G.add(c)}
 G.up=(t,a,far)=>{big.visible=!!far&&t>53.35&&t<55.3;far0.visible=!!far;for(const [b,F,L] of sec){const d=Math.abs(Math.atan2(Math.sin(a-b),Math.cos(a-b)));F.visible=far||d<1.25;L.visible=far||d<.85}cl.forEach(([c,p,s])=>c.position.set(p.x+.5*Math.sin(t*.2+s),p.y+.12*Math.sin(t*.5+s),p.z+.5*Math.cos(t*.2+s)))};return G}

function posts(G,RT){const wd=()=>K.pbr('dark_wood',1,1,{color:'#8a5836'});for(const s of RT.stops)if(s.tilt){const b=new THREE.Group();b.applyMatrix4(new THREE.Matrix4().makeRotationY(s.a*RAD).multiply(new THREE.Matrix4().makeTranslation(0,0,R0+(s.z||0))));for(const x of [-1.5,1.5]){const top=s.y+1.1,m=K.cyl(.09,.11,top+.5,wd(),x,-.5,-1.35,12),n=K.cyl(.07,.08,Math.max(.4,s.y-.7),wd(),x,-.25,1.0,12);b.add(m,n)}G.add(b)}}

// where the land still holds near its edge, for the rim of flowers
export const rim=(a,q=24.7,lo=-.16)=>{for(;q>21;q-=.12){const y=height(Math.sin(a)*q,Math.cos(a)*q,0);if(y>lo)return [q,y]}return null};
// real marigolds and hibiscus along the near edge, between two angles (3D scenes only)
function marigolds(a0,a1){const G=new THREE.Group(),r=rng(12),N=760,P=[],gs=new THREE.SphereGeometry(1,7,5);const pet=[];for(const [n,R_,y,s,t] of [[15,.085,0,.050,.15],[12,.062,.030,.045,.5],[8,.036,.052,.038,.9],[1,0,.066,.034,0]])for(let i=0;i<n;i++){const a=i/n*6.283+y*9;const g=gs.clone().scale(s,.34*s,.8*s).rotateZ(t).rotateY(-a).translate(Math.cos(a)*R_,y,Math.sin(a)*R_);pet.push(g)}
 const mrg=L=>{const p=[],n=[],ix=[];let o=0;for(const g of L){p.push(...g.attributes.position.array);n.push(...g.attributes.normal.array);for(const i of g.index.array)ix.push(i+o);o+=g.attributes.position.count}const q=new THREE.BufferGeometry();q.setAttribute('position',new THREE.Float32BufferAttribute(p,3));q.setAttribute('normal',new THREE.Float32BufferAttribute(n,3));q.setIndex(ix);return q};
 const lf=[];for(let i=0;i<9;i++){const a=i*2.4,l=.10+.03*(i%3);lf.push(new THREE.SphereGeometry(1,6,4).scale(l,.012,.034).translate(l,0,0).rotateZ(.75-.07*i).rotateY(a).translate(0,.02+.012*i,0))}lf.push(new THREE.CylinderGeometry(.008,.011,.30,5).translate(0,.15,0));
 const F=new THREE.InstancedMesh(mrg(pet),new THREE.MeshStandardMaterial({roughness:.72}),N),B=new THREE.InstancedMesh(mrg(lf),new THREE.MeshStandardMaterial({color:'#5d7a2c',roughness:.8,side:2}),N),M=new THREE.Matrix4(),q=new THREE.Quaternion(),e=new THREE.Euler(),c=new THREE.Color();let k=0;for(let i=0;i<N;i++){const a=(a0+(a1-a0)*r())*RAD,w=i%5<2?rim(a,26.3-1.0*r(),-1.3):rim(a,24.9-1.5*r()*r());if(!w)continue;const s=.75+r()*.75,x=Math.sin(a)*w[0],z=Math.cos(a)*w[0];e.set((r()-.5)*.35+.25*Math.cos(a),r()*6,(r()-.5)*.35);q.setFromEuler(e);M.compose(new THREE.Vector3(x,w[1]-.02,z),q,new THREE.Vector3(s,s,s));B.setMatrixAt(k,M);M.compose(new THREE.Vector3(x,w[1]+.29*s,z),q,new THREE.Vector3(s*1.05,s*1.05,s*1.05));F.setMatrixAt(k,M);F.setColorAt(k,c.set(['#f29a1e','#f7b733','#e8761a','#c5321f','#f6c95a'][r()*5|0]));k++}F.count=B.count=k;F.castShadow=B.castShadow=true;F.receiveShadow=true;F.frustumCulled=B.frustumCulled=false;G.add(B,F);return G}
