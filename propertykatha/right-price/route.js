// Where every stop stands on the island, the one camera path past all of them, the light through the day, and the land itself.
import * as THREE from 'three';import * as K from './kit.js';import * as R from './real.js';import {nz} from './panels.js';import {C,sheet,thread} from './cut.js';import {ridge} from './cut.js';import {clamp,lerp,ss,rng} from './lib.js';import {gchain} from './price.js';
export const R0=18;const RAD=Math.PI/180;
// i: scene, a: degrees round the island, k: which of its camera keys are used, v: when it is on the ground, y, z: offsets, tilt: big sheets lean up towards us like boards
const BASE=[
 {i:1,a:11,k:[-1,9.0],v:[-1,13]},
 {i:2,a:45,k:[10.2,16.9],v:[6,22]},
 {i:3,a:78,k:[18.0,21.2],v:[11,27],tilt:44,y:2.25},
 {i:4,a:111,k:[22.6,26.9],v:[17,32]},
 {i:5,a:144,k:[28.0,31.2],v:[22,37]},
 {i:6,a:178,k:[32.2,37.1],v:[27,42]},
 {i:7,a:212,k:[38.2,40.9],v:[32,47]},
 {i:8,a:246,k:[42.0,45.9],v:[37,53]},
 {i:9,a:280,k:[47.1,52.6],v:[41,57],tilt:44,y:2.25},
 {i:10,a:371,k:[55.7,70],v:[52.4,99]}];
const PAPER={1:{prune:12},7:{prune:12},10:{prune:12}};
// only the deep outer cliff, for the wide view
export function skirt(m){const p=m.geometry.attributes.position,x=m.geometry.index,K=[];for(let i=0;i<x.count;i+=3){const t=[x.getX(i),x.getX(i+1),x.getX(i+2)];if(t.some(j=>Math.max(Math.abs(p.getX(j)),Math.abs(p.getZ(j)))>26.9))K.push(...t)}m.geometry.setIndex(K);m.frustumCulled=false;return m}
export function route(film,SC){const stops=BASE.map(b=>{const d={...b,...(film==='paper'?PAPER[b.i]:{})};const M=new THREE.Matrix4().makeRotationY(d.a*RAD),T=new THREE.Matrix4().makeTranslation(d.x||0,d.y||0,R0+(d.z||0));M.multiply(T);if(d.tilt)M.multiply(new THREE.Matrix4().makeRotationX(d.tilt*RAD));d.M=M;d.all=d.i!==1;if(d.tilt)d.legs=1;return d});
 const keys=[];const cy=(v,M,a0)=>{const q=new THREE.Vector3(...v).applyMatrix4(M);let a=Math.atan2(q.x,q.z);while(a<a0-Math.PI)a+=2*Math.PI;while(a>a0+Math.PI)a-=2*Math.PI;return [a,Math.hypot(q.x,q.z),q.y]};
 for(const d of stops){const s=SC[d.i-1];for(const q of s.keys)if(q.t>=d.k[0]-1e-6&&q.t<=d.k[1]+1e-6)keys.push({t:q.t,p:cy(q.p,d.M,d.a*RAD),q:cy(q.q,d.M,d.a*RAD),f:cy(q.f,d.M,d.a*RAD),ap:q.ap,fov:q.fov,sy:q.sy,s:d.i});
  if(d.h){const o=keys.filter(k=>k.s===d.i).pop();keys.push({...o,t:d.h,p:[o.p[0]+.01,o.p[1]-.5,o.p[2]-.2]})}
  const own=keys.filter(k=>k.s===d.i);if(own.length===1&&d.k[1]-own[0].t>.5){const o=own[0];keys.push({...o,t:d.k[1],p:[o.p[0]+.03,o.p[1]-.4,o.p[2]-.1]})}
  if(!keys.some(k=>k.s===d.i))throw new Error('no camera keys for stop '+d.i)}
 // the reveal: up and away until the whole island is one piece of land, then down to the home we began with
 const E=360*RAD;keys.push({t:54.0,p:[E,64,58],q:[E,4,-3],f:[E,16,0],ap:.05,fov:46,sy:.02},{t:54.65,p:[E+.10,63,58],q:[E+.03,4,-3],f:[E,16,0],ap:.05,fov:46,sy:.02});
 keys.sort((a,b)=>a.t-b.t);return {stops,keys}}
