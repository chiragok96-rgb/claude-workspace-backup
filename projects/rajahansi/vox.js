// Voxel lyric film engine. Everything is a pure function of t (seconds). No Math.random / Date.now.
import * as THREE from 'three';import {RoundedBoxGeometry} from '/node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js';
export {THREE,RoundedBoxGeometry};
export const CTX={env:null,mats:[]};   // CTX.env: soft studio reflections for glossy things
export const gloss=(o={})=>{const m=new THREE.MeshPhysicalMaterial({roughness:.3,metalness:0,clearcoat:.7,clearcoatRoughness:.18,envMap:CTX.env,envMapIntensity:.55,...o});m.userData.e=m.envMapIntensity;CTX.mats.push(m);return m};
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,u)=>a+(b-a)*u;
export const ss=(a,b,x)=>{const u=clamp((x-a)/(b-a));return u*u*u*(u*(u*6-15)+10)};
export const back=u=>{u=clamp(u)-1;return u*u*(2.3*u+1.3)+1};          // small overshoot: blocks "click" into place
export function rng(s){s>>>=0;return()=>{s=(s+0x6D2B79F5)|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const O=new THREE.Object3D(),C=new THREE.Color(),HIDE=new THREE.Matrix4().makeScale(0,0,0);
const BOX=new THREE.BoxGeometry(1,1,1);
export const mat=(o={})=>new THREE.MeshStandardMaterial({roughness:.85,metalness:0,...o});
export const glow=()=>new THREE.MeshBasicMaterial({fog:false,toneMapped:false});
export const col=(c,j=0,R=null,gain=1)=>{const k=new THREE.Color(c);if(R&&j){const v=1+(R()-.5)*2*j;k.multiplyScalar(v)}return k.multiplyScalar(gain)};

// ---------- Bag: static boxes -> one instanced mesh. add(x,y,z, w,h,d, colour, {rx,ry,rz,j}) ; y is the box CENTRE
export class Bag{constructor(seed=1,m=mat()){this.R=rng(seed);this.m=m;this.a=[]}
  add(x,y,z,w,h,d,c,o={}){O.position.set(x,y,z);O.rotation.set(o.rx||0,o.ry||0,o.rz||0);O.scale.set(w,h,d);O.updateMatrix();this.a.push([O.matrix.clone(),col(c,o.j??.07,this.R,o.g||1)]);return this}
  tiles(S=26,shadow=true){const by=new Map();for(const e of this.a){const q=e[0].elements,k=Math.floor(q[12]/S)+','+Math.floor(q[14]/S);if(!by.has(k))by.set(k,[]);by.get(k).push(e)}const G=new THREE.Group();for(const a of by.values()){const k=new THREE.InstancedMesh(BOX,this.m,a.length);a.forEach(([M,c],i)=>{k.setMatrixAt(i,M);k.setColorAt(i,c)});k.castShadow=k.receiveShadow=shadow;k.computeBoundingSphere();G.add(k)}this.a=null;return G}
  build(shadow=true){const n=this.a.length,k=new THREE.InstancedMesh(BOX,this.m,n);this.a.forEach(([M,c],i)=>{k.setMatrixAt(i,M);k.setColorAt(i,c)});k.castShadow=k.receiveShadow=shadow;k.frustumCulled=false;this.a=null;return k}}
// Moving boxes: swarm(n, colours, (i,t,O,R0)=>void) sets O.position/rotation/scale for box i at time t
export function swarm(n,cols,fn,{seed=5,m=mat(),shadow=false,gain=1,j=.1}={}){const k=new THREE.InstancedMesh(BOX,m,n),R=rng(seed),r=[];
  for(let i=0;i<n;i++){r.push([R(),R(),R(),R(),R()]);k.setColorAt(i,col(cols[i%cols.length],j,R,gain))}k.frustumCulled=false;k.castShadow=shadow;
  k.userData.up=t=>{for(let i=0;i<n;i++){O.position.set(0,0,0);O.rotation.set(0,0,0);O.scale.set(1,1,1);if(fn(i,t,O,r[i])===false)k.setMatrixAt(i,HIDE);else{O.updateMatrix();k.setMatrixAt(i,O.matrix)}}k.instanceMatrix.needsUpdate=true};return k}

// ---------- Block lyrics. One Word per sung word; it assembles left to right at `t`, leaves at `out`.
// exit: 'burst' (outward sparks) 'fall' (drops like bricks) 'rise' (drifts up like petals) 'wind' (blown sideways)
export const FONT={or:"800 {s}px 'Noto Sans Oriya'",hi:"800 {s}px 'Noto Sans Devanagari'",en:"800 {s}px 'Inter Tight'",it:"italic 700 {s}px 'Cormorant'"};
export const scriptOf=s=>/[\u0B00-\u0B7F]/.test(s)?'or':/[\u0900-\u097F]/.test(s)?'hi':'en';
function raster(str,rows,ft){const f=FONT[ft||scriptOf(str)],SZ=rows*8,c=document.createElement('canvas');let g=c.getContext('2d',{willReadFrequently:true});g.font=f.replace('{s}',SZ);
  const W=Math.ceil(g.measureText(str).width)+SZ,H=SZ*2;c.width=W;c.height=H;g.font=f.replace('{s}',SZ);g.fillStyle='#fff';g.textBaseline='alphabetic';g.fillText(str,SZ/2,SZ*1.3);
  const d=g.getImageData(0,0,W,H).data,q=8,cells=[];for(let y=0;y+q<=H;y+=q)for(let x=0;x+q<=W;x+=q){let s=0;for(let j=0;j<q;j++)for(let i=0;i<q;i++)s+=d[((y+j)*W+x+i)*4+3];if(s/(q*q*255)>.46)cells.push([x/q,-y/q])}
  const xs=cells.map(c=>c[0]),ys=cells.map(c=>c[1]);const x0=Math.min(...xs),x1=Math.max(...xs);return{cells:cells.map(([x,y])=>[x-x0,y+SZ*1.3/q]),w:x1-x0+1,top:Math.max(...ys)+SZ*1.3/q}}
export function word(str,{t=0,out=1e9,size=1,rows=32,color='#fff',color2,depth=3,inDur=.32,outDur=.7,exit='burst',lit=0,shadow=true,seed=9,from=6,edge='',flat=0,gain=1,dot=1.05,font,shine=0,sway=null,ghost=0,solid=0}={}){
  const {cells:c0,w}=raster(str,rows,font),has=new Set(c0.map(c=>c[0]+','+Math.round(c[1]))),ring=[];for(const[x,y]of c0)for(let i=-2;i<=2;i++)for(let j=-2;j<=2;j++){if(i*i+j*j>5)continue;const q=(x+i)+','+Math.round(y+j);if(!has.has(q)){has.add(q);ring.push([x+i,y+j,1])}}
  const cells=edge?[...c0,...ring]:c0,n=cells.length,u=size/rows,R=rng(seed),r=cells.map(()=>[R()-.5,R()-.5,R()-.5,R()]);
  const m=flat?new THREE.MeshBasicMaterial({fog:false}):shine?gloss({roughness:.2,envMapIntensity:shine}):mat({roughness:.6});if(!flat)m.fog=false;if(lit&&!flat){m.emissive=new THREE.Color('#ffffff');m.emissiveIntensity=lit;m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <emissivemap_fragment>','totalEmissiveRadiance*=vColor*vColor'+(solid?'*vFz':'')+';');if(solid){s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying float vFz;').replace('#include <begin_vertex>','#include <begin_vertex>\nvFz=max(normal.z,.0);');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vFz;').replace('#include <color_fragment>','#include <color_fragment>\ndiffuseColor.rgb*=mix(.5,1.,vFz);')}}}
  const k=new THREE.InstancedMesh(BOX,m,n);k.frustumCulled=false;k.castShadow=shadow;cells.forEach((c,i)=>k.setColorAt(i,c[2]?col(edge,.03,R):col(color2&&c[1]<rows*.3?color2:color,solid?.05:.012,R,gain)));
  const base=ghost?cells.map((c,i)=>{const q=new THREE.Color();k.getColorAt(i,q);return q}):null;k.userData.w=w*u;k.userData.str=str;k.userData.lo=Math.min(...c0.map(c=>c[1]))*u;k.userData.hi=Math.max(...c0.map(c=>c[1]))*u;k.userData.t0=t;k.userData.t1=out;k.userData.up=T=>{k.visible=T>=t-.02-ghost&&T<out+outDur;if(!k.visible)return;
    for(let i=0;i<n;i++){const [cx,cy,rg]=cells[i],q=r[i];const a0=clamp((T-t-(cx/w)*inDur*.75-q[3]*.05)/(inDur*.45)),a=ghost?1:a0,e=back(a);if(ghost){const f=.16+.84*a0+.5*a0*(1-a0)*2;k.setColorAt(i,C.copy(base[i]).multiplyScalar(f))}
      if(a<=0){k.setMatrixAt(i,HIDE);continue}
      let x=(cx-w/2+.5)*u,y=cy*u,z=rg?-u*1.6:0,s=u*(.25+.75*Math.min(1,e)),rot=(1-Math.min(1,e))*q[0]*5;const f=(1-e)*u*from;x+=q[0]*f*2+f*.6;y+=q[1]*f*2;z+=q[2]*f*2;
      const b=T-out-(cx/w)*outDur*.3-q[3]*.08;if(b>0){const p=b/outDur;s*=clamp(1-p*(rg?3.2:1.15));rot+=q[1]*b*14;const L=size;
        if(exit==='burst'){const v=1-Math.exp(-b*7);x+=(q[0]*3+(cx/w-.5)*.8)*v*L;y+=(q[1]*2.4)*v*L-b*b*1.2*L;z+=q[2]*3*v*L}
        else if(exit==='fall'){y-=b*b*7*L;x+=q[0]*b*.6*L;z+=Math.abs(q[2])*b*1.5*L}
        else if(exit==='rise'){y+=b*b*3*L+b*.3*L;x+=Math.sin(b*6+q[3]*9)*.12*L*b*3;z+=q[2]*b*2*L}
        else{x+=b*b*8*L*(.5+q[3]);y+=(q[1]+.3)*b*1.2*L;z+=q[2]*b*L}}
      if(sway){const d=sway(x,y,T,cx/w);x+=d[0];y+=d[1]}O.position.set(x,y,z);O.rotation.set(rot,rot*.7,rot*.4);O.scale.set(s*dot,s*dot,s*depth);O.updateMatrix();k.setMatrixAt(i,O.matrix)}k.instanceMatrix.needsUpdate=true;if(ghost)k.instanceColor.needsUpdate=true};return k}
// Solid block letters: every letter is ONE clean mesh (no inner faces, so no hairlines). It moves as a whole; it never breaks into cubes.
// enter: 'stand' (hinges up from lying down) 'drop' (lands with one small bounce) 'grow' (rises out of what it stands on). It leaves by folding back down.
export function block(str,{t=0,out=1e9,size=1,rows=40,color='#fff',depth=9,inDur=.3,outDur=.2,enter='stand',lit=0,shadow=true,seed=9,font,sway=null,gain=1}={}){
  const {cells,w}=raster(str,rows,font),u=size/rows,R=rng(seed),key=(x,y)=>x+','+Math.round(y),at=new Map(cells.map((c,i)=>[key(...c),i])),id=cells.map(()=>-1),comp=[];
  cells.forEach((c,i)=>{if(id[i]>=0)return;const q=[i],k=comp.length;id[i]=k;for(let h=0;h<q.length;h++){const[x,y]=cells[q[h]];for(let a=-1;a<2;a++)for(let b=-1;b<2;b++){const j=at.get(key(x+a,y+b));if(j!==undefined&&id[j]<0){id[j]=k;q.push(j)}}}comp.push(q)});
  const ext=q=>{const X=q.map(i=>cells[i][0]),Y=q.map(i=>cells[i][1]);return{x0:Math.min(...X),x1:Math.max(...X),y0:Math.min(...Y),q}};
  // a dot belongs to the stem under it
  const L=comp.map(ext).sort((a,b)=>b.q.length-a.q.length),G=[];for(const c of L){const m=(c.x0+c.x1)/2,h=c.y0>rows*.45&&c.q.length<rows*rows*.03?G.filter(g=>g.y0<c.y0).sort((a,b)=>Math.abs((a.x0+a.x1)/2-m+rows*.06)-Math.abs((b.x0+b.x1)/2-m+rows*.06))[0]:null;if(h)h.q=h.q.concat(c.q);else G.push(c)}G.sort((a,b)=>a.x0-b.x0);
  const m=mat({roughness:.6,vertexColors:true});m.fog=false;if(lit){m.emissive=new THREE.Color('#ffffff');m.emissiveIntensity=lit}
  m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying float vFz;').replace('#include <begin_vertex>','#include <begin_vertex>\nvFz=max(normal.z,.0);');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vFz;').replace('#include <color_fragment>','#include <color_fragment>\ndiffuseColor.rgb*=mix(.5,1.,vFz);').replace('#include <emissivemap_fragment>','totalEmissiveRadiance*=vColor*vColor*vFz;')};
  const k=new THREE.Group(),D=depth*u/2,cx=x=>(x-w/2+.5)*u;
  const parts=G.map(g=>{const P=[],N=[],C2=[],mid=cx((g.x0+g.x1)/2),quad=(a,b,c,d,n,q)=>{for(const p of[a,b,c,a,c,d]){P.push(...p);N.push(...n);C2.push(q.r,q.g,q.b)}};
    for(const i of g.q){const[x,y]=cells[i],X=cx(x)-mid,Y=y*u,h=u/2,l=X-h,r=X+h,b=Y-h,t2=Y+h,q=col(color,.025,R,gain).clone(),no=(a,e)=>!at.has(key(x+a,y+e));
      quad([l,b,D],[r,b,D],[r,t2,D],[l,t2,D],[0,0,1],q);quad([r,b,-D],[l,b,-D],[l,t2,-D],[r,t2,-D],[0,0,-1],q);
      if(no(-1,0))quad([l,b,-D],[l,b,D],[l,t2,D],[l,t2,-D],[-1,0,0],q);if(no(1,0))quad([r,b,D],[r,b,-D],[r,t2,-D],[r,t2,D],[1,0,0],q);
      if(no(0,1))quad([l,t2,D],[r,t2,D],[r,t2,-D],[l,t2,-D],[0,1,0],q);if(no(0,-1))quad([l,b,-D],[r,b,-D],[r,b,D],[l,b,D],[0,-1,0],q)}
    const B=new THREE.BufferGeometry();B.setAttribute('position',new THREE.Float32BufferAttribute(P,3));B.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));B.setAttribute('color',new THREE.Float32BufferAttribute(C2,3));
    const o=new THREE.Mesh(B,m);o.castShadow=shadow;o.frustumCulled=false;k.add(o);return{o,mid,f:((g.x0+g.x1)/2)/w}});
  Object.assign(k.userData,{w:w*u,str,lo:Math.min(...cells.map(c=>c[1]))*u,hi:Math.max(...cells.map(c=>c[1]))*u,t0:t,t1:out});
  k.userData.up=T=>{k.visible=T>=t-.02&&T<out+outDur;if(!k.visible)return;for(const{o,mid,f}of parts){const a=clamp((T-t-f*inDur*.6)/(inDur*.75)),b=clamp((T-out)/outDur);o.visible=a>0&&b<1;if(!o.visible)continue;
      const e=1-Math.pow(1-a,3)*Math.cos(a*4.2),c=1-b*b;let x=mid,y=0,rx=0,sy=1,sc=1;
      if(enter==='drop'){y=(1-Math.min(1,a*1.7))**1*size*.9+(a>.59?Math.abs(Math.sin((a-.59)/.41*PI))*size*.07:0);sc=Math.min(1,.55+a*1.4)}
      else if(enter==='grow'){sy=Math.max(.02,e)}
      else{rx=-(1-e)*1.45;sy=Math.max(.05,Math.min(1,a*4))}
      if(b>0){rx-=(1-c)*1.5;sy*=Math.max(.03,c)}
      if(sway){const d=sway(mid,0,T,f);x+=d[0];y+=d[1]}o.position.set(x,y,0);o.rotation.x=rx;o.scale.set(sc,sy*sc,sc)}};return k}
