// PropertyKatha video 5 ("one land, four measures") - 0 .. 73.6 s, one continuous camera over one plot.
// World units are FEET. window.render(t) draws the frame; captions are composited later in Python.
import * as THREE from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {clamp,lerp,ss,sm,rng,makeNoise,fbmOf,cnv,pix,tex,spaced,fitFont} from '../film3/lib.js';

const W=1080,H=1920,DUR=73.6;
const out=document.getElementById('out'),O=out.getContext('2d');
const P=new URLSearchParams(location.search);
const GOLD='#e2b866',INK='#2a1d14',RED='#a8231c';
const A=33,B=66,A2=22,B2=99;                       // the same five decimal, two ways

async function fonts(){const L=[['700 60px NSO','ଘର'],['500 60px NSO','ଘର'],['600 60px CG','Deed'],['600 30px IT','FT'],['500 30px IT','FT']];
  await Promise.all(L.map(([f,s])=>document.fonts.load(f,s)));await document.fonts.ready}
let R,scene,cam,gl,sun,hemi;const st={};

// ---------------------------------------------------------------- camera: one descent, one rise
const KEYS=[[0.0,[0,0],139,34],[6.0,[0,0],123,34],[10.3,[0,0],110,34],[13.3,[0,-4],99,34],
 [14.5,[0,-10],78,36],[18.5,[0,-8],72,36],[21.0,[0,-6],75,36],[23.7,[0,-4],78,36],
 [24.1,[0,-2],75,36],[28.2,[0,0],67,36],[30.4,[0,0],62,36],[33.2,[0,0],59,36],
 [36.2,[0,0],80,36],[38.6,[0,2],88,36],[40.3,[0,4],99,36],[43.5,[0,6],105,36],
 [44.0,[0,12],129,36],[47.1,[0,16],158,36],
 [47.4,[0,12],147,36],[48.7,[0,-6],52,38],[50.7,[0,10],56,38],[52.6,[0,6],94,36],
 [52.9,[0,2],113,34],[55.2,[0,-14],59,36],[56.7,[0,-2],75,36],[59.7,[0,0],91,34],
 [62.1,[0,0],96,34],[64.5,[0,0],118,34],[73.6,[0,0],131,34]];
function camAt(t){let i=0;while(i<KEYS.length-2&&t>KEYS[i+1][0])i++;const a=KEYS[i],b=KEYS[i+1];
  const u=sm(0,1,(t-a[0])/(b[0]-a[0]));const tg=[lerp(a[1][0],b[1][0],u),lerp(a[1][1],b[1][1],u)];
  const h=lerp(a[2],b[2],u),fov=lerp(a[3],b[3],u);
  const d=[Math.sin(t*.21)*.6,0,Math.cos(t*.17)*.5];
  const ht=h*.42, dz=h*.90;                       // low eye line: the land runs away to a horizon
  return {pos:[tg[0]+d[0],ht,tg[1]+dz+d[2]],tgt:[tg[0]+d[0],2.4,tg[1]-h*.04+d[2]],fov}}

// ---------------------------------------------------------------- ground
function soilTex(){const n=makeNoise(7),f=fbmOf(n),n2=makeNoise(19);
  return tex(pix(1024,1024,(x,y)=>{const g=f(x*.013,y*.013,6),fine=n2(x*.6,y*.6),cl2=f(x*.055,y*.055,4);
    const k=clamp(.30+.42*g+.16*fine+.16*cl2);
    const gr=n(x*.03+40,y*.03+40)>.70?clamp((n(x*.03+40,y*.03+40)-.70)*3):0;
    const s=[lerp(74,118,k)|0,lerp(56,88,k)|0,lerp(44,66,k)|0];
    const v=[lerp(52,86,k)|0,lerp(62,96,k)|0,lerp(40,58,k)|0];
    return [lerp(s[0],v[0],gr*.75)|0,lerp(s[1],v[1],gr*.75)|0,lerp(s[2],v[2],gr*.75)|0]}),22,22)}
function bumpTex(){const n=makeNoise(23),f=fbmOf(n);
  return tex(pix(512,512,(x,y)=>{const k=clamp(f(x*.02,y*.02,5));const v=lerp(70,190,k)|0;return [v,v,v]}),8,8)}