// ---- light: one day, one evening, one new morning
const P3={day:{sky:['#f3dcae','#f8e8c6','#dfe8d6','#a3c9c1'],key:'#ffd29a',ki:4.3,kp:[-8,6.5,5],fill:'#ffd9b0',fi:.28,ei:.3,dome:1.2,dc:'#ffe6c8',exp:.84,sat:1.02,fog:'#eadfc0',scr:0,vig:.12,bloom:.2},
 eve:{sky:['#b8602f','#e08a45','#a8472a','#3a140e'],key:'#ffbf80',ki:3.0,kp:[-7,6,6.5],fill:'#c98a68',fi:.34,ei:.27,dome:.62,dc:'#ffb98a',exp:1.0,sat:1.03,fog:'#9a4a2a',scr:.55,vig:.4,bloom:.3},
 red:{sky:['#7a1c0c','#c8451c','#7a1a0c','#280804'],key:'#ff9a5a',ki:3.2,kp:[-6,7,8],fill:'#c05030',fi:.3,ei:.2,dome:.4,dc:'#ff9a70',exp:1.0,sat:1.08,fog:'#8a2c14',scr:.6,vig:.45,bloom:.34}};
const PP={day:{...P3.day,sky:['#efdcb0','#f7e9c6','#f0dcae','#e2c48c'],key:'#ffe0ae',ki:3.6,ei:.5,exp:.86,sat:1.08,fog:'#ecd9ac',dome:1},eve:{...P3.eve,sky:['#c8662c','#dd8440','#8a3a1c','#260e08'],ei:.36,exp:1.0},red:P3.red};
const TL=[[-1,'day'],[9.4,'day'],[11.2,'eve'],[17.0,'eve'],[18.6,'day'],[37.0,'day'],[38.6,'eve'],[45.6,'eve'],[47.2,'day'],[99,'day']];
const cc=new Map(),col=c=>{if(!cc.has(c))cc.set(c,new THREE.Color(c));return cc.get(c)};
export function light(film,t){const X=film==='paper'?PP:P3;let i=0;while(i<TL.length-2&&t>=TL[i+1][0])i++;const A=X[TL[i][1]],B=X[TL[i+1][1]],w=ss(TL[i][0],TL[i+1][0],t),n=k=>lerp(A[k],B[k],w),c=(a,b)=>col(a).clone().lerp(col(b),w);const o={};for(const k of ['ki','fi','ei','dome','exp','sat','scr','vig','bloom'])o[k]=n(k);for(const k of ['key','fill','dc','fog'])o[k]=c(A[k],B[k]);o.kp=A.kp.map((v,i)=>lerp(v,B.kp[i],w));o.sky=A.sky.map((v,i)=>c(v,B.sky[i]));if(film!=='paper')o.scr=Math.max(o.scr,.42*ss(3.1,3.7,t)*(1-ss(9.4,9.9,t)),.42*ss(21.9,22.4,t)*(1-ss(37.4,38,t)));return o}
// ---- the land. h(x,z) is its height; gorges are cut where the bridges stand
const loc=(x,z,a)=>{const c=Math.cos(a*RAD),s=Math.sin(a*RAD);return [x*c-z*s,x*s+z*c-R0]};
export function height(x,z,hill=1){const r=Math.hypot(x,z),a=Math.atan2(x,z);let y=.05*(nz(x*.8+9,z*.8+9,3)-.5)+hill*3.0*ss(12.6,5.5,r)*(.75+.7*nz(x*.16+20,z*.16+20,3));const e=25.0+.9*Math.sin(a*5+1)+1.3*(nz(Math.cos(a)*3+7,Math.sin(a)*3+7,3)-.5);y-=9*ss(e,e+1.5,r)+ss(e-1.2,e,r)*.25+Math.max(0,r-e-1.5)*5;
 const [u,v]=loc(x,z,11),q=Math.hypot(u/1.72,v/1.3);return y-1.5*ss(1.04,.90,q)}
