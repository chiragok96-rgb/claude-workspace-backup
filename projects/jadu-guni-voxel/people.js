// Clean block people, like good vinyl toys: a few big smooth blocks, one sharp drawn face. No small cubes anywhere.
import {THREE,RoundedBoxGeometry,CTX,mat,gloss,clamp,lerp,ss} from './vox.js';
const PI=Math.PI,B1=new RoundedBoxGeometry(1,1,1,3,.05),B2=new RoundedBoxGeometry(1,1,1,3,.09);
export const F0={gx:0,gy:0,lidL:0,lidR:0,happy:0,open:0,smile:.7,kiss:0,kaj:0,blush:1,brow:0,sad:0,heart:0,gloss:0,pup:1,spell:0};
const SZ=768;
function draw(g,o,f){const S=SZ/100,girl=o.girl;g.setTransform(S,0,0,S,0,0);g.globalAlpha=1;g.fillStyle=o.skin;g.fillRect(0,0,100,100);
  const R=(c,x,y,w,h,r=0)=>{g.fillStyle=c;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()},E=(c,x,y,a,b)=>{g.fillStyle=c;g.beginPath();g.ellipse(x,y,a,b,0,0,7);g.fill()},P=(c,w,fn)=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.beginPath();fn();g.stroke()};
  let q=g.createLinearGradient(0,60,0,100);q.addColorStop(0,'#c0603000');q.addColorStop(1,'#c060302e');g.fillStyle=q;g.fillRect(0,0,100,100);
  // cheeks
  for(const s of[-1,1]){q=g.createRadialGradient(50+s*31,71,1,50+s*31,71,12);q.addColorStop(0,girl?'#ff5a6acc':'#e8603a66');q.addColorStop(.55,girl?'#ff5a6a77':'#e8603a33');q.addColorStop(1,'#ff5a6a00');g.globalAlpha=Math.min(1,.62*f.blush);g.fillStyle=q;g.fillRect(0,0,100,100);g.globalAlpha=1}
  const zz=1+.24*(f.spell||0),ew=(girl?22:19)*zz,eh=(girl?27:23)*zz,ey=51,ink='#1c0d0a';
  for(const s of[-1,1]){const cx=50+s*(girl?20.5:20),x=cx-ew/2,y=ey-eh/2,lid=clamp(s<0?f.lidL:f.lidR),H=clamp(f.happy),sh=Math.max(lid,H);
    if(sh<.9){const top=y+eh*.92*sh;g.save();g.beginPath();g.rect(0,top,100,100);g.clip();g.beginPath();g.roundRect(x,y,ew,eh,7.5);g.clip();R('#fffdf8',x,y,ew,eh);
      const iw=ew*.74,ih=eh*.86,ix=cx+f.gx*ew*.15-iw/2-s*.6,iy=ey+f.gy*3-ih/2+1.2;
      if(f.heart>.5){const r=8.2,hx=cx,hy=ey-1.5;g.fillStyle='#ee1f45';g.beginPath();g.moveTo(hx,hy+r*1.15);g.bezierCurveTo(hx-r*1.75,hy-r*.05,hx-r*1.05,hy-r*1.35,hx,hy-r*.45);g.bezierCurveTo(hx+r*1.05,hy-r*1.35,hx+r*1.75,hy-r*.05,hx,hy+r*1.15);g.fill();E('#ffd0d8',hx-3.6,hy-3.2,1.5,1.2)}
      else{q=g.createLinearGradient(0,iy,0,iy+ih);q.addColorStop(0,'#1a0906');q.addColorStop(.45,o.i1);q.addColorStop(1,o.i2);g.fillStyle=q;g.beginPath();g.roundRect(ix,iy,iw,ih,6);g.fill();if(f.spell>.01){const cy=iy+ih*.47;g.globalAlpha=clamp(f.spell);const q2=g.createLinearGradient(0,iy,0,iy+ih);q2.addColorStop(0,'#2a0e06');q2.addColorStop(.5,'#8a3c10');q2.addColorStop(1,'#ffb52e');g.fillStyle=q2;g.beginPath();g.roundRect(ix,iy,iw,ih,6);g.fill();g.strokeStyle='#ffd257';g.lineWidth=1.3;g.beginPath();g.roundRect(ix+iw*.13,iy+ih*.13,iw*.74,ih*.68,5);g.stroke();g.globalAlpha=1}R('#0c0403',ix+iw*(.5-.25*f.pup),iy+ih*.2,iw*.5*f.pup,ih*.5,3.6);R('#ffffff',ix+iw*.1,iy+ih*.11,iw*.36,ih*.27,1.9);R('#ffffff',ix+iw*.66,iy+ih*.63,iw*.18,ih*.13,1.1)}
      q=g.createLinearGradient(0,top,0,top+6);q.addColorStop(0,'#30100a66');q.addColorStop(1,'#30100a00');g.fillStyle=q;g.fillRect(x,top,ew,6);g.restore();
      const k=girl?2.4+3.4*f.kaj:2;P(ink,k,()=>{if(sh<.06){g.moveTo(x-.3,y+7.5);g.quadraticCurveTo(x,y-.4,x+7.5,y-.4);g.lineTo(x+ew-7.5,y-.4);g.quadraticCurveTo(x+ew,y-.4,x+ew+.3,y+7.5)}else{g.moveTo(x-.5,top+1);g.quadraticCurveTo(cx,top-2,x+ew+.5,top+1)}});
      if(girl){const lx=cx+s*(ew/2),ly=sh<.06?y+5:top+1;P(ink,k*.95,()=>{g.moveTo(lx,ly);g.quadraticCurveTo(lx+s*3,ly-.6,lx+s*(4.6+3*f.kaj),ly-4.4-2.4*f.kaj)});if(f.kaj>.05)P(ink,1.2+1.8*f.kaj,()=>{g.moveTo(x+3,y+eh-.6);g.quadraticCurveTo(cx,y+eh+1.6,x+ew-3,y+eh-.6)})}}
    else P(ink,girl?3:2.7,()=>{if(H>=lid){g.moveTo(x+1.5,ey+4);g.quadraticCurveTo(cx,ey-8.5,x+ew-1.5,ey+4)}else{g.moveTo(x+1,ey+2);g.quadraticCurveTo(cx,ey+8,x+ew-1,ey+2);if(girl){g.moveTo(cx+s*ew/2,ey+2.5);g.lineTo(cx+s*(ew/2+4),ey-.5)}}});
    const by=y-6.4-f.brow*3-(H>.5?1:0);P(girl?'#4a2418':'#24130d',girl?1.9:3,()=>{g.moveTo(cx-s*8,by+1.6-f.sad*3.4);g.quadraticCurveTo(cx+s*1,by-2.2,cx+s*9.5,by+1.4+f.sad*1.6)})}
  P('#b5603c88',1.6,()=>{g.moveTo(48.4,69.6);g.quadraticCurveTo(50,71,51.6,69.6)});if(girl){E('#f0a828',54.6,69.4,1.35,1.35);E('#fff6d0',54.2,69,.5,.5)}
  const my=80.5,op=clamp(f.open),lip=girl?'#d81f42':'#a8483a';
  if(f.spell>.5){E(lip,50,my+1.4,3.9,4.3);E('#5e0c18',50,my+1.5,2.6,3.0)}
  else if(op>.06){const w=7+3.2*f.smile,h=2.5+8.5*op;const M=()=>{g.beginPath();g.moveTo(50-w,my-1.6);g.quadraticCurveTo(50,my+.4,50+w,my-1.6);g.quadraticCurveTo(50+w*.9,my+h,50,my+h);g.quadraticCurveTo(50-w*.9,my+h,50-w,my-1.6)};M();g.fillStyle='#5e0c18';g.fill();g.save();M();g.clip();R('#fffdf8',50-w,my-3,w*2,4,1);E('#ff6f82',50,my+h+1,w*.6,h*.45);g.restore();M();g.strokeStyle=lip;g.lineWidth=girl?1.5:1;g.stroke()}
  else if(girl){const w=lerp(6.6,4.6,f.kiss),h=lerp(2.6,3.6,f.kiss),u=1.6*(1-f.kiss);g.fillStyle=lip;g.beginPath();g.moveTo(50-w,my-u);g.quadraticCurveTo(50-w*.45,my-h,50,my-h*.35);g.quadraticCurveTo(50+w*.45,my-h,50+w,my-u);g.quadraticCurveTo(50+w*.45,my+h*1.2,50,my+h*1.2);g.quadraticCurveTo(50-w*.45,my+h*1.2,50-w,my-u);g.fill();P('#8a0f2a',.8,()=>{g.moveTo(50-w,my-u);g.quadraticCurveTo(50,my+1.6,50+w,my-u)});g.globalAlpha=.75;E('#ffe6ea',50+1.4,my+h*.62,w*.3,.55);g.globalAlpha=1;
    if(f.gloss>0&&f.gloss<1){g.globalAlpha=Math.sin(f.gloss*PI);E('#ffffff',50+w*(f.gloss*2-1)*.75,my+h*.35,1.9,1.1);g.globalAlpha=1}}
  else P('#7a2c22',1.9,()=>{g.moveTo(44.5,my-.8*f.smile);g.quadraticCurveTo(50,my+3.4*f.smile,55.5,my-.8*f.smile)});
  if(girl){E('#c8102e',50,31.5,2.5,2.5);E('#ff8a9a',49.4,30.9,.8,.7)}}
