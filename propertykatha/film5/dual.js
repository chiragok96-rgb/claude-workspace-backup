// PropertyKatha video 4 ("the double sale") - the paper section, t = 23.5 .. 61.2 s.
// One continuous camera gliding down a teak desk; no cuts. window.render(t) draws the frame (captions added in Python).
import * as THREE from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {clamp,lerp,ss,sm,rng,makeNoise,fbmOf,cnv,pix,tex,spaced,fitFont} from '../film3/lib.js';

const W=1080,H=1920,DUR=58.0;
const out=document.getElementById('out'),O=out.getContext('2d');
const P=new URLSearchParams(location.search);
const GOLD='#e2b866',INK='#2a1d14',PAPER='#efe6d0',RED='#a8231c';

async function fonts(){const L=[['700 60px NSO','ଘର'],['500 60px NSO','ଘର'],['600 60px CG','Deed'],['600 60px CGI','Deed'],['600 30px IT','EC'],['500 30px IT','EC']];
  await Promise.all(L.map(([f,s])=>document.fonts.load(f,s)));await document.fonts.ready}
let R,scene,cam,gl,spot,hemi;const st={};

// ---------------------------------------------------------------- camera stations (target [x,z], height, fov)
const KEYS=[[23.50,[0,0.10],3.15,38],[24.40,[0,-0.55],6.10,40],[26.20,[0,-2.20],7.10,40],[28.20,[0,-3.00],6.90,40],
 [29.50,[0,-4.00],6.60,40],[32.05,[0,-7.40],7.40,40],
 [33.60,[0,-9.90],6.80,40],[36.10,[0,-10.00],6.50,40],[39.30,[0,-10.10],6.20,40],
 [40.50,[0,-18.10],7.20,40],[43.00,[0,-18.20],6.50,40],[45.40,[0,-18.30],6.00,40],
 [46.50,[0,-26.60],6.90,40],[49.10,[0,-26.90],6.40,40],
 [50.30,[0,-35.20],9.50,40],[53.40,[0,-35.30],9.10,40],
 [56.20,[0,-35.40],9.90,40],[58.00,[0,-35.50],10.20,40]];
function camAt(t){let i=0;while(i<KEYS.length-2&&t>KEYS[i+1][0])i++;const a=KEYS[i],b=KEYS[i+1];
  const u=sm(0,1,(t-a[0])/(b[0]-a[0]));const tg=[lerp(a[1][0],b[1][0],u),lerp(a[1][1],b[1][1],u)];const h=lerp(a[2],b[2],u);
  const close=1-ss(24.40,25.60,t);                          // straight down on the deed at the hand-off, then tilt in
  const tilt=lerp(.30,0,close),off=lerp(.10*h,0,close);
  const d=[Math.sin(t*.29)*.09,0,Math.cos(t*.25)*.07];
  return {pos:[tg[0]+d[0],h,tg[1]+h*tilt+d[2]],tgt:[tg[0]+d[0],0,tg[1]-off+d[2]],fov:lerp(a[3],b[3],u)}}

// ---------------------------------------------------------------- textures
function woodTex(){const n=makeNoise(5),f=fbmOf(n),n2=makeNoise(9);const off=[0,.37,.71,.13,.52,.88];
  const c=pix(1024,2048,(x,y)=>{const pl=Math.floor(x/256),px=x%256;const yy=y+off[pl%6]*2048;const g=f(px*.012+pl*7,yy*.0016,5);
    const grain=.5+.5*Math.sin(px*.33+g*10+Math.sin(yy*.004+pl)*2.0);const fine=n2(px*.8,yy*.03);
    let k=clamp(.30+.30*g+.16*grain*grain+.18*fine+.08*Math.sin(pl*2.3));if(px<2||px>253)k*=.35;return [lerp(40,104,k)|0,lerp(21,58,k)|0,lerp(11,31,k)|0]});
  const T=tex(c,1.4,3);T.wrapS=THREE.MirroredRepeatWrapping;T.center.set(.5,.5);T.rotation=Math.PI/2;return T}
