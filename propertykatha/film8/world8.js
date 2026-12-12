// PropertyKatha 6 - Stamp Duty & Registration Fee.
//
// ONE scene. ONE camera. ONE continuous forward move, start to finish.
// There is no second scene to cut to, no dissolve, no whip, no flash. The camera is a crane
// flying down a road; every subject in the film is a real object standing beside that road,
// already there before the camera arrives and still there after it passes. Nothing slides in,
// nothing pops out.
//
// The camera path is a monotone cubic (Fritsch-Carlson) through one knot per spoken line, so
// its z only ever decreases: it can never reverse, bounce or zoom out. Every knot time comes
// straight from the voiceover transcript, so a number is on screen on the word, not before it.
import * as THREE from 'three';
import {clamp,lerp,ss,sm,rng,makeNoise,fbmOf,cnv,pix,tex,spaced,fitFont} from '../film3/lib.js';

const SS=+(new URLSearchParams(location.search).get('ss')||2);  // supersample factor
// Every text texture in this film is painted once, at build time. Nothing here waited for
// the web fonts, so a board painted before its face arrived kept the fallback glyphs - wrong
// Odia shaping and conjuncts - while a board that happened to repaint later came out right.
// That is why boards changed spelling mid-shot. Load every face first, then build.
for(const [f,sample] of [
  ['700 96px NSO','\u0B13\u0B21\u0B3C\u0B3F\u0B36\u0B3E \u0B1C\u0B2E\u0B3F \u0B26\u0B32\u0B3F\u0B32 \u0B24\u0B39\u0B38\u0B3F\u0B32 \u0B15\u0B3E\u0B30\u0B4D\u0B2F\u0B4D\u0B5F\u0B3E\u0B33\u0B5F'],
  ['500 96px NSO','\u0B13\u0B21\u0B3C\u0B3F\u0B36\u0B3E \u0B1C\u0B2E\u0B3F'],
  ['700 96px CG','Sale Deed'],['600 96px CG','Sale Deed'],['500 96px CG','Sale Deed'],
  ['700 96px CG','\u20b9 10,00,000'],['600 96px CG','\u20b9 10,00,000'],
  ['600 96px CGI','Benchmark Value'],['500 96px CGI','Benchmark Value'],
  ['600 36px IT','STAMP DUTY'],['500 36px IT','STAMP DUTY'],
  ['700 96px NSL','\u20b9 70,000'],['500 96px NSL','Mutation']])
  await document.fonts.load(f,sample).catch(()=>{});
await document.fonts.ready;

const W=1080*SS,H=1920*SS,DUR=79.97;
const INK='#2a1d14',GOLD='#a87a30',TEAL='#17544f',RUST='#8c3a18',CREAM='#f4ecd8';

// ---------------------------------------------------------------- textures
function soilTex(){const n=makeNoise(21),f=fbmOf(n),n2=makeNoise(33),n3=makeNoise(41);
  return tex(pix(1024,1024,(x,y)=>{const g=f(x*.0045,y*.0045,6),s=n2(x*.09,y*.09),d=n3(x*.5,y*.5);
    const k=clamp(.22+.50*g+.20*s+.12*d);
    return [lerp(126,188,k)|0,lerp(112,162,k)|0,lerp(70,96,k)|0]}),150,150)}
function grassTex(){const n=makeNoise(7),f=fbmOf(n),n2=makeNoise(14),n3=makeNoise(19);
  return tex(pix(1024,1024,(x,y)=>{const g=f(x*.006,y*.006,6),s=n2(x*.12,y*.12),d=n3(x*.6,y*.6);
    const k=clamp(.20+.52*g+.18*s+.14*d);
    return [lerp(74,138,k)|0,lerp(98,164,k)|0,lerp(50,76,k)|0]}),7,7)}
function tileTex(){const c=cnv(512,512),g=c.getContext('2d');g.fillStyle='#b05533';g.fillRect(0,0,512,512);
  const R=rng(3);for(let r=0;r<20;r++)for(let i=0;i<26;i++){const k=.90+R()*.17;
    g.fillStyle=`rgb(${Math.min(255,176*k)|0},${Math.min(255,85*k)|0},${Math.min(255,51*k)|0})`;
    g.fillRect(i*20+(r%2?10:0),r*26,18,23)}
  g.strokeStyle='rgba(60,22,10,.16)';g.lineWidth=2;
  for(let r=0;r<=20;r++){g.beginPath();g.moveTo(0,r*26);g.lineTo(512,r*26);g.stroke()}
  return tex(c,7,7)}
function skyTex(){return tex(pix(16,1024,(x,y)=>{const u=y/1023,k=Math.pow(u,1.45),w=Math.pow(u,6);
    return [lerp(104,252,k)+w*3|0,lerp(150,222,k)|0,lerp(196,186,k)|0]}))}
function paperFill(g,w,h,seed){const R=rng(seed);g.fillStyle='#f6efdd';g.fillRect(0,0,w,h);
  for(let i=0;i<2600;i++){const x=R()*w,y=R()*h,a=R()*.05;
    g.fillStyle=`rgba(${160+R()*60|0},${140+R()*50|0},${110+R()*40|0},${a})`;g.fillRect(x,y,2,2)}}

// ---------------------------------------------------------------- monotone cubic camera
// Fritsch-Carlson: between any two knots the curve is monotone, so a value that only
// decreases (the camera's z) can never turn back on itself. That is what makes this one shot.
function pchip(xs,ys){const n=xs.length,d=[],m=[];
  for(let i=0;i<n-1;i++)d[i]=(ys[i+1]-ys[i])/(xs[i+1]-xs[i]);
  m[0]=d[0];m[n-1]=d[n-2];
  for(let i=1;i<n-1;i++){
    if(d[i-1]*d[i]<=0)m[i]=0;
    else{const w1=2*(xs[i+1]-xs[i])+(xs[i]-xs[i-1]),w2=(xs[i+1]-xs[i])+2*(xs[i]-xs[i-1]);
      m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])}}
  return x=>{if(x<=xs[0])return ys[0];if(x>=xs[n-1])return ys[n-1];
    let i=0;while(x>xs[i+1])i++;
    const hh=xs[i+1]-xs[i],t=(x-xs[i])/hh,t2=t*t,t3=t2*t;
    return ys[i]*(2*t3-3*t2+1)+hh*m[i]*(t3-2*t2+t)+ys[i+1]*(-2*t3+3*t2)+hh*m[i+1]*(t3-t2)}}

