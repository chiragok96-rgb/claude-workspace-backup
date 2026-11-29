// PropertyKatha video 3 ("Legal heirs") - the paper section, t = 21.9 .. 63.9 s. One continuous camera over a teak desk.
// window.render(t) draws the frame (no captions: composited later in Python).
import * as THREE from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {clamp,lerp,ss,sm,rng,makeNoise,fbmOf,cnv,pix,tex,spaced,fitFont} from '../film3/lib.js';

const W=1080,H=1920,DUR=63.9;
const out=document.getElementById('out'),O=out.getContext('2d');
const P=new URLSearchParams(location.search);
const GOLD='#e2b866',INK='#2a1d14',PAPER='#efe6d0',GREEN='#2f7d4f',RED='#a8231c';

async function fonts(){const L=[['700 60px NSO','ଘର'],['500 60px NSO','ଘର'],['600 60px CG','Deed'],['600 60px CGI','Deed'],['600 30px IT','EMI'],['500 30px IT','EMI']];
  await Promise.all(L.map(([f,s])=>document.fonts.load(f,s)));await document.fonts.ready}
const img=src=>new Promise((res,rej)=>{const i=new Image();i.onload=()=>res(i);i.onerror=rej;i.src=src});

let R,scene,cam,gl,spot,hemi;const st={};
// ---------------------------------------------------------------- camera: stations along the desk (-z is up the frame)
const KEYS=[ // t, target [x,z], height, fov
 [21.9,[-0.12,-0.62],5.75,40],[22.75,[-0.12,-0.62],5.7,40],[24.1,[0,0.2],12.6,40],[31.4,[0.1,0.35],12.0,40],
 [33.0,[0,-9.0],10.6,40],[38.8,[0.05,-9.1],10.0,40],
 [40.4,[0,-18.0],9.6,40],[42.4,[0,-18.0],9.0,40],[45.9,[0,-18.25],6.8,40],
 [47.1,[0,-27.0],8.8,40],[49.9,[0.05,-27.1],8.2,40],
 [51.0,[0,-35.0],8.8,40],[53.7,[0,-35.1],8.3,40],
 [56.0,[0,-35.3],10.6,40],[63.9,[0,-35.4],11.4,40]];
function camAt(t){let i=0;while(i<KEYS.length-2&&t>KEYS[i+1][0])i++;const a=KEYS[i],b=KEYS[i+1];
  const u=sm(0,1,(t-a[0])/(b[0]-a[0]));const tg=[lerp(a[1][0],b[1][0],u),lerp(a[1][1],b[1][1],u)];const h=lerp(a[2],b[2],u);
  const close=1-ss(22.75,23.9,t);                       // straight down over the court paper, then tilt in
  const tilt=lerp(.30,0.0,close), off=lerp(.19*h,0,close);     // off: the station sits below the caption band
  const d=[Math.sin(t*.31)*.10,0,Math.cos(t*.27)*.08];
  return {pos:[tg[0]+d[0],h,tg[1]+h*tilt+d[2]],tgt:[tg[0]+d[0],0,tg[1]-off+d[2]],fov:lerp(a[3],b[3],u)}}

// ---------------------------------------------------------------- textures
function woodTex(){const n=makeNoise(5),f=fbmOf(n),n2=makeNoise(9);const off=[0,.37,.71,.13,.52,.88];
  const c=pix(1024,2048,(x,y)=>{const pl=Math.floor(x/256),px=x%256;const yy=y+off[pl%6]*2048;const g=f(px*.012+pl*7,yy*.0016,5);
    const grain=.5+.5*Math.sin(px*.33+g*10+Math.sin(yy*.004+pl)*2.0);const fine=n2(px*.8,yy*.03);
    let k=clamp(.30+.30*g+.16*grain*grain+.18*fine+.08*Math.sin(pl*2.3));if(px<2||px>253)k*=.35;return [lerp(40,104,k)|0,lerp(21,58,k)|0,lerp(11,31,k)|0]});const T=tex(c,1.4,3);T.wrapS=THREE.MirroredRepeatWrapping;T.center.set(.5,.5);T.rotation=Math.PI/2;return T}