function paperBase(g,w,h,seed=1){g.fillStyle=PAPER;g.fillRect(0,0,w,h);const r=rng(seed);
  for(let i=0;i<9000;i++){g.fillStyle=`rgba(90,60,30,${r()*.05})`;g.fillRect(r()*w,r()*h,1.5,1.5)}
  const v=g.createRadialGradient(w/2,h/2,w*.3,w/2,h/2,w*.85);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(110,80,40,.18)');g.fillStyle=v;g.fillRect(0,0,w,h)}
function header(g,w,en,od,y=150){g.textAlign='center';g.fillStyle=INK;g.font='600 64px CG';spaced(g,en,w/2,y,6);
  g.fillStyle='#7a1c16';g.font='700 78px NSO';g.fillText(od,w/2,y+105);g.strokeStyle='rgba(42,29,20,.7)';g.lineWidth=3;
  g.beginPath();g.moveTo(110,y+150);g.lineTo(w-110,y+150);g.stroke();g.lineWidth=1;g.beginPath();g.moveTo(110,y+160);g.lineTo(w-110,y+160);g.stroke()}
function lines(g,w,y0,n,gap=58,pad=120){g.strokeStyle='rgba(120,100,80,.55)';g.lineWidth=3;
  for(let i=0;i<n;i++){const y=y0+i*gap;g.beginPath();g.moveTo(pad,y);g.lineTo(w-pad-(i===n-1?300:0),y);g.stroke()}}
function regStamp(g,x,y,k,label='REGISTERED'){if(k<=0)return;g.save();g.globalAlpha=Math.min(1,k)*.92;g.translate(x,y);g.rotate(-.16);
  g.strokeStyle=RED;g.fillStyle=RED;g.lineWidth=12;g.beginPath();g.ellipse(0,0,250,150,0,0,7);g.stroke();
  g.lineWidth=4;g.beginPath();g.ellipse(0,0,222,124,0,0,7);g.stroke();
  g.font='600 62px IT';g.textAlign='center';spaced(g,label,0,20,8);g.font='500 26px IT';spaced(g,'SUB-REGISTRAR OFFICE',0,70,4);g.restore()}
function agrTex(g,w,h,reg){paperBase(g,w,h,6);header(g,w,'AGREEMENT FOR SALE','ବିକ୍ରୟ ଚୁକ୍ତିନାମା');
  g.fillStyle='#5b4632';g.font='600 34px CGI';g.textAlign='center';g.fillText('Advance paid · balance on registry',w/2,400);
  lines(g,w,500,7);
  g.fillStyle='#6b5a44';g.font='500 28px IT';spaced(g,'PURCHASER',200,1040,4,'left');g.fillText('',0,0);
  g.strokeStyle='rgba(42,29,20,.6)';g.lineWidth=2;g.beginPath();g.moveTo(180,1010);g.lineTo(560,1010);g.stroke();
  if(reg<=0){g.save();g.globalAlpha=.5;g.strokeStyle='#8a7050';g.setLineDash([16,14]);g.lineWidth=5;g.strokeRect(w*.42,h*.70,330,200);
    g.setLineDash([]);g.fillStyle='#8a7050';g.font='500 30px IT';g.textAlign='center';spaced(g,'NO SEAL',w*.42+165,h*.70+112,6);g.restore()}
  regStamp(g,w*.60,h*.78,reg)}
function deedTex(g,w,h,title,od,seed){paperBase(g,w,h,seed);header(g,w,title,od);
  g.fillStyle='#5b4632';g.font='600 34px CGI';g.textAlign='center';g.fillText('Executed and registered before the Sub-Registrar',w/2,400);
  lines(g,w,500,8);regStamp(g,w*.60,h*.78,1)}
function ecTex(g,w,h,hot){paperBase(g,w,h,8);header(g,w,'ENCUMBRANCE CERTIFICATE','ଋଣଭାର ପ୍ରମାଣପତ୍ର');
  g.font='500 28px IT';g.fillStyle='#6b5a44';g.textAlign='center';spaced(g,'TRANSACTIONS ON THIS PLOT',w/2,390,5);
  const rows=[['2019','MUTATION'],['2021','GIFT DEED'],['2024','SALE DEED'],['2025','—']];
  rows.forEach(([yr,kind],i)=>{const y=470+i*150,on=(i===2)&&hot>0;
    g.strokeStyle=on?`rgba(168,35,28,${.35+.6*hot})`:'rgba(42,29,20,.30)';g.lineWidth=on?6:2;g.strokeRect(110,y,w-220,120);
    if(on){g.save();g.globalAlpha=.16*hot;g.fillStyle=RED;g.fillRect(110,y,w-220,120);g.restore()}
    g.textAlign='left';g.fillStyle=on?'#8d1f18':INK;g.font='600 52px CG';g.fillText(yr,150,y+78);
    g.font='500 30px IT';g.fillStyle=on?'#8d1f18':'#6b5a44';spaced(g,kind,300,y+72,4,'left');
    if(on&&hot>.25){const k=clamp((hot-.25)/.75);g.save();g.globalAlpha=k;g.strokeStyle='#d8a23c';g.lineWidth=5;
      g.strokeRect(w-430,y+26,150,68);g.strokeStyle='rgba(200,210,235,'+(.5+.5*Math.sin(hot*22))+')';g.strokeRect(w-414,y+34,150,68);g.restore()}});
  g.textAlign='center';g.fillStyle='#5b4632';g.font='600 34px CGI';g.fillText('Issued by the Registration Office',w/2,1180)}
function bandTex(g,w,h,label){const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#e9e1cc');gr.addColorStop(1,'#d8cfb6');g.fillStyle=gr;g.fillRect(0,0,w,h);
  g.strokeStyle='rgba(90,70,40,.25)';for(let y=4;y<h;y+=7){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke()}
  g.fillStyle='#7a1c16';g.fillRect(w*.36,0,w*.28,h);g.fillStyle='#f6e7c4';g.font='600 40px IT';g.textAlign='center';spaced(g,label,w/2,h/2+14,6)}
function plateTex(g,w,h,od,en,hot){g.fillStyle=hot?'#f3e2bb':'#e7d7b2';g.fillRect(0,0,w,h);g.strokeStyle=hot?'#c08f2c':'#a87a30';g.lineWidth=10;g.strokeRect(8,8,w-16,h-16);
  g.textAlign='center';g.fillStyle='#3a2410';const s=fitFont(g,od,'NSO','700',104,w-90);g.fillText(od,w/2,h*.56);
  g.fillStyle='#8a5a12';g.font='600 30px IT';spaced(g,en,w/2,h*.84,5)}
function fileTex(g,w,h,yr){const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#b9a584');gr.addColorStop(1,'#8e7a5c');g.fillStyle=gr;g.fillRect(0,0,w,h);
  g.fillStyle='rgba(40,28,16,.30)';g.fillRect(0,h*.52,w,6);g.fillStyle='#efe3c4';g.fillRect(w*.60,h*.12,w*.3,h*.42);
  g.fillStyle='#4a3a22';g.font='600 46px CG';g.textAlign='center';g.fillText(yr,w*.75,h*.40)}
function canvasT(w,h,draw){const c=cnv(w,h),g=c.getContext('2d');draw(g,w,h);return {c,g,t:tex(c),key:null}}
function redraw(o,key,draw){if(o.key===key)return;o.key=key;o.g.clearRect(0,0,o.c.width,o.c.height);draw(o.g,o.c.width,o.c.height);o.t.needsUpdate=true}

// ---------------------------------------------------------------- objects
const paperMat=(t,th)=>[...Array(6)].map((_,i)=>new THREE.MeshStandardMaterial(i===2?{map:t,roughness:.82}:{color:th?'#ded2b4':'#e9e0cb',roughness:.9}));
function paper(t,w=2.1,d=2.97,th=.012){const m=new THREE.Mesh(new THREE.BoxGeometry(w,th,d),paperMat(t,th>.05));m.castShadow=m.receiveShadow=true;scene.add(m);return m}
function brass(w,h,d,T){const side=new THREE.MeshStandardMaterial({color:'#a87a30',metalness:.82,roughness:.32});
  const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),[...Array(6)].map((_,i)=>i===2&&T?new THREE.MeshStandardMaterial({map:T,metalness:.45,roughness:.42}):side));
  m.castShadow=m.receiveShadow=true;scene.add(m);return m}