// ---------------------------------------------------------------- the route
// t  : the midpoint of the line this station belongs to, straight from the transcript
// z  : where the station stands on the road
// cx : how far the camera is sitting off the centre line as it passes
// d  : how far in front of the station the camera is at that moment
// h  : camera height
// ly : what height the camera is looking at (lower than the subject, so the subject sits in
//      the upper two thirds of the frame and never lands under the caption)
// One station per spoken line, with the exact seconds that line occupies in the voiceover.
// Each station makes TWO camera knots: the camera ARRIVES at d0 just after the line starts
// and CLOSES to d1 just before it ends. All the travelling happens in the short gap between
// one line's close and the next line's arrival, so the camera dwells on a subject while the
// line is being spoken and moves briskly when it is not. It is still one unbroken move: the
// knots feed a monotone cubic, so camera z only ever decreases.
const ST=[
  {a: 0.03,b: 2.85,l:[ -6.4,3.3,    4],d0:19,d1:10.9,cx:-1.4,cy:6.0},
  {a: 2.95,b: 5.60,l:[-22.0,8.0,  -48],d0:56,d1:47,cx:-0.6,cy:8.6},
  {a: 5.65,b: 7.96,l:[  3.6,2.7,  -30],d0:17,d1:9.7,cx:-1.1,cy:4.8,k1:0.34},
  {a: 7.96,b: 9.95,l:[-17.0,7.5,  -44],d0:25,d1:19,cx:-1.0,cy:9.0,k0:0.06,k1:0.40},
  {a: 9.95,b:12.50,l:[  0.0,5.6,  -58],d0:21,d1:12.4,cx: 0.0,cy:6.4,k0:0.06},
  {a:12.50,b:16.80,l:[  3.6,2.7,  -70],d0:17,d1:9.7,cx:-1.1,cy:4.8},
  {a:16.80,b:19.12,l:[ -3.6,2.7,  -82],d0:16,d1:9.7,cx: 1.1,cy:4.8,k1:0.01},
  {a:19.12,b:24.25,l:[  3.6,2.7,  -95],d0:17,d1:9.7,cx:-1.1,cy:4.8,k0:0.21},
  {a:24.25,b:26.41,l:[ -3.6,2.7, -107],d0:16,d1:9.7,cx: 1.1,cy:4.8},
  {a:26.41,b:30.89,l:[  3.6,2.7, -121],d0:17,d1:11.4,cx:-1.1,cy:4.8,k1:0.02},
  {a:30.89,b:35.33,l:[-14.0,3.0, -151],d0:40,d1:34,cx: 1.0,cy:7.0,k0:0.23},
  {a:35.33,b:36.84,l:[ -3.6,2.8, -156],d0:16,d1:10.3,cx: 1.1,cy:5.0},
  {a:36.84,b:41.29,l:[  3.6,2.7, -168],d0:17,d1:9.7,cx:-1.1,cy:4.8,k1:0.34},
  {a:41.29,b:42.86,l:[-18.0,3.0, -206],d0:38,d1:32,cx: 0.4,cy:4.2,k0:0.05,k1:0.34},
  {a:42.86,b:45.85,l:[  3.6,2.7, -198],d0:14.5,d1:9.7,cx:-1.1,cy:4.8,k0:0.10,k1:0.06},
  {a:45.85,b:48.26,l:[ -3.6,2.7, -212],d0:16,d1:9.7,cx: 1.1,cy:4.8,k0:0.22},
  {a:48.26,b:50.96,l:[  3.6,2.7, -224],d0:17,d1:9.7,cx:-1.1,cy:4.8},
  {a:50.96,b:56.81,l:[  3.6,2.7, -238],d0:21,d1:10.5,cx:-1.3,cy:4.8},
  {a:56.81,b:59.23,l:[  3.6,2.7, -258],d0:16,d1:9.7,cx:-1.1,cy:4.8,k1:0.16},
  {a:59.23,b:61.93,l:[ -3.6,2.7, -270],d0:17,d1:9.7,cx: 1.1,cy:4.8,k1:0.34},
  {a:61.93,b:64.92,l:[ -3.6,2.7, -288],d0:17,d1:9.9,cx: 1.1,cy:4.8,k1:0.03},
  {a:64.92,b:67.85,l:[ 13.0,3.2, -330],d0:35,d1:31.5,cx: 0.6,cy:5.4,k0:0.22},
  {a:67.85,b:72.53,l:[  3.6,3.4, -352],d0:19,d1:10.7,cx:-1.4,cy:5.4},
  {a:72.53,b:77.02,l:[  3.6,2.7, -368],d0:18,d1:10.1,cx:-1.4,cy:5.2},
  {a:77.02,b:79.97,l:[  0.0,5.0, -406],d0:42,d1:30,cx: 0.0,cy:20.0}];
const KN=[];
// Fixed-second offsets made a long line crawl and a short one hurry, and pchip's monotone
// derivative collapsed to near zero where two very uneven segments met - the camera stalled
// at every knot, which is what read as lag. Proportional offsets restore an even pace, and
// a long hold gets intermediate knots so the push-in never flattens out in the middle.
for(const st of ST){const d=st.b-st.a;
  const t0=st.a+d*(st.k0??0.18), t1=st.b-d*(st.k1??0.10);
  const mid=Math.max(0,Math.round((t1-t0)/1.4)-1), pts=[[t0,st.d0]];
  for(let i=1;i<=mid;i++){const f=i/(mid+1);pts.push([t0+(t1-t0)*f,st.d0+(st.d1-st.d0)*f])}
  pts.push([t1,st.d1]);
  for(const [t,dist] of pts){
    const dx=st.l[0]-st.cx, dy=st.cy-st.l[1];
    const fz=Math.sqrt(Math.max(dist*dist-dx*dx-dy*dy,4));
    KN.push({t,p:[st.cx,st.cy,st.l[2]+fz],l:st.l.slice()})}}
// the camera must never turn back: prove it rather than hope
for(let i=1;i<KN.length;i++)if(KN[i].p[2]>=KN[i-1].p[2])
  console.log('CAMERA Z NOT MONOTONE at knot',i,KN[i-1].t,KN[i-1].p[2],'->',KN[i].t,KN[i].p[2]);
const KT=KN.map(k=>k.t);
const CP=[0,1,2].map(i=>pchip(KT,KN.map(k=>k.p[i])));
const CL=[0,1,2].map(i=>pchip(KT,KN.map(k=>k.l[i])));

// ---------------------------------------------------------------- scene
const cv=document.getElementById('out');
const R=new THREE.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});
R.setSize(W,H,false);R.setPixelRatio(1);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;
R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.06;
R.outputColorSpace=THREE.SRGBColorSpace;

const scene=new THREE.Scene();
scene.background=skyTex();scene.fog=new THREE.Fog('#f2dcbc',120,520);
const cam=new THREE.PerspectiveCamera(34,W/H,2.0,560);  // ONE focal length for the whole film
// near was .1 against a far of 620: almost the whole depth buffer was spent on the first
// metre, and the flat ground layers behind every object fought over the rest.
scene.add(new THREE.HemisphereLight('#ffe8c6','#7d6240',.88));
const sun=new THREE.DirectionalLight('#ffd59a',3.0);sun.castShadow=true;
sun.shadow.mapSize.set(4096,4096);sun.shadow.bias=-.0005;sun.shadow.radius=2;
sun.shadow.normalBias=.06;
// The sun travels with the camera, so without this the shadow map is re-rasterised on a
// slightly different grid every frame and every shadow edge crawls and strobes. Snapping
// the light to whole shadow texels IN LIGHT SPACE - not in world x/z, which is not the
// grid the map is drawn on - holds the edges perfectly still between frames.
const SUNOFF=new THREE.Vector3(-26,24,20);
const TEX=120/4096;
const _z=SUNOFF.clone().normalize();
const _x=new THREE.Vector3().crossVectors(new THREE.Vector3(0,1,0),_z).normalize();
const _y=new THREE.Vector3().crossVectors(_z,_x).normalize();
const _t=new THREE.Vector3(),_s=new THREE.Vector3();
function sunFollow(lx,lz){
  _t.set(lx,0,lz);
  const a=Math.round(_t.dot(_x)/TEX)*TEX, b=Math.round(_t.dot(_y)/TEX)*TEX, c=_t.dot(_z);
  _s.set(0,0,0).addScaledVector(_x,a).addScaledVector(_y,b).addScaledVector(_z,c);
  sun.target.position.copy(_s);
  sun.position.copy(_s).add(SUNOFF);
  sun.target.updateMatrixWorld();}
// a wider box so casters do not pop in and out at its edge as the camera moves
{const s=sun.shadow.camera;s.left=-60;s.right=60;s.top=60;s.bottom=-60;s.near=1;s.far=200}
scene.add(sun,sun.target);
const fill=new THREE.PointLight('#fff0d8',120,90,2);scene.add(fill);

const M=(c,r=.95,m=0)=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m});
function box(w,h,d,mat,x,y,z,p){const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mat);o.position.set(x,y,z);
  o.castShadow=o.receiveShadow=true;(p||scene).add(o);return o}
