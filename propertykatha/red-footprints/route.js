// The island of the red footprints: where every place stands, the one camera path round it, and the light of the day.
import * as THREE from 'three';import {nz} from './panels.js';import {lerp,ss} from './lib.js';import {FJ,T} from './film.js';
export const R0=18;const RAD=Math.PI/180;const STEP=45;export const DEG=[0,1,2,3,4,5,6,7].map(i=>i*STEP),WD=FJ.wide;
const V=[[-1,T(2,.34)],[T(1,.3),T(3,.34)],[T(2,.35),T(4,.34)],[T(3,.35),T(5,.34)],[T(4,.35),T(6,.34)],[T(5,.35),T(7,.34)],[T(6,.35),T(8,.34)],[T(7,.35),WD[0]+1]];
const BASE=DEG.map((a,i)=>({i:i+1,a,v:V[i]})).concat([{i:9,a:360,v:[WD[0]-.9,999]}]);
// only the deep outer cliff, for the wide view
export function skirt(m){const p=m.geometry.attributes.position,x=m.geometry.index,K=[];for(let i=0;i<x.count;i+=3){const t=[x.getX(i),x.getX(i+1),x.getX(i+2)];if(t.some(j=>Math.max(Math.abs(p.getX(j)),Math.abs(p.getZ(j)))>26.9))K.push(...t)}m.geometry.setIndex(K);m.frustumCulled=false;return m}
export function route(film,SC){const stops=BASE.map(b=>{const d={...b,prune:14};d.M=new THREE.Matrix4().makeRotationY(d.a*RAD).multiply(new THREE.Matrix4().makeTranslation(0,d.y||0,R0));d.all=d.i>1;return d});
 const keys=[];const cy=(v,M,a0)=>{const q=new THREE.Vector3(...v).applyMatrix4(M);let a=Math.atan2(q.x,q.z);while(a<a0-Math.PI)a+=2*Math.PI;while(a>a0+Math.PI)a-=2*Math.PI;return [a,Math.hypot(q.x,q.z),q.y]};
 for(const d of stops)for(const q of SC[d.i-1].keys)keys.push({t:q.t,p:cy(q.p,d.M,d.a*RAD),q:cy(q.q,d.M,d.a*RAD),f:cy(q.f,d.M,d.a*RAD),ap:q.ap,fov:q.fov,sy:q.sy,s:d.i});
 // between two places the camera lifts a little and looks down at the road, where the prints run on ahead
 for(let i=0;i<7;i++){const A=keys.filter(k=>k.s===i+1).pop(),B=keys.find(k=>k.s===i+2),t=(A.t+B.t)/2,a=(DEG[i]+STEP/2)*RAD;keys.push({t,p:[a,31.6,5.3],q:[a+.02,19.6,1.05],f:[a+.03,20.5,.4],ap:.03,fov:A.fov,sy:A.sy,s:0})}
 const E=360*RAD,[a,b]=FJ.wide;keys.push({t:a+1.35,p:[E-.06,84,70],q:[E-.02,1.2,-5],f:[E,16,0],ap:.05,fov:47,sy:.02},{t:b-1.15,p:[E+.10,83,70],q:[E+.03,1.2,-5],f:[E,16,0],ap:.05,fov:47,sy:.02});
 keys.sort((a,b)=>a.t-b.t);return {stops,keys}}
// ---- the look: one small step below the strong films (fathers-water, leaning-tree), clearly richer than a pastel. Measure with tools/colour.py
const D={sky:['#f0c98a','#e6d29c','#7cb8ae','#1f6c7d'],key:'#ffd9a0',ki:4.35,kp:[-8,6.5,5],fill:'#ffe0bd',fi:.26,ei:.29,dome:.62,dc:'#f2e6cf',exp:.97,sat:1.17,fog:'#c3cb98',scr:0,vig:.15,bloom:.15};
const PP={day:D,
 gold:{...D,sky:['#f2bd78','#eec888','#a3b184','#4b7a72'],key:'#ffd094',ki:4.35,fog:'#d2bd85',bloom:.19},
 cold:{...D,sky:['#a89484','#8f8683','#67626c','#3c3d50'],key:'#dfd4c8',ki:2.6,ei:.32,dome:.56,dc:'#d2cccb',sat:1.06,exp:.95,fog:'#8d8484',vig:.24},
 eve:{...D,sky:['#e6a672','#cd9d78','#748677','#2f5158'],key:'#ffcb9c',ki:3.4,sat:1.13,fi:.34,ei:.31,dome:.58,dc:'#e0c9b6',exp:.98,fog:'#a98566',vig:.22,bloom:.25},
 red:{...D,sky:['#d68c5e','#b36e4e','#7a4a3c','#47302c'],key:'#ffb183',ki:2.9,ei:.32,dome:.50,dc:'#d6b8a6',exp:.98,sat:1.14,fog:'#935f4b',vig:.24,bloom:.23},
 home:{...D,sky:['#f0c07c','#dec588','#69a894','#1b626e'],key:'#ffd094',ki:4.35,fog:'#c8bd88',bloom:.19,vig:.18},
 wide:{...D,sky:['#8fc0b4','#74b2ae','#4c9aa0','#27757f'],fog:'#a3c3a4',ki:4.35,vig:.10}};
const HIT=T(0,.86);
const TL=[[-1,'gold'],[HIT-.02,'gold'],[HIT+.45,'cold'],[T(1,1),'cold'],[T(2,.02),'day'],[T(3,1),'day'],[T(4,.3),'gold'],[T(4,1),'gold'],[T(5,.15),'eve'],[T(5,1),'eve'],[T(6,.25),'day'],[T(7,1),'day'],[T(8,.15),'red'],[T(8,.55),'red'],[T(8,.95),'gold'],[WD[0]+.1,'gold'],[WD[0]+1,'wide'],[WD[1]-.9,'wide'],[WD[1]+.3,'home'],[999,'home']];
const cc=new Map(),col=c=>{if(!cc.has(c))cc.set(c,new THREE.Color(c));return cc.get(c)};
export function light(film,t){let i=0;while(i<TL.length-2&&t>=TL[i+1][0])i++;const A=PP[TL[i][1]],B=PP[TL[i+1][1]],w=ss(TL[i][0],TL[i+1][0],t),n=k=>lerp(A[k],B[k],w),c=(a,b)=>col(a).clone().lerp(col(b),w);const o={};for(const k of ['ki','fi','ei','dome','exp','sat','scr','vig','bloom'])o[k]=n(k);for(const k of ['key','fill','dc','fog'])o[k]=c(A[k],B[k]);o.kp=A.kp.map((v,i)=>lerp(v,B.kp[i],w));o.sky=A.sky.map((v,i)=>c(v,B.sky[i]));return o}
// ---- the land: h(x,z) is its height
export const edge=a=>25.0+.9*Math.sin(a*5+1)+1.3*(nz(Math.cos(a)*3+7,Math.sin(a)*3+7,3)-.5);
export function height(x,z,hill=1){const r=Math.hypot(x,z),a=Math.atan2(x,z);let y=.05*(nz(x*.8+9,z*.8+9,3)-.5)*ss(23,19,r)+hill*2.6*ss(12.6,5.5,r)*(.75+.7*nz(x*.16+20,z*.16+20,3));const e=edge(a);y-=9*ss(e,e+1.5,r)+ss(e-1.2,e,r)*.25+Math.max(0,r-e-1.5)*5;return y}
export function ground(film,RT,SH){return SH.ground(height,R0,{edge,DEG,WD})}