function paperBase(g,w,h,seed=1){g.fillStyle=PAPER;g.fillRect(0,0,w,h);const r=rng(seed);
  for(let i=0;i<9000;i++){g.fillStyle=`rgba(90,60,30,${r()*.05})`;g.fillRect(r()*w,r()*h,1.5,1.5)}
  const v=g.createRadialGradient(w/2,h/2,w*.3,w/2,h/2,w*.85);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(110,80,40,.18)');g.fillStyle=v;g.fillRect(0,0,w,h)}
function header(g,w,en,od,y=150){g.textAlign='center';g.fillStyle=INK;g.font='600 64px CG';spaced(g,en,w/2,y,6);
  g.fillStyle='#7a1c16';g.font='700 78px NSO';g.fillText(od,w/2,y+105);g.strokeStyle='rgba(42,29,20,.7)';g.lineWidth=3;
  g.beginPath();g.moveTo(110,y+150);g.lineTo(w-110,y+150);g.stroke();g.lineWidth=1;g.beginPath();g.moveTo(110,y+160);g.lineTo(w-110,y+160);g.stroke()}
function tick(g,x,y,p,col=GREEN){if(p<=0)return;g.save();g.strokeStyle=col;g.lineWidth=12;g.lineCap='round';g.lineJoin='round';g.beginPath();
  const k=clamp(p);g.moveTo(x,y);const a=Math.min(1,k*2.2);g.lineTo(x+22*a,y+22*a);if(k>.45){const b=(k-.45)/.55;g.lineTo(x+22+46*b,y+22-58*b)}g.stroke();g.restore()}
function certTex(g,w,h,ticks,all){paperBase(g,w,h,3);header(g,w,'LEGAL HEIR CERTIFICATE','ଉତ୍ତରାଧିକାରୀ ପ୍ରମାଣପତ୍ର');
  g.fillStyle='#5b4632';g.font='600 34px CGI';g.textAlign='center';g.fillText('Office of the Tahasildar',w/2,370);
  g.font='500 30px IT';g.fillStyle='#6b5a44';spaced(g,'HEIRS OF THE LATE LAND-OWNER',w/2,440,4);
  const rows=[['ମା','MOTHER · WIFE'],['ଭାଇ','SON'],['ଭଉଣୀ','DAUGHTER']];
  rows.forEach(([o,e],i)=>{const y=560+i*190;g.strokeStyle='rgba(42,29,20,.35)';g.lineWidth=2;g.strokeRect(120,y-90,w-240,160);
    g.fillStyle=INK;g.font='600 40px CG';g.textAlign='left';g.fillText(String(i+1)+'.',150,y+8);
    g.font='700 72px NSO';g.fillText(o,220,y+14);g.fillStyle='#6b5a44';g.font='500 28px IT';spaced(g,e,470,y+2,4,'left');
    g.strokeStyle='#24324d';g.lineWidth=4;g.strokeRect(w-250,y-40,70,70);tick(g,w-238,y-6,ticks[i])});
  if(all>0){g.save();g.globalAlpha=all;g.fillStyle='#7a1c16';g.font='600 40px IT';g.textAlign='center';spaced(g,'ALL HEIRS NAMED',w/2,1180,6);g.restore()}
  g.fillStyle='#5b4632';g.font='600 34px CGI';g.textAlign='left';g.fillText('Seal & signature',140,1330);g.strokeStyle='rgba(42,29,20,.6)';g.beginPath();g.moveTo(140,1350);g.lineTo(480,1350);g.stroke()}
const SIGS=[[180,940],[180,1110],[180,1280]];
function sigPath(seed){const r=rng(seed),pts=[];let x=0;const N=90;for(let i=0;i<=N;i++){const u=i/N;x=u*330;
  const loop=Math.sin(u*Math.PI*7)*46*(.6+.4*Math.sin(u*9+seed));pts.push([x*1.15+Math.cos(u*Math.PI*14+seed)*22,loop-u*22])}return pts}
const SP=[sigPath(1),sigPath(2.3),sigPath(3.7)];
function deedTex(g,w,h,sig){paperBase(g,w,h,4);header(g,w,'SALE DEED','ବିକ୍ରୟ ଦଲିଲ');
  g.strokeStyle='rgba(120,100,80,.55)';g.lineWidth=3;for(let i=0;i<6;i++){const y=420+i*58;g.beginPath();g.moveTo(120,y);g.lineTo(w-120-(i===5?300:0),y);g.stroke()}
  const L=[['Seller','SON'],['Co-owner','MOTHER'],['Co-owner','DAUGHTER']];
  SIGS.forEach(([x,y],i)=>{g.strokeStyle='rgba(42,29,20,.6)';g.lineWidth=2;g.beginPath();g.moveTo(x,y+20);g.lineTo(x+420,y+20);g.stroke();
    g.fillStyle='#6b5a44';g.font='500 26px IT';g.textAlign='left';spaced(g,L[i][0].toUpperCase()+' · '+L[i][1],x+470,y+14,3,'left');
    const p=clamp(sig[i]);if(p>0){const pts=SP[i];g.save();g.strokeStyle='#1b2a5a';g.lineWidth=7;g.lineCap='round';g.lineJoin='round';g.beginPath();
      const n=Math.max(2,Math.round(p*pts.length));pts.slice(0,n).forEach(([px,py],k)=>{k?g.lineTo(x+30+px,y+py):g.moveTo(x+30+px,y+py)});g.stroke();g.restore()}})}
function sigTip(i,p){const pts=SP[i];const n=Math.min(pts.length-1,Math.max(0,Math.round(p*(pts.length-1))));return [SIGS[i][0]+30+pts[n][0],SIGS[i][1]+pts[n][1]]}
function releaseTex(g,w,h,stamp){paperBase(g,w,h,5);header(g,w,'RELEASE DEED','ତ୍ୟାଗପତ୍ର');
  g.fillStyle='#5b4632';g.font='600 36px CGI';g.textAlign='center';g.fillText('I give up my share in the said land',w/2,430);g.fillText('in favour of the purchaser.',w/2,480);
  g.strokeStyle='rgba(120,100,80,.55)';g.lineWidth=3;for(let i=0;i<5;i++){const y=600+i*58;g.beginPath();g.moveTo(120,y);g.lineTo(w-120-(i===4?280:0),y);g.stroke()}
  if(stamp>0){g.save();g.globalAlpha=stamp*.9;g.translate(w*.62,h*.74);g.rotate(-.18);g.strokeStyle=RED;g.fillStyle=RED;g.lineWidth=12;
    g.beginPath();g.ellipse(0,0,250,150,0,0,7);g.stroke();g.lineWidth=4;g.beginPath();g.ellipse(0,0,222,124,0,0,7);g.stroke();
    g.font='600 66px IT';g.textAlign='center';spaced(g,'REGISTERED',0,22,8);g.font='500 26px IT';spaced(g,'SUB-REGISTRAR OFFICE',0,72,4);g.restore()}}
function tokenTex(g,w,h,od,en){const r=g.createRadialGradient(w*.4,h*.35,10,w/2,h/2,w*.5);r.addColorStop(0,'#f6dc9a');r.addColorStop(.6,'#c9984a');r.addColorStop(1,'#7a5520');
  g.fillStyle=r;g.beginPath();g.arc(w/2,h/2,w/2,0,7);g.fill();g.strokeStyle='rgba(70,45,15,.6)';g.lineWidth=8;g.beginPath();g.arc(w/2,h/2,w/2-26,0,7);g.stroke();
  g.textAlign='center';g.fillStyle='rgba(255,240,200,.35)';g.font='700 132px NSO';g.fillText(od,w/2+2,h/2+38);g.fillStyle='#3a2410';g.fillText(od,w/2,h/2+35);
  g.font='600 34px IT';g.fillStyle='#4a3014';spaced(g,en,w/2,h/2+112,5)}
function cardTex(g,w,h,od,en,hl){g.fillStyle=hl?'#f6ecd2':'#ede4cf';g.fillRect(0,0,w,h);g.strokeStyle=hl?'#b8862e':'rgba(60,40,20,.35)';g.lineWidth=hl?10:4;g.strokeRect(18,18,w-36,h-36);
  g.textAlign='center';g.fillStyle=INK;const s=fitFont(g,od,'NSO','700',92,w-120);g.fillText(od,w/2,h*.52);g.fillStyle=hl?'#8a5a12':'#6b5a44';g.font='600 34px IT';spaced(g,en,w/2,h*.78,6)}
function bandTex(g,w,h){const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#e9e1cc');gr.addColorStop(1,'#d8cfb6');g.fillStyle=gr;g.fillRect(0,0,w,h);
  g.strokeStyle='rgba(90,70,40,.25)';for(let y=4;y<h;y+=7){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke()}
  g.fillStyle='#7a1c16';g.fillRect(w*.38,0,w*.24,h);g.fillStyle='#f6e7c4';g.font='600 40px IT';g.textAlign='center';spaced(g,'ADVANCE',w/2,h/2+14,6)}
function grassTex(){const n=makeNoise(21),f=fbmOf(n);return tex(pix(512,512,(x,y)=>{const k=f(x*.03,y*.03,4),s=n(x*.7,y*.7);const g=s>.45;return g?[lerp(58,92,k)|0,lerp(78,112,k)|0,lerp(30,44,k)|0]:[lerp(110,150,k)|0,lerp(62,86,k)|0,lerp(34,48,k)|0]}))}
function lateriteTex(){const n=makeNoise(31),f=fbmOf(n);return tex(pix(256,128,(x,y)=>{const k=f(x*.05,y*.05,4);const pit=n(x*.4,y*.4)>.82?.55:1;return [lerp(110,170,k)*pit|0,lerp(42,78,k)*pit|0,lerp(18,32,k)*pit|0]}))}
function canvasT(w,h,draw){const c=cnv(w,h),g=c.getContext('2d');draw(g,w,h);return {c,g,t:tex(c),key:null}}
function redraw(o,key,draw){if(o.key===key)return;o.key=key;o.g.clearRect(0,0,o.c.width,o.c.height);draw(o.g,o.c.width,o.c.height);o.t.needsUpdate=true}

// ---------------------------------------------------------------- objects
const paperMat=t=>[...Array(6)].map((_,i)=>new THREE.MeshStandardMaterial(i===2?{map:t,roughness:.82}:{color:'#e3d8bf',roughness:.9}));
function paper(t,w=2.1,d=2.97){const m=new THREE.Mesh(new THREE.BoxGeometry(w,.012,d),paperMat(t));m.castShadow=m.receiveShadow=true;scene.add(m);return m}
function token(od,en){const T=canvasT(512,512,(g,w,h)=>tokenTex(g,w,h,od,en));
  const side=new THREE.MeshStandardMaterial({color:'#a77a34',metalness:.85,roughness:.32});
  const m=new THREE.Mesh(new THREE.CylinderGeometry(.62,.62,.13,64),[side,new THREE.MeshStandardMaterial({map:T.t,metalness:.55,roughness:.38}),side]);
  m.castShadow=m.receiveShadow=true;scene.add(m);return m}
const lineMat=new THREE.MeshStandardMaterial({color:'#f0c46e',emissive:'#a8701c',emissiveIntensity:.9,metalness:.6,roughness:.3});
function bar(){const m=new THREE.Mesh(new THREE.BoxGeometry(1,.035,.05),lineMat);m.castShadow=true;scene.add(m);return m}
function setBar(m,a,b,k=1){const dx=b[0]-a[0],dz=b[1]-a[1],L0=Math.hypot(dx,dz)||1e-6,L=L0*clamp(k);m.visible=L>.01;if(!m.visible)return;m.scale.x=L;m.position.set(a[0]+dx/L0*L/2,.03,a[1]+dz/L0*L/2);m.rotation.y=-Math.atan2(dz,dx)}

async function init(){await fonts();
  gl=cnv(W,H);R=new THREE.WebGLRenderer({canvas:gl,antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H,false);
  R.outputColorSpace=THREE.SRGBColorSpace;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.05;R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;
  scene=new THREE.Scene();scene.background=new THREE.Color('#120a06');
  const pm=new THREE.PMREMGenerator(R);scene.environment=pm.fromScene(new RoomEnvironment(),.04).texture;
  cam=new THREE.PerspectiveCamera(40,W/H,.1,200);
  hemi=new THREE.HemisphereLight('#f6e2c4','#2a1a10',.55);scene.add(hemi);
  spot=new THREE.SpotLight('#ffd6a0',900,0,.62,.85,2);spot.castShadow=true;spot.shadow.mapSize.set(2048,2048);spot.shadow.bias=-.0004;spot.shadow.radius=6;scene.add(spot,spot.target);
  const desk=new THREE.Mesh(new THREE.PlaneGeometry(40,90),new THREE.MeshStandardMaterial({map:woodTex(),roughness:.48,metalness:.0,envMapIntensity:.35}));
  desk.rotation.x=-Math.PI/2;desk.position.z=-20;desk.receiveShadow=true;scene.add(desk);
  // S1: court notice + family tree + land
  const court=await img('tex/court.png');const ct=tex(court);st.court=paper(ct);
  st.tok={father:token('ବାପା','FATHER'),mother:token('ମା','MOTHER'),son:token('ପୁଅ','SON'),daughter:token('ଝିଅ','DAUGHTER')};
  st.bars={pp:bar(),drop:bar(),sib:bar(),dS:bar(),dD:bar()};
  st.ring=new THREE.Mesh(new THREE.TorusGeometry(.7,.045,12,72),new THREE.MeshStandardMaterial({color:'#c8281c',emissive:'#7a0c06',emissiveIntensity:.8,metalness:.5,roughness:.3}));st.ring.rotation.x=Math.PI/2;scene.add(st.ring);
  const gm=new THREE.MeshStandardMaterial({map:grassTex(),roughness:.95}),lm=new THREE.MeshStandardMaterial({map:lateriteTex(),roughness:.95});
  st.land=[0,1,2].map(i=>{const m=new THREE.Mesh(new THREE.BoxGeometry(1.2,.42,1.5),[lm,lm,gm,lm,lm,lm]);m.castShadow=m.receiveShadow=true;scene.add(m);return m});
  st.plates=[['ମା','MOTHER'],['ପୁଅ','SON'],['ଝିଅ','DAUGHTER']].map(([o,e])=>{const T=canvasT(512,256,(g,w,h)=>{g.fillStyle='#efe3c4';g.fillRect(0,0,w,h);g.strokeStyle='#a87a30';g.lineWidth=10;g.strokeRect(8,8,w-16,h-16);
    g.textAlign='center';g.fillStyle='#3a2410';g.font='700 110px NSO';g.fillText(o,w/2,140);g.fillStyle='#8a5a12';g.font='600 30px IT';spaced(g,e,w/2,214,5)});
    const m=new THREE.Mesh(new THREE.BoxGeometry(.9,.03,.45),[...Array(6)].map((_,i)=>new THREE.MeshStandardMaterial(i===2?{map:T.t,roughness:.6}:{color:'#a87a30',metalness:.8,roughness:.3})));m.castShadow=true;scene.add(m);return m});
  st.eq=[0,1,2,3].map(()=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.2,.03,.045),lineMat);scene.add(m);return m});
  st.seam=new THREE.Mesh(new THREE.BoxGeometry(3.7,.02,1.56),new THREE.MeshBasicMaterial({color:'#ffd27a',transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false}));scene.add(st.seam);
  // S2: advance + question
  const bt=canvasT(1024,256,bandTex);st.cash=new THREE.Mesh(new THREE.BoxGeometry(1.9,.34,.85),[...Array(6)].map((_,i)=>new THREE.MeshStandardMaterial(i===2?{map:bt.t,roughness:.8}:{color:'#d9cfb5',roughness:.9})));
  st.cash.castShadow=st.cash.receiveShadow=true;scene.add(st.cash);
  st.weight=new THREE.Group();{const bm=new THREE.MeshStandardMaterial({color:'#6e4a1c',metalness:.95,roughness:.28});const b1=new THREE.Mesh(new THREE.CylinderGeometry(.36,.42,.26,48),bm);b1.position.y=.13;
   const b2=new THREE.Mesh(new THREE.CylinderGeometry(.14,.2,.22,32),bm);b2.position.y=.37;const b3=new THREE.Mesh(new THREE.SphereGeometry(.17,32,16),bm);b3.position.y=.55;
   [b1,b2,b3].forEach(o=>{o.castShadow=true;st.weight.add(o)})}scene.add(st.weight);
  st.cardA=canvasT(900,560,(g,w,h)=>cardTex(g,w,h,'ନିଜେ କିଣିଥିଲେ?','BOUGHT IT HIMSELF',0));st.cardB=canvasT(900,560,(g,w,h)=>cardTex(g,w,h,'ବାପାଙ୍କଠୁ ପାଇଛନ୍ତି?','INHERITED',0));
  st.mA=paper(st.cardA.t,1.75,1.09);st.mB=paper(st.cardB.t,1.75,1.09);
  // S3-S5 documents
  st.cert=canvasT(1024,1448,(g,w,h)=>certTex(g,w,h,[0,0,0],0));st.mCert=paper(st.cert.t);
  st.deed=canvasT(1024,1448,(g,w,h)=>deedTex(g,w,h,[0,0,0]));st.mDeed=paper(st.deed.t);
  st.rel=canvasT(1024,1448,(g,w,h)=>releaseTex(g,w,h,0));st.mRel=paper(st.rel.t);
  const pen=new THREE.Group();const body=new THREE.Mesh(new THREE.CylinderGeometry(.06,.07,1.5,32),new THREE.MeshStandardMaterial({color:'#101418',metalness:.4,roughness:.25}));body.position.y=.95;
  const nib=new THREE.Mesh(new THREE.ConeGeometry(.06,.2,32),new THREE.MeshStandardMaterial({color:'#d8b060',metalness:1,roughness:.2}));nib.rotation.x=Math.PI;nib.position.y=.1;
  const clip=new THREE.Mesh(new THREE.BoxGeometry(.02,.5,.03),new THREE.MeshStandardMaterial({color:'#d8b060',metalness:1,roughness:.2}));clip.position.set(0,1.4,.08);
  pen.add(body,nib,clip);pen.scale.setScalar(.62);pen.traverse(o=>{if(o.isMesh)o.castShadow=true});scene.add(pen);st.pen=pen;
  const stamp=new THREE.Group();const wood=new THREE.MeshStandardMaterial({color:'#5a3018',roughness:.35,metalness:.05});
  const sb=new THREE.Mesh(new THREE.BoxGeometry(1.05,.2,.66),wood);sb.position.y=.14;const rub=new THREE.Mesh(new THREE.BoxGeometry(1.0,.05,.6),new THREE.MeshStandardMaterial({color:'#8a1a14',roughness:.7}));rub.position.y=.025;
  const sh=new THREE.Mesh(new THREE.CylinderGeometry(.1,.17,.7,32),wood);sh.position.y=.58;const sk=new THREE.Mesh(new THREE.SphereGeometry(.24,32,16),wood);sk.position.y=1.0;sk.scale.y=.8;
  stamp.add(sb,rub,sh,sk);stamp.traverse(o=>{if(o.isMesh)o.castShadow=true});scene.add(stamp);st.stamp=stamp;
  scene.traverse(o=>{if(o.isMesh){const ms=Array.isArray(o.material)?o.material:[o.material];ms.forEach(m=>{if(m&&'envMapIntensity' in m&&m.metalness<.5)m.envMapIntensity=.3})}});
  window.READY=true}