function tree(x,z,s,seed,dark,p){const g=new THREE.Group(),Rr=rng(seed);
  const tr=new THREE.Mesh(new THREE.CylinderGeometry(.14*s,.30*s,3.4*s,8),M('#6b4a2c'));
  tr.position.y=1.7*s;tr.castShadow=true;g.add(tr);
  for(let i=0;i<4;i++){const r=(1.9-i*.36)*s;
    const b=new THREE.Mesh(new THREE.IcosahedronGeometry(r,0),M(dark?'#2f5733':(i%2?'#3d6b3f':'#497c45')));
    b.position.set((Rr()-.5)*1.1*s,(3.4+i*1.05)*s,(Rr()-.5)*1.1*s);b.rotation.set(Rr()*3,Rr()*3,Rr()*3);
    b.castShadow=true;g.add(b)}
  g.position.set(x,0,z);g.scale.setScalar(.9+Rr()*.3);(p||scene).add(g);return g}

// the ground runs the whole length of the route in one piece - there is no seam to cross
const soil=soilTex(),grass=grassTex();
{const g=new THREE.Mesh(new THREE.PlaneGeometry(900,900),new THREE.MeshStandardMaterial({map:soil,roughness:.99,
   polygonOffset:true,polygonOffsetFactor:4,polygonOffsetUnits:8}));
 g.rotation.x=-Math.PI/2;g.position.y=-.06;g.receiveShadow=true;scene.add(g)}
const road=new THREE.Mesh(new THREE.PlaneGeometry(9.5,540),
  new THREE.MeshStandardMaterial({color:'#b08b5c',roughness:.99}));
road.rotation.x=-Math.PI/2;road.position.set(0,.08,-200);road.receiveShadow=true;scene.add(road);
[-1.5,1.5].forEach(c=>{const r=new THREE.Mesh(new THREE.PlaneGeometry(.5,540),
  new THREE.MeshStandardMaterial({color:'#8e6c43',roughness:.99}));
  r.rotation.x=-Math.PI/2;r.position.set(c,.10,-200);scene.add(r)});
{const Rv=rng(131);
 for(let i=0;i<620;i++){const sx=.22+Rv()*.55,side=Rv()<.5?-1:1;
   const b=new THREE.Mesh(new THREE.IcosahedronGeometry(sx,0),M(Rv()<.5?'#56713f':'#6a8248'));
   b.position.set(side*(5.6+Rv()*10),sx*.5,20-Rv()*420);b.scale.y=.6;b.receiveShadow=true;scene.add(b)}
 const SZ=[4,-30,-44,-58,-70,-82,-95,-107,-121,-151,-156,-168,-198,-206,-212,-224,-238,-258,-270,-288,-330,-352,-368];
 // nothing may stand in a sightline. These are the corridors the camera looks down at the
 // registry, the plots, the house and the tahsil; a single tree in one of them blacks out
 // the whole frame, which is exactly what happened the first time.
 const CORR=[[-56,-2,-64,4],[-60,6,-186,-104],[-36,2,-220,-160],[-4,44,-356,-258]];
 const free=(x,z)=>SZ.every(q=>Math.abs(z-q)>9)&&
   !CORR.some(([x0,x1,z0,z1])=>x>x0&&x<x1&&z>z0&&z<z1);
 for(let i=0;i<260;i++){const side=Rv()<.5?-1:1,x=side*(24+Rv()*26),z=18-Rv()*450;
   if(!free(x,z))continue;tree(x,z,1.3+Rv()*1.7,400+i,Rv()<.4)}
 for(let i=0;i<40;i++){const w=30+Rv()*40,d=22+Rv()*26;
   const f=new THREE.Mesh(new THREE.PlaneGeometry(w,d),
     new THREE.MeshStandardMaterial({color:['#8d7a4e','#6f7f48','#9b8355','#5f7442'][i%4],roughness:.99}));
   f.rotation.x=-Math.PI/2;f.position.set((Rv()-.5)*210,i*.0012,10-Rv()*470);
   f.material.polygonOffset=true;f.material.polygonOffsetFactor=2-i*.04;f.material.polygonOffsetUnits=4;
   f.receiveShadow=true;scene.add(f)}
 for(let i=0;i<10;i++){const h=new THREE.Mesh(new THREE.ConeGeometry(54+Rv()*48,22+Rv()*22,5),
     new THREE.MeshStandardMaterial({color:'#aab49a',roughness:1}));
   h.position.set((Rv()-.5)*460,0,-480-Rv()*90);h.rotation.y=Rv()*6;scene.add(h)}}

// ---------------------------------------------------------------- roadside boards
// Everything the film has to say that is not a document is said on a standing board: a
// stone plinth, two posts, a cream face. They are built once, in place, and never move.
function boardMesh(w,h,z,side,painter,px,py,yaw){
  const g=new THREE.Group();const x=side*3.6;
  g.position.set(x,0,z);g.rotation.y=(yaw===undefined?(side<0?0.52:-0.52):yaw);scene.add(g);
  box(w+1.5,.42,1.5,M('#9c8a6a',.97),0,.21,0,g);
  [-w/2+.3,w/2-.3].forEach(px2=>{const p=new THREE.Mesh(new THREE.CylinderGeometry(.14,.17,1.55,10),M('#7a5a36',.9));
    p.position.set(px2,1.0,0);p.castShadow=true;g.add(p)});
  const c=cnv(px,py),ctx=c.getContext('2d');const T=tex(c);
  const face=box(w,h,.16,new THREE.MeshStandardMaterial({map:T,roughness:.62}),0,1.7+h/2,0,g);
  box(w+.3,.18,.26,M(GOLD,.42,.65),0,1.7+h+.14,0,g);
  box(w+.3,.18,.26,M(GOLD,.42,.65),0,1.62,0,g);
  return {g,face,c,ctx,T,key:null,w,h,z,x,draw(k,fn){if(this.key===k)return;this.key=k;
    this.ctx.clearRect(0,0,px,py);fn(this.ctx,px,py);this.T.needsUpdate=true}}}

// a number board: Odia line, small gold English line, one big figure
function numFace(g,w,h,o){
  paperFill(g,w,h,o.seed||5);
  g.strokeStyle='rgba(42,29,20,.20)';g.lineWidth=7;g.strokeRect(20,20,w-40,h-40);
  g.strokeStyle='rgba(168,122,48,.55)';g.lineWidth=3;g.strokeRect(40,40,w-80,h-80);
  g.textAlign='center';
  g.fillStyle=INK;fitFont(g,o.od,'NSO','700',96,w-170);g.fillText(o.od,w/2,h*.175);
  g.fillStyle=GOLD;g.font='600 36px IT';spaced(g,o.en,w/2,h*.235,6);
  g.strokeStyle='rgba(42,29,20,.22)';g.lineWidth=3;
  g.beginPath();g.moveTo(w*.22,h*.285);g.lineTo(w*.78,h*.285);g.stroke();
  if(o.was){
    g.fillStyle='#b0a28c';fitFont(g,o.was,'CG','700',200,w*.52);
    const m=g.measureText(o.was).width;g.fillText(o.was,w/2,h*.50);
    g.strokeStyle=RUST;g.lineWidth=16;
    g.beginPath();g.moveTo(w/2-m/2-18,h*.455);g.lineTo(w/2+m/2+18,h*.455);g.stroke();
    g.fillStyle='#8a7050';g.font='600 96px IT';g.fillText('\u2193',w/2,h*.625);
    g.fillStyle=o.col||TEAL;fitFont(g,o.big,'CG','700',300,w*.70);g.fillText(o.big,w/2,h*.84);
  }else if(o.big){
    g.fillStyle=o.col||RUST;fitFont(g,o.big,'CG','700',250,w-200);
    g.fillText(o.big,w/2,o.sub?h*.60:h*.64);
    if(o.sub){g.fillStyle='#6b5a44';g.font='500 46px IT';spaced(g,o.sub,w/2,h*.72,5)}}
  if(o.line){g.fillStyle='#5b4632';fitFont(g,o.line,'CGI','600',62,w-200);g.fillText(o.line,w/2,h*.56)}
  if(o.send){const cy=h*.60,r=w*.15;
    g.strokeStyle=GOLD;g.lineWidth=7;g.beginPath();g.arc(w/2,cy,r,0,7);g.stroke();
    g.strokeStyle='rgba(168,122,48,.28)';g.lineWidth=3;g.beginPath();g.arc(w/2,cy,r+22,0,7);g.stroke();
    g.fillStyle=GOLD;g.beginPath();
    g.moveTo(w/2+r*.52,cy);g.lineTo(w/2-r*.40,cy-r*.46);g.lineTo(w/2-r*.14,cy);
    g.lineTo(w/2-r*.40,cy+r*.46);g.closePath();g.fill();
    g.fillStyle=GOLD;g.font='600 36px IT';spaced(g,'FORWARD IT',w/2,cy+r+w*.085,6)}
  if(o.note){g.fillStyle='#7d6c56';g.font='500 40px IT';spaced(g,o.note,w/2,h*.90,4)}}