// ---------------------------------------------------------------- canvas helpers
function canvasT(w,h,draw){const c=cnv(w,h),g=c.getContext('2d');draw(g,w,h);return {c,g,t:tex(c),key:null}}
function redraw(o,key,draw){if(o.key===key)return;o.key=key;o.g.clearRect(0,0,o.c.width,o.c.height);draw(o.g,o.c.width,o.c.height);o.t.needsUpdate=true}
function plaqueTex(g,w,h,big,small,hot){g.clearRect(0,0,w,h);
  const r=18;g.fillStyle=hot?'rgba(248,236,206,.96)':'rgba(232,218,188,.93)';
  g.beginPath();g.roundRect(6,6,w-12,h-12,r);g.fill();
  g.strokeStyle=hot?'#c08f2c':'#9c7636';g.lineWidth=7;g.stroke();
  g.textAlign='center';g.fillStyle='#39230f';const s=fitFont(g,big,'CG','600',Math.round(h*.46),w-70);g.fillText(big,w/2,h*.56);
  if(small){g.fillStyle='#8a5a12';g.font=`600 ${Math.round(h*.15)}px IT`;spaced(g,small,w/2,h*.84,5)}}
function planTex(g,w,h,kind,lit){g.clearRect(0,0,w,h);
  g.fillStyle=lit?'rgba(246,234,204,.26)':'rgba(40,34,26,.44)';g.fillRect(0,0,w,h);
  g.strokeStyle=lit?'#4a3010':'#d8cbb0';g.lineWidth=Math.max(9,w*.022);g.strokeRect(0,0,w,h);
  const wall=(x,y,ww,hh)=>{g.strokeRect(x,y,ww,hh)};
  g.lineWidth=Math.max(6,w*.016);
  if(kind==='wide'){                                   // 33 x 66: rooms around an open courtyard
    const m=w*.07;wall(m,m,w*.38,h*.26);wall(w*.55,m,w*.38,h*.26);
    wall(m,h*.36,w*.30,h*.28);wall(w*.70,h*.36,w*.23,h*.28);
    wall(m,h*.70,w*.86,h*.23);
    g.fillStyle=lit?'rgba(255,214,140,.50)':'rgba(120,110,92,.30)';g.fillRect(w*.36,h*.36,w*.30,h*.28);
    g.fillStyle=lit?'#5a3c12':'#efe4cc';g.font=`600 ${Math.round(h*.042)}px IT`;g.textAlign='center';
    spaced(g,'OPEN COURTYARD',w*.51,h*.52,4);
  }else{                                               // 22 x 99: one room behind another, down a corridor
    const m=w*.10;let y=h*.05;
    for(let i=0;i<5;i++){wall(m,y,w*.52,h*.155);y+=h*.175}
    g.fillStyle=lit?'rgba(255,214,140,.25)':'rgba(16,14,11,.72)';g.fillRect(w*.66,h*.05,w*.24,h*.90);
    g.save();g.translate(w*.78,h*.5);g.rotate(-Math.PI/2);
    g.fillStyle=lit?'#5a3c12':'#efe4cc';g.font=`600 ${Math.round(w*.075)}px IT`;g.textAlign='center';
    spaced(g,'NARROW LANE',0,0,4);g.restore();
  }}
function pattaTex(g,w,h,hot){g.fillStyle='#efe6d0';g.fillRect(0,0,w,h);const r=rng(5);
  for(let i=0;i<6000;i++){g.fillStyle=`rgba(90,60,30,${r()*.05})`;g.fillRect(r()*w,r()*h,1.6,1.6)}
  g.textAlign='center';g.fillStyle=INK;g.font='600 54px CG';spaced(g,'RECORD OF RIGHTS',w/2,120,6);
  g.fillStyle='#7a1c16';g.font='700 66px NSO';g.fillText('ଜମି ବିବରଣୀ',w/2,205);
  g.strokeStyle='rgba(42,29,20,.6)';g.lineWidth=3;g.beginPath();g.moveTo(90,245);g.lineTo(w-90,245);g.stroke();
  const rows=[['ଖତିଆନ','KHATIAN','—'],['ପ୍ଲଟ','PLOT','—'],['ରକବା','AREA','୦.୦୫୦ ଏକର']];
  rows.forEach(([o,e,v],i)=>{const y=320+i*150,on=i===2&&hot>0;
    g.strokeStyle=on?`rgba(168,120,40,${.4+.6*hot})`:'rgba(42,29,20,.28)';g.lineWidth=on?7:2;g.strokeRect(70,y,w-140,120);
    if(on){g.save();g.globalAlpha=.20*hot;g.fillStyle='#d8a23c';g.fillRect(70,y,w-140,120);g.restore()}
    g.textAlign='left';g.fillStyle=on?'#7a5208':INK;g.font='700 54px NSO';g.fillText(o,110,y+80);
    g.font='500 26px IT';g.fillStyle=on?'#7a5208':'#6b5a44';spaced(g,e,330,y+74,4,'left');
    g.textAlign='right';g.font='600 50px CG';g.fillStyle=on?'#7a5208':INK;g.fillText(v,w-110,y+80)})}