// A lyric line: words=[['str',time],...] laid out centred, one or more rows ('\n' starts a new row)
export function line(words,{out,size=1,gap=.32,lead=1.35,maxW=1e9,...o}={}){const g=new THREE.Group(),rows=[[]];words.forEach(([s,t,x={}],i)=>{if(s==='\n'){rows.push([]);return}rows.at(-1).push((o.solid?block:word)(s,{t,out,size,seed:31+i*7,...o,...x}))});
  let W=0;rows.forEach((r,j)=>{const w=r.reduce((a,k)=>a+k.userData.w,0)+gap*size*(r.length-1);W=Math.max(W,w);let x=-w/2;for(const k of r){k.position.set(x+k.userData.w/2,-j*lead*size,0);x+=k.userData.w+gap*size;g.add(k)}});
  if(W>maxW)g.scale.setScalar(maxW/W);g.userData.w=Math.min(W,maxW);g.userData.up=t=>g.children.forEach(k=>k.userData.up&&k.userData.up(t));return g}

// ---------- Block person, about 1.9 units tall, feet at y=0, faces +z
const RB=new RoundedBoxGeometry(1,1,1,2,.07);
const px=(w,h,fn)=>{const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'));const t=new THREE.CanvasTexture(c);t.magFilter=t.minFilter=THREE.NearestFilter;t.generateMipmaps=false;t.colorSpace=THREE.SRGBColorSpace;return t};
function face(o,st){return px(192,192,g=>{g.scale(4,4);const R=(c,x,y,w,h)=>{g.fillStyle=c;g.fillRect(x,y,w,h)};R(o.skin,0,0,48,48);
  const hc=o.girl?'#2e1a14':'#22140f',up=st==='wonder'?-1.5:0,dx=st==='left'?-2:st==='right'?2:0;
  for(const s of [0,1]){const x=s?27.5:8.5;
    if(st==='blink'){R('#20100c',x,25.5,12,1.6)}
    else if(st==='happy'){R('#20100c',x+3,20,6,1.8);R('#20100c',x+1.4,21.4,2.4,1.8);R('#20100c',x+8.2,21.4,2.4,1.8);R('#20100c',x,23,2,2.2);R('#20100c',x+10,23,2,2.2)}
    else{R('#fffdf6',x+.5,17,11,13.5);R('#fffdf6',x,18.5,12,10.5);const ix=x+2.2+dx,iy=17.6+up*.6;R('#1a0d09',ix,iy,7.8,12);R('#4a2617',ix+1,iy+6.5,5.8,4.6);R('#8a5232',ix+1.8,iy+8.7,4.2,2);R('#ffffff',ix+1,iy+1.2,3,3.6);R('#ffffff',ix+5.2,iy+6.4,1.6,1.8);
      R('#1a0d09',x-.2,15.9,12.4,1.7);if(o.girl){R('#1a0d09',s?x+11.6:x-1.6,14.8,2,2.2);R('#1a0d09',s?x+12.6:x-2.4,13.8,1.4,1.6)}}
    const b=o.girl?1.4:2.1,y=(st==='wonder'?9.2:10.6);R(hc,x+3,y,6.4,b);R(hc,s?x+9:x+1,y+1,2.4,b);R(hc,s?x+1.4:x+8.6,y+.9,2,b)}
  R('#0000001c',22.6,30.5,2.8,2);R('#f0706055',4,32,8,3.6);R('#f0706055',36,32,8,3.6);R('#f0706033',5,31,6,5.6);R('#f0706033',37,31,6,5.6);
  const m=o.girl?'#c22a3a':'#8a3a30';if(st==='sing'){R('#5c1720',20,36,8,6);R('#e0606a',21.5,39.6,5,2.4)}else if(st==='wonder'){R('#5c1720',22,37,4,4.4)}
  else if(st==='happy'){R('#6a1a24',18,36,12,2);R('#6a1a24',19,38,10,2);R('#6a1a24',21,40,6,1.2);R('#fff8f0',19.4,36.2,9.2,1.5)}
  else{R(m,19,38.4,10,1.7);R(m,17.4,37,2,1.7);R(m,28.6,37,2,1.7)}
  if(o.bindi)R('#c21a2b',23,12,3,3)})}
export function person(o={}){o={skin:'#a8683f',hair:'#1a1210',top:'#e9e2d2',low:'#4a3b32',shoe:'#2c1c16',...o};const root=new THREE.Group(),AL=[],M=(c)=>mat({color:c,roughness:.8});
  const bx=(p,w,h,d,c,x,y,z,mt)=>{const k=new THREE.Mesh(Math.max(w,h,d)>.13&&Math.min(w,h)>.06?RB:BOX,mt||M(c));k.scale.set(w,h,d);k.position.set(x,y,z);k.castShadow=k.receiveShadow=true;p.add(k);return k},G=(p,x,y,z)=>{const g=new THREE.Group();g.position.set(x,y,z);p.add(g);return g};
  const hip=G(root,0,.78,0),body=G(hip,0,0,0);bx(body,.5,.62,.28,o.top,0,.33,0);if(o.vest){bx(body,.18,.6,.3,o.vest,-.165,.33,0);bx(body,.18,.6,.3,o.vest,.165,.33,0)}
  if(o.sash)bx(body,.13,.8,.31,o.sash,0,.34,0).rotation.z=.6;if(o.stole)for(const s of[-1,1]){bx(body,.11,.46,.03,o.stole,s*.15,.4,.155);bx(body,.112,.05,.034,'#fbf3e2',s*.15,.22,.156);bx(body,.12,.05,.32,o.stole,s*.15,.63,0)}if(o.neck){for(let i=0;i<5;i++)bx(body,.05,.05,.04,'#e8b13a',(i-2)*.07,.6-(2-Math.abs(i-2))*.035,.155)}
  const legs=[-1,1].map(s=>{const h=G(hip,s*.125,0,0);bx(h,.22,.42,.24,o.low,0,-.2,0);const k=G(h,0,-.4,0);bx(k,.2,.32,.22,o.low,0,-.15,0);bx(k,.22,.09,.32,o.shoe,0,-.335,.04);if(o.alta){AL.push(bx(k,.24,.045,.34,o.alta,0,-.362,.04),bx(k,.2,.02,.12,o.alta,0,-.285,.14),bx(k,.232,.05,.332,o.alta,0,-.33,.042));bx(k,.225,.03,.24,'#f0c050',0,-.24,0)}return{h,k}});
  let skirt;if(o.skirt){skirt=G(hip,0,.04,0);for(let i=0;i<7;i++){bx(skirt,.5+i*.035,.103,.3+i*.045,i===5?(o.trim||'#e8b13a'):o.skirt,0,-.05-i*.1,0)}}
  const arms=[-1,1].map(s=>{const h=G(body,s*.325,.58,0);bx(h,.16,.3,.18,o.sleeve||o.top,0,-.13,0);const e=G(h,0,-.28,0);bx(e,.13,.24,.14,o.bareArm?o.skin:(o.sleeve||o.top),0,-.1,0);if(o.bangle)for(let i=0;i<3;i++)bx(e,.15,.025,.16,i%2?'#fff3d6':o.bangle,0,-.12-i*.04,0);const hd=bx(e,.12,.1,.13,o.skin,0,-.26,0);return{h,e,hd}});
  const neck=G(body,0,.64,0);bx(neck,.16,.1,.16,o.skin,0,.02,0);const head=G(neck,0,.05,0);const F={};for(const s of ['open','blink','sing','happy','wonder','left','right'])F[s]=face(o,s);const fm=mat({map:F.open,roughness:.8}),sk=M(o.skin);const hk=new THREE.Mesh(RB,[sk,sk,sk,sk,fm,sk]);hk.scale.set(.52,.5,.48);hk.position.y=.27;hk.castShadow=true;head.add(hk);
  const R=rng(o.seed||3);const H=(w,h,d,x,y,z)=>bx(head,w,h,d,col(o.hair,.25,R),x,y,z);for(let i=0;i<7;i++){const x=(i-3)*.078;H(.078,.1+(o.girl?0:R()*.05),.54,x,.55,-.01);H(.078,.4+(o.girl?.26+R()*.05:-.08),.07,x,o.girl?.24:.36,-.26);if(o.girl?Math.abs(i-3)>0:1)H(.078,o.girl?.05+Math.abs(i-3)*.03:.06+R()*.07,.05,x,.49,.25)}
  for(const s of[-1,1])for(let i=0;i<5;i++)H(.05,o.girl?.62:.2,.095,s*.275,o.girl?.22:.44,-.23+i*.085-(o.girl?.03:0));
  if(o.girl&&!o.plain){bx(head,.045,.07,.05,'#f0bd48',0,.49,.265);for(const s of[-1,1])bx(head,.05,.09,.05,'#f0bd48',s*.29,.1,.12)}if(o.flower)for(let i=0;i<6;i++)bx(head,.09,.09,.09,i%2?o.flower:'#fff4e0',-.25+i*.1,.3+(i%2)*.03,-.32);
  if(o.glasses){for(const s of[-1,1]){bx(head,.2,.03,.03,'#15100e',s*.115,.36,.255);bx(head,.2,.03,.03,'#15100e',s*.115,.19,.255);bx(head,.03,.18,.03,'#15100e',s*.21,.275,.255);bx(head,.03,.18,.03,'#15100e',s*.025,.275,.255)}}
  const cl=[];if(o.scarf){let p=G(body,o.girl?-.2:0,.56,-.17);for(let i=0;i<9;i++){const g=G(p,0,i?-.13:0,0);bx(g,.2,.135,.03,i>6?(o.trim||o.scarf):o.scarf,0,-.065,0);cl.push(g);p=g}}
  // pose: {walk:phase|null, amp, wind, headY, headX, lean, armL:[x,z,elbow], armR:[...], sing, sit, kneel}
  root.userData.pose=(t,p={})=>{const s=o.seed||3,br=Math.sin(t*1.9+s);body.scale.y=1+br*.008;hip.position.y=.78;const w=p.walk;let sw=0;if(w!=null){const a=p.amp??1;sw=Math.sin(w)*a;legs.forEach((L,i)=>{const q=(i?-1:1)*(o.skirt?.4:1);L.h.rotation.x=-Math.sin(w)*q*.55*a;L.k.rotation.x=Math.max(0,Math.sin(w+(i?0:Math.PI)+.9))*.8*a*(o.skirt?.3:1)});hip.position.y+=Math.abs(Math.cos(w))*.035*a}else legs.forEach(L=>{L.h.rotation.x=0;L.k.rotation.x=0});
    if(p.sit){hip.position.y=.3;legs.forEach((L,i)=>{L.h.rotation.x=-1.5;L.k.rotation.x=.5+i*.15});if(skirt)skirt.visible=false}else if(p.kneel){const q=clamp(p.kneel),m=(o,k,b)=>o.rotation[k]=lerp(o.rotation[k],b,q);hip.position.y=lerp(hip.position.y,.42,q);m(legs[0].h,'x',-1.45);m(legs[0].k,'x',1.5);m(legs[1].h,'x',.1);m(legs[1].k,'x',1.55);if(skirt)skirt.scale.y=lerp(1,.52,q)}else if(skirt){skirt.visible=true;skirt.scale.y=1-.3*(p.lift||0)}
    body.rotation.x=(p.lean||0)+Math.sin(t*1.3+s)*.012;head.rotation.y=(p.headY||0)+Math.sin(t*.7+s*2)*.05;head.rotation.x=(p.headX||0)+br*.012;head.rotation.z=(p.tilt||0)+Math.sin(t*.9+s)*.02;
    arms.forEach((A,i)=>{const q=i?p.armR:p.armL,m=i?1:-1;if(q)A.h.rotation.set(q[0],0,q[1]*m),A.e.rotation.x=-(q[2]||0);else A.h.rotation.set(sw*(i?-.6:.6)*-1,0,m*.06+br*.01*m),A.e.rotation.x=-.12-Math.abs(sw)*.25});
    const W=p.wind??.35;cl.forEach((g,i)=>{g.rotation.x=(i?.0:.25)+W*(i<3?.32:.06)+Math.sin(t*4.2-i*.65)*.13*(.3+W);g.rotation.z=Math.sin(t*2.7-i*.5)*.07*(1+W)});
    const b=(t*.31+s*.37)%1;const mood=p.face||'open';const f=b>.965&&mood!=='happy'?'blink':mood;if(F[f]&&fm.map!==F[f]){fm.map=F[f];fm.needsUpdate=true}};
  root.userData.parts={head,body,arms,bx,G,alta:AL};root.userData.hand=arms.map(a=>a.hd);root.userData.pose(0);return root}

// ---------- Camera: takes=[{keys:[{t,p:[x,y,z],l:[x,y,z],fov,roll}], sky, ...}], velocity-continuous monotone curves. Holds drift, whips are just keys close together.
export function pchip(T,Y){const n=T.length,h=[],d=[],m=Array(n).fill(0);for(let i=0;i<n-1;i++){h[i]=T[i+1]-T[i];d[i]=(Y[i+1]-Y[i])/h[i]}for(let i=1;i<n-1;i++)if(d[i-1]*d[i]>0){const a=2*h[i]+h[i-1],b=h[i]+2*h[i-1];m[i]=(a+b)/(a/d[i-1]+b/d[i])}if(n>1){m[0]=d[0];m[n-1]=d[n-2]}
  return t=>{if(n<2||t<=T[0])return Y[0]+(n>1?m[0]*(t-T[0]):0);if(t>=T[n-1])return Y[n-1]+m[n-1]*(t-T[n-1]);let i=0;while(t>T[i+1])i++;const u=(t-T[i])/h[i],v=1-u;return Y[i]*(1+2*u)*v*v+m[i]*h[i]*u*v*v+Y[i+1]*u*u*(3-2*u)-m[i+1]*h[i]*u*u*v}}
function rig(keys){const at=keys.findIndex(k=>k.cut);if(at>0){const a=rig(keys.slice(0,at)),b=rig(keys.slice(at).map((k,i)=>i?k:{...k,cut:0})),T=keys[at].t,pick=(f,g)=>t=>t<T-1e-6?f(t):g(t);return{cut:T,p:a.p.map((f,i)=>pick(f,b.p[i])),l:a.l.map((f,i)=>pick(f,b.l[i])),f:pick(a.f,b.f),r:pick(a.r,b.r)}}const T=keys.map(k=>k.t),c=f=>pchip(T,keys.map(f));return{p:[0,1,2].map(i=>c(k=>k.p[i])),l:[0,1,2].map(i=>c(k=>k.l[i])),f:c(k=>k.fov||46),r:c(k=>k.roll||0)}}

// ---------- Post
const V='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const sh=(f,u)=>new THREE.ShaderMaterial({vertexShader:V,fragmentShader:'varying vec2 v;'+f,uniforms:u,depthTest:false,depthWrite:false});
export async function boot(film,q){
  const k=+(q.get('k')||.5),W=Math.round(1080*k/2)*2,H=Math.round(1920*k/2)*2;
  const u=new Set(film.scripts||['or','hi','en']),dir={or:['Noto Sans Oriya','noto-sans-oriya','oriya'],hi:['Noto Sans Devanagari','noto-sans-devanagari','devanagari'],en:['Inter Tight','inter-tight','latin']};if(u.has('en')){const f=new FontFace('Cormorant',"url(/node_modules/@fontsource/cormorant/files/cormorant-latin-700-italic.woff2)",{weight:'700',style:'italic'});document.fonts.add(await f.load())}
  await Promise.all([...u].map(async s=>{const [n,p,b]=dir[s];const f=new FontFace(n,`url(/node_modules/@fontsource/${p}/files/${p}-${b}-800-normal.woff2)`,{weight:'800'});document.fonts.add(await f.load())}));
  const r=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});r.setSize(W,H);r.localClippingEnabled=true;document.body.append(r.domElement);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;r.shadowMap.autoUpdate=false;r.toneMapping=THREE.NoToneMapping;r.outputColorSpace=THREE.LinearSRGBColorSpace;
  {const es=new THREE.Scene(),bm=(c,i)=>new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(i),side:THREE.BackSide}),pl=(x,y,z,w,h,c,i)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),bm(c,i));m.material.side=THREE.DoubleSide;m.position.set(x,y,z);m.lookAt(0,0,0);es.add(m)};es.add(new THREE.Mesh(new THREE.SphereGeometry(20,24,16),bm('#3a4a58',.55)));pl(-5,7,6,5,4,'#fff2dc',7);pl(6,6,-5,5,4,'#fff2dc',6);pl(7,2,6,2,6,'#cfe8ff',3);pl(-7,1,-6,2,6,'#ffd0a0',3);pl(0,-8,0,14,14,'#8a5a3a',.6);const pg=new THREE.PMREMGenerator(r);CTX.env=pg.fromScene(es,.03).texture}
  const rt=(w,h,o={})=>new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType,depthBuffer:false,...o});
  const A=rt(W,H,{depthBuffer:true,samples:4,depthTexture:new THREE.DepthTexture(W,H,THREE.UnsignedIntType)}),S=rt(W,H,{type:THREE.FloatType}),B=[];for(let i=0,w=W>>1,h=H>>1;i<5;i++,w>>=1,h>>=1)B.push([rt(w,h),rt(w,h)]);
  const D1=rt(W>>1,H>>1),D2=rt(W>>1,H>>1);const cam2=new THREE.Camera(),qs=new THREE.Scene(),quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2));quad.frustumCulled=false;qs.add(quad);const pass=(m,t)=>{quad.material=m;r.setRenderTarget(t);r.render(qs,cam2)};
  const add=sh(`uniform sampler2D a,dt;uniform float w,sd,ao,tn;uniform vec2 px;const float N=.05,F=900.;
   float Z(vec2 p){float d=texture2D(dt,p).r;return N*F/(F-d*(F-N));}
   void main(){vec3 c=min(texture2D(a,v).rgb,vec3(12.));float z=Z(v),o=0.;if(z<44.&&ao>0.){float an=6.283*fract(52.9829*fract(dot(gl_FragCoord.xy+sd*5.588,vec2(.06711,.00584))));
     for(int i=0;i<7;i++){float r=(float(i)+.6)/7.;an+=2.4;vec2 q=vec2(cos(an),sin(an))*r*.42/(z*tn)*vec2(px.x/px.y,1.);q=clamp(q,-.12,.12);float A=z-Z(v+q),B=z-Z(v-q);float k=(A+B)*.5;o+=smoothstep(.006*z*.25,.16,k)*(1.-smoothstep(.45,1.1,max(A,B)));}
     o/=7.;float l=max(c.r,max(c.g,c.b));c*=mix(vec3(1.),vec3(1.)-vec3(.92,1.,.96)*min(o*ao*1.7,.8)*(1.-smoothstep(24.,42.,z)),1.-smoothstep(1.,1.6,l));}
   gl_FragColor=vec4(c*w,1.);}`,{a:{value:null},dt:{value:A.depthTexture},w:{value:1},sd:{value:0},ao:{value:1},tn:{value:.4},px:{value:new THREE.Vector2(H,W)}});add.blending=THREE.CustomBlending;add.blendSrc=THREE.OneFactor;add.blendDst=THREE.OneFactor;add.transparent=true;
  const bright=sh('uniform sampler2D a;uniform float w;void main(){vec3 c=texture2D(a,v).rgb;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(.85,1.7,l),1.);}',{a:{value:null}});
  const blur=sh('uniform sampler2D a;uniform vec2 d;void main(){vec3 c=vec3(0.);float s=0.;for(int i=-6;i<=6;i++){float w=exp(-float(i*i)/14.);c+=texture2D(a,v+d*float(i)).rgb*w;s+=w;}gl_FragColor=vec4(c/s,1.);}',{a:{value:null},d:{value:new THREE.Vector2}});
  const fin=sh(`uniform sampler2D a,b0,b1,b2,b3,b4,db,dt;uniform float fd,fa,t,bl,ex,sat,con,vig;uniform vec3 lo,hi;
   float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+t*7.13)*43758.5453);}
   void main(){vec3 c=texture2D(a,v).rgb;if(fa>.01){float d=texture2D(dt,v).r,z=45./(900.-d*899.95);c=mix(c,texture2D(db,v).rgb,fa*smoothstep(fd*1.25,fd*3.2,z));}vec3 b=texture2D(b0,v).rgb*.3+texture2D(b1,v).rgb*.3+texture2D(b2,v).rgb*.3+texture2D(b3,v).rgb*.35+texture2D(b4,v).rgb*.4;c+=b*bl;c*=ex;
   vec2 q=v-.5;c*=1.-vig*smoothstep(.25,.85,length(q*vec2(.8,1.)));c=mix(c,vec3(dot(c,vec3(.3,.6,.1))),.06+.25*smoothstep(1.2,5.,max(c.r,max(c.g,c.b))));c=c*(1.+c*.12)/(1.+c*.62);c=clamp(c,0.,1.);c=pow(c,vec3(1./2.2));
   float l=dot(c,vec3(.3,.6,.1));c=mix(vec3(l),c,sat);c=mix(c,c*c*(3.-2.*c),con);c+=lo*(1.-l)*(1.-l)+hi*l*l;c+=(h(v*913.)-.5)*.018;gl_FragColor=vec4(c,1.);}`,
   {a:{value:S.texture},...Object.fromEntries(B.map((b,i)=>['b'+i,{value:b[0].texture}])),db:{value:D1.texture},dt:{value:A.depthTexture},fd:{value:5},fa:{value:0},t:{value:0},bl:{value:.6},ex:{value:1},sat:{value:1},con:{value:.25},vig:{value:.3},lo:{value:new THREE.Vector3},hi:{value:new THREE.Vector3}});
  const cam=new THREE.PerspectiveCamera(46,W/H,.05,900),a0=+(q.get('a')||-1),b0=+(q.get('b')||1e9);
  // each take = its own world: {from,to,sky:{top,mid,low,midAt},fog:[colour,near,far],sun:{dir,color,power,size},ambient:[sky,ground,power],look:{...},keys,build(scene)=>up(t)}
  const takes=film.takes.filter(k=>k.to>a0&&k.from<b0).map(k=>{const s=new THREE.Scene();if(k.fog)s.fog=new THREE.Fog(k.fog[0],k.fog[1],k.fog[2]);
    const sk=k.sky,sm=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:{a:{value:col(sk.top)},b:{value:col(sk.mid)},c:{value:col(sk.low)},m:{value:sk.midAt||.3},st:{value:sk.stars||0}},vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 p;uniform vec3 a,b,c;uniform float m,st;float h(vec3 q){return fract(sin(dot(q,vec3(127.1,311.7,74.7)))*43758.5453);}
     void main(){vec3 d=normalize(p);float y=max(d.y,0.);vec3 k=mix(c,b,smoothstep(0.,m,y));k=mix(k,a,smoothstep(m*.7,m*2.4,y));float la=asin(clamp(d.y,-1.,1.))*46.;vec2 sv=vec2(atan(d.z,d.x)*max(.2,cos((floor(la)+.5)/46.))*46.,la),sg=floor(sv);vec3 g=vec3(sg,1.);vec2 sf=abs(fract(sv)-.5);float s=step(.975,h(g))*h(g+3.)*step(max(sf.x,sf.y),.09+.09*h(g+7.));k+=st*s*smoothstep(.1,.5,y)*vec3(1.,.95,.85)*2.;gl_FragColor=vec4(k,1.);}`});
    const dome=new THREE.Mesh(new THREE.SphereGeometry(400,32,24),sm);dome.renderOrder=-9;s.add(dome);
    const L=new THREE.DirectionalLight(k.sun.color,k.sun.power),z=k.sun.size||14;L.castShadow=true;L.shadow.mapSize.set(2048,2048);Object.assign(L.shadow.camera,{left:-z,right:z,top:z,bottom:-z,near:1,far:400});L.shadow.bias=-.0006;L.shadow.normalBias=.03;L.shadow.radius=3;const Hm=new THREE.HemisphereLight(...k.ambient);s.add(L,L.target,Hm);
    const up=k.build(s),live=[];s.traverse(o=>{if(o.userData.up&&!o.parent?.userData.up)live.push(o)});return{...k,s,L,Hm,dome,up,live,rig:k.view?{p:[0,1,2].map(i=>t=>k.view(t).p[i]),l:[0,1,2].map(i=>t=>k.view(t).l[i]),f:t=>k.view(t).fov,r:t=>k.view(t).roll}:rig(k.keys)}});
  const setEnv=(k,t)=>{if(!k.env)return;const E=k.env;let i=0;while(i<E.length-2&&t>E[i+1].t)i++;const a=E[i],b=E[i+1],u=ss(a.t,b.t,t),c=(o,n)=>o.copy(col(a[n])).lerp(C.copy(col(b[n])),u),n=q=>lerp(a[q],b[q],u);
    const U=k.dome.material.uniforms;c(U.a.value,'top');c(U.b.value,'mid');c(U.c.value,'low');U.m.value=n('midAt');U.st.value=n('stars');c(k.s.fog.color,'fog');k.s.fog.near=n('near');k.s.fog.far=n('far');c(k.L.color,'sun');k.L.intensity=n('sunP');c(k.Hm.color,'amb');c(k.Hm.groundColor,'ground');k.Hm.intensity=n('ambP');
    k.sun.dir=[0,1,2].map(j=>lerp(a.dir[j],b.dir[j],u));const z=n('size');{const e=E[0].envi==null?1:n('envi');CTX.mats.forEach(m=>m.envMapIntensity=m.userData.e*e)}const sc=k.L.shadow.camera;sc.left=sc.bottom=-z;sc.right=sc.top=z;sc.updateProjectionMatrix();k.L.shadow.normalBias=.03*Math.max(1,z/16);k.look={bloom:n('bloom'),exposure:n('exp'),sat:n('sat'),vig:E[0].vig==null?.25:n('vig'),contrast:E[0].con==null?undefined:n('con')}};
  const wp=film.warp||(t=>t);const place=(k,t0)=>{const t=wp(t0);const g=k.rig,sh=k.shake?k.shake(t):0,n=(a,b)=>Math.sin(t*a+b);cam.position.set(g.p[0](t)+n(.9,1)*.012+n(41,2)*sh,g.p[1](t)+n(1.1,3)*.012+n(37,5)*sh,g.p[2](t));cam.up.set(0,1,0);cam.lookAt(g.l[0](t),g.l[1](t),g.l[2](t));cam.rotateZ(g.r(t));cam.fov=g.f(t)-(film.kick?film.kick(t0):0);cam.updateProjectionMatrix();cam.updateMatrixWorld();k.dome.position.copy(cam.position)};
  const M0=new THREE.Vector3,corner=(k,t)=>{place(k,t);const v=cam.matrixWorldInverse.clone().premultiply(cam.projectionMatrix);return v};
  window.DUR=film.dur;window.CHECK=()=>{const o=[],P=new THREE.Vector3;takes[0].s.traverse(k=>{if(k.userData.str&&k.visible){let p=k,v=true;while(p){v=v&&p.visible;p=p.parent}if(!v)return;const w=k.userData.w,q=[];for(const x of[-w/2,w/2])for(const y of[k.userData.lo,k.userData.hi]){P.set(x,y,0).applyMatrix4(k.matrixWorld).project(cam);q.push([P.x*.5+.5,.5-P.y*.5,P.z])}o.push([k.userData.str,k.userData.t0,k.userData.t1,Math.min(...q.map(a=>a[0])),Math.max(...q.map(a=>a[0])),Math.min(...q.map(a=>a[1])),Math.max(...q.map(a=>a[1]))])}});return o};
  window.render=(t,sub=0,shutter=.55)=>{const k=takes.find(k=>t>=k.from-1e-6&&t<k.to)||takes.at(-1);const fps=30,dt=shutter/fps;
    // adaptive motion blur: measure how far the look-target zone moves on screen inside the shutter
    let n=sub;if(!n){const a=corner(k,t),b=corner(k,t+dt);place(k,t);let mx=0;for(const x of[-.9,0,.9])for(const y of[-.9,0,.9])for(const zc of[.975,.995]){M0.set(x,y,zc).unproject(cam);const p=M0.clone().applyMatrix4(a),e=M0.clone().applyMatrix4(b);mx=Math.max(mx,Math.hypot((p.x-e.x)*540,(p.y-e.y)*960))}n=clamp(Math.ceil(mx/10),film.minSub||3,film.maxSub||12)}
    setEnv(k,wp(t));r.setRenderTarget(S);r.setClearColor(0,0);r.clear();r.autoClear=false;
    for(let i=0;i<n;i++){CTX.sub=i;const T=Math.min(t+dt*(i+.5)/n,k.to-1e-4);place(k,T);if(k.up)k.up(wp(T),cam);k.live.forEach(o=>o.userData.up(T));if(!i){const f=k.sun.at?k.sun.at(wp(t)):k.rig.l.map(g=>g(wp(t)));k.L.target.position.set(...f);k.L.position.set(f[0]+k.sun.dir[0]*150,f[1]+k.sun.dir[1]*150,f[2]+k.sun.dir[2]*150);r.shadowMap.needsUpdate=true}
      r.setRenderTarget(A);r.setClearColor(0,1);r.clear();r.render(k.s,cam);add.uniforms.a.value=A.texture;add.uniforms.w.value=1/n;add.uniforms.sd.value=i+Math.round(t*30)%8*n;add.uniforms.tn.value=2*Math.tan(cam.fov*Math.PI/360);add.uniforms.ao.value=k.ao??1;pass(add,S)}
    const FO=cam.userData.foc||[5,0];fin.uniforms.fd.value=FO[0];fin.uniforms.fa.value=FO[1];if(FO[1]>.01){let q=S.texture;for(const m of[1,2.2]){blur.uniforms.a.value=q;blur.uniforms.d.value.set(m*1.5/W,0);pass(blur,D2);blur.uniforms.a.value=D2.texture;blur.uniforms.d.value.set(0,m*1.5/H);pass(blur,D1);q=D1.texture}}let src=S.texture;for(let i=0;i<B.length;i++){const[x,y]=B[i],m=i?blur:bright;if(!i){bright.uniforms.a.value=src;pass(bright,x);src=x.texture}blur.uniforms.a.value=src;blur.uniforms.d.value.set(1/x.width,0);pass(blur,y);blur.uniforms.a.value=y.texture;blur.uniforms.d.value.set(0,1/x.height);pass(blur,x);src=x.texture}
    const l=(typeof k.look==='function'?k.look(t):k.look)||{},U=fin.uniforms;U.t.value=Math.floor(t*30)%97;U.bl.value=l.bloom??.6;U.ex.value=l.exposure??1;U.sat.value=l.sat??1;U.con.value=l.contrast??.34;U.vig.value=l.vig??.3;U.lo.value.set(...(l.shadows||[.03,.018,.035]));U.hi.value.set(...(l.highs||[.015,.005,-.02]));pass(fin,null);
    window.SUB=n;return r.domElement.toDataURL('image/jpeg',.95)}}