// a document on a stand: an actual sheet, upright, facing the road
function docMesh(z,side,px,py,yaw){
  const g=new THREE.Group();const x=side*3.6;
  g.position.set(x,0,z);g.rotation.y=(yaw===undefined?(side<0?0.50:-0.50):yaw);scene.add(g);
  box(3.2,.36,1.4,M('#8f7c5c',.97),0,.18,0,g);
  [-1.1,1.1].forEach(px2=>{const p=new THREE.Mesh(new THREE.CylinderGeometry(.10,.13,1.5,10),M('#6d4f2e',.9));
    p.position.set(px2,.95,-.1);p.castShadow=true;g.add(p)});
  const back=box(2.52,3.37,.14,M('#6d4f2e',.86),0,1.55+1.76,0,g);back.rotation.x=-.06;
  const c=cnv(px,py),ctx=c.getContext('2d');const T=tex(c);
  const face=new THREE.Mesh(new THREE.PlaneGeometry(2.3,3.15),
    new THREE.MeshStandardMaterial({map:T,roughness:.84}));
  face.position.set(0,1.55+1.76,.10);face.rotation.x=-.06;face.castShadow=true;g.add(face);
  return {g,face,c,ctx,T,key:null,z,x,draw(k,fn){if(this.key===k)return;this.key=k;
    this.ctx.clearRect(0,0,px,py);fn(this.ctx,px,py);this.T.needsUpdate=true}}}

function docHead(g,w,en,od){
  g.textAlign='center';g.fillStyle=INK;g.font=`600 ${Math.round(w*.062)}px CG`;spaced(g,en,w/2,w*.15,6);
  g.fillStyle='#7a1c16';fitFont(g,od,'NSO','700',Math.round(w*.095),w-150);g.fillText(od,w/2,w*.265);
  g.strokeStyle='rgba(42,29,20,.35)';g.lineWidth=3;
  g.beginPath();g.moveTo(90,w*.31);g.lineTo(w-90,w*.31);g.stroke()}
function ruled(g,w,y,n,x0,x1){g.strokeStyle='rgba(42,29,20,.14)';g.lineWidth=3;
  for(let i=0;i<n;i++){g.beginPath();g.moveTo(x0||110,y+i*52);g.lineTo(x1||w-110,y+i*52);g.stroke()}}
function sealStamp(g,x,y,k,txt,col){if(k<=.01)return;g.save();g.globalAlpha=clamp(k);
  g.translate(x,y);g.rotate(-.22);g.strokeStyle=col||'#9a2b20';g.lineWidth=7;
  g.beginPath();g.arc(0,0,105,0,6.2832);g.stroke();
  g.beginPath();g.arc(0,0,86,0,6.2832);g.lineWidth=3;g.stroke();
  g.fillStyle=col||'#9a2b20';g.textAlign='center';g.font='700 40px CG';g.fillText(txt,0,14);g.restore()}

// ---------------------------------------------------------------- stations
const S={};
// 1  the plot, the price paid
{const plot=new THREE.Group();plot.position.set(-16,0,2);plot.rotation.y=.26;scene.add(plot);
 const pad=new THREE.Mesh(new THREE.BoxGeometry(19,.34,15),new THREE.MeshStandardMaterial({map:grass,roughness:.98}));
 pad.position.y=.17;pad.receiveShadow=true;plot.add(pad);
 const Rg=rng(91);
 for(let i=0;i<80;i++){const sx=.20+Rg()*.30;
   const b=new THREE.Mesh(new THREE.IcosahedronGeometry(sx,0),M(Rg()<.5?'#3f6b3c':'#4d7b43'));
   b.position.set((Rg()-.5)*18,.34+sx*.3,(Rg()-.5)*14);b.scale.y=.55;plot.add(b)}
 [[-9.2,-7.2],[9.2,-7.2],[-9.2,7.2],[9.2,7.2]].forEach(([x,z])=>{
   box(.46,1.6,.46,M('#f2ead7',.88),x,.80,z,plot);box(.56,.16,.56,M('#b4421f',.85),x,1.64,z,plot)});
 S.priceBoard=boardMesh(2.6,3.1,4,-1,null,1024,1220,.30);
 S.priceBoard.g.position.x=-6.4;
 S.priceBoard.draw('p',(g,w,h)=>numFace(g,w,h,{od:'ଆପଣ ଦେଲେ',en:'PRICE PAID FOR THE LAND',
   big:'₹ 10,00,000',col:INK,seed:5}));}

// 2  the registry office, straddling the road
{const reg=new THREE.Group();reg.position.set(-26,0,-48);reg.rotation.y=.42;scene.add(reg);
 box(18,.5,14,M('#c9b58f',.97),0,.25,5,reg);
 box(16,2.0,13,M('#e2d4b8',.94),0,1.0,0,reg);
 [0,1,2].forEach(i=>box(14-i*1.0,.55,1.6+i*1.1,M('#dccfb0',.95),0,.28+i*.5,7.0+i*.9,reg));
 box(13.6,11.5,10,M('#efdfbc',.92),0,7.8,0,reg);
 const ped=new THREE.Mesh(new THREE.ConeGeometry(9.4,4.2,4),new THREE.MeshStandardMaterial({map:tileTex(),roughness:.92}));
 ped.position.y=15.6;ped.rotation.y=Math.PI/4;ped.castShadow=true;reg.add(ped);
 for(let i=-2;i<=2;i++){const p=new THREE.Mesh(new THREE.CylinderGeometry(.52,.60,9.6,14),M('#f6ead0',.88));
   p.position.set(i*2.9,6.8,5.4);p.castShadow=true;reg.add(p)}
 box(7.6,1.7,.34,M('#2f4a46',.7),0,13.2,5.6,reg);
 const nc=cnv(1024,200),ng=nc.getContext('2d');
 ng.fillStyle='#e9dcbe';ng.fillRect(0,0,1024,200);ng.strokeStyle=GOLD;ng.lineWidth=8;ng.strokeRect(6,6,1012,188);
 ng.textAlign='center';ng.fillStyle='#3a2410';fitFont(ng,'ସରକାରୀ ରେଜିଷ୍ଟ୍ରୀ କାର୍ଯ୍ୟାଳୟ','NSO','700',92,964);
 ng.fillText('ସରକାରୀ ରେଜିଷ୍ଟ୍ରୀ କାର୍ଯ୍ୟାଳୟ',512,118);
 ng.fillStyle='#8a5a12';ng.font='600 26px IT';spaced(ng,'REGISTRY OFFICE',512,170,5);
 box(7.0,1.4,.14,new THREE.MeshStandardMaterial({map:tex(nc),roughness:.5}),0,13.2,5.8,reg);
 // the extra seventy thousand, on a board beside the gate
 S.extra=boardMesh(2.6,3.1,-30,1,null,1024,1220);
 S.extra.draw('x',(g,w,h)=>numFace(g,w,h,{od:'ଆହୁରି ଦେବାକୁ ହେବ',en:'EXTRA, AT THE REGISTRY',
   big:'₹ 70,000',col:RUST,seed:9}));
 // notes travelling up the road into the office
 const noteC=cnv(256,128),ng2=noteC.getContext('2d');
 {const gr=ng2.createLinearGradient(0,0,256,0);gr.addColorStop(0,'#5d7a62');gr.addColorStop(.5,'#89a78a');gr.addColorStop(1,'#5d7a62');
  ng2.fillStyle=gr;ng2.fillRect(0,0,256,128);ng2.strokeStyle='rgba(20,40,24,.5)';ng2.lineWidth=4;ng2.strokeRect(6,6,244,116);
  ng2.textAlign='center';ng2.fillStyle='#eaf3e8';ng2.font='600 40px CG';ng2.fillText('500',128,78)}
 const nmat=new THREE.MeshStandardMaterial({map:tex(noteC),roughness:.86,side:THREE.DoubleSide});
 S.notes=[];for(let i=0;i<34;i++){const m=new THREE.Mesh(new THREE.PlaneGeometry(2.0,1.0),nmat);
   m.castShadow=true;m.visible=false;scene.add(m);S.notes.push(m)}}