function figTex(g,w,h,kind){g.clearRect(0,0,w,h);g.fillStyle='#000';g.strokeStyle='#000';
  const cx=w*.5,gy=h*.985,U=h/10.4;
  const limb=(x0,y0,x1,y1,x2,y2,t)=>{g.lineWidth=t;g.lineCap='round';g.lineJoin='round';
    g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y1);if(x2!==undefined)g.lineTo(x2,y2);g.stroke()};
  if(kind==='old'){                                   // jeje: stooped, dhoti, walking stick
    const lean=U*1.15, hy=gy-U*7.5;
    g.beginPath();g.arc(cx+lean,hy,U*.60,0,7);g.fill();
    g.beginPath();g.moveTo(cx+lean-U*.5,hy+U*.5);g.quadraticCurveTo(cx+U*.1,gy-U*5.4,cx-U*.55,gy-U*4.2);
    g.lineTo(cx+U*.75,gy-U*4.0);g.quadraticCurveTo(cx+lean+U*.8,gy-U*5.6,cx+lean+U*.55,hy+U*.4);g.closePath();g.fill();
    g.beginPath();g.moveTo(cx-U*1.25,gy);g.lineTo(cx+U*1.25,gy);g.lineTo(cx+U*.85,gy-U*4.0);g.lineTo(cx-U*.65,gy-U*4.1);g.closePath();g.fill();
    limb(cx+lean+U*.3,gy-U*6.4,cx+U*2.0,gy-U*3.4,cx+U*2.05,gy,U*.34);
    limb(cx-U*.5,gy-U*6.2,cx-U*1.1,gy-U*3.0,undefined,undefined,U*.34);
  }else if(kind==='man'){                             // bapa: upright, gamcha over the shoulder
    const hy=gy-U*8.5;
    g.beginPath();g.arc(cx,hy,U*.62,0,7);g.fill();
    g.beginPath();g.moveTo(cx-U*1.0,gy-U*7.7);g.lineTo(cx+U*1.0,gy-U*7.7);g.lineTo(cx+U*.78,gy-U*4.1);g.lineTo(cx-U*.78,gy-U*4.1);g.closePath();g.fill();
    g.beginPath();g.moveTo(cx+U*.55,gy-U*7.8);g.lineTo(cx+U*1.35,gy-U*7.4);g.lineTo(cx+U*1.15,gy-U*3.6);g.lineTo(cx+U*.80,gy-U*3.9);g.closePath();g.fill();
    limb(cx-U*.85,gy-U*7.2,cx-U*1.15,gy-U*4.6,cx-U*.55,gy-U*4.1,U*.36);
    limb(cx+U*.85,gy-U*7.2,cx+U*1.05,gy-U*4.6,undefined,undefined,U*.36);
    limb(cx-U*.38,gy-U*4.1,cx-U*.52,gy,undefined,undefined,U*.50);limb(cx+U*.38,gy-U*4.1,cx+U*.52,gy,undefined,undefined,U*.50);
  }else if(kind==='broker'){                          // broker: phone to the ear, case in hand
    const hy=gy-U*8.5;
    g.beginPath();g.arc(cx,hy,U*.60,0,7);g.fill();
    g.beginPath();g.moveTo(cx-U*.95,gy-U*7.7);g.lineTo(cx+U*.95,gy-U*7.7);g.lineTo(cx+U*.72,gy-U*4.1);g.lineTo(cx-U*.72,gy-U*4.1);g.closePath();g.fill();
    limb(cx-U*.80,gy-U*7.3,cx-U*1.25,gy-U*8.1,cx-U*.55,gy-U*8.5,U*.34);
    limb(cx+U*.80,gy-U*7.3,cx+U*1.15,gy-U*4.8,cx+U*1.20,gy-U*3.3,U*.34);
    g.fillRect(cx+U*.80,gy-U*3.3,U*.95,U*.75);
    limb(cx-U*.36,gy-U*4.1,cx-U*.50,gy,undefined,undefined,U*.48);limb(cx+U*.36,gy-U*4.1,cx+U*.50,gy,undefined,undefined,U*.48);
  }else{                                              // architect: hard hat, rolled drawing under the arm
    const hy=gy-U*8.5;
    g.beginPath();g.arc(cx,hy,U*.58,0,7);g.fill();
    g.beginPath();g.ellipse(cx,hy-U*.34,U*.96,U*.34,0,0,7);g.fill();
    g.beginPath();g.moveTo(cx-U*.92,gy-U*7.7);g.lineTo(cx+U*.92,gy-U*7.7);g.lineTo(cx+U*.70,gy-U*4.1);g.lineTo(cx-U*.70,gy-U*4.1);g.closePath();g.fill();
    limb(cx-U*.78,gy-U*7.3,cx-U*1.30,gy-U*6.0,cx-U*.70,gy-U*5.2,U*.34);
    g.save();g.translate(cx-U*1.05,gy-U*5.6);g.rotate(-.35);g.fillRect(-U*.22,-U*1.9,U*.44,U*3.8);g.restore();
    limb(cx+U*.78,gy-U*7.3,cx+U*1.05,gy-U*4.8,undefined,undefined,U*.34);
    limb(cx-U*.34,gy-U*4.1,cx-U*.48,gy,undefined,undefined,U*.48);limb(cx+U*.34,gy-U*4.1,cx+U*.48,gy,undefined,undefined,U*.48);
  }}