// ---------------------------------------------------------------- per-frame state
function place(m,x,z,y=.006,ry=0,rx=0){m.position.set(x,y,z);m.rotation.set(rx,ry,0)}
function slide(t,t0,dur=.7){return 1-sm(t0,t0+dur,t)}            // 1 -> 0 (entering)
function update(t){
  const c=camAt(t);cam.position.set(...c.pos);cam.lookAt(...c.tgt);cam.fov=c.fov;cam.updateProjectionMatrix();
  const tg=c.tgt;spot.position.set(tg[0]-4.5,15+.4*c.pos[1],tg[2]+5);spot.target.position.set(tg[0],0,tg[2]+.6);
  const ov=ss(53.7,56.2,t);spot.angle=lerp(.62,1.05,ov);spot.intensity=lerp(900,2600,ov);hemi.intensity=lerp(.55,.9,ov);
  // court notice: under the camera at the hand-off, slides off to the right
  const ex=sm(23.0,23.95,t);place(st.court,ex*5.5,0.05-ex*.4,.006+ex*.25,-ex*.5);st.court.visible=t<24.1;
  // family tree: father + son (22.3, 22.8); mother + daughter join at 23.95 / 24.5; heirs light up 25.2
  const TK=st.tok,BR=st.bars;const spread=sm(23.9,24.8,t);const mar=sm(27.05,28.2,t);
  const pos={father:[lerp(0,.95,spread),-1.75],mother:[-.95,-1.75],son:[lerp(0,-.95,spread),.15],daughter:[.95+.55*mar,.15]};
  const appear={father:23.0,son:23.4,mother:23.95,daughter:24.55};
  for(const k in TK){const m=TK[k],a=sm(appear[k],appear[k]+.55,t);m.visible=a>.002;const p=pos[k];
    m.position.set(p[0]+(k==='mother'?-(1-a)*3:k==='daughter'?(1-a)*3:0),.065,p[1]);if(k==='father'||k==='son')m.scale.setScalar(Math.max(.001,a));m.rotation.set(0,Math.PI/2+(1-a)*1.2,0);
    const em=k==='father'?0:ss(25.1,25.9,t)*(.5+.5*ss(29.6,30.4,t));m.material[1].emissive=new THREE.Color('#ffb84a');m.material[1].emissiveIntensity=.35*em;
    if(k==='father'){m.material[1].color.setScalar(1-.35*ss(25.0,25.8,t))}}
  const kp=ss(24.1,24.7,t),kd=ss(23.4,23.85,t);
  const midTop=[(pos.mother[0]+pos.father[0])/2*kp+pos.father[0]*(1-kp),-1.75];
  setBar(BR.pp,pos.mother,pos.father,kp);setBar(BR.drop,[midTop[0],-1.1],[midTop[0],-.62],kd);
  const kS=ss(24.5,25.0,t);setBar(BR.sib,[pos.son[0],-.62],[pos.daughter[0],-.62],kS);
  setBar(BR.dS,[pos.son[0],-.62],[pos.son[0],-.5],kS);setBar(BR.dD,[pos.daughter[0],-.62],[pos.daughter[0],-.5],kS);
  BR.drop.visible=kd>.01&&t>23.35;if(spread<1&&kd>0){setBar(BR.drop,[pos.father[0],-1.1],[pos.son[0],-.5],kd)}
  st.ring.visible=mar>.01;st.ring.position.set(pos.daughter[0],.08,pos.daughter[1]);st.ring.scale.setScalar(lerp(1.6,1,mar));st.ring.material.opacity=mar;
  // land: rises at 28.0, splits into three equal shares 28.7, gold lines from each heir 29.4-30.4
  const la=sm(27.9,28.6,t),sp=sm(28.7,29.6,t);
  st.land.forEach((m,i)=>{m.visible=la>.002;m.position.set((i-1)*(1.2+.28*sp),.16-(1-la)*.4,2.25);m.scale.y=Math.max(.01,la)});
  st.plates.forEach((m,i)=>{const k=sm(29.3+i*.25,29.9+i*.25,t);m.visible=k>.002&&la>.5;m.position.set((i-1)*(1.2+.28*sp),.37+.04+(1-k)*.8,2.25);m.rotation.set(0,(1-k)*.8,0)});
  const ke=ss(30.4,30.9,t);st.eq.forEach((m,j)=>{const side=j<2?-1:1,row=j%2;m.visible=ke>.01;m.scale.x=Math.max(.01,ke);m.position.set(side*(.74+.14*sp)*sp/1,.40,2.25+(row?.07:-.07))});
  // S2 (z=-9): advance slides in (32.0), a brass weight holds it (33.4); two questions (34.5, 37.1); inherited lights (38.9)
  const cs=slide(t,31.9,.8);place(st.cash,3.4*cs,-8.1,.17);st.cash.visible=t>31.0&&t<41;
  const wd=clamp((t-33.25)/.28);const bo=t>33.53?Math.exp(-(t-33.53)*9)*Math.abs(Math.sin((t-33.53)*24))*.12:0;
  st.weight.position.set(.62,.34+(1-wd*wd)*3.5+bo,-8.1);st.weight.visible=t>33.0&&t<41;
  const qa=sm(34.45,35.15,t),qb=sm(37.05,37.75,t),pick=ss(38.3,38.7,t);
  place(st.mA,-1.0-(1-qa)*3.5,-10.05+(1-qa)*.2,.006,.05*(1-qa)+.03);place(st.mB,1.0+(1-qb)*3.5,-10.05,.006+pick*.12,-.03);
  st.mA.visible=qa>.002&&t<41;st.mB.visible=qb>.002&&t<41;
  st.mA.material[2].color.setScalar(1-.45*pick);st.mB.material[2].emissive=new THREE.Color('#ffcf7a');st.mB.material[2].emissiveIntensity=.12*pick;
  redraw(st.cardB,'b'+(pick>.5?1:0),(g,w,h)=>cardTex(g,w,h,'ବାପାଙ୍କଠୁ ପାଇଛନ୍ତି?','INHERITED',pick>.5));
  // S3 (z=-18): Legal Heir Certificate slides in (40.1); names tick 43.2 / 43.8 / 44.45; "all named" 45.1
  const ca=slide(t,40.05,.9);place(st.mCert,0,-18-ca*4.5,.006+ca*.3,ca*.25);st.mCert.visible=t>39.5;
  const tk=[ss(43.15,43.55,t),ss(43.75,44.15,t),ss(44.4,44.8,t)],al=ss(45.05,45.5,t);
  redraw(st.cert,tk.map(v=>Math.round(v*12)).join('_')+'_'+Math.round(al*8),(g,w,h)=>certTex(g,w,h,tk,al));
  // S4 (z=-27): Sale Deed slides in (46.3); three signatures 47.2-47.9, 48.0-48.7, 48.8-49.5 with the pen
  const da=slide(t,46.2,.9);place(st.mDeed,0,-27-da*4.5,.006+da*.3,-da*.2);st.mDeed.visible=t>45.6;
  const sg=[ss(47.2,47.9,t),ss(48.0,48.7,t),ss(48.8,49.5,t)];
  redraw(st.deed,sg.map(v=>Math.round(v*40)).join('_'),(g,w,h)=>deedTex(g,w,h,sg));
  let si=sg.findIndex(v=>v<1);if(si<0)si=2;const tip=sigTip(si,sg[si]);const u=tip[0]/1024-.5,v=tip[1]/1448-.5;
  const penA=ss(46.8,47.15,t)*(1-ss(49.5,50.0,t));const lift=(si>0&&sg[si]===0)?.25:0;
  st.pen.visible=penA>.01;st.pen.position.set(u*2.1+(1-penA)*2.5,.015+lift+(1-penA)*.8,-27+v*2.97);st.pen.rotation.set(.5,0,-.45);
  const fan=sm(53.8,55.6,t);
  if(fan>0){const F=[[st.mCert,-1.3,-35.35,.2,.010,-18],[st.mDeed,0,-35.75,0,.016,-27],[st.mRel,1.3,-35.35,-.2,.022,-35]];
    for(const [m,x,z,r,y,z0] of F){if(m===st.mRel){place(m,x*fan,lerp(-35,z,fan),.006+(y-.006)*fan,r*fan)}else{const k=sm(53.8,55.6,t);place(m,x*k,lerp(-35-9,z,k),y+.2*(1-k),r*k+(1-k)*.3)}}}
  // S5 (z=-35): Release deed slides in (50.1); stamp slams 52.05, lifts 52.5
  const ra=slide(t,50.05,.9);if(t<53.8)place(st.mRel,0,-35-ra*4.5,.006+ra*.3,ra*.2);st.mRel.visible=t>49.5;
  let sy=t<51.55?1.6:t<52.05?lerp(1.6,0,clamp((t-51.55)/.5)**3):t<52.45?0:lerp(0,1.6,sm(52.45,52.85,t));const sx=4.2*(1-sm(50.95,51.55,t))+4.2*sm(52.8,53.3,t);
  st.stamp.visible=t>50.95&&t<53.35;st.stamp.position.set(.62*2.1-1.05+sx,sy+.012,-35+.24*2.97);st.stamp.rotation.set(0,.18,0);
  const imp=ss(52.05,52.12,t);redraw(st.rel,'r'+Math.round(imp*6),(g,w,h)=>releaseTex(g,w,h,imp));
  return c}