// 2b  the question the viewer is asking, built over the road
{const A=new THREE.Group();A.position.set(0,0,-58);scene.add(A);
 [-5.6,5.6].forEach(x=>{box(1.4,7.4,1.4,M('#d9c9a6',.96),x,3.7,0,A);
   box(1.9,.5,1.9,M('#c9b58f',.96),x,7.55,0,A)});
 box(13.0,1.0,1.7,M('#c9b58f',.96),0,8.2,0,A);
 const ac=cnv(1024,400),ag=ac.getContext('2d');
 paperFill(ag,1024,400,61);ag.strokeStyle=GOLD;ag.lineWidth=7;ag.strokeRect(8,8,1008,384);
 ag.textAlign='center';ag.fillStyle=INK;fitFont(ag,'ହେଲେ କାହିଁକି?','NSO','700',120,930);
 ag.fillText('ହେଲେ କାହିଁକି?',512,210);
 ag.fillStyle=GOLD;ag.font='600 34px IT';spaced(ag,'BUT WHY?',512,300,7);
 box(3.6,1.5,.16,new THREE.MeshStandardMaterial({map:tex(ac),roughness:.6}),0,6.1,.9,A);}

// 3  the sale deed, and the stamp that lands on it
S.deed=docMesh(-70,1,1024,1408);
S.stampDuty=boardMesh(2.6,3.1,-82,-1,null,1024,1220);
S.regFee=boardMesh(2.6,3.1,-95,1,null,1024,1220);
S.regAmt=boardMesh(2.6,3.1,-107,-1,null,1024,1220);
S.lowDeed=docMesh(-121,1,1024,1408);

// 4  the plots, each with the government rate standing on it.
// They run away from the camera up the left of the road: a row across the frame cannot fit
// in 9:16, a row into the distance can.
{const Rm=rng(17);S.plots=[];
 for(let i=0;i<7;i++){
   const pz=-136-i*5.0, hi=(i===3);
   const pad=new THREE.Mesh(new THREE.BoxGeometry(7.0,.22,6.2),
     new THREE.MeshStandardMaterial({map:grass,roughness:.98}));
   pad.position.set(-14,.13,pz);pad.rotation.y=.12;pad.receiveShadow=true;scene.add(pad);
   for(let k=0;k<10;k++){const sx=.2+Rm()*.25;
     const b2=new THREE.Mesh(new THREE.IcosahedronGeometry(sx,0),M('#436f3e',.95));
     b2.position.set(-14+(Rm()-.5)*6,.22+sx*.3,pz+(Rm()-.5)*5.4);b2.scale.y=.55;scene.add(b2)}
   const h=hi?5.2:2.2+Rm()*1.2;
   const pil=box(2.4,h,2.4,M(hi?TEAL:'#d8c49c',.9),-14,h/2+.22,pz,null);
   const cap=box(2.7,.26,2.7,M(GOLD,.42,.6),-14,0,pz,null);cap.visible=false;
   pil.scale.y=.001;S.plots.push([pil,h,hi,cap])}
 S.benchBoard=boardMesh(2.6,3.1,-156,-1,null,1024,1220);
 S.lowBoard=boardMesh(2.6,3.1,-168,1,null,1024,1220);
 S.benchBoard.draw('b',(g,w,h)=>numFace(g,w,h,{od:'ସରକାରୀ ଦର',en:'BENCHMARK VALUE',
   big:'\u20b9 10,00,000',col:TEAL,seed:13}));
 S.lowBoard.draw('l',(g,w,h)=>numFace(g,w,h,{od:'ଦଲିଲରେ ଲେଖା',en:'WRITTEN IN THE DEED',
   big:'\u20b9 6,00,000',col:'#9a8a74',seed:19,note:'THE HIGHER ONE DECIDES'}));}

// 5  the house, in her name
{const H=new THREE.Group();H.position.set(-18,0,-206);H.rotation.y=.40;scene.add(H);
 box(9.1,.55,6.8,M('#d8c8a6',.97),0,.48,0,H);
 box(7.9,3.1,5.6,M('#efe4cd',.94),0,2.3,0,H);
 const roof=new THREE.Mesh(new THREE.ConeGeometry(7.1,1.75,4),new THREE.MeshStandardMaterial({map:tileTex(),roughness:.92}));
 roof.position.y=4.72;roof.rotation.y=Math.PI/4;roof.castShadow=true;H.add(roof);
 box(8.8,.24,6.5,M('#8d6a44',.95),0,3.92,0,H);
 box(1.6,2.2,.22,M('#7a5330',.75),0,1.85,2.85,H);
 [-2.65,2.65].forEach(x=>{box(1.4,1.05,.18,M('#b9d2d8',.30,.12),x,2.72,2.85,H);
   box(1.6,.16,.24,M('#c8b48e',.9),x,3.32,2.89,H)});
 [-3.5,-1.2,1.2,3.5].forEach(x=>{const p=new THREE.Mesh(new THREE.CylinderGeometry(.16,.19,2.7,12),M('#e8dcc2',.92));
   p.position.set(x,1.7,4.05);p.castShadow=true;H.add(p)});
 box(8.4,.24,2.8,M('#ded0b2',.96),0,3.12,4.05,H);
 box(8.6,.30,3.0,M('#cbba98',.97),0,.36,4.15,H);
 S.nameBoard=boardMesh(2.6,3.1,-198,1,null,1024,1220);
 S.nameBoard.draw('n',(g,w,h)=>numFace(g,w,h,{od:'ମା, ପତ୍ନୀ ବା ଝିଅଙ୍କ ନାଁରେ',en:'BOUGHT IN HER NAME',
   big:'₹ 10,00,000',col:INK,seed:23,sub:'SAME LAND, SAME PRICE'}));
 S.sixBoard=boardMesh(2.6,3.1,-212,-1,null,1024,1220);
 S.sixBoard.draw('s',(g,w,h)=>numFace(g,w,h,{od:'ଷ୍ଟାମ୍ପ ଡ୍ୟୁଟି',en:'STAMP DUTY',was:'7%',big:'6%',col:TEAL,seed:29}));
 S.savedBoard=boardMesh(2.6,3.1,-224,1,null,1024,1220);
 S.savedBoard.draw('v',(g,w,h)=>numFace(g,w,h,{od:'ବଞ୍ଚିଲା',en:'SAVED ON TEN LAKH',
   big:'₹ 10,000',col:TEAL,seed:31}));}