// ---------------------------------------------------------------- objects
const flat=(w,d,m)=>{const o=new THREE.Mesh(new THREE.PlaneGeometry(w,d),m);o.rotation.x=-Math.PI/2;scene.add(o);return o};
const glowM=(c,o=1)=>new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:o,depthWrite:false});
function barMat(c){return new THREE.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:.55,roughness:.4,metalness:.3})}
function bar(m){const o=new THREE.Mesh(new THREE.BoxGeometry(1,.42,.42),m);o.castShadow=true;o.receiveShadow=true;scene.add(o);return o}
function setBar(o,x0,z0,x1,z1,k=1){const dx=x1-x0,dz=z1-z0,L0=Math.hypot(dx,dz)||1e-6,L=L0*clamp(k);
  o.visible=L>.05;if(!o.visible)return;o.scale.x=L;o.position.set(x0+dx/L0*L/2,2.05,z0+dz/L0*L/2);o.rotation.y=-Math.atan2(dz,dx)}
function ringBars(m,n=4){return [...Array(n)].map(()=>bar(m))}
function setRing(bars,w,d,k,cx=0,cz=0){const hw=w/2,hd=d/2;
  const c=[[cx-hw,cz-hd],[cx+hw,cz-hd],[cx+hw,cz+hd],[cx-hw,cz+hd]];
  bars.forEach((b,i)=>{const a=c[i],e=c[(i+1)%4];setBar(b,a[0],a[1],e[0],e[1],clamp(k*4-i))})}