export function person(o={}){const girl=!!o.girl,root=new THREE.Group(),C={},m=(c,k={})=>C[c]||(C[c]=mat({color:c,roughness:.62,...k}));
  const skin=m(o.skin,{roughness:.55}),gold=gloss({color:'#ffb93a',metalness:.6,roughness:.28,envMapIntensity:1.2,emissive:'#7a3c00',emissiveIntensity:.3}),hair=gloss({color:o.hair,roughness:.5,clearcoat:.25,envMapIntensity:.35});
  const A=(p,w,h,d,mt,x,y,z,r,geo)=>{const k=new THREE.Mesh(geo||(Math.min(w,h,d)>.07?B1:B1),mt);k.scale.set(w,h,d);k.position.set(x,y,z);if(r)k.rotation.set(...r);k.castShadow=k.receiveShadow=true;p.add(k);return k},G=(p,x,y,z)=>{const g=new THREE.Group();g.position.set(x,y,z);p.add(g);return g};
  const top=m(o.top),low=m(o.low),trim=m(o.trim,{emissive:o.trim,emissiveIntensity:.12});const hip=G(root,0,.56,0),body=G(hip,0,0,0);
  A(body,.4,.5,.25,top,0,.25,0);const legs=[-1,1].map(s=>{const h=G(hip,s*.105,0,0);A(h,.185,.46,.2,girl?skin:low,0,-.24,0);A(h,.195,.1,.28,girl?skin:m(o.shoe||'#5a2c1a'),0,-.51,.035);if(girl){A(h,.2,.03,.285,m('#c8102e'),0,-.545,.036);A(h,.205,.035,.215,gold,0,-.4,0)}return h});
  let skirt=null,panels=[];
  if(girl){skirt=G(hip,0,.03,0);A(skirt,.43,.16,.28,low,0,-.05,0);A(skirt,.49,.18,.33,low,0,-.19,0);A(skirt,.55,.14,.38,low,0,-.33,0);A(skirt,.565,.05,.395,trim,0,-.415,0);A(skirt,.16,.4,.03,m(o.pleat),0,-.2,.185,[-.13,0,0]);A(body,.43,.055,.28,trim,0,.02,0);
    A(body,.17,.6,.03,low,.0,.27,.135,[0,0,.62]);A(body,.03,.6,.035,trim,.085,.31,.137,[0,0,.62]);A(body,.17,.6,.03,low,0,.27,-.135,[0,0,-.62]);for(let i=0;i<5;i++)A(body,.045,.045,.03,gold,(i-2)*.055,.44-(2-Math.abs(i-2))*.028,.142)}
  else{A(body,.42,.26,.27,top,0,-.06,0);A(body,.05,.3,.02,trim,0,.33,.128);for(const s of[-1,1]){A(body,.1,.5,.035,m(o.stole),s*.13,.24,.14);A(body,.102,.045,.04,m('#fff4e0'),s*.13,.07,.142);A(body,.11,.05,.29,m(o.stole),s*.13,.5,0)}}
  const arms=[-1,1].map(s=>{const h=G(body,s*.262,.45,0);A(h,.135,.26,.16,top,0,-.09,0);if(girl)A(h,.142,.035,.167,trim,0,-.205,0);const e=G(h,0,-.22,0);A(e,.115,.27,.135,girl?skin:top,0,-.1,0);if(girl)for(let i=0;i<3;i++)A(e,.13,.026,.15,i%2?m('#e5203f'):gold,0,-.13-i*.034,0);else A(e,.13,.04,.15,trim,0,-.215,0);const hd=A(e,.125,.12,.145,skin,0,-.285,0);return{h,e,hd}});
  const neck=G(body,0,.5,0);A(neck,.14,.08,.14,skin,0,.02,0);const head=G(neck,0,.05,0),HY=.36;
  const cv=document.createElement('canvas');cv.width=cv.height=SZ;const g=cv.getContext('2d'),tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;tx.generateMipmaps=true;tx.minFilter=THREE.LinearMipmapLinearFilter;
  const fm=mat({map:tx,roughness:.55}),W=.76,HH=.72,DD=.66;A(head,W,HH,DD,skin,0,HY,0,null,B2);
  // the face is one flat, sharp picture just in front of the head
  {const s=new THREE.Shape(),w=W/2-.03,h=HH/2-.03,r=.035;s.moveTo(-w+r,-h);s.lineTo(w-r,-h);s.quadraticCurveTo(w,-h,w,-h+r);s.lineTo(w,h-r);s.quadraticCurveTo(w,h,w-r,h);s.lineTo(-w+r,h);s.quadraticCurveTo(-w,h,-w,h-r);s.lineTo(-w,-h+r);s.quadraticCurveTo(-w,-h,-w+r,-h);const q=new THREE.ShapeGeometry(s,6),P=q.attributes.position,U=q.attributes.uv;for(let i=0;i<P.count;i++)U.setXY(i,P.getX(i)/W+.5,P.getY(i)/HH+.5);const k=new THREE.Mesh(q,fm);k.position.set(0,HY,DD/2+.002);k.receiveShadow=true;head.add(k)}
  const H=(w,h,d,x,y,z,r)=>A(head,w,h,d,hair,x,HY+y,z,r);
  if(girl){H(.84,.2,.76,0,.335,-.01);H(.84,.74,.26,0,.0,-.27);for(const s of[-1,1]){H(.085,.5,.42,s*.395,.14,-.07);H(.075,.62,.13,s*.4,-.06,.27)}
    // centre parting: two smooth panels
    for(const s of[-1,1]){H(.4,.12,.08,s*.21,.27,.345,[0,0,-s*.24]);H(.17,.2,.075,s*.325,.19,.34,[0,0,-s*.12])}
    H(.4,.24,.36,0,.52,-.16);H(.28,.1,.26,0,.67,-.16);const fl=m('#fffaf0',{emissive:'#fff2dc',emissiveIntensity:.18}),fo=m('#ff8a1f');for(let i=0;i<14;i++){const a=i/14*PI*2;A(head,.1,.1,.1,i%5===2?fo:fl,Math.cos(a)*.25,HY+.445,-.16+Math.sin(a)*.23,[0,-a,0])}
    A(head,.026,.13,.025,gold,0,HY+.29,.395);A(head,.075,.075,.03,gold,0,HY+.2,.375,[0,0,PI/4]);A(head,.035,.035,.03,m('#e5203f'),0,HY+.2,.387,[0,0,PI/4]);
    for(const s of[-1,1]){A(head,.05,.05,.05,gold,s*.45,HY-.13,.2);A(head,.09,.09,.09,gold,s*.45,HY-.21,.2);A(head,.1,.03,.1,m('#e5203f'),s*.45,HY-.265,.2)}}
  else{H(.82,.22,.74,0,.33,-.01);H(.82,.5,.28,0,.11,-.24);for(const s of[-1,1]){H(.07,.24,.34,s*.39,.17,.06);A(head,.06,.13,.12,skin,s*.4,HY-.04,.02)}H(.3,.17,.1,-.25,.26,.34);H(.28,.13,.1,.03,.285,.345);H(.24,.2,.1,.285,.245,.34);H(.5,.1,.5,-.08,.46,.0)}
  const cl=[];if(girl){let p=G(body,-.1,.46,-.14);for(let i=0;i<5;i++){const q=G(p,0,i?-.17:0,0);A(q,.24,.185,.03,i===4?trim:low,0,-.085,0);cl.push(q);p=q}}
  let key='';root.userData.pose=(t,p={})=>{const s=o.seed||1,br=Math.sin(t*2.1+s);hip.position.y=.56;const w=p.walk;let sw=0;if(w!=null){const a=p.amp??1;sw=Math.sin(w)*a;legs.forEach((L,i)=>L.rotation.x=-Math.sin(w)*(i?-1:1)*(girl?.45:.7)*a);hip.position.y+=Math.abs(Math.cos(w))*.045*a}else legs.forEach(L=>L.rotation.x=0);
    const q=clamp(p.sit||0);if(q){legs.forEach((L,i)=>L.rotation.x=lerp(L.rotation.x,-1.45,q));hip.position.y-=.42*q}const kn=clamp(p.kneel||0);if(kn){hip.position.y-=.3*kn;legs[0].rotation.x=-1.4*kn;legs[1].rotation.x=.9*kn}if(p.crouch)hip.position.y-=.16*p.crouch;
    if(skirt){skirt.rotation.x=-.9*q;const tw=p.twirl||0;skirt.scale.set(1+tw*.35,1-tw*.12,1+tw*.45);skirt.rotation.z=Math.sin(w||0)*.05*(p.amp??1)}
    body.rotation.x=(p.lean||0)+Math.sin(t*1.3+s)*.012;body.rotation.z=p.side||0;body.rotation.y=p.turn||0;head.rotation.set((p.headX||0)+br*.012,(p.headY||0)+Math.sin(t*.8+s*2)*.03,(p.tilt||0)+Math.sin(t*1.1+s)*.02);
    arms.forEach((A,i)=>{const a=i?p.armR:p.armL,k=i?1:-1;if(a){A.h.rotation.set(a[0],a[3]||0,a[1]*k);A.e.rotation.x=-(a[2]||0)}else{A.h.rotation.set(sw*(i?1:-1)*.6,0,k*.1+br*.012*k);A.e.rotation.x=-.15-Math.abs(sw)*.3}});
    const V=p.wind??.35;cl.forEach((c,i)=>{c.rotation.x=(i?0:.2)+V*(i<2?.4:.1)+Math.sin(t*4.2-i*.8)*.13*(.3+V);c.rotation.z=Math.sin(t*2.7-i*.5)*.07*(1+V)});
    const f={...F0,...(p.f||{})},b=(t*.29+s*.41)%1,bk=b>.955&&!p.noBlink?Math.sin((b-.955)/.045*PI):0;f.lidL=Math.max(f.lidL,f.spell>.3?0:bk);f.lidR=Math.max(f.lidR,f.spell>.3?0:bk);const k=Object.values(f).map(v=>Math.round(v*40)).join();if(k!==key){key=k;draw(g,o,f);tx.needsUpdate=true}};
  root.userData.parts={head,body,hip,arms,HY};root.userData.pose(0);return root}
export const HER=(o={})=>person({girl:1,seed:2,skin:'#f6c49c',hair:'#22120f',top:'#a81048',low:'#d81b5c',pleat:'#e8386f',trim:'#f5b83c',i1:'#5a2412',i2:'#c87430',...o});
export const HIM=(o={})=>person({seed:5,skin:'#cf8f62',hair:'#1a100d',top:'#0f8f86',low:'#f2e6cf',trim:'#f5b83c',stole:'#c8202f',i1:'#34180c',i2:'#8a5430',...o});