// 5b  "do you want to save money?" needs something that shows saving, not just a house.
// A clay gullak stands by the road with coins going into it. It is here from the first
// frame like everything else in this world; only the coins move. It stands beyond the
// house, on the far side of the camera's line to it, so it reads on the LEFT of frame and
// the right third stays clear for a character.
{const Rg=rng(63);S.coins=[];
 const GX=-13.5, GZ=-195, G=new THREE.Group();
 G.position.set(GX,0,GZ);G.scale.setScalar(1.5);scene.add(G);
 box(2.3,.5,2.3,M('#cdbb98',.97),0,.25,0,G).receiveShadow=true;
 const pot=new THREE.Mesh(new THREE.SphereGeometry(1.0,22,18),M('#b5633a',.86));
 pot.scale.set(1,.88,1);pot.position.set(0,1.38,0);pot.castShadow=true;G.add(pot);
 const neck=new THREE.Mesh(new THREE.CylinderGeometry(.42,.52,.42,18),M('#9c5230',.88));
 neck.position.set(0,2.18,0);neck.castShadow=true;G.add(neck);
 const rim=new THREE.Mesh(new THREE.TorusGeometry(.44,.055,10,26),M('#d8ae52',.45,.2));
 rim.rotation.x=Math.PI/2;rim.position.set(0,2.38,0);G.add(rim);
 box(.62,.07,.16,M('#3a2a1c',.9),0,2.40,0,G);                 // the slot
 {const b=new THREE.Mesh(new THREE.TorusGeometry(.98,.07,10,30),M('#8d4a28',.9));
  b.rotation.x=Math.PI/2;b.position.set(0,1.05,0);G.add(b)}
 for(let i=0;i<7;i++){
   const c=new THREE.Mesh(new THREE.CylinderGeometry(.24,.24,.05,20),M('#f3c95a',.42,.18));
   c.castShadow=true;c.visible=false;G.add(c);
   S.coins.push([c,(Rg()-.5)*.5,(Rg()-.5)*.4,Rg()*6]);}}

// 6  the gift deed and what it costs
S.gift=docMesh(-238,1,1024,1408);
S.giftSon=boardMesh(2.6,3.1,-258,1,null,1024,1220);
S.giftDau=boardMesh(2.6,3.1,-270,-1,null,1024,1220);

// 7  the tahsil, and the mutation record
{const T=new THREE.Group();T.position.set(14,0,-330);T.rotation.y=-.18;scene.add(T);
 box(9.5,.45,9,M('#c9b58f',.97),0,.22,2,T);
 box(8.2,4.6,6.4,M('#ece0c4',.94),0,2.5,-2,T);
 const rf=new THREE.Mesh(new THREE.ConeGeometry(5.9,2.2,4),new THREE.MeshStandardMaterial({map:tileTex(),roughness:.92}));
 rf.position.set(0,5.9,-2);rf.rotation.y=Math.PI/4;rf.castShadow=true;T.add(rf);
 [-2.7,-.9,.9,2.7].forEach(x=>{const p=new THREE.Mesh(new THREE.CylinderGeometry(.19,.22,3.2,12),M('#f0e6cc',.9));
   p.position.set(x,1.9,2.2);p.castShadow=true;T.add(p)});
 box(9.0,.3,4.0,M('#ded0b2',.96),0,3.8,3.0,T);
 const tc=cnv(768,160),tg=tc.getContext('2d');
 tg.fillStyle='#e9dcbe';tg.fillRect(0,0,768,160);tg.strokeStyle=GOLD;tg.lineWidth=7;tg.strokeRect(5,5,758,150);
 tg.textAlign='center';tg.fillStyle='#3a2410';fitFont(tg,'ତହସିଲ କାର୍ଯ୍ୟାଳୟ','NSO','700',76,700);
 tg.fillText('ତହସିଲ କାର୍ଯ୍ୟାଳୟ',384,92);
 tg.fillStyle='#8a5a12';tg.font='600 22px IT';spaced(tg,'TAHSIL OFFICE',384,134,5);
 box(6.4,1.35,.14,new THREE.MeshStandardMaterial({map:tex(tc),roughness:.5}),0,5.1,2.0,T);}
S.mut=docMesh(-288,-1,1024,1408);

// 8  the cost board, before you register
S.igr=boardMesh(2.9,3.6,-352,1,null,1024,1270);

// 8b  the closing line has its own board, and the left of the road is deliberately empty
S.send=boardMesh(2.6,3.1,-368,1,null,1024,1220);

// 9  the road out
{const Rr=rng(57);
 for(let i=0;i<5;i++){const side=i%2?1:-1;tree(side*(8.5+Rr()*3),-380-i*9,1.6+Rr()*.7,700+i)}}

// ---------------------------------------------------------------- document faces
function deedFace(g,w,h,o){
  paperFill(g,w,h,4);docHead(g,w,'SALE DEED','ବିକ୍ରୟ ଦଲିଲ');
  g.textAlign='center';g.fillStyle='#5b4632';g.font=`600 ${Math.round(w*.040)}px CGI`;
  g.fillText('Consideration paid by the purchaser',w/2,w*.40);
  g.fillStyle=INK;fitFont(g,'₹ 10,00,000','CG','700',Math.round(w*.145),w-220);
  g.fillText('₹ 10,00,000',w/2,w*.55);
  g.fillStyle=GOLD;g.font=`600 ${Math.round(w*.030)}px IT`;spaced(g,'CONSIDERATION',w/2,w*.60,5);
  ruled(g,w,w*.72,4);
  if(o.name>0){g.save();g.globalAlpha=clamp(o.name);
    g.textAlign='center';g.fillStyle='#3d2b1c';fitFont(g,'ନିଜ ନାଁରେ','NSO','700',Math.round(w*.075),w-300);
    g.fillText('ନିଜ ନାଁରେ',w/2,w*.95);
    g.fillStyle='#8a7050';g.font=`500 ${Math.round(w*.028)}px IT`;spaced(g,'IN YOUR OWN NAME',w/2,w*1.00,5);g.restore()}
  sealStamp(g,w*.50,h*.80,o.seal,'REGISTERED');}
function lowDeedFace(g,w,h,o){
  paperFill(g,w,h,8);docHead(g,w,'SALE DEED','ବିକ୍ରୟ ଦଲିଲ');
  g.textAlign='center';g.fillStyle='#5b4632';g.font=`600 ${Math.round(w*.040)}px CGI`;
  g.fillText('Price written in the deed',w/2,w*.40);
  g.fillStyle='#9a8a74';fitFont(g,'₹ 6,00,000','CG','700',Math.round(w*.145),w-220);
  const m=g.measureText('₹ 6,00,000').width;g.fillText('₹ 6,00,000',w/2,w*.55);
  if(o.cross>0){g.save();g.globalAlpha=clamp(o.cross);g.strokeStyle=RUST;g.lineWidth=Math.round(w*.016);
    g.beginPath();g.moveTo(w/2-m/2-18,w*.50);g.lineTo(w/2-m/2-18+(m+36)*clamp(o.cross),w*.50);g.stroke();g.restore()}
  ruled(g,w,w*.66,3);
  if(o.no>0){g.save();g.globalAlpha=clamp(o.no);
    g.textAlign='center';g.fillStyle=RUST;fitFont(g,'ନା','NSO','700',Math.round(w*.26),w-300);
    g.fillText('ନା',w/2,h*.80);
    g.fillStyle='#8a7050';g.font=`500 ${Math.round(w*.030)}px IT`;spaced(g,'NO GAIN',w/2,h*.86,6);g.restore()}}