async function init(){await fonts();
  gl=cnv(W,H);R=new THREE.WebGLRenderer({canvas:gl,antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H,false);
  R.outputColorSpace=THREE.SRGBColorSpace;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=0.82;
  R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;
  scene=new THREE.Scene();
  scene.fog=new THREE.Fog('#c99a66',300,1500);
  const skyT=tex(pix(32,512,(x,y)=>{const k=y/511;
    const a=[112,150,196],b=[232,186,140],c=[248,214,158];
    const m=k<.62?[lerp(a[0],b[0],k/.62)|0,lerp(a[1],b[1],k/.62)|0,lerp(a[2],b[2],k/.62)|0]
                 :[lerp(b[0],c[0],(k-.62)/.38)|0,lerp(b[1],c[1],(k-.62)/.38)|0,lerp(b[2],c[2],(k-.62)/.38)|0];
    return m}));
  const sky=new THREE.Mesh(new THREE.SphereGeometry(2600,32,20),new THREE.MeshBasicMaterial({map:skyT,side:THREE.BackSide,fog:false}));
  scene.add(sky);
  const treeT=canvasT(2048,256,(g,w,h)=>{g.clearRect(0,0,w,h);const r=rng(11);
    for(let i=0;i<420;i++){const x=r()*w,bh=h*(.14+r()*.26),bw=h*(.05+r()*.09);
      g.fillStyle=`rgba(${56+r()*20|0},${62+r()*22|0},${44+r()*16|0},${.72+r()*.24})`;
      g.beginPath();g.ellipse(x,h-bh*.40,bw,bh*.52,0,0,7);g.fill()}
    g.fillStyle='rgba(62,60,42,.92)';g.fillRect(0,h-7,w,7)});
  const trees=new THREE.Mesh(new THREE.CylinderGeometry(760,760,58,64,1,true),
    new THREE.MeshBasicMaterial({map:treeT.t,transparent:true,side:THREE.BackSide,depthWrite:false}));
  trees.position.y=16;scene.add(trees);
  const pm=new THREE.PMREMGenerator(R);scene.environment=pm.fromScene(new RoomEnvironment(),.05).texture;
  cam=new THREE.PerspectiveCamera(34,W/H,.5,4200);
  hemi=new THREE.HemisphereLight('#f6dcb8','#241608',.34);scene.add(hemi);
  sun=new THREE.DirectionalLight('#ffd3a0',2.0);sun.position.set(-146,54,62);sun.castShadow=true;
  sun.shadow.mapSize.set(2048,2048);sun.shadow.camera.left=-140;sun.shadow.camera.right=140;
  sun.shadow.camera.top=140;sun.shadow.camera.bottom=-140;sun.shadow.camera.near=1;sun.shadow.camera.far=420;sun.shadow.normalBias=0.02;sun.shadow.bias=-.0009;scene.add(sun);
  const gm=new THREE.MeshStandardMaterial({map:soilTex(),bumpMap:bumpTex(),bumpScale:2.2,roughness:.96,metalness:0});
  const ground=flat(900,900,gm);ground.receiveShadow=true;ground.position.y=0;
  // act 1: four ways of measuring the same plot
  st.rope=ringBars(barMat('#c8862e'));
  st.pegs=[...Array(12)].map(()=>{const o=new THREE.Mesh(new THREE.CylinderGeometry(.42,.52,2.6,10),
    new THREE.MeshStandardMaterial({color:'#6b4a24',roughness:.85}));o.castShadow=true;scene.add(o);return o});
  st.chain=ringBars(barMat('#b9c2cc'));
  st.stakes=[...Array(8)].map(()=>{const o=new THREE.Mesh(new THREE.BoxGeometry(.6,3.4,.6),
    new THREE.MeshStandardMaterial({color:'#8d939b',metalness:.8,roughness:.35}));o.castShadow=true;scene.add(o);return o});
  st.gridT=canvasT(1024,1024,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='rgba(226,184,102,.95)';g.lineWidth=7;
    for(let i=0;i<=5;i++){const y=i*h/5;g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke()}
    g.lineWidth=9;g.strokeRect(4,4,w-8,h-8)});
  st.grid=flat(A,B,new THREE.MeshBasicMaterial({map:st.gridT.t,transparent:true,opacity:0,depthWrite:false}));st.grid.position.y=.10;
  st.meshT=canvasT(1024,1024,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='rgba(206,224,244,.55)';g.lineWidth=2;
    for(let i=0;i<=33;i++){const x=i*w/33;g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke()}
    for(let i=0;i<=66;i++){const y=i*h/66;g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke()}});
  st.mesh=flat(A,B,new THREE.MeshBasicMaterial({map:st.meshT.t,transparent:true,opacity:0,depthWrite:false}));st.mesh.position.y=.14;
  // the gold area: five decimal tiles that re-stack
  st.tiles=[...Array(5)].map(()=>{const o=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),
    new THREE.MeshStandardMaterial({color:'#caa263',emissive:'#6d4d14',emissiveIntensity:.35,roughness:.85,transparent:true,opacity:0}));
    o.castShadow=o.receiveShadow=true;scene.add(o);return o});
  st.area=flat(1,1,glowM('#e2b866',0));st.area.position.y=.06;
  st.edge=ringBars(barMat('#f0c870'));
  st.ghost=ringBars(barMat('#9fb6cf'));
  // plaques that sit on the ground
  const mk=(w,h)=>{const T=canvasT(w,h,(g,a,b)=>plaqueTex(g,a,b,'','',false));
    const o=new THREE.Mesh(new THREE.PlaneGeometry(1,1),
      new THREE.MeshStandardMaterial({map:T.t,transparent:true,opacity:0,roughness:.8,side:THREE.DoubleSide}));
    o.castShadow=true;scene.add(o);return {T,o}};
  st.p1=mk(760,300);st.p2=mk(760,300);st.p3=mk(900,320);
  // house plans
  st.planT=canvasT(760,1200,(g,w,h)=>planTex(g,w,h,'wide',true));
  st.plan=flat(1,1,new THREE.MeshBasicMaterial({map:st.planT.t,transparent:true,opacity:0,depthWrite:false}));st.plan.position.y=.18;
  // the record of rights
  st.pattaT=canvasT(900,1280,(g,w,h)=>pattaTex(g,w,h,0));
  st.patta=flat(26,37,new THREE.MeshBasicMaterial({map:st.pattaT.t,transparent:true,opacity:0,depthWrite:false}));st.patta.position.y=.22;
  st.figs=['old','man','broker','arch'].map((k,i)=>{
    const T=canvasT(256,512,(g,w,h)=>figTex(g,w,h,k));
    const m=new THREE.Mesh(new THREE.PlaneGeometry(7.0,14.0),
      new THREE.MeshStandardMaterial({map:T.t,transparent:true,alphaTest:.45,color:'#1d1308',roughness:1,side:THREE.DoubleSide}));
    m.castShadow=true;m.receiveShadow=false;
    m.customDepthMaterial=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking,map:T.t,alphaTest:.45});
    m.position.set(-15+i*10.0,7.0,B/2-4);scene.add(m);return m});
  const wmat=new THREE.MeshStandardMaterial({color:'#cdbb98',roughness:.9});
  st.walls=[...Array(26)].map(()=>{const o=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),wmat);
    o.castShadow=o.receiveShadow=true;o.visible=false;scene.add(o);return o});
  window.READY=true}
