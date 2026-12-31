// Voxel lyric film engine. Everything is a pure function of t (seconds). No Math.random / Date.now.
import * as THREE from 'three';
export {THREE};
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
  build(shadow=true){const n=this.a.length,k=new THREE.InstancedMesh(BOX,this.m,n);this.a.forEach(([M,c],i)=>{k.setMatrixAt(i,M);k.setColorAt(i,c)});k.castShadow=k.receiveShadow=shadow;k.frustumCulled=false;this.a=null;return k}}
// Moving boxes: swarm(n, colours, (i,t,O,R0)=>void) sets O.position/rotation/scale for box i at time t
export function swarm(n,cols,fn,{seed=5,m=mat(),shadow=false,gain=1,j=.1}={}){const k=new THREE.InstancedMesh(BOX,m,n),R=rng(seed),r=[];
  for(let i=0;i<n;i++){r.push([R(),R(),R(),R(),R()]);k.setColorAt(i,col(cols[i%cols.length],j,R,gain))}k.frustumCulled=false;k.castShadow=shadow;
  k.userData.up=t=>{for(let i=0;i<n;i++){O.position.set(0,0,0);O.rotation.set(0,0,0);O.scale.set(1,1,1);if(fn(i,t,O,r[i])===false)k.setMatrixAt(i,HIDE);else{O.updateMatrix();k.setMatrixAt(i,O.matrix)}}k.instanceMatrix.needsUpdate=true};return k}

// ---------- Block lyrics. One Word per sung word; it assembles left to right at `t`, leaves at `out`.
// exit: 'burst' (outward sparks) 'fall' (drops like bricks) 'rise' (drifts up like petals) 'wind' (blown sideways)
export const FONT={or:"800 {s}px 'Noto Sans Oriya'",hi:"800 {s}px 'Noto Sans Devanagari'",en:"800 {s}px 'Inter Tight'"};
export const scriptOf=s=>/[\u0B00-\u0B7F]/.test(s)?'or':/[\u0900-\u097F]/.test(s)?'hi':'en';
function raster(str,rows){const f=FONT[scriptOf(str)],SZ=rows*8,c=document.createElement('canvas');let g=c.getContext('2d',{willReadFrequently:true});g.font=f.replace('{s}',SZ);
  const W=Math.ceil(g.measureText(str).width)+SZ,H=SZ*2;c.width=W;c.height=H;g.font=f.replace('{s}',SZ);g.fillStyle='#fff';g.textBaseline='alphabetic';const BL=Math.round(SZ*1.3/8)*8;g.fillText(str,SZ/2,BL);
  const d=g.getImageData(0,0,W,H).data,q=8,cells=[];for(let y=0;y+q<=H;y+=q)for(let x=0;x+q<=W;x+=q){let s=0;for(let j=0;j<q;j++)for(let i=0;i<q;i++)s+=d[((y+j)*W+x+i)*4+3];if(s/(q*q*255)>.46)cells.push([x/q,-y/q])}
  const xs=cells.map(c=>c[0]),ys=cells.map(c=>c[1]);const x0=Math.min(...xs),x1=Math.max(...xs);return{cells:cells.map(([x,y])=>[x-x0,y+BL/q-1]),w:x1-x0+1,top:Math.max(...ys)+BL/q}}
