// Cute glossy toy people. About 1.7 units tall, feet at y=0, facing +z. The face is a living drawing: every feature is a number, so looks blend smoothly.
import {THREE,RoundedBoxGeometry,CTX,mat,gloss,clamp,lerp,ss,rng} from './vox.js';
const RB0=new RoundedBoxGeometry(1,1,1,4,.16),RH0=new RoundedBoxGeometry(1,1,1,6,.24),BALL0=new THREE.SphereGeometry(.5,20,16),CAP0=new THREE.CapsuleGeometry(.5,1,8,16);
export const FACE0={gx:0,gy:0,lidL:0,lidR:0,happy:0,open:0,smile:.7,kiss:0,kaj:0,pup:1,blush:1,brow:0,shine:0,heart:0,drool:0,lip:0,gloss:0};
const MB=new RoundedBoxGeometry(1,1,1,3,.07),MH=new RoundedBoxGeometry(1,1,1,4,.12),MD=new RoundedBoxGeometry(1,1,1,3,.2),MC=new RoundedBoxGeometry(1,2,1,4,.2);const KB=new RoundedBoxGeometry(1,1,1,2,.045),KC=new THREE.BoxGeometry(1,2,1);const SZ=640,PX=80,lo=document.createElement('canvas');lo.width=lo.height=PX;
// block style: the same face, drawn in crisp pixels
function pixelate(g){const q=lo.getContext('2d');q.imageSmoothingEnabled=true;q.imageSmoothingQuality='high';q.drawImage(g.canvas,0,0,PX,PX);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.imageSmoothingEnabled=false;g.drawImage(lo,0,0,SZ,SZ)}
function drawFace(g,o,f){const S=SZ,E=(x,y,rx,ry,c)=>{g.fillStyle=c;g.beginPath();g.ellipse(x*S,y*S,rx*S,ry*S,0,0,7);g.fill()};
  g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.fillStyle=o.skin;g.fillRect(0,0,S,S);
  // soft shading: cheeks, chin, a bright glossy forehead and nose
  const G=(x,y,r,c,a)=>{const q=g.createRadialGradient(x*S,y*S,0,x*S,y*S,r*S);q.addColorStop(0,c+a);q.addColorStop(1,c+'00');g.fillStyle=q;g.fillRect(0,0,S,S)};
  G(.5,.32,.34,'#ffffff','30');for(const s of[-1,1]){G(.5+s*.31,.765,.15,o.blushC||'#ff5a6e',o.girl?'88':'44');G(.5+s*.31,.765,.15,o.blushC||'#ff5a6e',f.blush>1?'55':'00')}
  const eh=o.girl?.168:.14,ew=o.girl?.12:.1,ey=.575,ex=o.girl?.176:.178;
  for(const s of[-1,1]){const x=.5+s*ex,lid=clamp(s<0?f.lidL:f.lidR),H=clamp(f.happy);
    const shut=Math.max(lid,H);g.save();
    if(shut<.96){const top=ey-eh+2*eh*shut*.88;
      g.beginPath();g.rect((x-ew*1.4)*S,top*S,ew*2.8*S,(ey+eh*1.1-top)*S);g.clip();
      g.beginPath();g.ellipse(x*S,ey*S,ew*S,eh*S,0,0,7);g.clip();g.fillStyle='#fffdf9';g.fillRect(0,0,S,S);
      const ix=x+f.gx*ew*.42,iy=ey+.008+f.gy*eh*.3,ir=ew*.86,ih=eh*.86;
      const q=g.createLinearGradient(0,(iy-ih)*S,0,(iy+ih)*S);q.addColorStop(0,'#160806');q.addColorStop(.5,o.iris1||'#4a1d10');q.addColorStop(1,o.iris2||'#d07a35');g.fillStyle=q;g.beginPath();g.ellipse(ix*S,iy*S,ir*S,ih*S,0,0,7);g.fill();
      if(f.heart>.5){g.fillStyle='#fffdf9';g.fillRect(0,0,S,S);const q=.062*S*(1+.0),hx=x*S,hy=(ey+.012)*S;g.fillStyle='#e8183e';g.beginPath();g.moveTo(hx,hy+q*1.15);g.bezierCurveTo(hx-q*1.9,hy-q*.1,hx-q*1.1,hy-q*1.5,hx,hy-q*.55);g.bezierCurveTo(hx+q*1.1,hy-q*1.5,hx+q*1.9,hy-q*.1,hx,hy+q*1.15);g.fill();E(x-.03,ey-.03,.014,.014,'#ffd9de')}else{g.lineWidth=.008*S;g.strokeStyle='#140705';g.stroke();
      E(ix,iy-.004,ir*.5*f.pup,ih*.52*f.pup,'#080303');
      const kw=clamp(1.7-f.pup*.7);g.globalAlpha=kw;E(ix-ir*.34,iy-ih*.42,ir*.34,ih*.3,'#ffffff');E(ix+ir*.42,iy+ih*.36,ir*.17,ih*.14,'#ffffff');E(ix+ir*.3,iy-ih*.56,ir*.1,ih*.08,'#ffffff');g.globalAlpha=.35*kw;E(ix,iy+ih*.62,ir*.55,ih*.2,'#ffd9a0');g.globalAlpha=1;}
      const sh=g.createLinearGradient(0,(top)*S,0,(top+.06)*S);sh.addColorStop(0,'#3a141055');sh.addColorStop(1,'#3a141000');g.fillStyle=sh;g.fillRect(0,0,S,S)}
    g.restore();
    // lashes and kajal
    g.lineCap='round';g.lineJoin='round';g.strokeStyle='#120706';const K=o.girl?.021+.03*f.kaj:.015;
    if(shut<.96){const top=ey-eh+2*eh*shut*.88,k=Math.sqrt(Math.max(0,1-Math.pow((top-ey)/eh,2)));const w0=ew*Math.max(.8,k)*1.03;
      g.lineWidth=K*S;g.beginPath();if(shut<.12)g.ellipse(x*S,ey*S,ew*1.02*S,eh*1.02*S,0,Math.PI*1.03,Math.PI*1.97);else{g.moveTo((x-w0)*S,(top+.012)*S);g.quadraticCurveTo(x*S,(top-.03)*S,(x+w0)*S,(top+.012)*S)}g.stroke();
      if(o.girl){const cx=x+s*ew*.98,cy=shut<.12?ey-eh*.16:top+.01;g.lineWidth=K*.9*S;g.beginPath();g.moveTo(cx*S,cy*S);g.quadraticCurveTo((cx+s*.03)*S,(cy-.012)*S,(cx+s*(.045+.035*f.kaj))*S,(cy-.05-.03*f.kaj)*S);g.stroke();
        }
      // the kajal being drawn: a bold line sweeping along the lid
    }else{g.lineWidth=(K+.006)*S;g.beginPath();if(H>lid*.9){g.moveTo((x-ew)*S,(ey+.045)*S);g.quadraticCurveTo(x*S,(ey-.12)*S,(x+ew)*S,(ey+.045)*S)}else{g.moveTo((x-ew)*S,(ey+.02)*S);g.quadraticCurveTo(x*S,(ey+.095)*S,(x+ew)*S,(ey+.02)*S)}g.stroke();if(o.girl){g.lineWidth=.014*S;g.beginPath();g.moveTo((x+s*ew)*S,(ey+.03)*S);g.lineTo((x+s*(ew+.04))*S,(ey+.0)*S);g.stroke()}}
    // brows: soft arches
    g.strokeStyle=o.girl?'#3a1c12':'#22120c';g.lineWidth=(o.girl?.017:.028)*S;const by=ey-eh-.062-f.brow*.03-(H>.5?.01:0);g.beginPath();g.moveTo((x-s*.062)*S,(by+.012-f.brow*.004)*S);g.quadraticCurveTo((x+s*.01)*S,(by-.026)*S,(x+s*.088)*S,(by+.012)*S);g.stroke()}
  // nose
  g.strokeStyle='#c0705044';g.lineWidth=.013*S;g.beginPath();g.arc(.5*S,.704*S,.016*S,.25,2.9);g.stroke();E(.496,.684,.009,.009,'#ffffffcc');
  if(o.girl){E(.541,.711,.0135,.0135,'#e9a92e');E(.537,.706,.005,.005,'#fff8d8')}
  // mouth
  const my=.82,op=clamp(f.open),sm=f.smile,ki=clamp(f.kiss);const lip=o.girl?'#e0304e':'#b5523f';
  if(op>.06){const w=lerp(.052,.092,sm)*(1-.35*ki),h=.02+.085*op;g.fillStyle='#6a0f1c';const mp=()=>{g.beginPath();g.moveTo((.5-w)*S,(my-.012)*S);g.quadraticCurveTo(.5*S,(my-.012+.018)*S,(.5+w)*S,(my-.012)*S);g.quadraticCurveTo((.5+w*.86)*S,(my+h)*S,.5*S,(my+h)*S);g.quadraticCurveTo((.5-w*.86)*S,(my+h)*S,(.5-w)*S,(my-.012)*S);g.closePath()};mp();g.fill();g.save();g.clip();E(.5,my-.012,w*.86,.022,'#fffdf8');E(.5,my+h+.004,w*.62,h*.5,'#ff7486');g.restore();mp();g.lineWidth=(o.girl?.013:.008)*S;g.strokeStyle=lip;g.stroke();if(o.girl)E(.5+w*.25,my+h-.001,w*.2,.0045,'#ffd9de')}
  else if(o.girl){// closed, glossy, heart-shaped lips
    const li=f.lip||0,w=(lerp(.062,.042,ki)+.012*sm)*(1+.75*li),h=lerp(.026,.036,ki)*(1+.75*li),u=.016*sm*(1-ki);g.fillStyle=lip;g.beginPath();g.moveTo((.5-w)*S,(my-u)*S);g.quadraticCurveTo((.5-w*.45)*S,(my-h*.95)*S,.5*S,(my-h*.4)*S);g.quadraticCurveTo((.5+w*.45)*S,(my-h*.95)*S,(.5+w)*S,(my-u)*S);g.quadraticCurveTo((.5+w*.5)*S,(my+h*1.25)*S,.5*S,(my+h*1.25)*S);g.quadraticCurveTo((.5-w*.5)*S,(my+h*1.25)*S,(.5-w)*S,(my-u)*S);g.fill();
    g.strokeStyle='#8d1230';g.lineWidth=.006*S;g.beginPath();g.moveTo((.5-w)*S,(my-u)*S);g.quadraticCurveTo(.5*S,(my+.014)*S,(.5+w)*S,(my-u)*S);g.stroke();E(.5+w*.18,my+h*.72,w*.3,.0062,'#ffe3e8');E(.5-w*.36,my-h*.4,w*.14,.0045,'#ffc3cd');
    if(f.gloss>0&&f.gloss<1){const gx=.5+w*(f.gloss*2-1)*.8,q=Math.sin(f.gloss*3.1416);g.save();g.globalAlpha=.95*q;E(gx,my+h*.45,w*.34,h*.42,'#fff4f2');g.restore()}
    if(f.shine>.02){const r=.055*f.shine,cx=.5+w*.75,cy=my-.02;g.fillStyle='#ffffff';g.beginPath();for(let i=0;i<8;i++){const a=i/8*6.2832-1.5708,q=i%2?r*.16:r;g.lineTo((cx+Math.cos(a)*q)*S,(cy+Math.sin(a)*q)*S)}g.fill()}}
  else{const w=.05+.012*sm;g.strokeStyle='#7a2c22';g.lineWidth=.014*S;g.beginPath();g.moveTo((.5-w)*S,(my-.008*sm)*S);g.quadraticCurveTo(.5*S,(my+.034*sm)*S,(.5+w)*S,(my-.008*sm)*S);g.stroke()}
  if(f.drool>.02){const L=.03+.13*f.drool,dx=.575,dy=my+.015;E(dx,dy+L*.4,.021,L*.55,'#7fd4f5');E(dx,dy+L*.86,.034,.036,'#7fd4f5');E(dx-.01,dy+L*.8,.011,.014,'#ffffff')}
  if(o.girl){E(.5,.385,.023,.023,'#c8102e');E(.494,.378,.007,.006,'#ff8a9a')}
}
// Rebuild a figure from thousands of tiny glossy cubes: every joint becomes a small grid, so it still moves like a doll.
const UB=new RoundedBoxGeometry(1,1,1,1,.13),_o=new THREE.Object3D(),_v=new THREE.Vector3(),_c=new THREE.Color();
const inside=(g,p)=>{const T=g.type;if(T==='SphereGeometry')return p.length()<=.5;if(T==='CapsuleGeometry'){const y=Math.max(0,Math.abs(p.y)-.5);return Math.hypot(p.x,y,p.z)<=.5}if(T==='ConeGeometry')return Math.abs(p.y)<=.5&&Math.hypot(p.x,p.z)<=.5*(.5-p.y);const r=g.userData.r??.12,q=[p.x,p.y,p.z].map(a=>Math.max(0,Math.abs(a)-.5+r));return Math.abs(p.x)<=.5&&Math.abs(p.y)<=.5&&Math.abs(p.z)<=.5&&Math.hypot(...q)<=r};
function voxelize(root,u,faceMesh,facePix){const VX=[],PB=new THREE.BoxGeometry(1,1,1);root.userData.near=d=>{const g=PB;if(VX[0].geometry!==g)VX.forEach(k=>k.geometry=g)};const groups=new Map();root.updateMatrixWorld(true);root.traverse(o=>{if(o.isMesh&&!o.isInstancedMesh){const a=groups.get(o.parent)||[];a.push(o);groups.set(o.parent,a)}});let F=null;
  const vm=new Map(),mk=m=>{if(!vm.has(m)){const k=m.clone();k.color.set('#ffffff');k.map=null;k.emissiveMap=null;k.emissiveIntensity=m===faceMesh.material[4]?0:Math.min(m.emissiveIntensity,.12);if(m===faceMesh.material[4]){k.roughness=.62;k.envMapIntensity=.25}k.userData.e=k.envMapIntensity;CTX.mats.push(k);vm.set(m,k)}return vm.get(m)};
  for(const[G,ms]of groups){const cell=new Map();for(const m of ms){const s=m.scale;s.set(Math.max(s.x,u*1.02),Math.max(s.y,u*(m.geometry.type==='CapsuleGeometry'?.6:1.02)),Math.max(s.z,u*1.02));m.updateMatrix();const inv=m.matrix.clone().invert();const b=new THREE.Box3();m.geometry.computeBoundingBox();b.copy(m.geometry.boundingBox).applyMatrix4(m.matrix);
      const R=k=>[Math.floor(b.min[k]/u),Math.ceil(b.max[k]/u)],[x0,x1]=R('x'),[y0,y1]=R('y'),[z0,z1]=R('z');for(let x=x0;x<=x1;x++)for(let y=y0;y<=y1;y++)for(let z=z0;z<=z1;z++){_v.set((x+.5)*u,(y+.5)*u,(z+.5)*u).applyMatrix4(inv);if(inside(m.geometry,_v))cell.set(x+','+y+','+z,m)}}
    const by=new Map();for(const[k,m]of cell){const[x,y,z]=k.split(',').map(Number);if(cell.has(x+1+','+y+','+z)&&cell.has(x-1+','+y+','+z)&&cell.has(x+','+(y+1)+','+z)&&cell.has(x+','+(y-1)+','+z)&&cell.has(x+','+y+','+(z+1))&&cell.has(x+','+y+','+(z-1)))continue;
      const front=m===faceMesh&&!cell.has(x+','+y+','+(z+1))&&z*u>.2;const mt=m===faceMesh?(front?m.material[4]:m.material[0]):m.material,head=m===faceMesh,key=front?'F':head?'S':mt.uuid;if(!by.has(key))by.set(key,{mt,a:[],front,head});by.get(key).a.push([x,y,z])}
    for(const m of ms)G.remove(m);
    // the head is lit as ONE smooth rounded form, so the tiny steps on cheeks and chin never show as lines
    const hc=[...by.values()].filter(q=>q.head).flatMap(q=>q.a),ext=i=>[Math.min(...hc.map(p=>p[i])),Math.max(...hc.map(p=>p[i]))+1];
    const skin=()=>{const m=mk(faceMesh.material[4]);if(!m.userData.round){const E=[0,1,2].map(ext),ctr=E.map(([a,b])=>((a+b)/2*u).toFixed(5)),rad=E.map(([a,b])=>((b-a)/2*u).toFixed(5));m.userData.round=1;m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <beginnormal_vertex>',`#include <beginnormal_vertex>\n{vec3 q=(instanceMatrix[3].xyz-vec3(${ctr}))/vec3(${rad});objectNormal=normalize(q*q*q*vec3(.9,.8,1.)+vec3(0.,0.,.02))/${(1/u).toFixed(4)};}`)}}return m};
    for(const{mt,a,front,head}of by.values()){const k=new THREE.InstancedMesh(UB,head?skin():mk(mt),a.length);k.frustumCulled=false;k.castShadow=k.receiveShadow=true;a.forEach(([x,y,z],i)=>{_o.position.set((x+.5)*u,(y+.5)*u,(z+.5)*u);_o.rotation.set(0,0,0);_o.scale.setScalar(u*1.01);_o.updateMatrix();k.setMatrixAt(i,_o.matrix);const h=Math.abs(Math.sin(x*12.9+y*78.2+z*37.7)*43758.5)%1;k.setColorAt(i,_c.copy(mt.color).multiplyScalar(head?1:.93+h*.14))});G.add(k);VX.push(k);if(front)F={k,a}}}
  return px=>{if(!F)return;const{k,a}=F;a.forEach(([x,y],i)=>{const[r,g,b]=px(((x+.5)*u)/.78+.5,1-((y+.5)*u-facePix)/.72-.5);k.setColorAt(i,_c.setRGB(r/255,g/255,b/255,THREE.SRGBColorSpace))});k.instanceColor.needsUpdate=true}}
RB0.userData.r=.16;RH0.userData.r=.26;
export function chibi(o={}){o={skin:'#f7cdab',hair:'#1c0f0d',top:'#c2185b',low:'#c2185b',trim:'#f0b13a',...o};const K=!!o.block,Mi=!!o.mid,RB=K?KB:Mi?MB:RB0,RH=K?KB:Mi?MH:RH0,BALL=K?KB:Mi?MD:BALL0,CAP=K?KC:Mi?MC:CAP0;const root=new THREE.Group(),girl=!!o.girl;
  const GM={},m=(c,k={})=>{const id=c+JSON.stringify(k);return GM[id]||(GM[id]=gloss({color:c,roughness:.55,clearcoat:.25,envMapIntensity:.32,...k}))};
  const skin=gloss({color:o.skin,emissive:o.skin,emissiveIntensity:.1,roughness:.36,clearcoat:.85,clearcoatRoughness:.22,envMapIntensity:.42}),gold=gloss({color:'#ffb52e',metalness:.65,roughness:.22,envMapIntensity:1.5,emissive:'#7a3c00',emissiveIntensity:.35}),hair=gloss({color:o.hair,roughness:.38,clearcoat:.45,clearcoatRoughness:.3,envMapIntensity:.32});
  const cloth=m(o.low),blouse=m(o.top===o.low?o.low:o.top),trim=gloss({color:o.trim,metalness:.35,roughness:.3,envMapIntensity:.9,emissive:o.trim,emissiveIntensity:.12});
  const A=(p,geo,w,h,d,mt,x,y,z,r)=>{const k=new THREE.Mesh(geo,mt);k.scale.set(w,h,d);k.position.set(x,y,z);if(r)k.rotation.set(...r);k.castShadow=k.receiveShadow=true;p.add(k);return k},bx=(p,...a)=>A(p,RB,...a),bl=(p,r,...a)=>A(p,BALL,r,r,r,...a),G=(p,x,y,z)=>{const g=new THREE.Group();g.position.set(x,y,z);p.add(g);return g};
  const hip=G(root,0,.42,0),body=G(hip,0,0,0);
  // torso
  bx(body,.4,.42,.27,blouse,0,.21,0);
  if(girl){bx(body,.13,.6,.3,cloth,.0,.23,0,[0,0,.72]);bx(body,.03,.62,.305,trim,.065,.26,0,[0,0,.72]);for(let i=0;i<7;i++){const a=(i-3)*.3;bl(body,.042,gold,Math.sin(a)*.13,.35-Math.cos(a)*.075,.14)}bl(body,.07,gold,0,.255,.15);bx(body,.43,.05,.29,trim,0,.02,0)}
  else{bx(body,.42,.3,.29,blouse,0,-.06,0);bx(body,.05,.34,.02,trim,0,.2,.14);for(const s of[-1,1]){bx(body,.1,.44,.04,m(o.stole),s*.13,.22,.145);bx(body,.102,.05,.045,m('#fff4e0'),s*.13,.06,.147);bx(body,.102,.03,.045,m('#fff4e0'),s*.13,.13,.147);bx(body,.11,.06,.32,m(o.stole),s*.13,.42,0)}}
  // legs, feet, skirt
  const legs=[-1,1].map(s=>{const h=G(hip,s*.1,0,0);bx(h,.17,.36,.19,girl?skin:m(o.low),0,-.17,0);const ft=bx(h,.17,.09,.25,girl?skin:m(o.shoe||'#5a2c1a'),0,-.375,.04);if(girl){bx(h,.178,.035,.258,m('#c8102e'),0,-.405,.04);bx(h,.19,.035,.21,gold,0,-.3,0)}return h});
  let skirt=null,rows=[];if(girl){skirt=G(hip,0,.02,0);for(let i=0;i<5;i++){const q=G(skirt,0,-.04-i*.078,0);bx(q,.42+i*.05,.1,.3+i*.05,i===4?trim:cloth,0,0,0);rows.push(q)};for(let i=0;i<5;i++)bx(skirt,.035,.32,.02,cloth,(i-2)*.05,-.18,.2+.0,[-.18,0,0])}
  // arms
  const arms=[-1,1].map(s=>{const h=G(body,s*.235,.36,0);bx(h,.14,.22,.15,blouse,0,-.08,0);if(girl)bx(h,.145,.03,.155,trim,0,-.18,0);const e=G(h,0,-.2,0);bx(e,.115,.2,.12,skin,0,-.07,0);if(girl)for(let i=0;i<3;i++)bx(e,.135,.022,.14,i%2?m('#e5203f'):gold,0,-.09-i*.03,0);else bx(e,.13,.09,.135,blouse,0,-.0,0);const hd=bl(e,.135,skin,0,-.21,0);return{h,e,hd}});
  // head
  const neck=G(body,0,.42,0);bx(neck,.13,.1,.13,skin,0,.01,0);const head=G(neck,0,.03,0),HY=.36;const cv=document.createElement('canvas');cv.width=cv.height=SZ;const g=cv.getContext('2d'),tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=4;
  const fm=gloss({map:tx,emissive:'#ffffff',emissiveMap:tx,emissiveIntensity:.1,roughness:.34,clearcoat:.85,clearcoatRoughness:.2,envMapIntensity:.42});const hk=new THREE.Mesh(RH,[skin,skin,skin,skin,fm,skin]);hk.scale.set(.78,.72,.68);hk.position.y=HY;hk.castShadow=true;head.add(hk);
  const H=(w,h,d,x,y,z,r,geo=RB)=>A(head,geo,w,h,d,hair,x,y,z,r);
  if(girl){H(.86,.56,.7,0,HY+.13,-.07,null,RH);H(.86,.62,.4,0,HY-.02,-.23,null,RH);
    // side-parted fringe that frames the face
    if(K){const shine=gloss({color:'#8a5a48',roughness:.25,envMapIntensity:.9});const R=rng(4),shade=[.8,1,1.25].map(k=>{const q=hair.clone();q.color.multiplyScalar(k);q.emissive=new THREE.Color('#2a1410');q.emissiveIntensity=k*.25;return q}),S=(w,h,d,x,y,z)=>A(head,RB,w,h,d,shade[(R()*3)|0],x,y,z);
      for(let i=0;i<9;i++){const x=(i-4)*.092,a=Math.abs(i-3.4);S(.092,.13+a*.052,.09,x,HY+.36-(.13+a*.052)/2,.36);if(i%4!==2)A(head,KB,.07,.026,.01,shine,x,HY+.285-Math.abs(i-4)*.008,.407)}
      for(const s of[-1,1])for(let i=0;i<4;i++)S(.075,.62-i*.03+R()*.1+(i>1?.1:0),.12,s*.425,HY+.03,.3-i*.13);
      for(let i=0;i<9;i++)S(.094,.9+R()*.1,.09,(i-4)*.094,HY-.12,-.44)}else{
    const Q=(w,l,d,x,y,z,r)=>A(head,CAP,w,l/2,d,hair,x,y,z,r);
    Q(.2,.62,.16,.2,HY+.27,.3,[0,0,1.13]);Q(.2,.46,.16,-.24,HY+.265,.3,[0,0,-1.0]);Q(.15,.34,.14,.355,HY+.12,.29,[0,0,.42]);Q(.14,.32,.14,-.365,HY+.1,.29,[0,0,-.38]);
    for(const s of[-1,1]){Q(.1,.42,.15,s*.41,HY-.1,.2,[0,0,s*.04]);Q(.07,.22,.1,s*.395,HY-.34,.21,[0,0,-s*.3])}
    }
    if(K){// a low side bun of stacked blocks, wrapped in jasmine and one hibiscus
      const b=G(head,.2,HY+.42,-.14);A(b,KB,.4,.12,.36,hair,0,.0,0);A(b,KB,.33,.1,.3,hair,0,.1,0);A(b,KB,.2,.06,.19,hair,0,.17,0);
      const w=m('#fffaf0',{roughness:.6,emissive:'#fff2dc',emissiveIntensity:.25});for(let i=0;i<16;i++){const a=i/16*Math.PI*2;A(b,KB,.085,.085,.085,w,Math.cos(a)*.25,-.0+(i%2)*.035,Math.sin(a)*.23,[0,a,0])}
      const f=G(head,-.33,HY+.3,.34),r=m('#e8203a'),y=m('#ffc52e');for(const[x,yy]of[[-.07,0],[.07,0],[0,.07],[0,-.07]])A(f,KB,.085,.085,.05,r,x,yy,0);A(f,KB,.06,.06,.08,y,0,0,.02)}else{
    const bun=G(head,0,HY+.43,-.14);A(bun,BALL,.4,.36,.38,hair,0,.09,0);for(let i=0;i<13;i++){const a=i/13*Math.PI*2;bl(bun,.12,m(i%4===0?'#ff8a1f':'#fffaf0',{roughness:.6}),Math.cos(a)*.25,.0-Math.sin(a)*.03,Math.sin(a)*.22)}
    }
    // tikka, jhumka
    bx(head,.02,.15,.025,gold,-.02,HY+.3,.385,[-.2,0,0]);bl(head,.07,gold,-.02,HY+.205,.38);bl(head,.034,m('#e5203f'),-.02,HY+.205,.412);
    for(const s of[-1,1]){bl(head,.06,gold,s*.44,HY-.13,.12);A(head,K?KB:new THREE.ConeGeometry(.5,1,14),.12,.11,.12,gold,s*.445,HY-.225,.12);for(let i=0;i<3;i++)bl(head,.026,m('#e5203f'),s*.445+(i-1)*.035,HY-.295,.12)}}
  else{H(.85,.5,.72,0,HY+.17,-.05,null,RH);H(.84,.34,.4,0,HY+.02,-.2,null,RH);const R=rng(8);for(let i=0;i<7;i++)H(.17,.2,.14,(i-3)*.115,HY+.29+((i*7)%3)*.02,.31,[.15,0,(R()-.5)*.9]);for(let i=0;i<5;i++)H(.2,.16,.24,(i-2)*.14,HY+.42,.02+R()*.1,[R()*.5-.6,0,(R()-.5)*.7]);for(const s of[-1,1])H(.08,.2,.2,s*.4,HY+.08,.14);for(const s of[-1,1])bl(head,.13,skin,s*.4,HY-.06,.02)}
  // flowing end of the saree / gamucha
  const cl=[];{let p=G(body,girl?-.13:.0,.38,-.15);if(girl)for(let i=0;i<8;i++){const q=G(p,0,i?-.105:0,0);bx(q,.24,.125,.028,i>5?trim:cloth,0,-.05,0);cl.push(q);p=q}}
  let key='',paint=null;const lo2=document.createElement('canvas');
  if(o.vox){paint=voxelize(root,o.vox,hk,HY);lo2.width=Math.round(.78/o.vox);lo2.height=Math.round(.72/o.vox)}
  root.userData.pose=(t,p={})=>{const s=o.seed||1,br=Math.sin(t*2.1+s);body.scale.set(1-br*.004,1+br*.012,1);hip.position.y=.42;const w=p.walk;let sw=0;
    if(w!=null){const a=p.amp??1;sw=Math.sin(w)*a;legs.forEach((L,i)=>{L.rotation.x=-Math.sin(w)*(i?-1:1)*(girl?.5:.75)*a});hip.position.y+=Math.abs(Math.cos(w))*.05*a}else legs.forEach(L=>L.rotation.x=0);
    const q=clamp(p.sit||0);if(q){legs.forEach((L,i)=>L.rotation.x=lerp(L.rotation.x,-1.35+Math.sin(t*3+i*2)*.12,q))}
    if(skirt){skirt.rotation.x=-.95*q;const tw=p.twirl||0;rows.forEach((r,i)=>{r.scale.x=1+tw*.13*i;r.scale.z=1+tw*.2*i;r.position.y=(-.04-i*.078)*(1-tw*.22)});skirt.rotation.z=Math.sin(w||0)*.05*(p.amp??1)}
    if(p.crouch)hip.position.y-=.16*p.crouch;
    body.rotation.x=(p.lean||0)+Math.sin(t*1.3+s)*.012;body.rotation.z=(p.side||0);head.rotation.y=(p.headY||0)+Math.sin(t*.8+s*2)*.04;head.rotation.x=(p.headX||0)+br*.012;head.rotation.z=(p.tilt||0)+Math.sin(t*1.1+s)*.025;
    arms.forEach((A,i)=>{const a=i?p.armR:p.armL,k=i?1:-1;if(a)A.h.rotation.set(a[0],a[3]||0,a[1]*k),A.e.rotation.x=-(a[2]||0);else A.h.rotation.set(sw*(i?1:-1)*.6,0,k*.16+br*.015*k),A.e.rotation.x=-.2-Math.abs(sw)*.3});
    const W=p.wind??.35;cl.forEach((c,i)=>{c.rotation.x=(i?0:.25)+W*(i<3?.36:.07)+Math.sin(t*4.4-i*.7)*.13*(.3+W);c.rotation.z=Math.sin(t*2.7-i*.5)*.07*(1+W)});
    // face
    const f={...FACE0,...(p.f||{})};const b=((t*.29+s*.41)%1);const bk=b>.955&&!p.noBlink?Math.sin((b-.955)/.045*Math.PI):0;f.lidL=Math.max(f.lidL,bk);f.lidR=Math.max(f.lidR,bk);
    const k=Object.values(f).map(v=>Math.round(v*40)).join();if(k!==key){key=k;drawFace(g,o,f);if(K)pixelate(g);if(paint){const q=lo2.getContext('2d',{willReadFrequently:true});q.imageSmoothingQuality='high';q.drawImage(cv,0,0,lo2.width,lo2.height);const D=q.getImageData(0,0,lo2.width,lo2.height).data,w=lo2.width,h=lo2.height;paint((a,b)=>{const i=(clamp(Math.floor(b*h),0,h-1)*w+clamp(Math.floor(a*w),0,w-1))*4;return[D[i],D[i+1],D[i+2]]})}else tx.needsUpdate=true}};
  root.userData.parts={head,body,hip,arms,skirt,G,bl,bx,gold,cloth,blouse,HY};root.userData.pose(0);return root}
