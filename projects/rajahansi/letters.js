// Clean vector letters: real font outlines, extruded, with a fine bevel. No pixels. Each letter is one solid piece that stands up when sung.
import {THREE,mat,clamp,lerp} from './vox.js';import opentype from '/node_modules/three/examples/jsm/libs/opentype.module.js';
const PI=Math.PI;export const FT={};for(const k of ['en','it'])FT[k]=opentype.parse(await (await fetch('/fonts/'+k+'.ttf')).arrayBuffer());
export const shapes=(ft,ch)=>{const g=ft.charToGlyph(ch),p=new THREE.ShapePath(),k=1/ft.unitsPerEm;for(const c of g.path.commands){if(c.type==='M')p.moveTo(c.x*k,c.y*k);else if(c.type==='L')p.lineTo(c.x*k,c.y*k);else if(c.type==='Q')p.quadraticCurveTo(c.x1*k,c.y1*k,c.x*k,c.y*k);else if(c.type==='C')p.bezierCurveTo(c.x1*k,c.y1*k,c.x2*k,c.y2*k,c.x*k,c.y*k)}
  // group contours: a contour inside another one is its hole
  const S=p.subPaths.map(q=>q.getPoints(10)).filter(q=>q.length>3),ar=S.map(q=>Math.abs(THREE.ShapeUtils.area(q))),inn=(a,b)=>{let c=false;const[x,y]=[a.x,a.y];for(let i=0,j=b.length-1;i<b.length;j=i++)if((b[i].y>y)!==(b[j].y>y)&&x<(b[j].x-b[i].x)*(y-b[i].y)/(b[j].y-b[i].y)+b[i].x)c=!c;return c};
  // direction tells outer shape from hole, so overlapping strokes stay solid
  const sg=S.map(q=>Math.sign(THREE.ShapeUtils.area(q))),big=sg[ar.indexOf(Math.max(...ar))];const out=[];S.forEach((q,i)=>{if(sg[i]!==big)return;const s=new THREE.Shape(q);S.forEach((r,j)=>{if(sg[j]===big||!inn(r[0],q))return;const own=S.map((x,k)=>k).filter(k=>sg[k]===big&&inn(r[0],S[k])).sort((x,y)=>ar[x]-ar[y])[0];if(own===i)s.holes.push(new THREE.Path(r))});out.push(s)});return{sh:out,adv:g.advanceWidth*k}};
// enter: 'stand' | 'grow' | 'drop' ; leave: folds back
export const TEXTS=[];
export function text(words,{size=1,color='#fff3da',font='en',depth=.2,lit=.35,out=1e9,maxW=1e9,gap=.3,inDur=.3,outDur=.22,enter='stand',sway=null,track=0,shadow=true}={}){
  const root=new THREE.Group();TEXTS.push(root);let X=0;const all=[];
  words.forEach(([str,t,o={}],wi)=>{const f=o.font||font,ft=FT[f],c=o.color||color,L=o.lit??lit,fm=mat({color:c,roughness:.42,emissive:c,emissiveIntensity:L}),sd=mat({color:new THREE.Color(c).multiplyScalar(f==='it'?.42:.5),roughness:.6});fm.fog=sd.fog=false;const D=(o.depth??depth),bv=f==='it'?.008:.012,k=f==='it'?1.22:1;
    if(wi)X+=gap*size;const x0=X,ls=[];[...str].forEach((ch,i,A)=>{const{sh,adv}=shapes(ft,ch);const kr=i?ft.getKerningValue(ft.charToGlyph(A[i-1]),ft.charToGlyph(ch))/ft.unitsPerEm:0;X+=kr*size*k;if(sh.length){const g=new THREE.ExtrudeGeometry(sh,{depth:D,bevelEnabled:true,bevelThickness:.014,bevelSize:bv,bevelOffset:f==='it'?.004:0,bevelSegments:2,curveSegments:10});g.translate(-adv/2,0,-D/2);const m=new THREE.Mesh(g,[fm,sd]);m.scale.setScalar(size*k);m.castShadow=shadow;m.receiveShadow=false;m.frustumCulled=false;ls.push({m,x:X+adv/2*size*k,s:size*k})}X+=(adv+track)*size*k});
    all.push({t,ls,x0,x1:X,out:o.out??out,str})});
  const W=X,sc=Math.min(1,maxW/W);root.scale.setScalar(sc);root.userData.w=W*sc;
  for(const w of all){const g=new THREE.Group();g.userData={str:w.str,w:w.x1-w.x0,lo:-.2*size,hi:.75*size,t0:w.t,t1:w.out};g.position.x=(w.x0+w.x1)/2-W/2;w.g=g;for(const l of w.ls){l.x-=(w.x0+w.x1)/2;g.add(l.m)}root.add(g)}
  root.userData.up=T=>{for(const w of all){w.g.visible=T>=w.t-.02&&T<w.out+outDur;if(!w.g.visible)continue;const n=w.ls.length;w.ls.forEach(({m,x,s},i)=>{const f=n>1?i/(n-1):0,a=clamp((T-w.t-f*inDur*.55)/(inDur*.75)),b=clamp((T-w.out)/outDur);m.visible=a>0&&b<1;if(!m.visible)return;const e=1-Math.pow(1-a,3)*Math.cos(a*4.2),c=1-b*b;let y=0,rx=0,sy=1,q=1;
    if(enter==='grow')sy=Math.max(.02,e);else if(enter==='drop'){y=(1-Math.min(1,a*1.7))*size*.9+(a>.59?Math.sin((a-.59)/.41*PI)*size*.07:0);q=Math.min(1,.55+a*1.4)}else{rx=-(1-e)*1.45;sy=Math.max(.05,Math.min(1,a*4))}
    if(b>0){rx-=(1-c)*1.5;sy*=Math.max(.03,c)}let X=x;if(sway){const d=sway(x,0,T,f);X+=d[0];y+=d[1]}m.position.set(X,y,0);m.rotation.x=rx;m.scale.set(s*q,s*sy*q,s*q)})}};root.userData.up(-1);return root}