const WIDE=[[-12,-26,10,.8],[2,-26,12,.8],[-16,-20,.8,13],[16,-20,.8,13],[-16,-2,.8,14],[16,-2,.8,14],
  [-16,26,.8,13],[16,26,.8,13],[-6,32,20,.8],[-12,6,9,.8],[6,6,9,.8],[-2,-13,.8,9],[-2,13,.8,9]];
const NARROW=[[-10,-44,.8,100],[10,-44,.8,100],[-1,-46,18,.8],[-1,-28,18,.8],[-1,-10,18,.8],
  [-1,8,18,.8],[-1,26,18,.8],[-1,44,18,.8],[2,0,.8,96]];
function walls(spec,k,sy){let n=0;
  st.walls.forEach(o=>o.visible=false);
  spec.forEach((q,i)=>{const o=st.walls[n++];if(!o)return;
    const kk=clamp(k*spec.length-i*.55);if(kk<=.02)return;o.visible=true;
    o.scale.set(q[2],sy*kk,q[3]);o.position.set(q[0],sy*kk/2,q[1])})}

// ---------------------------------------------------------------- per-frame
function fade(o,v){o.material.opacity=v;o.visible=v>.004}
function plaque(p,big,small,hot,x,z,a,w,d){redraw(p.T,big+'|'+small+'|'+hot,(g,ww,hh)=>plaqueTex(g,ww,hh,big,small,hot));
  p.o.scale.set(w,d,1);p.o.position.set(x,d*.62+1.2,z);
  p.o.lookAt(cam.position.x,d*.62+1.2,cam.position.z);fade(p.o,a)}
