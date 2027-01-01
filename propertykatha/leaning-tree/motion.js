// motion helpers shared by all scenes
import * as THREE from 'three';
import * as K from './kit.js';
import {clamp,lerp,ss,sm,rng,cnv,makeNoise} from './lib.js';
const {D,V,at,grp,paper,box,cyl,std,mesh}=K;const PI=Math.PI;const N1=makeNoise(77);
export const SRC={};const memo={},src=(k,f)=>memo[k]||(memo[k]=f());const s$=k=>src(k,SRC[k]);const copyC=c=>{const o=cnv(c.width,c.height);o.getContext('2d').drawImage(c,0,0);return o};
export const wob=(t,s=0,f=.35)=>(N1(t*f+s*17.3,s*5.1)-.5)*2;
export const eo=(a,b,t)=>1-Math.pow(1-clamp((t-a)/(b-a)),3),ei=(a,b,t)=>Math.pow(clamp((t-a)/(b-a)),3);
export const back=(a,b,t,s=1.4)=>{const x=clamp((t-a)/(b-a))-1;return 1+(s+1)*x*x*x+s*x*x};
export const kf=(t,k)=>{if(t<=k[0][0])return k[0].slice(1);for(let i=1;i<k.length;i++)if(t<=k[i][0]){const u=sm(k[i-1][0],k[i][0],t);return k[i].slice(1).map((v,j)=>lerp(k[i-1][j+1],v,u))}return k[k.length-1].slice(1)};
export const drop=(t,T0,h=4.5,d=.42)=>{const x=(t-T0)/d;if(x<-1)return h;if(x<0)return h*(1-(x+1)*(x+1));const q=t-T0;return .1*Math.abs(Math.sin(q*13))*Math.exp(-q*8)};
// a paper whose print changes: draw(g,gm) paints on top of version A
export function live(A,w,o){const a=s$(A),c=copyC(a.c),m=a.m?copyC(a.m):null;const p=paper({c,m},w,o);const mt=p.userData.mesh.material;let last='';p.show=(key,list)=>{if(key===last)return;last=key;[[c,'c'],[m,'m']].forEach(([d,q])=>{if(!d)return;const g=d.getContext('2d');g.globalAlpha=1;g.drawImage(a[q],0,0);list.forEach(([B,al,clip])=>{if(al<=0)return;g.save();if(typeof B==='function'){if(q==='c')B(g)}else{if(clip){g.beginPath();clip(g);g.clip()}g.globalAlpha=al;g.drawImage(s$(B)[q],0,0)}g.restore()})});mt.map.needsUpdate=true;if(mt.metalnessMap)mt.metalnessMap.needsUpdate=true};return p}
export const pap=(k,w,o)=>paper(s$(k),w,o);
export const spot=(p,px,py,up=.02)=>{const u=p.userData,x=(px/u.c.width-.5)*u.w*p.scale.x,z=(py/u.c.height-.5)*u.h*p.scale.z,c=Math.cos(p.rotation.y),s=Math.sin(p.rotation.y);return [p.position.x+x*c+z*s,p.position.y+up,p.position.z-x*s+z*c]};
export const curl=(p,k)=>{p.userData.mesh.scale.z=k};
// board-piece walk: keys [t,x,z,ry], little hops while moving
export function walk(o,t,k,y=0,hop=.13,step=.3){const [x,z,r]=kf(t,k);let h=0,ti=0;for(let i=1;i<k.length;i++)if(t>k[i-1][0]&&t<k[i][0]){const d=Math.hypot(k[i][1]-k[i-1][1],k[i][2]-k[i-1][2]);if(d>.08){const n=Math.max(1,Math.round((k[i][0]-k[i-1][0])/step)),u=(t-k[i-1][0])/(k[i][0]-k[i-1][0])*n,q=u%1;h=hop*4*q*(1-q);ti=Math.sin(u*PI)*.07}}o.position.set(x,y+h,z);o.rotation.set(0,r+wob(t,x+z,.5)*.07,ti+wob(t,z,.4)*.012)}
export const jump=(t,a,d,h)=>{const u=(t-a)/d;return u>0&&u<1?h*4*u*(1-u):0};
// hand stamp: swings in, slams at T0, lifts away
export function strike(s,t,T0,[x,y,z],ry,{from=[2.6,4.6,.8],hov=1.35,lift=.2,rest=null}={}){const a=T0-.62,b=T0-.17,c=T0+lift;s.visible=t>a&&(rest||t<c+.5);if(!s.visible)return;let q=[0,0,0],tl=0;
  if(t<b){const u=sm(a,b,t);q=[lerp(from[0],.12,u),lerp(from[1],hov,u),lerp(from[2],.1,u)];tl=lerp(.7,.2,u)}else if(t<T0){const u=ei(b,T0,t);q=[lerp(.12,0,u),lerp(hov,0,u),lerp(.1,0,u)];tl=lerp(.2,0,u)}else if(t<c){tl=0;q=[0,-.0,0]}
  else{const u=ss(c,c+.5,t),e=rest||[from[0],from[1],from[2],.6];q=[e[0]*u,e[1]*(rest?u:u*u*.6+u*.4),e[2]*u];tl=e[3]*u;if(rest)q[1]+=wob(t,4)*.03}
  s.position.set(x+q[0],y+q[1],z+q[2]);s.rotation.set(tl*.35,ry,-tl)}