export function ground(film,RT,SH){if(film==='paper'){const G=SH.ground(height,R0,{skirt});posts(G,RT);return G}const G=new THREE.Group();const dirt=BASE.map(b=>b.a);const mix=(x,z)=>{let m=-.1;for(const a of dirt){const [u,v]=loc(x,z,a);m=Math.max(m,1.15*Math.exp(-(u*u/5+(v-1.2)**2/6)))}const r=Math.hypot(x,z);const h=height(x,z);if(h<-.35)return 1.9+.5*Math.sin(h*4+nz(x,z,2)*3);return Math.max(m,.75*Math.exp(-((r-20.6)**2)/.9))};const T=R.terrain(height,{w:54,d:54,n:420,mix}),far0=skirt(R.terrain(height,{w:84,d:84,n:260,mix}));G.add(T,far0);
 const sec=[],NS=12;for(let s=0;s<NS;s++){const F=R.forest(52,r=>{const a=(s+r())/NS*6.283,q=3+r()*10.6,x=Math.sin(a)*q,z=Math.cos(a)*q,h=height(x,z);return h<-.5?null:[x,h-.06,z]},{s:.85,seed:s+5}),
 L=R.grass(1250,r=>{const a=(s+r())/NS*6.283,q=14+r()*11,x=Math.sin(a)*q,z=Math.cos(a)*q,h=height(x,z);if(h<-.3||h>.2)return null;for(const b of dirt){const [u,v]=loc(x,z,b);if(u*u/4.4+(v-1)**2/5<1)return null}return [x,h-.01,z]},{h:.12,seed:s+3});const L2=R.grass(420,r=>{const a=(s+r())/NS*6.283,q=22.5+r()*2.2,x=Math.sin(a)*q,z=Math.cos(a)*q,h=height(x,z);return h<-.3?null:[x,h-.01,z]},{h:.30,seed:s+40});L.add(L2);sec.push([(s+.5)/NS*6.283,F,L]);G.add(F,L)}G.traverse(o=>{if(o===T||o===far0)o.castShadow=false});
 // the gold thread lies along the road all the way round
 posts(G,RT);
 const pts=[];for(let d=0;d<=366;d+=2.5){const q=21.6+.28*Math.sin(d*.13),x=Math.sin(d*RAD)*q,z=Math.cos(d*RAD)*q;let h=height(x,z);pts.push([x,(h<-.4?-.02:h)+.05,z])}G.add(gchain(pts,.034));const big=gchain(pts.map(([x,y,z])=>[x*1.07,y+.08,z*1.07]),.13,{L:1.5});big.visible=false;G.add(big);
 const cl=[];const rr=rng(4);for(let i=0;i<44;i++){const a=rr()*6.283,q=26+rr()*15,c=R.cloud(1.6+rr()*2.4,i+3);c.position.set(Math.sin(a)*q,-6.5-rr()*3,Math.cos(a)*q);c.rotation.y=rr()*6;cl.push([c,c.position.clone(),rr()*6]);G.add(c)}
 G.up=(t,a,far)=>{big.visible=!!far&&t>53.35&&t<55.3;far0.visible=!!far;for(const [b,F,L] of sec){const d=Math.abs(Math.atan2(Math.sin(a-b),Math.cos(a-b)));F.visible=far||d<1.25;L.visible=far||d<.85}cl.forEach(([c,p,s])=>c.position.set(p.x+.5*Math.sin(t*.2+s),p.y+.12*Math.sin(t*.5+s),p.z+.5*Math.cos(t*.2+s)))};return G}

function posts(G,RT){const wd=()=>K.pbr('dark_wood',1,1,{color:'#8a5836'});for(const s of RT.stops)if(s.tilt){const b=new THREE.Group();b.applyMatrix4(new THREE.Matrix4().makeRotationY(s.a*RAD).multiply(new THREE.Matrix4().makeTranslation(0,0,R0+(s.z||0))));for(const x of [-1.5,1.5]){const top=s.y+1.1,m=K.cyl(.09,.11,top+.5,wd(),x,-.5,-1.35,12),n=K.cyl(.07,.08,Math.max(.4,s.y-.7),wd(),x,-.25,1.0,12);b.add(m,n)}G.add(b)}}