function giftFace(g,w,h,o){
  paperFill(g,w,h,33);docHead(g,w,'GIFT DEED','ଦାନ ଦଲିଲ');
  g.textAlign='center';g.fillStyle='#5b4632';g.font=`600 ${Math.round(w*.040)}px CGI`;
  g.fillText('Father to son, without consideration',w/2,w*.40);
  ruled(g,w,w*.50,3);
  // the line runs almost six seconds; the page must read from its first frame
  {const cy=w*.62,bw=w*.30,bh=w*.17;
   [[-1,'ବାପା','FATHER'],[1,'ପୁଅ','SON']].forEach(([sd,od,en])=>{
     const cx=w/2+sd*w*.21;
     g.fillStyle='rgba(255,252,244,.95)';g.strokeStyle='rgba(168,122,48,.55)';g.lineWidth=3;
     g.beginPath();g.rect(cx-bw/2,cy-bh/2,bw,bh);g.fill();g.stroke();
     g.fillStyle=INK;fitFont(g,od,'NSO','700',Math.round(w*.070),bw-40);g.fillText(od,cx,cy+w*.012);
     g.fillStyle=GOLD;g.font=`600 ${Math.round(w*.024)}px IT`;spaced(g,en,cx,cy+bh/2+w*.045,5)});
   g.strokeStyle=GOLD;g.lineWidth=5;g.beginPath();
   g.moveTo(w/2-w*.045,cy);g.lineTo(w/2+w*.045,cy);g.stroke();
   g.beginPath();g.moveTo(w/2+w*.045,cy);g.lineTo(w/2+w*.018,cy-w*.022);
   g.lineTo(w/2+w*.018,cy+w*.022);g.closePath();g.fillStyle=GOLD;g.fill()}
  if(o.q>0){g.save();g.globalAlpha=clamp(o.q);
    g.fillStyle=RUST;fitFont(g,'ମାଗଣା?','NSO','700',Math.round(w*.13),w-260);g.fillText('ମାଗଣା?',w/2,w*.86);
    g.fillStyle='#8a7050';g.font=`500 ${Math.round(w*.030)}px IT`;spaced(g,'IS IT FREE?',w/2,w*.92,6);g.restore()}
  if(o.a>0){g.save();g.globalAlpha=clamp(o.a);
    g.fillStyle=INK;fitFont(g,'ନା','NSO','700',Math.round(w*.16),w-300);g.fillText('ନା',w/2,h*.84);
    g.fillStyle='#8a7050';g.font=`500 ${Math.round(w*.030)}px IT`;spaced(g,'NO',w/2,h*.89,6);g.restore()}}
function mutFace(g,w,h,o){
  paperFill(g,w,h,41);docHead(g,w,'MUTATION','ମ୍ୟୁଟେସନ');
  g.textAlign='center';g.fillStyle='#5b4632';g.font=`600 ${Math.round(w*.040)}px CGI`;
  g.fillText('Inherited land, recorded at the Tahsil',w/2,w*.40);
  g.fillStyle=TEAL;fitFont(g,'0%','CG','700',Math.round(w*.26),w-300);g.fillText('0%',w/2,w*.70);
  g.fillStyle=INK;fitFont(g,'ଷ୍ଟାମ୍ପ ଡ୍ୟୁଟି ନାହିଁ','NSO','700',Math.round(w*.070),w-220);
  g.fillText('ଷ୍ଟାମ୍ପ ଡ୍ୟୁଟି ନାହିଁ',w/2,w*.80);
  ruled(g,w,w*.92,3);
  sealStamp(g,w*.50,h*.84,o.seal,'MUTATED','#1f5a52');}
function igrFace(g,w,h){
  paperFill(g,w,h,47);
  g.strokeStyle='rgba(42,29,20,.20)';g.lineWidth=6;g.strokeRect(16,16,w-32,h-32);
  g.textAlign='center';g.fillStyle=INK;fitFont(g,'IGR ODISHA','CG','600',Math.round(h*.075),w-320);spaced(g,'IGR ODISHA',w/2,h*.16,8);
  g.fillStyle=GOLD;fitFont(g,'KNOW YOUR COST BEFORE YOU REGISTER',   'IT','600',Math.round(h*.040),w-300);
  spaced(g,'KNOW YOUR COST BEFORE YOU REGISTER',w/2,h*.245,3);
  const rows=[['CONSIDERATION','₹ 10,00,000'],['BENCHMARK','₹ 10,00,000'],
              ['STAMP DUTY  5%','₹ 50,000'],['REGISTRATION  2%','₹ 20,000']];
  rows.forEach(([a,b],i)=>{const y=h*.355+i*h*.108;
    g.fillStyle='rgba(42,29,20,.05)';g.fillRect(80,y-h*.062,w-160,h*.088);
    g.textAlign='left';g.fillStyle='#6b5a44';fitFont(g,a,'IT','500',Math.round(h*.036),w*.44);spaced(g,a,110,y,3,'left');
    g.textAlign='right';g.fillStyle=INK;g.font=`600 ${Math.round(h*.055)}px CG`;g.fillText(b,w-110,y+4)});
  const y=h*.86;g.fillStyle='#f0e2bd';g.fillRect(80,y-h*.070,w-160,h*.105);
  g.strokeStyle=GOLD;g.lineWidth=4;g.strokeRect(80,y-h*.070,w-160,h*.105);
  g.textAlign='left';g.fillStyle='#6b5a44';g.font=`500 ${Math.round(h*.042)}px IT`;spaced(g,'TOTAL',110,y,4,'left');
  g.textAlign='right';g.fillStyle=RUST;g.font=`700 ${Math.round(h*.070)}px CG`;g.fillText('₹ 70,000',w-110,y+6)}

// ---------------------------------------------------------------- per-frame
S.stamp=(()=>{const gp=new THREE.Group();const wood=M('#4a2612',.62);
  const sb=box(1.30,.24,.84,wood,0,.17,0,gp);
  box(1.24,.07,.78,M('#8a1a14',.7),0,.03,0,gp);
  const sh=new THREE.Mesh(new THREE.CylinderGeometry(.13,.21,.86,20),wood);sh.position.y=.72;sh.castShadow=true;gp.add(sh);
  const kn=new THREE.Mesh(new THREE.SphereGeometry(.24,24,14),wood);kn.position.y=1.24;kn.scale.y=.8;kn.castShadow=true;gp.add(kn);
  gp.visible=false;scene.add(gp);return gp})();