const glowMat=c=>new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:.95,blending:THREE.AdditiveBlending,depthWrite:false});

async function init(){await fonts();
  gl=cnv(W,H);R=new THREE.WebGLRenderer({canvas:gl,antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H,false);
  R.outputColorSpace=THREE.SRGBColorSpace;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.05;R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;
  scene=new THREE.Scene();scene.background=new THREE.Color('#120a06');
  const pm=new THREE.PMREMGenerator(R);scene.environment=pm.fromScene(new RoomEnvironment(),.04).texture;
  cam=new THREE.PerspectiveCamera(40,W/H,.1,220);
  hemi=new THREE.HemisphereLight('#f6e2c4','#2a1a10',.55);scene.add(hemi);
  spot=new THREE.SpotLight('#ffd6a0',900,0,.62,.85,2);spot.castShadow=true;spot.shadow.mapSize.set(2048,2048);spot.shadow.bias=-.0004;spot.shadow.radius=6;scene.add(spot,spot.target);
  const desk=new THREE.Mesh(new THREE.PlaneGeometry(40,110),new THREE.MeshStandardMaterial({map:woodTex(),roughness:.48,metalness:0,envMapIntensity:.35}));
  desk.rotation.x=-Math.PI/2;desk.position.z=-22;desk.receiveShadow=true;scene.add(desk);

  // S1 (z 0..-4): the registered deed wins, the agreement + advance are stopped by the OWNER bar
  st.deed=canvasT(1024,1448,(g,w,h)=>deedTex(g,w,h,'SALE DEED','ବିକ୍ରୟ ଦଲିଲ',4));st.mDeed=paper(st.deed.t,2.1,2.97,.075);
  st.agr=canvasT(1024,1448,(g,w,h)=>agrTex(g,w,h,0));st.mAgr=paper(st.agr.t,1.95,2.76,.012);
  st.advT=canvasT(1024,256,(g,w,h)=>bandTex(g,w,h,'ADVANCE'));
  st.adv=brass(1.7,.30,.78,st.advT.t);
  st.ownT=canvasT(1024,256,(g,w,h)=>bandTex(g,w,h,'OWNER'));
  st.own=brass(6.6,.46,.50,st.ownT.t);
  st.ripple=new THREE.Mesh(new THREE.PlaneGeometry(6.6,2.2),glowMat('#ffd9a0'));st.ripple.rotation.x=-Math.PI/2;st.ripple.material.opacity=0;scene.add(st.ripple);
  // the years of case: a receding corridor of files
  st.files=[];for(let i=0;i<9;i++){const T=canvasT(256,128,(g,w,h)=>fileTex(g,w,h,String(2025+i)));
    const m=brass(1.5,.22,.95,T.t);m.material=m.material.map((mm,k)=>k===2?new THREE.MeshStandardMaterial({map:T.t,roughness:.85,metalness:0}):new THREE.MeshStandardMaterial({color:'#9b8763',roughness:.9}));
    st.files.push(m)}
  st.lost=brass(1.1,.14,.52,canvasT(512,256,(g,w,h)=>plateTex(g,w,h,'୫ ଲକ୍ଷ','ADVANCE PAID',0)).t);

  // S2 (z ≈ -9.6): the thin agreement gains a seal and keeps its place
  st.agr2=canvasT(1024,1448,(g,w,h)=>agrTex(g,w,h,0));st.mAgr2=paper(st.agr2.t,1.95,2.76,.012);
  st.later=canvasT(1024,1448,(g,w,h)=>deedTex(g,w,h,'LATER SALE DEED','ପରବର୍ତ୍ତୀ ଦଲିଲ',9));st.mLater=paper(st.later.t,1.95,2.76,.05);
  const stamp=new THREE.Group();const wood=new THREE.MeshStandardMaterial({color:'#5a3018',roughness:.35,metalness:.05});
  const sb=new THREE.Mesh(new THREE.BoxGeometry(1.05,.2,.66),wood);sb.position.y=.14;
  const rub=new THREE.Mesh(new THREE.BoxGeometry(1.0,.05,.6),new THREE.MeshStandardMaterial({color:'#8a1a14',roughness:.7}));rub.position.y=.025;
  const sh=new THREE.Mesh(new THREE.CylinderGeometry(.1,.17,.7,32),wood);sh.position.y=.58;
  const sk=new THREE.Mesh(new THREE.SphereGeometry(.24,32,16),wood);sk.position.y=1.0;sk.scale.y=.8;
  stamp.add(sb,rub,sh,sk);stamp.traverse(o=>{if(o.isMesh)o.castShadow=true});scene.add(stamp);st.stamp=stamp;
  st.n1=brass(.42,.08,.42,canvasT(256,256,(g,w,h)=>plateTex(g,w,h,'୧','FIRST',1)).t);
  st.n2=brass(.42,.08,.42,canvasT(256,256,(g,w,h)=>plateTex(g,w,h,'୨','SECOND',0)).t);

  // S3 (z = -18): the encumbrance certificate
  st.ec=canvasT(1024,1448,(g,w,h)=>ecTex(g,w,h,0));st.mEC=paper(st.ec.t,2.1,2.97,.014);

  // S4 (z = -27): the bank rail leaves a trace, cash leaves none
  st.rail=new THREE.Mesh(new THREE.BoxGeometry(1,.02,.13),glowMat('#8fd6ff'));st.rail.position.set(0,.02,-27);scene.add(st.rail);
  st.trace=new THREE.Mesh(new THREE.BoxGeometry(1,.025,.20),glowMat('#bfe9ff'));st.trace.position.set(0,.03,-27);scene.add(st.trace);
  st.coin=brass(.95,.18,.95,canvasT(256,256,(g,w,h)=>plateTex(g,w,h,'₹','TRANSFER',1)).t);
  st.cash2=brass(1.85,.30,.86,canvasT(1024,256,(g,w,h)=>bandTex(g,w,h,'CASH')).t);
  st.mark=[];for(let i=0;i<4;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(1,.07,.26),new THREE.MeshBasicMaterial({color:i<2?'#27a558':'#c8321f',transparent:true,depthWrite:false}));m.position.y=.14;m.renderOrder=5;scene.add(m);st.mark.push(m)}
  st.dust=[];for(let i=0;i<26;i++){const m=new THREE.Mesh(new THREE.PlaneGeometry(.07,.07),glowMat('#c9ad7c'));m.rotation.x=-Math.PI/2;m.material.opacity=0;scene.add(m);st.dust.push(m)}

  // S5 (z = -35): the three shields fan out under the CTA
  st.fan=[st.mAgr2,st.mEC,st.coin];
  scene.traverse(o=>{if(o.isMesh){const ms=Array.isArray(o.material)?o.material:[o.material];ms.forEach(m=>{if(m&&'envMapIntensity' in m&&m.metalness<.5)m.envMapIntensity=.3})}});
  window.READY=true}