// ---------------------------------------------------------------- 2D post: warm vignette, slam flash
function post(t){O.save();const g=O.createRadialGradient(540,1000,480,540,1000,1300);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(10,5,2,.55)');O.fillStyle=g;O.fillRect(0,0,W,H);
  const fl=t>52.05?Math.exp(-(t-52.05)*6)*.12*Math.min(1,(t-52.05)/.03):0;if(fl>.003){O.fillStyle=`rgba(255,236,200,${fl})`;O.fillRect(0,0,W,H)}O.restore()}
const WD=[[23.6,22.5],[24.1,23.0],[26.1,23.4],[27.55,23.95],[28.3,24.55],[28.95,25.1],[29.5,27.05],[30.9,27.9],[32.0,28.7],[32.55,29.3],[33.3,30.4],[33.5,31.4],[34.67,31.9],[35.3,33.25],[37.25,34.45],[38.95,37.05],[41.0,38.3],[41.9,38.8],[43.0,40.05],[46.56,43.15],[47.12,43.75],[47.7,44.4],[48.4,45.05],[49.75,45.9],[50.2,46.2],[50.6,47.2],[52.0,48.8],[52.7,49.5],[53.1,49.9],[53.3,50.1],[54.6,52.05],[55.3,52.45],[56.0,53.8],[57.6,55.6],[63.9,63.9]];
function warp(t){if(t<=WD[0][0])return WD[0][1]-(WD[0][0]-t);for(let i=0;i<WD.length-1;i++){const a=WD[i],b=WD[i+1];if(t<=b[0])return a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0])}return WD[WD.length-1][1]}
window.render=async function(t){t=clamp(warp(t),21.9,DUR);update(t);R.render(scene,cam);O.clearRect(0,0,W,H);O.drawImage(gl,0,0);post(t);return true};
window.DUR=DUR;
init().then(()=>{window.render(parseFloat(P.get('t')||'22'))}).catch(e=>{console.error(e);window.ERR=String(e&&e.stack||e)});