function update(t){
  const c=camAt(t);cam.position.set(...c.pos);cam.lookAt(...c.tgt);cam.fov=c.fov;cam.updateProjectionMatrix();
  // the sun climbs a little as the film opens up, then warms again for the house beats
  const k1=ss(12,22,t),k2=ss(46,54,t);
  sun.position.set(lerp(lerp(-146,-128,k1),-156,k2),lerp(lerp(54,66,k1),50,k2),lerp(lerp(62,52,k1),70,k2));
  sun.intensity=lerp(lerp(2.0,2.3,k1),1.9,k2);hemi.intensity=lerp(.34,.42,k1);
  // --- act 1: rope, chain, grid, mesh over the same ground
  const rk=sm(0.15,1.70,t)*(1-ss(2.3,3.0,t)*(1-ss(10.3,10.8,t)));
  setRing(st.rope,A,B,rk);
  st.pegs.forEach((p,i)=>{const side=i<6?-1:1,j=i%6;const z=-B/2+ (j/5)*B;
    const kk=sm(0.15+i*.12,0.6+i*.12,t)*(1-ss(2.3,3.0,t)*(1-ss(10.3,10.8,t)));
    p.visible=kk>.02;p.position.set(side*A/2,1.3-(1-kk)*3,z)});
  const ck=sm(2.30,3.90,t)*(1-ss(4.3,5.0,t)*(1-ss(10.3,10.8,t)));
  setRing(st.chain,A+1.6,B+1.6,ck);
  st.stakes.forEach((s,i)=>{const side=i<4?-1:1,j=i%4;const z=-B/2+(j/3)*B;
    const kk=sm(2.30+i*.14,2.8+i*.14,t)*(1-ss(4.3,5.0,t)*(1-ss(10.3,10.8,t)));
    s.visible=kk>.02;s.position.set(side*(A/2+.8),1.7-(1-kk)*4,z)});
  const gk=sm(4.35,6.10,t)*(1-ss(6.7,7.4,t)*(1-ss(10.3,10.8,t)))*(1-ss(13.3,14.2,t));
  fade(st.grid,.95*gk);
  const mk2=sm(6.70,9.60,t)*(1-ss(13.3,14.2,t));
  fade(st.mesh,.85*mk2);
  // the four voices: each stands at the far edge as the line is spoken, shadow reaching over the plot
  const FW=[[0.10,2.30],[2.30,4.30],[4.30,6.65],[6.65,10.30]];
  st.figs.forEach((m,i)=>{const [a,b]=FW[i];
    const on=ss(a,a+.55,t)*(1-ss(b,b+.5,t))+ss(10.30,10.80,t)*(1-ss(12.4,13.2,t));
    const k=clamp(on);m.visible=k>.03;m.material.opacity=k;
    m.position.set(-15+i*10.0,7.0-(1-k)*2.2,B/2-4);m.lookAt(cam.position.x,7.0,cam.position.z)});

  // --- act 2: the ladder
  const one=ss(14.6,15.4,t)*(1-ss(18.4,18.9,t));           // one decimal
  const gun=ss(18.7,19.6,t)*(1-ss(20.9,21.5,t));           // two and a half
  const maa=ss(21.2,22.0,t)*(1-ss(23.5,24.1,t));           // maana varies
  const two=ss(24.4,25.4,t)*(1-ss(33.4,34.0,t));           // the father's two guntha
  const five=ss(28.3,29.4,t)*(1-ss(33.4,34.0,t));
  const tile=B/5;
  st.tiles.forEach((o,i)=>{
    let a=0,w=A,d=tile,x=0,z=-B/2+tile*(i+.5);
    if(one>0&&i===2) a=.30*one;
    if(gun>0&&i<3){a=Math.max(a,.30*gun*(i<2?1:1));if(i===2){d=tile/2;z=-B/2+tile*2+tile/4}}
    if(two>0) a=Math.max(a,.20*two);
    if(five>0) a=Math.max(a,.34*five*ss(28.4+i*.42,29.0+i*.42,t));
    o.scale.set(w,1.1,d);o.position.set(x,.55+1.4*a,z);fade(o,Math.min(1,a*2.6))});
  // the area and its edge
  const ar=Math.max(two,five,ss(36.2,37.2,t)*(1-ss(64.5,65.4,t)));
  // --- act 4: the same five decimal, two shapes
  const mo=sm(43.6,46.3,t)*(1-sm(47.5,48.4,t));            // 33x66 -> 22x99 -> back
  const w0=lerp(A,A2,mo),d0=lerp(B,B2,mo);
  st.area.scale.set(w0,d0,1);st.area.position.set(0,.06,lerp(0,(B2-B)/2,mo)*0+ (d0-B)/2*0);
  fade(st.area,.11*ar);
  setRing(st.edge,w0,d0,ar>.02?1:0);
  // the other shape, ghosted, while both are called five decimal
  const gh=ss(47.4,48.1,t)*(1-ss(52.4,53.0,t));
  setRing(st.ghost,A2,B2,gh?1:0);st.ghost.forEach(b=>{if(b.material.opacity!==undefined)b.visible=b.visible&&gh>.02});
  // --- the house plans
  const pw=ss(40.4,41.4,t)*(1-ss(43.6,44.2,t))+ss(48.8,49.6,t)*(1-ss(50.7,51.2,t));
  const pn=ss(44.3,45.3,t)*(1-ss(47.4,48.0,t))+ss(50.8,51.6,t)*(1-ss(52.5,53.1,t));
  const pk=Math.max(pw,pn);
  if(pk>.02) walls(pn>pw?NARROW:WIDE,pk,6.5); else st.walls.forEach(o=>o.visible=false);
  fade(st.plan,0);
  // --- the record of rights
  const pa=ss(55.2,56.1,t)*(1-ss(59.6,60.3,t));
  st.patta.position.set(-1,.22,-16);fade(st.patta,pa);
  redraw(st.pattaT,'p'+Math.round(ss(55.8,56.6,t)*8),(g,w,h)=>pattaTex(g,w,h,ss(55.8,56.6,t)));
  // --- plaques: every number is on the ground, not only in the caption
  plaque(st.p1,'435 sq ft','ONE DECIMAL',true,0,-B/2+tile*2.5-tile*1.6,one*.98,22,8.7);
  plaque(st.p2,'2½ decimal','ONE GUNTHA',true,0,-B/2+tile*1.4-9,gun*.98,22,8.7);
  const n2178=Math.round(2178*ss(30.5,32.8,t));
  plaque(st.p3,five>.1?(n2178?n2178.toLocaleString('en-IN')+' sq ft':'5 decimal'):'2 guntha',
         five>.1?'TWO GUNTHA  ·  FIVE DECIMAL':'THE FATHER’S LAND',true,0,-B/2-12,Math.max(two,five)*.98,26,9.2);
  const dw=ss(40.5,41.3,t)*(1-ss(43.6,44.2,t)),dn=ss(44.4,45.2,t)*(1-ss(47.5,48.1,t));
  if(dw>.01) plaque(st.p1,'33 \u00d7 66 ft','FIVE DECIMAL',true,0,-B/2-11,dw*.98,24,9);
  else if(dn>.01) plaque(st.p1,'22 \u00d7 99 ft','FIVE DECIMAL',true,0,-B2/2-13,dn*.98,24,9);
  // maana has no single size: the outline breathes between three, each named
  const mv=maa>0?maa:(ss(64.6,65.6,t)*(1-ss(68.0,68.8,t)));
  if(mv>.02){const ph=(t*0.55)%3, idx=Math.floor(ph), fr2=sm(0,1,clamp((ph-idx)*2.2));
    const SZ=[[26,52],[33,66],[40,80]], NM=['CUTTACK','PURI','BALASORE'];
    const w1=lerp(SZ[idx][0],SZ[(idx+1)%3][0],fr2), d1=lerp(SZ[idx][1],SZ[(idx+1)%3][1],fr2);
    setRing(st.ghost,w1,d1,1);
    plaque(st.p2,'ଏକ ମାଣ', NM[idx]+'  \u00b7  VARIES BY REGION',true,0,-B2/2-10,mv*.95,24,9);}
  // the thesis: area tells you how much, shape tells you what house
  const th1=ss(59.9,60.8,t)*(1-ss(62.0,62.5,t)), th2=ss(62.2,63.0,t)*(1-ss(64.2,64.8,t));
  if(th1>.02){st.area.scale.set(A,B,1);st.area.position.set(0,.06,0);fade(st.area,.26*th1*(.75+.25*Math.sin(t*7)));
    setRing(st.edge,A,B,1);plaque(st.p3,'ରକବା','HOW MUCH LAND',true,0,-B/2-12,th1*.95,24,9);}
  if(th2>.02){setRing(st.edge,A,B,1);walls(WIDE,th2,6.5);
    plaque(st.p3,'ଲମ୍ବ \u00d7 ଓସାର','WHAT HOUSE',true,0,-B/2-12,th2*.95,24,9);}
  if(ss(65.6,66.4,t)*(1-ss(68.0,68.6,t))>.3) plaque(st.p1,'?','ONE MAANA = HOW MANY GUNTHA',true,0,-4,1,26,10);
  return c}

function post(t){O.save();const g=O.createRadialGradient(540,980,460,540,980,1320);
  g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(12,6,2,.52)');O.fillStyle=g;O.fillRect(0,0,W,H);
  const fl=ss(10.3,10.5,t)*(1-ss(10.6,11.4,t));if(fl>.004){O.fillStyle=`rgba(255,238,206,${.10*fl})`;O.fillRect(0,0,W,H)}O.restore()}
window.render=async function(t){t=clamp(t,0,DUR);update(t);R.render(scene,cam);O.clearRect(0,0,W,H);O.drawImage(gl,0,0);post(t);return true};
window.DUR=DUR;
init().then(()=>{window.render(parseFloat(P.get('t')||'1'))}).catch(e=>{console.error(e);window.ERR=String(e&&e.stack||e)});