// ---------------------------------------------------------------- per-frame state
function place(m,x,z,y=.006,ry=0,rx=0){m.position.set(x,y,z);m.rotation.set(rx,ry,0)}
function hide(...ms){ms.forEach(m=>m.visible=false)}
function update(t){
  const c=camAt(t);cam.position.set(...c.pos);cam.lookAt(...c.tgt);cam.fov=c.fov;cam.updateProjectionMatrix();
  const tg=c.tgt;spot.position.set(tg[0]-4.5,15+.4*c.pos[1],tg[2]+5);spot.target.position.set(tg[0],0,tg[2]+.6);
  const dim=ss(28.3,29.5,t)*(1-ss(32.2,33.0,t));                 // the cold trough over the years of case
  const ov=ss(50.3,52.6,t);const fin=ss(57.0,57.9,t);
  spot.angle=lerp(.62,1.05,ov);spot.intensity=lerp(900,2600,ov)*lerp(1,.45,dim)*lerp(1,.08,fin);hemi.intensity=lerp(.55,.9,ov)*lerp(1,.5,dim)*lerp(1,.10,fin);

  // --- S1: the deed arrives under the camera, the agreement and the advance come up beside it
  const ex1=sm(28.05,29.10,t);                               // S1 clears the desk by sinking, not by cutting
  const dz=ss(24.4,25.6,t);
  st.mDeed.visible=ex1<.99;place(st.mDeed,-5.2*ex1,lerp(.10,-1.55,dz),.038,0);
  const ag=sm(23.95,25.20,t);
  st.mAgr.visible=t>23.9&&ex1<.99;place(st.mAgr,lerp(-4.6,-0.98,ag)-5.2*ex1,lerp(-1.0,-2.35,ag),.006,.06);
  const ad=sm(24.60,25.80,t);
  st.adv.visible=(t>24.5&&ex1<.99)||(t>32.25&&t<35.4);
  if(t<30){st.adv.position.set(lerp(4.8,1.08,ad)+5.2*ex1,.15,lerp(-1.0,-2.35,ad));st.adv.scale.setScalar(1)}
  else{const bg=sm(32.25,33.10,t),gx=sm(34.60,35.30,t);st.adv.position.set(7.2*gx,.15+(1-bg)*1.6,-10.55);st.adv.scale.setScalar(lerp(1,1.45,bg))}
  st.adv.rotation.set(0,-.05,0);
  // the OWNER bar comes down; the deed slides under it, the other two are stopped dead
  const ow=sm(26.10,26.75,t);
  st.own.visible=t>26.0&&ex1<.99;st.own.position.set(0,lerp(3.6,.23,ow)+3.4*ex1,-2.95);
  if(t>26.8&&t<28.6){const push=sm(26.85,27.45,t);
    st.mAgr.position.z=lerp(-2.35,-2.42,push);st.adv.position.z=lerp(-2.35,-2.42,push);
    st.mDeed.position.z=lerp(-1.55,-3.95,sm(26.85,27.60,t));}
  const rip=ss(27.30,27.50,t)*(1-ss(27.5,28.3,t));st.ripple.material.opacity=.55*rip;st.ripple.position.set(0,.02,-2.62);st.ripple.scale.set(1,1,1+1.6*rip);
  // --- the years of case: a corridor of files with the lost advance on top
  const fz=sm(29.40,31.60,t);
  st.files.forEach((m,i)=>{const k=sm(28.30+i*.22,28.95+i*.22,t);const fx=sm(31.95,33.05,t);m.visible=k>.01&&fx<.99;
    m.position.set((i%2?-1.05:1.05)+(i%3-1)*.20+(i%2?-5.5:5.5)*fx,.11+(i>4?.24:0)-(1-k)*0.42,-4.9-i*.60);m.rotation.set(0,(i%2?.08:-.07),0)});
  const lk=sm(30.20,31.10,t);st.lost.visible=lk>.01&&sm(31.95,33.05,t)<.99;
  st.lost.position.set(1.05+5.5*sm(31.95,33.05,t),.30+(1-lk)*0.9,-7.6);st.lost.rotation.set(0,-.07,0);
  st.lost.material.forEach(m=>{if(m.color)m.color.setScalar(1-.45*sm(31.4,32.4,t))});

  // --- S2 (z ≈ -9.7): the agreement is registered and keeps priority
  const a2=sm(32.60,33.70,t);
  st.mAgr2.visible=t>32.5&&t<56.4;
  
  if(t<50.3)place(st.mAgr2,lerp(-4.8,0,a2),lerp(-9.7,-9.7,a2),.006,.03);
  const press=t>34.25&&t<36.45;const sin_=sm(34.25,34.70,t)*(1-sm(36.05,36.45,t));
  let sy=t<34.95?lerp(2.0,0,sm(34.55,34.95,t)):t<35.35?0:lerp(0,2.0,sm(35.35,35.85,t));
  st.stamp.visible=press;st.stamp.position.set(.55+4.2*(1-sin_),sy+.02,-10.45);st.stamp.rotation.set(0,.16,0);
  const reg=ss(34.95,35.10,t);redraw(st.agr2,'r'+Math.round(reg*6),(g,w,h)=>agrTex(g,w,h,reg));
  if(reg>.5&&t<50.3){st.mAgr2.scale.y=lerp(1,4.2,ss(35.0,35.9,t))}                 // thin paper becomes a heavy document
  const lt=sm(36.40,37.45,t);
  st.mLater.visible=t>36.3&&t<39.9;place(st.mLater,lerp(4.8,.30,lt),lerp(-9.5,-9.95,lt),.012,-.04);
  const up=sm(37.80,38.90,t);
  if(t>37.7&&t<50.3){st.mAgr2.position.y=.006+.52*up;st.mAgr2.position.x=lerp(0,-.30,up)}
  st.n1.visible=st.n2.visible=up>.2&&t<39.9;
  st.n1.position.set(-1.45,.60*up+.04,-9.1);st.n2.position.set(1.50,.05,-9.1);

  // --- S3 (z = -18): the encumbrance certificate; the old sale lights up red
  const ek=sm(40.10,41.10,t);
  st.mEC.visible=t>40.0&&t<56.4;
  if(t<50.3)place(st.mEC,0,-18-(1-ek)*4.5,.006+(1-ek)*.30,(1-ek)*.22);
  const hot=ss(43.20,44.10,t)*(1-.25*ss(45.4,46.4,t));
  redraw(st.ec,'h'+Math.round(hot*10),(g,w,h)=>ecTex(g,w,h,hot));

  // --- S4 (z = -27): the rail keeps a trace, cash keeps none
  const rk=sm(46.20,46.90,t),mv=sm(46.90,48.10,t);
  st.rail.visible=t>46.1&&t<56.4;st.rail.scale.x=4.2*rk;st.rail.position.set(0,.018,-28.10);st.rail.material.opacity=.60*rk;
  st.trace.visible=st.rail.visible;st.trace.scale.x=Math.max(.01,2.6*mv);st.trace.position.set(-1.55+1.3*mv,.028,-28.10);st.trace.material.opacity=.9*rk;
  st.coin.visible=t>46.3&&t<56.4;
  if(t<50.3)st.coin.position.set(lerp(-1.55,1.05,mv),.11,-28.10);
  const cm=sm(48.40,49.30,t),fade=ss(49.00,49.60,t);
  st.cash2.visible=t>48.3&&t<50.2;st.cash2.position.set(lerp(-1.55,1.05,cm),.16,-28.60);
  st.cash2.material.forEach(m=>{m.transparent=true;m.opacity=1-fade});
  st.dust.forEach((m,i)=>{const r=((i*37)%100)/100,k=ss(49.0,49.9,t);m.visible=k>.02&&t<50.4;
    m.material.opacity=.5*k*(1-k);m.position.set(lerp(-1.55,1.05,cm)+(r-.5)*1.7,.05+k*(.3+r*.7),-28.60+(r-.5)*.9)});

  // --- S5 (z = -35): the three shields fan out beneath the call to action
  // a tick beside the transfer, a cross over the cash
  const tk=ss(48.00,48.45,t)*(1-ss(50.30,50.80,t)),xk=ss(48.55,48.90,t)*(1-ss(50.10,50.50,t));
  const cxp=st.cash2.position.x;
  const MK=[[0,tk,0.10,-28.05,-0.46,-.95,.17],[1,tk,0.36,-28.05,0.74,.50,.17],
            [2,xk,cxp,-28.60,0.98,.78,.46],[3,xk,cxp,-28.60,0.98,-.78,.46]];
  MK.forEach(([i,k,x,z,sx,rz,my])=>{const m=st.mark[i];m.visible=k>.02;m.material.opacity=.95*k;
    m.scale.set(Math.abs(sx)*k,1,1);m.position.set(x,my,z);m.rotation.y=rz});
  // --- S5: the three shields come in under the call to action, then clear for the end card
  if(t>=50.3){const F=[[st.mAgr2,-1.70,-35.85,.16,.012],[st.mEC,0,-36.35,0,.018],[st.coin,1.78,-35.80,-.16,.11]];
    F.forEach(([m,x,z,r,y],i)=>{const k=sm(50.30+i*.18,50.95+i*.18,t),go=sm(55.90,57.40,t);
      m.visible=k>.01&&go<.99;if(m!==st.coin)m.scale.y=1;
      m.position.set(lerp(x<0?-3.6:3.6,x,k)+(x<0?-7.5:7.5)*go,y,z);m.rotation.set(0,r*k,0)})}
  return c}

// ---------------------------------------------------------------- 2D post
function post(t){O.save();const g=O.createRadialGradient(540,1000,480,540,1000,1300);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(10,5,2,.55)');O.fillStyle=g;O.fillRect(0,0,W,H);
  const fl=t>34.95?Math.exp(-(t-34.95)*6)*.14*Math.min(1,(t-34.95)/.03):0;if(fl>.003){O.fillStyle=`rgba(255,236,200,${fl})`;O.fillRect(0,0,W,H)}
  const cold=ss(29.4,30.6,t)*(1-ss(32.0,32.9,t));if(cold>.01){O.fillStyle=`rgba(40,54,78,${.17*cold})`;O.fillRect(0,0,W,H)}O.restore()}
window.render=async function(t){t=clamp(t,23.5,DUR);update(t);R.render(scene,cam);O.clearRect(0,0,W,H);O.drawImage(gl,0,0);post(t);return true};
window.DUR=DUR;
init().then(()=>{window.render(parseFloat(P.get('t')||'26'))}).catch(e=>{console.error(e);window.ERR=String(e&&e.stack||e)});