export function word(str,{t=0,out=1e9,size=1,rows=32,color='#fff',color2,depth=3,inDur=.26,outDur=.5,exit='burst',lit=0,shadow=true,seed=9,from=2.2,edge=null,flat=0,paint=0,vary=.1,grad}={}){
  const {cells:c0,w}=raster(str,rows),has=new Set(c0.map(c=>c[0]+','+Math.round(c[1]))),ring=[];for(const[x,y]of c0)for(let i=-2;i<=2;i++)for(let j=-2;j<=2;j++){if(i*i+j*j>5)continue;const q=(x+i)+','+Math.round(y+j);if(!has.has(q)){has.add(q);ring.push([x+i,y+j,1])}}
  const cells=edge?[...c0,...ring]:c0,n=cells.length,u=size/rows,R=rng(seed),r=cells.map(()=>[R()-.5,R()-.5,R()-.5,R()]);
  const gc=grad?new THREE.Color(grad):null,hi=Math.max(...c0.map(c=>c[1]));if(paint){depth=.25;shadow=false}const m=flat?new THREE.MeshBasicMaterial({fog:false}):mat({roughness:.6});if(lit&&!flat){m.emissive=new THREE.Color('#ffffff');m.emissiveIntensity=lit;m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <emissivemap_fragment>','totalEmissiveRadiance*=vColor*vColor;')}}
  const k=new THREE.InstancedMesh(BOX,m,n);k.frustumCulled=false;k.castShadow=shadow;cells.forEach((c,i)=>k.setColorAt(i,c[2]?col(edge,.12,R):(()=>{const q=col(color2&&c[1]<rows*.3?color2:color,vary,R);return gc?q.lerp(gc,.75*clamp(1-c[1]/hi)):q})()));k.userData.t=t;k.userData.probe={str,a:t+inDur,b:out,h:(hi+1)*u};k.userData.tip=T=>[(clamp((T-t)/inDur)-.5)*w*u,(.45+.35*Math.sin(T*38))*size,u*depth];
  k.userData.w=w*u;k.userData.up=T=>{k.visible=T>=t-.02&&T<out+outDur;if(!k.visible)return;
    for(let i=0;i<n;i++){const [cx,cy,rg]=cells[i],q=r[i];const a=clamp((T-t-(cx/w)*inDur*.75-q[3]*.05)/(inDur*.45)),e=back(a);
      if(a<=0){k.setMatrixAt(i,HIDE);continue}
      let x=(cx-w/2+.5)*u,y=cy*u,z=rg?-u*1.6:0,s=u*(.25+.75*Math.min(1,e)),rot=(1-Math.min(1,e))*q[0]*5;const f=(1-e)*u*from;x+=q[0]*f*2+f*.6;y+=q[1]*f*2;z+=q[2]*f*2;
      const b=T-out-(cx/w)*outDur*.3-q[3]*.08;if(b>0){const p=b/outDur;s*=clamp(1-p*1.15);rot+=q[1]*b*14;const L=size;
        if(exit==='burst'){const v=1-Math.exp(-b*7);x+=(q[0]*3+(cx/w-.5)*.8)*v*L;y+=(q[1]*2.4)*v*L-b*b*1.2*L;z+=q[2]*3*v*L}
        else if(exit==='fall'){y-=b*b*7*L;x+=q[0]*b*.6*L;z+=Math.abs(q[2])*b*1.5*L}
        else if(exit==='rise'){y+=b*b*3*L+b*.3*L;x+=Math.sin(b*6+q[3]*9)*.12*L*b*3;z+=q[2]*b*2*L}
        else if(exit==='sink'){y-=ss(0,1,p)*L*1.25;s=u;rot=0}else if(exit==='zip'){x+=p*p*p*26*L;s=u;rot=0}else{x+=b*b*8*L*(.5+q[3]);y+=(q[1]+.3)*b*1.2*L;z+=q[2]*b*L}}
      O.position.set(x,y,z);O.rotation.set(rot,rot*.7,rot*.4);O.scale.set(s*.965,s*.965,s*depth);O.updateMatrix();k.setMatrixAt(i,O.matrix)}k.instanceMatrix.needsUpdate=true};return k}
// A lyric line: words=[['str',time],...] laid out centred, one or more rows ('\n' starts a new row)
export function line(words,{out,size=1,gap=.32,lead=1.35,maxW=1e9,...o}={}){const g=new THREE.Group(),rows=[[]];words.forEach(([s,t,x={}],i)=>{if(s==='\n'){rows.push([]);return}rows.at(-1).push(word(s,{t,out,size,seed:31+i*7,...o,...x}))});
  let W=0;rows.forEach((r,j)=>{const w=r.reduce((a,k)=>a+k.userData.w,0)+gap*size*(r.length-1);W=Math.max(W,w);let x=-w/2;for(const k of r){k.position.set(x+k.userData.w/2,-j*lead*size,0);x+=k.userData.w+gap*size;g.add(k)}});
  if(W>maxW)g.scale.setScalar(maxW/W);g.userData.w=Math.min(W,maxW);g.userData.up=t=>g.children.forEach(k=>k.userData.up(t));return g}

// ---------- Block person, about 1.9 units tall, feet at y=0, faces +z
const px=(w,h,fn)=>{const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'));const t=new THREE.CanvasTexture(c);t.magFilter=t.minFilter=THREE.NearestFilter;t.generateMipmaps=false;t.colorSpace=THREE.SRGBColorSpace;return t};
function face(o,st){return px(48,48,g=>{const R=(c,x,y,w,h)=>{g.fillStyle=c;g.fillRect(x,y,w,h)};R(o.skin,0,0,48,48);const bl=st==='blink'||st==='shut';
  for(const s of [0,1]){const x=s?29:9;if(bl){R('#2a1712',x,25,10,2)}else{R('#fffaf0',x,20,10,10);R('#2a1712',x+(s?1:3),20,6,10);R('#fff',x+(s?2:4),21,2,3);if(o.girl){R('#1a0e0b',x-1,18,12,2);R('#1a0e0b',s?x+10:x-2,17,2,3)}}R(o.girl?'#3a2219':'#2a1811',x+(s?1:1),12,8,2);R(o.girl?'#3a2219':'#2a1811',s?x:x+8,13,2,1);R(o.girl?'#3a2219':'#2a1811',s?x+8:x-1,13,3,2)}
  R('#00000018',22,29,4,4);R('#e0785a55',6,32,7,4);R('#e0785a55',35,32,7,4);const m=o.girl?'#b8313a':'#8a3f34';if(o.beard){R('#241510',4,40,40,8);R('#241510',4,30,4,12);R('#241510',40,30,4,12);R('#241510',15,33,18,3);R('#241510',14,35,3,6);R('#241510',31,35,3,6)}if(st==='shout'){R('#3d0d14',18,36,12,9);R('#fff6ea',20,36,8,2)}else if(st==='sing')R('#5c1720',19,36,10,6);else if(st==='sad'||st==='shut'){R(m,19,37,10,2);R(m,17,39,2,2);R(m,29,39,2,2)}else{R(m,18,38,12,2);R(m,16,36,2,2);R(m,30,36,2,2)}
  if(o.bindi)R('#c21a2b',23,12,3,3)})}
export function person(o={}){o={skin:'#a8683f',hair:'#1a1210',top:'#e9e2d2',low:'#4a3b32',shoe:'#2c1c16',...o};const root=new THREE.Group(),M=(c)=>mat({color:c,roughness:.8});
  const bx=(p,w,h,d,c,x,y,z,mt)=>{const k=new THREE.Mesh(BOX,mt||M(c));k.scale.set(w,h,d);k.position.set(x,y,z);k.castShadow=k.receiveShadow=true;p.add(k);return k},G=(p,x,y,z)=>{const g=new THREE.Group();g.position.set(x,y,z);p.add(g);return g};
  const hip=G(root,0,.78,0),body=G(hip,0,0,0);bx(body,.5,.62,.28,o.top,0,.33,0);if(o.vest){bx(body,.18,.6,.3,o.vest,-.165,.33,0);bx(body,.18,.6,.3,o.vest,.165,.33,0)}
  if(o.sash)bx(body,.13,.8,.31,o.sash,0,.34,0).rotation.z=.6;if(o.stole)for(const s of[-1,1]){bx(body,.11,.46,.03,o.stole,s*.15,.4,.155);bx(body,.112,.05,.034,'#fbf3e2',s*.15,.22,.156);bx(body,.12,.05,.32,o.stole,s*.15,.63,0)}if(o.neck){for(let i=0;i<5;i++)bx(body,.05,.05,.04,'#e8b13a',(i-2)*.07,.6-(2-Math.abs(i-2))*.035,.155)}
  const legs=[-1,1].map(s=>{const h=G(hip,s*.125,0,0);bx(h,.22,.42,.24,o.low,0,-.2,0);const k=G(h,0,-.4,0);bx(k,.2,.32,.22,o.low,0,-.15,0);bx(k,.22,.09,.32,o.shoe,0,-.335,.04);if(o.alta){bx(k,.24,.045,.34,o.alta,0,-.362,.04);bx(k,.2,.02,.12,o.alta,0,-.285,.14);bx(k,.225,.03,.24,'#f0c050',0,-.24,0)}return{h,k}});
  let skirt;if(o.skirt){skirt=G(hip,0,.04,0);for(let i=0;i<7;i++){bx(skirt,.5+i*.035,.103,.3+i*.045,i===5?(o.trim||'#e8b13a'):o.skirt,0,-.05-i*.1,0)}}
  const arms=[-1,1].map(s=>{const h=G(body,s*.325,.58,0);bx(h,.16,.3,.18,o.sleeve||o.top,0,-.13,0);const e=G(h,0,-.28,0);bx(e,.13,.24,.14,o.bareArm?o.skin:(o.sleeve||o.top),0,-.1,0);if(o.bangle)for(let i=0;i<3;i++)bx(e,.15,.025,.16,i%2?'#fff3d6':o.bangle,0,-.12-i*.04,0);const hd=bx(e,.12,.1,.13,o.skin,0,-.26,0);return{h,e,hd}});
  const neck=G(body,0,.64,0);bx(neck,.16,.1,.16,o.skin,0,.02,0);const head=G(neck,0,.05,0);const F={};for(const s of ['open','blink','sing','sad','shut','shout'])F[s]=face(o,s);const fm=mat({map:F.open,roughness:.8}),sk=M(o.skin);const hk=new THREE.Mesh(BOX,[sk,sk,sk,sk,fm,sk]);hk.scale.set(.52,.5,.48);hk.position.y=.27;hk.castShadow=true;head.add(hk);
  const R=rng(o.seed||3);const H=(w,h,d,x,y,z)=>bx(head,w,h,d,col(o.hair,.25,R),x,y,z);for(let i=0;i<7;i++){const x=(i-3)*.078;H(.078,.1+(o.girl?0:R()*.05),.54,x,.55,-.01);H(.078,.4+(o.girl?.26+R()*.05:-.08),.07,x,o.girl?.24:.36,-.26);if(o.girl?Math.abs(i-3)>0:1)H(.078,o.girl?.05+Math.abs(i-3)*.03:.06+R()*.07,.05,x,.49,.25)}
  for(const s of[-1,1])for(let i=0;i<5;i++)H(.05,o.girl?.62:.2,.095,s*.275,o.girl?.22:.44,-.23+i*.085-(o.girl?.03:0));
  if(o.girl){bx(head,.045,.07,.05,'#f0bd48',0,.49,.265);for(const s of[-1,1])bx(head,.05,.09,.05,'#f0bd48',s*.29,.1,.12)}if(o.flower)for(let i=0;i<6;i++)bx(head,.09,.09,.09,i%2?o.flower:'#fff4e0',-.25+i*.1,.3+(i%2)*.03,-.32);
  if(o.glasses){for(const s of[-1,1]){bx(head,.2,.03,.03,'#15100e',s*.115,.36,.255);bx(head,.2,.03,.03,'#15100e',s*.115,.19,.255);bx(head,.03,.18,.03,'#15100e',s*.21,.275,.255);bx(head,.03,.18,.03,'#15100e',s*.025,.275,.255)}}
  const cl=[];if(o.scarf){let p=G(body,o.girl?-.2:0,.56,-.17);for(let i=0;i<9;i++){const g=G(p,0,i?-.13:0,0);bx(g,.2,.135,.03,i>6?(o.trim||o.scarf):o.scarf,0,-.065,0);cl.push(g);p=g}}
  // pose: {walk:phase|null, amp, wind, headY, headX, lean, armL:[x,z,elbow], armR:[...], sing, sit, kneel}
  root.userData.pose=(t,p={})=>{const s=o.seed||3,br=Math.sin(t*1.9+s);body.scale.y=1+br*.008;hip.position.y=.78;const w=p.walk;let sw=0;if(w!=null){const a=p.amp??1;sw=Math.sin(w)*a;legs.forEach((L,i)=>{const q=(i?-1:1)*(o.skirt?.4:1);L.h.rotation.x=-Math.sin(w)*q*.55*a;L.k.rotation.x=Math.max(0,Math.sin(w+(i?0:Math.PI)+.9))*.8*a*(o.skirt?.3:1)});hip.position.y+=Math.abs(Math.cos(w))*.035*a}else legs.forEach(L=>{L.h.rotation.x=0;L.k.rotation.x=0});
    if(p.sit){hip.position.y=.3;legs.forEach((L,i)=>{L.h.rotation.x=-1.5;L.k.rotation.x=.5+i*.15});if(skirt)skirt.visible=false}else if(p.kneel){const q=clamp(p.kneel),m=(o,k,b)=>o.rotation[k]=lerp(o.rotation[k],b,q);hip.position.y=lerp(hip.position.y,.42,q);m(legs[0].h,'x',-1.45);m(legs[0].k,'x',1.5);m(legs[1].h,'x',.1);m(legs[1].k,'x',1.55);if(skirt)skirt.scale.y=lerp(1,.52,q)}else if(skirt){skirt.visible=true;skirt.scale.y=1-.3*(p.lift||0)}
    body.rotation.x=(p.lean||0)+Math.sin(t*1.3+s)*.012;head.rotation.y=(p.headY||0)+Math.sin(t*.7+s*2)*.05;head.rotation.x=(p.headX||0)+br*.012;head.rotation.z=(p.tilt||0)+Math.sin(t*.9+s)*.02;
    arms.forEach((A,i)=>{const q=i?p.armR:p.armL,m=i?1:-1;if(q)A.h.rotation.set(q[0],0,q[1]*m),A.e.rotation.x=-(q[2]||0);else A.h.rotation.set(sw*(i?-.6:.6)*-1,0,m*.06+br*.01*m),A.e.rotation.x=-.12-Math.abs(sw)*.25});
    const W=p.wind??.35;cl.forEach((g,i)=>{g.rotation.x=(i?.0:.25)+W*(i<3?.32:.06)+Math.sin(t*4.2-i*.65)*.13*(.3+W);g.rotation.z=Math.sin(t*2.7-i*.5)*.07*(1+W)});
    const b=(t*.31+s*.37)%1;const f=p.face&&p.face!=='sad'?p.face:b>.965?'blink':p.face||(p.sing?'sing':'open');if(fm.map!==F[f]){fm.map=F[f];fm.needsUpdate=true}};
  root.userData.hand=arms.map(a=>a.hd);root.userData.pose(0);return root}

// ---------- Camera: takes=[{keys:[{t,p:[x,y,z],l:[x,y,z],fov,roll}], sky, ...}], velocity-continuous monotone curves. Holds drift, whips are just keys close together.
export function pchip(T,Y){const n=T.length,h=[],d=[],m=Array(n).fill(0);for(let i=0;i<n-1;i++){h[i]=T[i+1]-T[i];d[i]=(Y[i+1]-Y[i])/h[i]}for(let i=1;i<n-1;i++)if(d[i-1]*d[i]>0){const a=2*h[i]+h[i-1],b=h[i]+2*h[i-1];m[i]=(a+b)/(a/d[i-1]+b/d[i])}if(n>1){m[0]=d[0];m[n-1]=d[n-2]}
  return t=>{if(n<2||t<=T[0])return Y[0]+(n>1?m[0]*(t-T[0]):0);if(t>=T[n-1])return Y[n-1]+m[n-1]*(t-T[n-1]);let i=0;while(t>T[i+1])i++;const u=(t-T[i])/h[i],v=1-u;return Y[i]*(1+2*u)*v*v+m[i]*h[i]*u*v*v+Y[i+1]*u*u*(3-2*u)-m[i+1]*h[i]*u*u*v}}
function rig(keys){const T=keys.map(k=>k.t),c=f=>pchip(T,keys.map(f));return{p:[0,1,2].map(i=>c(k=>k.p[i])),l:[0,1,2].map(i=>c(k=>k.l[i])),f:c(k=>k.fov||46),r:c(k=>k.roll||0)}}

// ---------- Post
const V='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const sh=(f,u)=>new THREE.ShaderMaterial({vertexShader:V,fragmentShader:'varying vec2 v;'+f,uniforms:u,depthTest:false,depthWrite:false});
// live picture of the neighbouring world, for windows inside a scene (page, photo, porthole, glass dome)
export const GUEST={tx:{value:null},kp:{value:null},on:{value:0},res:{value:new THREE.Vector2(1,1)},u:{value:0}};
export const FXH=`uniform sampler2D a,b;uniform float u,t,asp;uniform vec4 c;float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}float fb(vec2 p){return ns(p)*.5+ns(p*2.03+7.)*.27+ns(p*4.1+3.)*.15+ns(p*8.3)*.08;}float S(float x){x=clamp(x,0.,1.);return x*x*(3.-2.*x);}\n`;
export async function boot(film,q){
  const k=+(q.get('k')||.5),W=Math.round(1080*k/2)*2,H=Math.round(1920*k/2)*2;
  const u=new Set(film.scripts||['or','hi','en']),dir={or:['Noto Sans Oriya','noto-sans-oriya','oriya'],hi:['Noto Sans Devanagari','noto-sans-devanagari','devanagari'],en:['Inter Tight','inter-tight','latin']};
  await Promise.all([...u].map(async s=>{const [n,p,b]=dir[s];const f=new FontFace(n,`url(/node_modules/@fontsource/${p}/files/${p}-${b}-800-normal.woff2)`,{weight:'800'});document.fonts.add(await f.load())}));
  for(const[n,p,o]of film.fonts||[])document.fonts.add(await new FontFace(n,`url(/node_modules/@fontsource/${p})`,o).load());
  const r=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});r.setSize(W,H);document.body.append(r.domElement);r.localClippingEnabled=true;r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;r.shadowMap.autoUpdate=false;r.toneMapping=THREE.NoToneMapping;r.outputColorSpace=THREE.LinearSRGBColorSpace;
  const MS0=+(q.get('ms')||4),HAL=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b)}return r};
  const rt=(w,h,o={})=>new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType,depthBuffer:false,...o});
  const A=rt(W,H,{depthBuffer:true,samples:MS0,depthTexture:new THREE.DepthTexture(W,H,THREE.UnsignedIntType)}),S=rt(W,H,{type:THREE.FloatType}),B=[];for(let i=0,w=W>>1,h=H>>1;i<5;i++,w>>=1,h>>=1)B.push([rt(w,h),rt(w,h)]);
  // depth first: solid things are laid down cheaply, so that the costly skin and cloth shading runs once per pixel
  const PZ=new THREE.MeshBasicMaterial({colorWrite:false,polygonOffset:true,polygonOffsetFactor:1.5,polygonOffsetUnits:4});const prez=s=>{const H=[];s.traverseVisible(o=>{const m=o.material;if(!m)return;const M=Array.isArray(m)?m:[m];if(!o.isMesh||M.some(x=>x.transparent||x.isShaderMaterial||x.alphaTest>0||x.side!==0||x.depthTest===false||x.depthWrite===false||x.onBeforeCompile!==THREE.Material.prototype.onBeforeCompile)){H.push([o,o.layers.mask]);o.layers.mask=0}});const au=r.shadowMap.needsUpdate;r.shadowMap.needsUpdate=false;s.overrideMaterial=PZ;r.render(s,cam);s.overrideMaterial=null;r.shadowMap.needsUpdate=au;for(const[o,m]of H)o.layers.mask=m};
  const cam2=new THREE.Camera(),qs=new THREE.Scene(),quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2));quad.frustumCulled=false;qs.add(quad);const pass=(m,t)=>{quad.material=m;r.setRenderTarget(t);r.render(qs,cam2)};
  const GQ=q.get('g'),Gd=!GQ||GQ==='0'?null:(d=>GQ.includes(',')?GQ.split(',').map((x,i)=>x===''?d[i]:+x):d)([.75,.07,1.04,1.08,.55,1.32,.8,.36]);
  const AN=q.get('look')?16:7; // contact-shading samples: round faces need a finer grain
  const add=sh(`uniform sampler2D a,dt;uniform float w,sd,ao,tn,fo,am;uniform vec2 px;const float N=.05,F=900.;
   float Z(vec2 p){float d=texture2D(dt,p).r;return N*F/(F-d*(F-N));}
   void main(){vec3 c=min(texture2D(a,v).rgb,vec3(12.));float z=Z(v),o=0.;if(z<44.&&ao>0.){float an=6.283*fract(52.9829*fract(dot(gl_FragCoord.xy+sd*5.588,vec2(.06711,.00584))));
     for(int i=0;i<${AN};i++){float r=(float(i)+.6)/${AN}.;an+=2.4;vec2 q=vec2(cos(an),sin(an))*r*.42/(z*tn)*vec2(px.x/px.y,1.);q=clamp(q,-.12,.12);float A=z-Z(v+q),B=z-Z(v-q);float k=(A+B)*.5;o+=smoothstep(.006*z*.25,.16,k)*(1.-smoothstep(.45,1.1,max(A,B)));}
     o/=${AN}.;float l=max(c.r,max(c.g,c.b));c*=mix(vec3(1.),vec3(1.)-vec3(.92,1.,.96)*min(o*ao*1.7,.8)*(1.-smoothstep(24.,42.,z)),1.-smoothstep(1.,1.6,l));}
   float cc=0.;if(am>0.){float f1=fo*1.1+1.1,f0=fo*.62;cc=z>f1?1.-f1/z:z<f0?-min(.8,(f0/z-1.)*.9):0.;}gl_FragColor=vec4(c*w,cc*w*am);}`,{fo:{value:6},am:{value:0},a:{value:null},dt:{value:A.depthTexture},w:{value:1},sd:{value:0},ao:{value:1},tn:{value:.4},px:{value:new THREE.Vector2(H,W)}});add.blending=THREE.CustomBlending;add.blendSrc=THREE.OneFactor;add.blendDst=THREE.OneFactor;add.transparent=true;
  // lens blur: S.a holds how far out of focus a pixel is (+ behind, - in front). film.dof = [[t,amount],...]; people and words stay in the sharp zone
  const S2=rt(W,H),dofT=q.get('dof')==='0'?null:film.dof,dofA=t=>{if(!dofT)return 0;let i=0;while(i<dofT.length-2&&t>dofT[i+1][0])i++;return lerp(dofT[i][1],dofT[i+1][1],ss(dofT[i][0],dofT[i+1][0],t))};
  const lensB=sh(`uniform sampler2D a;uniform vec2 px;uniform float R;void main(){vec4 c0=texture2D(a,v);float s0=abs(c0.a)*R,n=1.;vec3 c=min(c0.rgb,vec3(7.));
   for(int i=0;i<72;i++){float r=sqrt((float(i)+.5)/72.)*R,an=float(i)*2.39996;vec4 k=texture2D(a,v+vec2(cos(an),sin(an))*r*px);float s=abs(k.a)*R;if(k.a>c0.a)s=min(s,s0*1.6);float m=smoothstep(r-.7,r+.7,s);c+=mix(c/n,min(k.rgb,vec3(7.)),m);n+=1.;}gl_FragColor=vec4(c/n,1.);}`,{a:{value:S.texture},px:{value:new THREE.Vector2(1/W,1/H)},R:{value:22*W/1080}});
  const bright=sh('uniform sampler2D a;uniform float w;void main(){vec3 c=texture2D(a,v).rgb;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(.85,1.7,l),1.);}',{a:{value:null}});
  const blur=sh('uniform sampler2D a;uniform vec2 d;void main(){vec3 c=vec3(0.);float s=0.;for(int i=-6;i<=6;i++){float w=exp(-float(i*i)/14.);c+=texture2D(a,v+d*float(i)).rgb*w;s+=w;}gl_FragColor=vec4(c/s,1.);}',{a:{value:null},d:{value:new THREE.Vector2}});
  const fin=sh(`uniform sampler2D a,b0,b1,b2,b3,b4;uniform float t,bl,ex,sat,con,vig,raw,bp;uniform vec3 lo,hi;
   float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+t*7.13)*43758.5453);}
   void main(){vec3 c=texture2D(a,v).rgb;if(raw>.5){c*=ex;c=c*(1.+c*.12)/(1.+c*.62);gl_FragColor=vec4(pow(clamp(c,0.,1.),vec3(1./2.2)),1.);return;}vec3 b=texture2D(b0,v).rgb*.3+texture2D(b1,v).rgb*.3+texture2D(b2,v).rgb*.3+texture2D(b3,v).rgb*.35+texture2D(b4,v).rgb*.4;c+=b*bl;c*=ex;
   vec2 q=v-.5;c*=1.-vig*smoothstep(.25,.85,length(q*vec2(.8,1.)));c=mix(c,vec3(dot(c,vec3(.3,.6,.1))),.06+.25*smoothstep(1.2,5.,max(c.r,max(c.g,c.b))));c=c*(1.+c*.12)/(1.+c*.62);c=clamp(c,0.,1.);c=pow(c,vec3(1./2.2));
   c=max(c-bp,0.)/(1.-bp);float l=dot(c,vec3(.3,.6,.1));c=mix(vec3(l),c,sat);c=mix(c,c*c*(3.-2.*c),con);c+=lo*(1.-l)*(1.-l)+hi*l*l;c+=(h(v*913.)-.5)*.018;gl_FragColor=vec4(c,1.);}`,
   {a:{value:S.texture},...Object.fromEntries(B.map((b,i)=>['b'+i,{value:b[0].texture}])),t:{value:0},bl:{value:.6},ex:{value:1},sat:{value:1},con:{value:.25},vig:{value:.3},raw:{value:+(q.get('raw')||0)},bp:{value:Gd?Gd[1]:0},lo:{value:new THREE.Vector3},hi:{value:new THREE.Vector3}});
  const cam=new THREE.PerspectiveCamera(46,W/H,.05,900),a0=+(q.get('a')||-1),b0=+(q.get('b')||1e9);
  // each take = its own world: {from,to,sky:{top,mid,low,midAt},fog:[colour,near,far],sun:{dir,color,power,size},ambient:[sky,ground,power],look:{...},keys,build(scene)=>up(t)}
  const kpN=new Set(Object.entries(film.keep||{}).filter(([i])=>film.takes.some(k=>k.id===i&&k.to>a0&&k.from<b0)).map(e=>e[1].id)),takes=film.takes.filter(k=>k.to>a0&&k.from<b0||kpN.has(k.id)).map(k=>{const s=new THREE.Scene();if(k.fog){s.fog=new THREE.Fog(k.fog[0],k.fog[1],k.fog[2]);s.fog.color.multiplyScalar(k.sky.gain||1)}
    const sk=k.sky,sm=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:{a:{value:col(sk.top)},b:{value:col(sk.mid)},c:{value:col(sk.low)},m:{value:sk.midAt||.3},st:{value:sk.stars||0},gn:{value:sk.gain||1}},vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 p;uniform vec3 a,b,c;uniform float m,st,gn;float h(vec3 q){return fract(sin(dot(q,vec3(127.1,311.7,74.7)))*43758.5453);}
     void main(){vec3 d=normalize(p);float y=max(d.y,0.);vec3 k=mix(c,b,smoothstep(0.,m,y));k=mix(k,a,smoothstep(m*.7,m*2.4,y));vec3 g=floor(d*150.);float s=step(.9975,h(g))*h(g+3.);k+=st*s*smoothstep(.1,.5,y)*vec3(1.,.95,.85)*2.;gl_FragColor=vec4(k*gn,1.);}`});
    const dome=new THREE.Mesh(new THREE.SphereGeometry(400,32,24),sm);dome.renderOrder=-9;s.add(dome);
    const L=new THREE.DirectionalLight(k.sun.color,k.sun.power),z=k.sun.size||14;L.castShadow=true;L.shadow.mapSize.set(2048,2048);Object.assign(L.shadow.camera,{left:-z,right:z,top:z,bottom:-z,near:1,far:400});L.shadow.bias=-.0006;L.shadow.normalBias=.03;L.shadow.radius=3;const Hm=new THREE.HemisphereLight(...k.ambient);s.add(L,L.target,Hm);
    if(Gd&&!k.env){L.intensity*=Gd[5];Hm.intensity*=Gd[4];sm.uniforms.gn.value*=Gd[6];if(s.fog){s.fog.color.multiplyScalar(Gd[6]);s.fog.near*=1.3;s.fog.far*=1.2}}const up=k.build(s),live=[];s.traverse(o=>{if(o.userData.up&&!o.parent?.userData.up)live.push(o)});return{...k,s,L,Hm,dome,up,live,rig:rig(k.keys)}});
  const setEnv=(k,t)=>{if(!k.env)return;const E=k.env;let i=0;while(i<E.length-2&&t>E[i+1].t)i++;const a=E[i],b=E[i+1],u=ss(a.t,b.t,t),c=(o,n)=>o.copy(col(a[n])).lerp(C.copy(col(b[n])),u),n=q=>lerp(a[q],b[q],u);
    const U=k.dome.material.uniforms;c(U.a.value,'top');c(U.b.value,'mid');c(U.c.value,'low');U.m.value=n('midAt');U.st.value=n('stars');U.gn.value=n('gain');c(k.s.fog.color,'fog');k.s.fog.color.multiplyScalar(n('gain'));k.s.fog.near=n('near');k.s.fog.far=n('far');c(k.L.color,'sun');k.L.intensity=n('sunP');c(k.Hm.color,'amb');c(k.Hm.groundColor,'ground');k.Hm.intensity=n('ambP');
    if(Gd){U.gn.value*=Gd[6];k.s.fog.color.multiplyScalar(Gd[6]);k.s.fog.near*=1.3;k.s.fog.far*=1.2;k.L.intensity*=Gd[5];k.Hm.intensity*=Gd[4]}k.sun.dir=[0,1,2].map(j=>lerp(a.dir[j],b.dir[j],u));const z=n('size'),sc=k.L.shadow.camera;sc.left=sc.bottom=-z;sc.right=sc.top=z;sc.updateProjectionMatrix();k.L.shadow.normalBias=.03*Math.max(1,z/16);k.look={bloom:n('bloom'),exposure:n('exp'),sat:n('sat'),vig:.25}};
  const wp=film.warp||(t=>t);const place=(k,t0)=>{const t=wp(t0);const g=k.rig,sh=k.shake?k.shake(t):0,n=(a,b)=>Math.sin(t*a+b),st=film.steady?.[k.id],dr=.012*ss(0,.5,Math.min(Math.abs(t-k.from),Math.abs(k.to-t)))*(st?1-ss(st[0],st[1],t):1);cam.position.set(g.p[0](t)+n(.9,1)*dr+n(41,2)*sh,g.p[1](t)+n(1.1,3)*dr+n(37,5)*sh,g.p[2](t));cam.up.set(...(k.upv||[0,1,0]));cam.lookAt(g.l[0](t),g.l[1](t),g.l[2](t));cam.rotateZ(g.r(t));cam.fov=g.f(t)-(film.kick?film.kick(t0):0);cam.updateProjectionMatrix();cam.updateMatrixWorld();k.dome.position.copy(cam.position)};
  const TR=film.trans,byId=id=>takes.find(k=>k.id===id),SA=TR&&rt(W,H),SB=TR&&rt(W,H);GUEST.res.value.set(W,H);
  let SC;const fxM={},fx=n=>fxM[n]??=sh(FXH+film.fx[n],{a:{value:null},b:{value:null},u:{value:0},t:{value:0},c:{value:new THREE.Vector4},asp:{value:H/W}});
  const KP=new Map,M0=new THREE.Vector3,corner=(k,t)=>{place(k,t);const v=cam.matrixWorldInverse.clone().premultiply(cam.projectionMatrix);return v};
  const PFon=q.get('prof'),px1=new Uint8Array(4);let pT=0;const PF=n=>{if(!PFon)return;const g=r.getContext();const rt0=r.getRenderTarget();if(rt0){const b=new Float32Array(4);g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,b)}else g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px1);const t=performance.now();(window.PF??={})[n]=((window.PF[n]||0)+t-pT);pT=t};
  window.DUR=film.dur;film.after?.(r);
  // where every finished word stands on a 1080x1920 screen at time t (tools/safe.mjs)
  window.boxes=t=>{let k=takes.find(k=>t>=k.from-1e-6&&t<k.to);if(TR){let i=0;while(i<TR.length&&t>=TR[i].b)i++;k=byId(film.order[i])}if(!k)return[];place(k,t);if(k.up)k.up(wp(t),cam);k.s.updateMatrixWorld(true);const out=[];k.s.traverse(o=>{const p=o.userData.probe;if(!p||t<p.a||t>p.b)return;const w=o.userData.w/2;let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(const x of[-w,w])for(const y of[0,p.h]){M0.set(x,y,0).applyMatrix4(o.matrixWorld).project(cam);const X=(M0.x+1)*540,Y=(1-M0.y)*960;x0=Math.min(x0,X);x1=Math.max(x1,X);y0=Math.min(y0,Y);y1=Math.max(y1,Y)}out.push([p.str+'@'+o.userData.t,x0,x1,y0,y1])});return out};
  window.render=(t,sub=0,shutter=.55)=>{window.PF={};pT=performance.now();const fps=30,dt=shutter/fps;let k,k2,tr,ti=0;if(TR){while(ti<TR.length&&t>=TR[ti].b)ti++;tr=TR[ti]&&t>=TR[ti].a?TR[ti]:null;k=byId(film.order[ti]);if(tr)k2=byId(film.order[ti+1])}else k=takes.find(k=>t>=k.from-1e-6&&t<k.to)||takes.at(-1);let N0=0;
    // adaptive motion blur: measure how far the look-target zone moves on screen inside the shutter
    const acc=(k,t,out)=>{t=k.tm?k.tm(t):t;let n=sub;if(!n){const a=corner(k,t),b=corner(k,t+dt);place(k,t);let mx=0;for(const x of[-.9,0,.9])for(const y of[-.9,0,.9])for(const zc of[.975,.995]){M0.set(x,y,zc).unproject(cam);const p=M0.clone().applyMatrix4(a),e=M0.clone().applyMatrix4(b);mx=Math.max(mx,Math.hypot((p.x-e.x)*540,(p.y-e.y)*960))}n=clamp(Math.ceil(mx/10),(typeof k.minSub==='function'?k.minSub(t):k.minSub)||film.minSub||3,(typeof k.maxSub==='function'?k.maxSub(t):k.maxSub)||film.maxSub||12)}if(!MS0)n=Math.max(+(q.get('sub0')||6),n);
    N0+=n;if(window.DRY)return{};add.uniforms.am.value=0;
    setEnv(k,wp(t));r.setRenderTarget(out);r.setClearColor(0,0);r.clear();r.autoClear=false;
    for(let i=0;i<n;i++){const T=t+dt*(i+.5)/n;place(k,T);if(k.up)k.up(wp(T),cam);k.live.forEach(o=>o.userData.up(T));place(k,T);PF('js');if(!MS0){const e=cam.projectionMatrix.elements;e[8]+=(HAL(i+1,2)-.5)*2/W;e[9]+=(HAL(i+1,3)-.5)*2/H;cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert()}if(!i){const f=k.sun.at?k.sun.at(wp(t)):k.rig.l.map(g=>g(wp(t)));k.L.target.position.set(...f);k.L.position.set(f[0]+k.sun.dir[0]*150,f[1]+k.sun.dir[1]*150,f[2]+k.sun.dir[2]*150);r.shadowMap.needsUpdate=true}
      r.setRenderTarget(A);r.setClearColor(0,1);r.clear();r.render(k.s,cam);PF(i?'scene':'scene+shadow');add.uniforms.a.value=A.texture;add.uniforms.w.value=1/n;add.uniforms.sd.value=i+Math.round(t*30)%8*n;add.uniforms.tn.value=2*Math.tan(cam.fov*Math.PI/360);add.uniforms.ao.value=(q.get('noao')?0:1)*(k.ao??1)*(q.get('look')?.72:1);pass(add,out);PF('ao')}
      return typeof k.look==='function'?k.look(t):k.look||{}};
    const DA=0;let L0;
    // a frozen picture of an earlier world (the photo in her hands): made once, then kept
    for(const q of[k,k2])if(q?.inset&&byId(q.inset)&&t<(q.insetTo??1e9)){SC??=rt(W,H);const n0=N0;acc(byId(q.inset),t,SC);N0=n0;GUEST.kp.value=SC.texture;break}
    const kp=film.keep?.[k.id];if(kp&&!KP.has(k.id)){const R=rt(W,H);acc(byId(kp.id),kp.t,R);KP.set(k.id,R);N0=0}if(kp)GUEST.kp.value=KP.get(k.id).texture;if(!tr)L0=acc(k,t,S);else{const u=clamp((t-tr.a)/(tr.b-tr.a)),mixL=(A,B,v)=>{const o={};for(const q of['bloom','exposure','sat','vig'])o[q]=lerp(A[q]??1,B[q]??1,v);return o},w=(tr.w||(x=>ss(.2,.8,x)))(u);
      if(tr.host!=null){const g=tr.host?k:k2,h=tr.host?k2:k;GUEST.tx.value=null;const lg=acc(g,t,SB);GUEST.tx.value=SB.texture;GUEST.on.value=1;GUEST.u.value=u;const lh=acc(h,t,S);GUEST.tx.value=null;GUEST.on.value=0;L0=tr.host?mixL(lg,lh,w):mixL(lh,lg,w)}
      else{const la=acc(k,t,SA),lb=acc(k2,t,SB),m=fx(tr.fx);m.uniforms.a.value=SA.texture;m.uniforms.b.value=SB.texture;m.uniforms.u.value=u;m.uniforms.t.value=t;if(tr.at){const Q=tr.at(t,{A:k,B:k2,place,cam,THREE});m.uniforms.c.value.set(...Q)}pass(m,S);L0=mixL(la,lb,w)}}
    let src=S.texture;if(DA>.004){pass(lensB,S2);src=S2.texture}fin.uniforms.a.value=src;for(let i=0;i<B.length;i++){const[x,y]=B[i],m=i?blur:bright;if(!i){bright.uniforms.a.value=src;pass(bright,x);src=x.texture}blur.uniforms.a.value=src;blur.uniforms.d.value.set(1/x.width,0);pass(blur,y);blur.uniforms.a.value=y.texture;blur.uniforms.d.value.set(0,1/x.height);pass(blur,x);src=x.texture}
    const l=L0,U=fin.uniforms;U.t.value=Math.floor(t*30)%97;U.bl.value=l.bloom??.6;U.ex.value=l.exposure??1;U.sat.value=l.sat??1;U.con.value=l.contrast??.18;U.vig.value=l.vig??.3;U.lo.value.set(...(l.shadows||[.03,.018,.035]));U.hi.value.set(...(l.highs||[.015,.005,-.02]));if(Gd){U.con.value=Gd[0]+((l.contrast??.18)-.18)*.5;U.ex.value*=Gd[2];U.sat.value*=Gd[3];U.vig.value=Gd[7];U.bl.value*=.72;U.lo.value.set(.004,.0,.014);U.hi.value.set(.014,.004,-.018)}pass(fin,null);
    PF('post');window.SUB=N0;return r.domElement.toDataURL('image/jpeg',.95)}}

// Threads that hold a word up: hang(word, height above it, colour). Add next to the word (same parent), after it is positioned.
export function hang(k,h=4,color='#caa46a',n=3){const g=new THREE.Group(),w=k.userData.w,m=mat({color}),b=[];for(let i=0;i<n;i++){const q=new THREE.Mesh(BOX,m);b.push(q);g.add(q)}g.userData.up=T=>{const u=ss(k.userData.t-.22,k.userData.t+.05,T);g.visible=k.visible&&u>0;b.forEach((q,i)=>{const x=k.position.x+(n>1?(i/(n-1)-.5)*w*.8:0),y0=k.position.y+(k.userData.top??.55),L=Math.max(.001,h*u);q.scale.set(.014,L,.014);q.position.set(x,y0+h-L/2,k.position.z)})};return g}
// Warm practical lamp: block shade + glowing core + a real light that falls off. flicker 0..1
export function lamp(x,y,z,{color='#ffb060',power=7,dist=7,cord=1.2,size=.2,flicker=.05,shade='#6a4a2a'}={}){const g=new THREE.Group(),q=(w,h,d,c,yy,M)=>{const k=new THREE.Mesh(BOX,M||mat({color:c}));k.scale.set(w,h,d);k.position.y=yy;g.add(k)};q(size*1.7,size*.35,size*1.7,shade,size*.6);q(.02,cord,.02,'#1a1210',size*.75+cord/2);const G=glow();G.color.copy(col('#ffdca0',0,null,1.7));q(size,size*.8,size,0,0,G);const L=new THREE.PointLight(color,power,dist,1.7);L.position.y=-size*.6;g.add(L);g.position.set(x,y,z);g.userData.up=t=>{L.intensity=power*(1-flicker*.5+flicker*Math.sin(t*9+x*7)*Math.sin(t*5.3+z))};return g}
// Pixel picture made of cubes: pix(['..x..'], {x:'#fff'}, cell, depth) centred on 0,0
export function pix(rows,pal,c=.05,d=.05,m=mat()){const b=new Bag(4,m),H=rows.length,W=Math.max(...rows.map(r=>r.length));rows.forEach((r,j)=>[...r].forEach((ch,i)=>{if(pal[ch])b.add((i-W/2+.5)*c,(H/2-j-.5)*c,0,c*.98,c*.98,d,pal[ch],{j:.05})}));return b.build()}