let ready=false;
window.render=async function(t){
  t=clamp(t,0,DUR);

  // ---- camera: one monotone path, one focal length, no cuts anywhere in the film
  const px=CP[0](t),py=CP[1](t),pz=CP[2](t);
  const lx=CL[0](t),ly=CL[1](t),lz=CL[2](t);
  cam.position.set(px+Math.sin(t*0.57)*0.14+Math.sin(t*0.23+1.1)*0.09,
                   py+Math.sin(t*0.37+1.7)*0.10,
                   pz);
  cam.lookAt(lx,ly,lz);
  sunFollow(lx,lz);
  fill.position.set(px,py+2.2,pz+1.0);

  // ---- 2.95-7.96  the extra seventy thousand, revealed on the word (5.65)
  const ex=ss(5.65,6.35,t);
  S.extra.face.material.opacity=1;S.extra.g.visible=t>2.0;
  S.extra.g.scale.y=lerp(.0,1,ss(2.6,3.6,t));
  S.extra.draw('x'+(ex>.5?1:0),(g,w,h)=>numFace(g,w,h,{od:'ଆହୁରି ଦେବାକୁ ହେବ',en:'EXTRA, AT THE REGISTRY',
    big:ex>.5?'₹ 70,000':'?',col:RUST,seed:9}));

  // ---- 7.96-9.95  the money goes to the government
  const fly=ss(7.96,10.6,t);
  S.notes.forEach((m,i)=>{const r=i/33,q=((i*37)%100)/100,k=clamp((fly-r*.40)/.60);
    m.visible=fly>.01&&k<.995;
    m.position.set(lerp(-5+q*4,-24,k)+Math.sin(k*5+i)*1.3,
                   lerp(1.4,9.5,Math.sin(k*3.1416)*.62+k*.60)+q*1.7,
                   lerp(-34,-46,k));
    m.rotation.set(-.6+k*.9+q,q*6+k*3.2,k*1.4+q*.8);
    m.scale.setScalar(lerp(1,.6,k))});

  // ---- 12.50-19.12  stamp duty: the deed, the name, the seal
  S.deed.draw('d'+Math.round(ss(14.34,16.40,t)*8)+'_'+Math.round(ss(17.4,18.6,t)*8),
    (g,w,h)=>deedFace(g,w,h,{name:ss(14.34,16.40,t),seal:ss(17.4,18.6,t)}));
  const sdrop=ss(16.80,17.55,t),slift=ss(17.9,18.9,t);
  S.stamp.visible=t>16.3&&t<19.4;
  if(S.stamp.visible){
    const dy=lerp(3.0,.42,Math.pow(sdrop,.7))+slift*3.4;
    S.stamp.position.set(S.deed.x+.55,S.deed.g.position.y+3.30+dy-1.2,S.deed.z+.55);
    S.stamp.rotation.y=S.deed.g.rotation.y;
    S.stamp.scale.setScalar(.9*ss(16.30,16.70,t)*(1-ss(19.0,19.4,t)))}
  S.stampDuty.g.visible=t>15.0;S.stampDuty.g.scale.y=ss(15.4,16.4,t);
  S.stampDuty.draw('sd'+(t>16.80?1:0),(g,w,h)=>numFace(g,w,h,{od:'ନିଜ ନାଁରେ କରିବାର ଖର୍ଚ୍ଚ',en:'STAMP DUTY',
    big:t>16.80?'5%':'',col:RUST,seed:11,sub:t>16.80?'₹ 50,000 ON TEN LAKH':''}));

  // ---- 19.12-26.41  registration fee
  S.regFee.g.visible=t>18.0;S.regFee.g.scale.y=ss(18.4,19.4,t);
  S.regFee.draw('rf',(g,w,h)=>numFace(g,w,h,{od:'ରେଜିଷ୍ଟ୍ରିର ଖର୍ଚ୍ଚ',en:'REGISTRATION FEE',
    big:'',col:TEAL,line:'the cost of registering the deed',seed:15}));
  S.regAmt.g.visible=t>23.2;S.regAmt.g.scale.y=ss(23.4,24.4,t);
  S.regAmt.draw('ra'+(t>24.25?1:0),(g,w,h)=>numFace(g,w,h,{od:'ଦୁଇ ପ୍ରତିଶତ',en:'TWO PERCENT',
    big:t>24.25?'2%':'',col:TEAL,seed:21,sub:t>24.25?'₹ 20,000':''}));

  // ---- 26.41-30.89  a lower price in the deed buys nothing
  S.lowDeed.draw('ld'+Math.round(ss(28.6,29.6,t)*8)+'_'+Math.round(ss(29.9,30.7,t)*8),
    (g,w,h)=>lowDeedFace(g,w,h,{cross:ss(28.6,29.6,t),no:ss(29.9,30.7,t)}));

  // ---- 30.89-41.29  the plots, their government rate, the benchmark
  S.plots.forEach(([m,hh,hi,cap],i)=>{
    const k=ss(31.0+i*.22,32.2+i*.22,t);
    m.scale.y=Math.max(k,.001);m.position.y=.22+hh*k/2;
    cap.visible=k>.05;cap.position.y=.22+hh*k+.13});
  S.benchBoard.g.visible=t>34.5;S.benchBoard.g.scale.y=ss(34.8,35.7,t);
  S.lowBoard.g.visible=t>36.4;S.lowBoard.g.scale.y=ss(36.7,37.6,t);

  // ---- 42.86-50.96  in her name
  S.nameBoard.g.visible=t>42.0;S.nameBoard.g.scale.y=ss(42.4,43.4,t);
  S.sixBoard.g.visible=t>45.0;S.sixBoard.g.scale.y=ss(45.3,46.3,t);
  S.savedBoard.g.visible=t>47.6;S.savedBoard.g.scale.y=ss(47.9,48.9,t);

  // ---- 50.96-61.93  gift deed
  S.gift.draw('g'+Math.round(ss(54.6,55.8,t)*8)+'_'+Math.round(ss(56.81,57.9,t)*8),
    (g,w,h)=>giftFace(g,w,h,{q:ss(54.6,55.8,t),a:ss(56.81,57.9,t)}));
  S.giftSon.g.visible=t>56.2;S.giftSon.g.scale.y=ss(56.5,57.5,t);
  S.giftSon.draw('gs',(g,w,h)=>numFace(g,w,h,{od:'ପୁଅକୁ ଦେଲେ',en:'TO A SON',big:'7%',col:RUST,seed:35}));
  S.giftDau.g.visible=t>58.6;S.giftDau.g.scale.y=ss(58.9,59.9,t);
  S.giftDau.draw('gd',(g,w,h)=>numFace(g,w,h,{od:'ଝିଅ ବା ବୋହୂଙ୍କୁ ଦେଲେ',en:'TO A DAUGHTER',big:'6%',col:TEAL,seed:37}));

  // ---- 61.93-67.85  inheritance, mutation
  S.mut.draw('m'+Math.round(ss(62.6,63.9,t)*8),(g,w,h)=>mutFace(g,w,h,{seal:ss(62.6,63.9,t)}));

  // ---- 67.85-72.53  the cost board
  S.igr.g.visible=t>66.8;S.igr.g.scale.y=ss(67.2,68.4,t);
  S.igr.draw('i',igrFace);
  // the coins drop while the voice asks "do you want to save money?"
  S.coins.forEach(([c,ox,oz,ph],i)=>{
    const k=ss(41.30+i*0.17,41.98+i*0.17,t);
    c.visible=k>0.001&&k<0.999;
    if(!c.visible)return;
    const e=k*k;
    c.position.set(ox*(1-e),lerp(5.2,2.44,e),oz*(1-e));
    c.rotation.set(ph+k*7,ph*2+k*5,ph*.5+k*3)});
  S.send.g.visible=t>71.6;S.send.g.scale.y=ss(71.9,73.0,t);
  S.send.draw('se',(g,w,h)=>numFace(g,w,h,{od:'ଏହି ଭିଡିଓ ପଠାନ୍ତୁ',en:'SEND THIS ON',
    big:'',col:INK,send:1,note:'TO SOMEONE BUYING LAND',seed:53}));

  if(!ready){ready=true}
  R.render(scene,cam);
};
// the delivered frame is the supersampled render averaged down to 1080x1920
{const o=document.createElement('canvas');o.width=1080;o.height=1920;
 const oc=o.getContext('2d');oc.imageSmoothingEnabled=true;oc.imageSmoothingQuality='high';
 window.shot=()=>{oc.drawImage(cv,0,0,1080,1920);return o.toDataURL('image/png')}}
window.DUR=DUR;
// one warm-up frame so every texture and shadow map exists before the first screenshot
await window.render(0);
await new Promise(r=>setTimeout(r,120));
window.READY=true;