export const setLens=(W,p,lx,lz,R,zoom,y)=>{const G=W.children[0],L=G.children[0],uv=L.geometry.attributes.uv,q=L.geometry.attributes.position,u=p.userData;for(let i=0;i<uv.count;i++)uv.setXY(i,(lx+q.getX(i)/zoom)/u.w+.5,.5-(lz-q.getY(i)/zoom)/u.h);uv.needsUpdate=true;G.position.set(lx,y,lz)};
export const tubes=g=>{const r=[];g.traverse(o=>{if(o.isMesh&&o.geometry.type==='TubeGeometry')r.push(o)});return r};
export const drawTube=(o,u)=>{const p=o.geometry.parameters,n=p.tubularSegments,k=p.radialSegments*6;o.visible=u>.002;o.geometry.setDrawRange(0,Math.round(n*clamp(u))*k)};
const knot=g=>{let k;g.traverse(o=>{if(o.isMesh&&o.geometry.type==='SphereGeometry')k=o});return k};
export const sway=(root,amp=1)=>{const f=[],tr=[];root.traverse(o=>{if(o.isGroup&&o.children.length===1&&o.children[0].geometry&&o.children[0].geometry.type==='PlaneGeometry'&&o.children[0].geometry.parameters.heightSegments===14)f.push([o.children[0],o.children[0].rotation.x,f.length])});return t=>f.forEach(([m,r,i])=>{const g=.5+.5*N1(t*.5,3.3);m.rotation.x=r+amp*(.05*Math.sin(t*2.1+i*.9)+.04*g*Math.sin(t*3.3+i*1.7));m.rotation.z=amp*.05*Math.sin(t*1.7+i*2.3)})};
const watch=(s)=>{const w=K.model('vintage_pocket_watch',s,'x');const h={};w.traverse(o=>{if(/hour_hand/.test(o.name))h.h=o;if(/minute_hand/.test(o.name))h.m=o;if(/second_hand/.test(o.name))h.s=o});w.tick=(t,sp=1)=>{const st=Math.floor(t*4)+ss(0,.3,(t*4)%1);if(h.s)h.s.rotation.z=-st*PI/30*(sp>1?6:1);if(h.m)h.m.rotation.z=-t*.02*sp*sp;if(h.h)h.h.rotation.z=-t*.02*sp*sp/12};return w};
export const emis=(o,f)=>{const r=[];o.traverse(m=>{if(m.isMesh&&m.material.emissiveIntensity!==undefined&&m.material.emissive.getHex()&&!m.material.emissiveMap)r.push([m.material,m.material.emissiveIntensity])});const u=[...new Map(r)].map(([m,v])=>[m,v,m.color.clone()]);return k=>u.forEach(([m,v,c])=>{m.emissiveIntensity=v*k;m.color.copy(c).multiplyScalar(Math.min(1,.05+.95*k))})};
export const mat=(o,op)=>{o.traverse(m=>{if(m.isMesh){m.material=m.material.clone();m.material.transparent=true}});return k=>o.traverse(m=>{if(m.isMesh)m.material.opacity=k*(op||1)})};
const slabRoute=(pts,r=.055)=>{const c='#ffb740',m=std(c,.4,0,{emissive:c,emissiveIntensity:2.6}),G=new THREE.Group(),L=[];let tot=0;for(let i=1;i<pts.length;i++){const [a,b]=[pts[i-1],pts[i]],l=Math.hypot(b[0]-a[0],b[1]-a[1]);const g=new THREE.CylinderGeometry(r,r,1,10);g.translate(0,.5,0);const o=new THREE.Mesh(g,m);o.position.set(a[0],r,a[1]);o.quaternion.setFromUnitVectors(V(0,1,0),V(b[0]-a[0],0,b[1]-a[1]).normalize());const j=new THREE.Mesh(new THREE.SphereGeometry(r,12,10),m);j.position.set(a[0],r,a[1]);G.add(o,j);L.push([o,j,tot,l,a,b]);tot+=l}
  const hd=new THREE.Mesh(new THREE.SphereGeometry(r*1.9,18,14),std('#ffe2a0',.4,0,{emissive:'#ffd070',emissiveIntensity:4}));G.add(hd);const pos=d=>{for(const [,,s,l,a,b] of L)if(d<=s+l||s+l>=tot-1e-6){const u=clamp((d-s)/l);return [lerp(a[0],b[0],u),lerp(a[1],b[1],u)]}};
  G.set=(u,k=1,h=1)=>{const d=u*tot;G.visible=u>0&&k>.01;for(const [o,j,s,l] of L){const q=clamp((d-s)/l);o.visible=j.visible=q>0;o.scale.y=Math.max(.001,q*l)}m.emissiveIntensity=2.6*k;m.color.set(c).multiplyScalar(k);const p=pos(d);hd.position.set(p[0],r,p[1]);hd.visible=h>.02;hd.scale.setScalar(Math.max(.01,h));return p};G.pos=pos;G.tot=tot;return G};
