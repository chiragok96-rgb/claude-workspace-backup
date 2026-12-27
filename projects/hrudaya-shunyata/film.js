// HRUDAYARA EI SUNYATA - one place, one take: a stepwell shaped like a heart, at night, lit by diyas. A heart with a hole in it.
// She was beside him; the lamps die. He asks the well, his voice lights them again and comes back. The well shows what each hid from the other.
// Then the echo says "you" three times: the water shows her in his place, then her pointing at him, then himself.
import {THREE,Bag,swarm,line,mat,glow,rng,ss,clamp,lerp,pchip} from './vox.js';
import {lake} from './water.js';import {toy,HER,HIM} from './people.js';
const PI=Math.PI,TAU=PI*2,V3=THREE.Vector3;
const env=(t,a,b,c,d)=>ss(a,b,t)*(1-ss(c,d,t));
// ---- camera: one path, no cut; last pose = first pose
const KEYS=[
 {t:0,p:[-9,65,45],l:[0,0,-4.6]},{t:1.7,p:[-1.2,60,42],l:[0,0,-4.4]},{t:2.06,p:[0,28,25],l:[0,1.5,-4]},{t:2.42,p:[.12,2.5,3.6],l:[.02,2.2,-5]},{t:2.8,p:[-1.15,2.0,1.65],l:[.02,1.9,-5]},{t:3.8,p:[-.75,1.85,1.0],l:[0,1.9,-5]},{t:5.0,p:[-.1,3.5,8.0],l:[0,3.0,-5]},
 {t:5.75,p:[-3.4,2.1,1.0],l:[.1,2.3,-3.6]},{t:6.25,p:[-5.5,1.5,-2.6],l:[2.2,2.35,-3.3]},{t:7.35,p:[-5.2,1.5,-2.7],l:[2.2,2.4,-3.25]},{t:8.05,p:[-2.0,1.75,-.1],l:[-.42,1.86,-4]},{t:8.8,p:[-1.0,1.72,-.15],l:[-.42,1.9,-4]},{t:10.3,p:[-.55,1.74,-.35],l:[-.44,1.9,-4]},
 {t:11.0,p:[.75,2.55,4.7],l:[0,2.85,-6]},{t:13.4,p:[.1,2.45,3.95],l:[0,2.85,-6]},{t:15.4,p:[-.55,2.4,3.3],l:[0,2.85,-6]},{t:16.5,p:[1.5,3.5,5.5],l:[-.1,2.85,-5]},{t:18.3,p:[1.0,3.2,4.7],l:[-.15,2.75,-5]},
 {t:19.0,p:[-.25,1.97,4.56],l:[-.5,.36,-4]},{t:20.2,p:[-.4,1.9,4.2],l:[-.5,.34,-4]},{t:21.5,p:[-.55,1.85,3.95],l:[-.5,.33,-4]},{t:22.55,p:[-.65,1.82,3.8],l:[-.5,.32,-4]},{t:23.1,p:[-.3,14,16],l:[-.2,1,-4]},{t:23.55,p:[-5.5,48,37],l:[0,0,-4.2]},{t:23.93,p:[-9,65,45],l:[0,0,-4.6]}];
const CT=KEYS.map(k=>k.t),cf=(q,i)=>pchip(CT,KEYS.map(k=>k[q][i])),cp=[0,1,2].map(i=>cf('p',i)),cl=[0,1,2].map(i=>cf('l',i));
// words laid out for the camera at time `at` but standing in the world: d = distance, fy = height in frame (-1..1)
function W(words,{at,d,fx=0,fy=.5,w=.76,h=.066,...o}){const c=new THREE.PerspectiveCamera(46,.5625);c.position.set(...cp.map(f=>f(at)));c.lookAt(...cl.map(f=>f(at)));const H=Math.tan(23*PI/180)*d,g=line(words,{size:h*2*H,maxW:w*2*H*.5625,...WD,...o});
  g.position.set(fx*H*.5625,fy*H,-d).applyQuaternion(c.quaternion).add(c.position);g.quaternion.copy(c.quaternion);return g}
// words built out of the stone of the well house
const ON=(words,y,size,o={})=>{const g=new THREE.Group(),z=o.z??ZF+.1,a=line(words,{size,...WD,...o}),b=line(words.map(([w,t])=>[w,t]),{size,...WD,...o,color:'#04090c',lit:0,depth:1});b.position.set(size*.075,-size*.085,-.07);a.position.z=.05;g.add(b,a);g.position.set(o.x||0,y,z);g.userData.up=t=>{a.userData.up(t);b.userData.up(t)};g.userData.m=a.children.map(k=>k.material);return g};
const WD={lit:.85,shadow:false,outDur:.45,gap:.34,rows:44,edge:null,depth:7};
const IV='#ffe9c9',GO='#ffb84a',RO='#ff4a4a';
// ---- light: deep teal night, one family of warm lamps
const NIGHT={top:'#04101f',mid:'#0c2a44',low:'#2a4a60',midAt:.22,stars:1,fog:'#0a2035',near:70,far:230,sun:'#7db4f0',sunP:.7,amb:'#3a78c8',ground:'#4a3040',ambP:.8,dir:[-.55,.75,.35],size:26,bloom:.7,exp:1.2,sat:1.08};
const WELL={...NIGHT,near:18,far:80,size:11,sunP:.7,ambP:.6},SHOW={...WELL,sunP:.16,ambP:.34,exp:1.15,bloom:.6},MIRROR={...WELL,sunP:.75,ambP:.66,bloom:.62};
const E=(t,o)=>({t,...o});
// ---- the heart in plan: tip towards us, lobes and the well house at the back
const R0=13,ZC=3,ZF=-6.4,NL=7,TW=.9,TH=.8,GY=NL*TH,inP=(x,z)=>{const X=x/R0,Y=-(z-ZC)/R0,a=X*X+Y*Y-1;return a*a*a-X*X*Y*Y*Y<0};
const rim=[];for(let i=0;i<720;i++){const a=i/720*TAU,s=Math.sin(a);let lo=0,hi=2;const dx=Math.cos(a),dy=s;for(let n=0;n<30;n++){const m=(lo+hi)/2;inP(dx*m*R0,ZC-dy*m*R0)?lo=m:hi=m}rim.push([dx*lo*R0,ZC-dy*lo*R0])}
const depth=(x,z)=>{let m=1e9;for(const[a,b]of rim){const d=(a-x)**2+(b-z)**2;if(d<m)m=d}return Math.sqrt(m)*(inP(x,z)?1:-1)};
const HX=-.5,PZ=-3.72,PY=.16;               // where he sits: the edge of the landing
const LX=3.3,house=(x,z,m=0)=>Math.abs(x)<4.1+m&&z<ZF+m&&z>-13,land=(x,z,m=0)=>Math.abs(x)<LX+m&&z>=ZF-m&&z<PZ+m;

export default {dur:23.93,scripts:['or'],fonts:[['Cormorant','cormorant-garamond/files/cormorant-garamond-latin-500-italic.woff2',{style:'italic',weight:'500'}]],minSub:4,takes:[{from:0,to:30,sky:{top:'#024',mid:'#246',low:'#468',stars:1},fog:['#024',10,100],sun:{dir:[1,1,1],color:'#fff',power:1,size:20,at:t=>t<1.9||t>23.2?[0,2,0]:[0,2,-4]},ambient:['#fff','#888',1],
 env:[E(0,NIGHT),E(1.3,NIGHT),E(2.3,WELL),E(10.4,WELL),E(11.1,SHOW),E(15.7,SHOW),E(16.4,WELL),E(18.3,WELL),E(19,MIRROR),E(22.5,MIRROR),E(23.2,NIGHT),E(24,NIGHT)],
 keys:KEYS,build(s){const add=(o,...p)=>{if(p.length)o.position.set(...p);s.add(o);return o},R=rng(11);
  // ---- lamps: [x,y,z, normal angle]. Every lamp is a clay cup, a flame, and a pool of light on the stone
  const LP=[],lamp=(x,y,z,a,k=1)=>LP.push({x,y,z,a,k,d:Math.hypot(x-HX,z-PZ)+y*.4,r:R()});
  // terraces
  const st=new Bag(3,mat({roughness:.9})),S1=['#c4875a','#b97d52','#cf9362','#ad744c'],g=.5,D=new Map;const dk=(i,k)=>{const q=i+','+k;if(!D.has(q))D.set(q,depth((i+.5)*g,(k+.5)*g));return D.get(q)};
  for(let i=-34;i<34;i++)for(let k=-26;k<38;k++){const x=(i+.5)*g,z=(k+.5)*g,d=dk(i,k);if(d<-1.6||house(x,z,.7)||land(x,z,-.2))continue;const L=Math.min(NL,Math.floor(d/TW)+1);
    if(d<0){st.add(x,GY-.45,z,g*.97,1.2,g*.97,d>-.9?'#c99a6a':'#6d5a4c');continue}if(L>=NL&&d>NL*TW-.05)continue;const top=GY-L*TH,zig=0;st.add(x,top-.75-zig,z,g*.97,1.5,g*.97,S1[(R()*4)|0],{j:.09})}
  // lamps along each terrace edge, walked along inset copies of the rim
  for(let L=0;L<NL;L++){const ins=L*TW+(L?.2:-.35);let last=null,n=0;for(let i=0;i<rim.length;i++){const[a,b]=rim[i],[c,e]=rim[(i+4)%720];let nx=-(e-b),nz=c-a;const l=Math.hypot(nx,nz)||1;nx/=l;nz/=l;let sg=inP(a+nx*.6,b+nz*.6)?1:-1;const x=a+nx*sg*ins,z=b+nz*sg*ins;if(Math.abs(depth(x,z)-ins)>.16||house(x,z,.5)||land(x,z,.5))continue;const sp=L?1.55:1.15;if(last&&Math.hypot(x-last[0],z-last[1])<sp)continue;last=[x,z];n++;lamp(x,L?GY-(L)*TH-TH+TH:GY+.15,z,Math.atan2(nx*sg,nz*sg),L?1:1.25)}}
  // ---- the well house: carved wall with niches, a small Kalinga spire, a landing painted with white jhoti
  const h=new Bag(5,mat({roughness:.88})),pm=mat({roughness:.8}),pn=new Bag(25,pm),TEAL=new THREE.Color(.3,.92,1.12),WARM=new THREE.Color(1,1,1),S2=['#c98d5c','#bd8252','#d39866'],HT=7.4;
  for(let x=-4;x<4;x+=.5)for(let y=-1;y<HT;y+=.5){const cx=x+.25,cy=y+.25,panel=Math.abs(cx)<2.6&&cy>.4&&cy<5.9,niche=Math.abs(Math.abs(cx)-3.25)<.3&&[1.75,3.25,4.75].some(q=>Math.abs(cy-q)<.3);(panel?pn:h).add(cx,cy,ZF-1.6+(panel?-.0:.12)-(niche?.42:0)+(panel?0:(R()*.05)),panel?.501:.49,panel?.501:.49,3.2,niche?'#6b4630':panel?['#cf9360','#c98c5a','#d59a68'][(R()*3)|0]:S2[(R()*3)|0],{j:panel?.035:.08})}
  for(const y of[6.05,7.45])h.add(0,y,ZF-1.4,8.7,.2,3.5,'#dcb083');h.add(0,6.25,ZF-1.4,8.4,.12,3.5,'#a5343a');for(const q of[-1,1])for(let y=.6;y<6;y+=.45)h.add(q*2.72,y,ZF+.1,.24,.42,.3,Math.round(y/.45)%4===0?'#e6bd8c':'#b98a60');
  for(let i=0;i<17;i++)h.add(-4+i*.5,7.66,ZF+.2,.3,.26,.3,'#d8ac7f');
  for(let i=0;i<13;i++){const u=i/12,w=3.5*(1-u*u*.75);h.add(0,7.75+i*.42,ZF-2.6,w,.4,w,i%3===2?'#dcae80':'#b8875f');for(const q of[-1,1])h.add(q*w*.27,7.75+i*.42,ZF-2.6,w*.13,.41,w+.12,'#cfa074')}h.add(0,13.3,ZF-2.6,1.5,.4,1.5,'#e3b888');h.add(0,13.7,ZF-2.6,.5,.5,.5,'#f0b94a',{g:1.5});h.add(0,14.2,ZF-2.6,.16,.7,.16,'#f0b94a',{g:1.5});
  for(let x=-LX;x<LX-.01;x+=.55)for(let z=ZF;z<PZ-.05;z+=.536)h.add(x+.275,PY-.75,z+.268,.54,1.5,.526,['#a8473a','#9c4034','#b14e40'][(R()*3)|0],{j:.05});
  for(let x=-LX;x<LX-.01;x+=.275){h.add(x+.14,PY+.012,PZ-.12,.1,.02,.1,'#fff2dc',{ry:.785});h.add(x+.14,PY+.012,PZ-.28,.26,.02,.03,'#fff2dc')}
  const jh=(x,z,r)=>{for(let q=0;q<8;q++){const a=q/8*TAU;for(let i=1;i<4;i++)h.add(x+Math.cos(a)*r*i*.25,PY+.012,z+Math.sin(a)*r*i*.25,.11,.02,.05+.03*i,'#fff2dc',{ry:-a});h.add(x+Math.cos(a+.39)*r*.95,PY+.012,z+Math.sin(a+.39)*r*.95,.08,.02,.08,'#fff2dc',{ry:-a})}h.add(x,PY+.014,z,.1,.02,.1,'#f0a030')};jh(0,-5.05,.62);jh(-2.35,-5.05,.42);jh(2.35,-5.05,.42);
  add(st.build());add(pn.build());
  for(const q of[-1,1]){for(const y of[1.5,3.0,4.5])lamp(q*3.25,y,ZF-.12,0,1.1);lamp(q*3.02,PY,PZ-.25,0,1.15);}
  for(const q of[-1,1]){for(let y=1.05;y<5;y+=.68)lamp(q*2.17,y,ZF+.1,0,.95);lamp(q*1.86,5.25,ZF+.1,0,.95)}for(let x=-1.24;x<1.3;x+=.62)lamp(x,5.25,ZF+.1,0,.95);for(let x=-2.48;x<2.5;x+=.62)lamp(x,PY,ZF+.22,0,1.2);
  for(const l of LP)if(l.z>ZF&&l.z<ZF+.15)h.add(l.x,l.y-.04,l.z,.36,.08,.3,'#e0aa78');
  add(h.build());
  // marigold strings on the well house
  const mg=new Bag(7,mat({roughness:.75,emissive:'#a84a08',emissiveIntensity:.42}));const MG=['#ff9d1f','#ffb52e','#f47b16'],bead=(x,y,z,i,c)=>mg.add(x+(R()-.5)*.03,y,z+(R()-.5)*.03,.15,.14,.15,c||MG[i%3],{ry:i,rx:i*.7,j:.08});
  for(let sw=0;sw<4;sw++){const a=-2.72+sw*1.36;for(let i=0;i<=11;i++){const u=i/11;bead(a+u*1.36,6.12-Math.sin(u*PI)*.26,ZF+.24,i,i%6===0?'#fff1dc':null)}}for(const x of[-2.72,2.72])for(let i=0;i<30;i++)bead(x,5.9-i*.135,ZF+.32,i,i%8===7?'#c9253c':null);add(mg.build());
  // ---- the town asleep around the well
  const tw=new Bag(8),win=[];for(let i=-15;i<=15;i++)for(let k=-22;k<=17;k++){const x=i*4.4+(R()-.5)*1.4,z=k*4.4+(R()-.5)*1.4,d=depth(x,z);if(d>-4.6||(Math.abs(x)<18&&z<-15&&z>-37)||z>58)continue;const w=2.6+R()*1.5,l=2.6+R()*1.5,H=1.8+R()*2.6+(Math.hypot(x,z)>46?R()*3:0),c=['#3f5568','#4a5d6c','#5a5a62','#38505f','#6b5a56'][(R()*5)|0];if(R()<.14){for(let q=0;q<4;q++)tw.add(x+(R()-.5)*2,GY+1+R()*2,z+(R()-.5)*2,1.7,1.5,1.7,['#1f4a47','#275a50','#1b3f42'][(R()*3)|0]);continue}
    tw.add(x,GY+H/2,z,w,H,l,c);if(R()<.45){for(let q=0;q<3;q++)tw.add(x,GY+H+.18+q*.34,z,w*(1.12-q*.36),.36,l*1.1,['#8a3d34','#7a352f','#96473a'][(R()*3)|0])}else{tw.add(x,GY+H+.12,z,w+.2,.24,l+.2,'#71808a');if(R()<.5)tw.add(x+w*.2,GY+H+.6,z-l*.2,w*.4,.9,l*.4,c)}
    for(let q=0;q<3;q++)if(R()<.72)win.push([x+(q-1)*w*.3,GY+.7+R()*(H-1.2),z+l/2+.03]);if(R()<.4)win.push([x-w/2-.03,GY+H*.55,z,1])}
  for(let x=-68;x<68;x+=2)for(let z=-100;z<62;z+=2){const d=depth(x+1,z+1);if(d>-2.2)continue;tw.add(x+1,GY-.45,z+1,2.01,.6,2.01,d>-5?['#5d5a58','#54534f'][(R()*2)|0]:['#2b4048','#27393f','#30474c'][(R()*3)|0])}
  add(tw.build());add(swarm(win.length,['#ffc565','#ffad4a','#ffdc94'],(i,t,O)=>{const[x,y,z,sd]=win[i];O.position.set(x,y,z);O.scale.set(sd?.05:.42,.55,sd?.42:.05)},{seed:12,m:glow(),gain:1.25}));
  // ---- water at the bottom of the heart
  const sea=lake(10.5,s);add(sea,0,0,2);sea.camera&&sea.camera.layers.enable(2);const WU=sea.userData.U;WU.deep.value.set('#04212e');
  // ---- how bright a lamp is: they die, his voice wakes them, the echo runs through them
  const on=(l,t)=>{let v=1-ss(3.15+l.d*.085,3.45+l.d*.085,t);v=Math.max(v,ss(6.42+l.d*.03,6.68+l.d*.03,t));if(t>8.4&&t<10.9)for(let n=0;n<3;n++){const q=8.75+n*.55+(16-l.d)*.05;v+=.8*env(t,q-.12,q,q+.05,q+.4)}v*=1-(l.z>ZF&&l.z<ZF+.3&&Math.abs(l.x)<2.6?.94:.6)*env(t,10.6,11.1,15.6,16.2);if(t>16.4&&t<19)for(let n=0;n<4;n++){const q=16.55+n*.55+l.d*.055;v+=1.1*env(t,q-.12,q,q+.05,q+.4)}v*=1-(l.z>ZF&&l.z<ZF+.3&&Math.abs(l.x)>2.55?.8:Math.abs(l.x)>1.9&&l.y>.6?.72:.35)*env(t,18.5,18.9,22.6,23.1);return v*l.k};
  const cup=new Bag(9);for(const l of LP){cup.add(l.x,l.y+.05,l.z,.2,.1,.2,'#8f4b2c',{ry:l.a});cup.add(l.x,l.y+.11,l.z,.26,.05,.26,'#b5673c',{ry:l.a})}add(cup.build(false));
  add(swarm(LP.length*2,['#ff8a22','#ffd27a'],(i,t,O,r)=>{const l=LP[i>>1],v=on(l,t);if(v<.03)return false;const f=1+.13*Math.sin(t*(11+r[0]*5)+r[1]*9)+.07*Math.sin(t*23+r[2]*9),k=Math.min(1.25,v)*(cam0>25?1.9:1);O.position.set(l.x+Math.sin(t*7+r[1]*9)*.012,l.y+.15+(i&1?.06:.1)*f*k,l.z);O.rotation.y=l.a+.785;const w=i&1?.05:.085,H=cam0>25?1:.8;O.scale.set(w*k,(i&1?.13:.24)*f*k*H,w*k)},{seed:13,m:glow(),gain:2.1}));
  const gc=document.createElement('canvas');gc.width=gc.height=128;{const q=gc.getContext('2d'),r=q.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.25,'rgba(255,255,255,.5)');r.addColorStop(.6,'rgba(255,255,255,.13)');r.addColorStop(1,'rgba(255,255,255,0)');q.fillStyle='#000';q.fillRect(0,0,128,128);q.fillStyle=r;q.fillRect(0,0,128,128)}
  const pool=new THREE.InstancedMesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(gc),blending:THREE.AdditiveBlending,transparent:true,depthWrite:false,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4}),LP.length*2),PO=new THREE.Object3D,PCc=new THREE.Color;pool.frustumCulled=false;pool.setColorAt(0,PCc);add(pool);
  const poolUp=t=>{LP.forEach((l,i)=>{const v=on(l,t)*(.92+.08*Math.sin(t*9+l.r*30));for(const q of[0,1]){PO.rotation.set(0,0,0);if(q){PO.position.set(l.x-Math.sin(l.a)*.23,l.y+.42,l.z-Math.cos(l.a)*.23);PO.rotation.y=l.a;PO.scale.set(2.3,1.9,1)}else{PO.position.set(l.x+Math.sin(l.a)*.12,l.y+.03,l.z+Math.cos(l.a)*.12);PO.rotation.x=-PI/2;PO.scale.set(2.5,2.5,1)}PO.updateMatrix();pool.setMatrixAt(i*2+q,PO.matrix);PCc.set('#ff8a30').multiplyScalar(v*(q?.62:.72));pool.setColorAt(i*2+q,PCc)}});pool.instanceMatrix.needsUpdate=pool.instanceColor.needsUpdate=true};
  let cam0=60;
  // ---- the two of them, and what the water shows instead of him
  const mats=o=>{const S=new Set;o.traverse(m=>{if(m.isMesh)for(const k of[].concat(m.material))S.add(k)});return[...S]};
  const he=add(toy(HIM)),she=add(toy(HER)),mHer=add(toy({...HER,seed:11})),mHim=add(toy({...HIM,seed:7}));for(const o of[mHer,mHim])o.traverse(m=>m.layers.set(2));
  for(const o of[mHer,mHim]){const f=new THREE.Mesh(new THREE.BoxGeometry(.06,.14,.06),new THREE.MeshStandardMaterial({color:o===mHer?HER.skin:HIM.skin}));f.position.set(0,-.1,.02);f.layers.set(2);o.userData.hand[1].add(f);o.userData.fin=f}
  const lay=(o,n)=>{if(o.userData.ln!==n){o.userData.ln=n;o.traverse(m=>m.layers.set(n))}};
  const cut=new THREE.Plane(new V3(-1,0,0),0);for(const m of mats(she)){m.clippingPlanes=[cut];m.clipShadows=true}
  const here=t=>t<8?1-ss(3.0,4.05,t):t<13?ss(10.75,11.2,t):1-ss(15.75,16.35,t);
  const PCS=['#ff9d1f','#ffb52e','#f4761a','#c9253c','#fff1dc'];
  add(swarm(700,PCS,(i,t,O,r)=>{if(t<2.9||t>18.4)return false;const sit=t<8,rise=t>8&&t<13,P=sit?[-HX,PY,PZ]:[.74,PY,-4.95],y0=r[1]*(sit?1.35:1.8),x0=(r[0]-.5)*.66,g=.5-x0/1.3;const T0=sit?lerp(3.05,4.0,g):rise?lerp(10.78,11.15,1-g):lerp(15.78,16.3,g),q=rise?(T0-t)/.6:(t-T0)/2.0;if(q<=0||q>=1)return false;const k=q*q*.6+q*.4;
    O.position.set(P[0]+x0+k*(.6+r[2]*2.4)+Math.sin(q*7+r[3]*9)*.2*q,Math.max(.04,P[1]+y0+k*(.5+r[3]*2.2)-q*q*1.4*r[4]),P[2]+(r[4]-.5)*.4+k*(r[2]-.25)*2.4);O.rotation.set(q*r[2]*9+r[0]*6,q*r[3]*9,q*4);O.scale.set(.095,.03,.08).multiplyScalar((.7+.6*r[4])*Math.min(1,(1-q)*2.2))},{seed:21,m:mat({emissive:'#8a3a10',emissiveIntensity:.35})}));
  // fireflies, petals afloat
  add(swarm(150,['#ffd98a','#ffbf5a'],(i,t,O,r)=>{if(t<2.1||t>23)return false;O.position.set((r[0]-.5)*13+Math.sin(t*.5+r[2]*9)*.5,.6+r[1]*7+Math.sin(t*.7+r[3]*9)*.3,-5.6+r[2]*8);if(cam1.distanceTo(O.position)<2.4||Math.abs(O.position.x)<1.9&&O.position.y<2.5)return false;O.scale.setScalar((.014+.016*r[4])*(.5+.5*Math.sin(t*2.2+i)))},{seed:31,m:glow(),gain:1.6}));const cam1=new V3;
  add(swarm(90,PCS,(i,t,O,r)=>{const a=r[0]*TAU,q=1.2+r[1]*5;O.position.set(Math.cos(a)*q*1.1+Math.sin(t*.3+r[2]*9)*.1,.03,1+Math.sin(a)*q*.8);if(O.position.z<PZ+.4||Math.abs(O.position.x-HX)<1.1&&O.position.z<1.2||t>18&&t<23&&O.position.z<2.4)return false;O.rotation.set(0,r[3]*6+t*.1,0);O.scale.set(.13,.03,.1)},{seed:33,m:mat({roughness:.7})}));
  // ---- his voice: rings across the water; and the answer coming back to his ear
  const NR=130,ring=(n,f)=>add(swarm(NR*n,['#ffd58a','#ffc060','#fff0cc'],(i,t,O)=>{const q=f((i/NR)|0,t);if(!q)return false;const a=(i%NR)/NR*TAU;O.position.copy(q.p).addScaledVector(q.u,Math.cos(a)*q.r).addScaledVector(q.v,Math.sin(a)*q.r);O.lookAt(q.p);O.scale.set(q.s,q.s,q.s)},{seed:41,m:glow(),gain:1.3})),basis=(a,b)=>{const d=b.clone().sub(a).normalize(),u=new V3(0,1,0).cross(d).normalize();return{u,v:d.clone().cross(u)}};
  const M0=new V3(HX,1.5,PZ+.35),M1=new V3(HX+3.4,2.1,.6),B1=basis(M0,M1);
  ring(5,(n,t)=>{const q=(t-6.38-n*.19)/.95;if(q<=0||q>=1)return;return{p:M0.clone().lerp(M1,q),r:.06+q*.85,s:.026*(1-q)*Math.min(1,q*9)+.004,u:B1.u,v:B1.v}});
  // ---- the lantern they stand around, one flower each, and their shadows
  const lan=new Bag(14);lan.add(0,.04,0,.5,.08,.5,'#8f4b2c');lan.add(0,.12,0,.62,.08,.62,'#b5673c');const lanM=add(lan.build(),0,PY,-4.15);
  const LO=t=>env(t,10.6,11.1,15.55,16.0)*(1-.35*env(t,14.8,14.95,15.0,15.2));add(swarm(16,['#ffb13d','#ffe08a','#ff7a2a'],(i,t,O,r)=>{const a=LO(t);if(a<=0)return false;const q=(r[0]+t*1.9)%1;O.position.set(Math.sin(t*9+r[1]*9)*.03+(r[1]-.5)*.2*(1-q),PY+.18+q*.42*a,-4.15+(r[2]-.5)*.18*(1-q));O.scale.setScalar(.12*(1-q)*a)},{seed:51,m:glow(),gain:2.1}));
  const flw=who=>{const k=new Bag(15,mat({roughness:.6}));k.add(0,-.12,0,.028,.32,.028,'#4f8f4a');k.add(.05,-.1,0,.1,.025,.05,'#4f8f4a',{rz:.5});for(let l=0;l<3;l++)for(let q=0;q<7-l*2;q++){const a=q/(7-l*2)*TAU+l;k.add(Math.cos(a)*(.085-l*.028),.05+l*.03,Math.sin(a)*(.085-l*.028),.075,.09,.035,['#d3162e','#e8283f','#ff4d5e'][l],{ry:-a+PI/2,rx:.5-l*.2})}const m=k.build();who.userData.hand[who===he?0:1].add(m);return m};
  const inv=new V3,flowers=[flw(he),flw(she)];
  const PXW=150,PXH=118,sc=document.createElement('canvas');sc.width=PXW;sc.height=PXH;const sg=sc.getContext('2d'),stx=new THREE.CanvasTexture(sc);stx.magFilter=THREE.NearestFilter;stx.minFilter=THREE.LinearFilter;stx.generateMipmaps=false;stx.colorSpace=THREE.SRGBColorSpace;
  const SW=5.2,shp=add(new THREE.Mesh(new THREE.PlaneGeometry(SW,SW*PXH/PXW),new THREE.MeshBasicMaterial({map:stx,transparent:true,depthWrite:false,fog:false})),0,PY+SW*PXH/PXW/2,ZF+.03);
  // one shadow: a hand in front that gives a flower, a hand behind that holds a knife (kn 0..1 drawn, hot 0..1 red, up 0..1 raised)
  const fig=(x,dir,girl,{kn,hot,up,sway,st,fl})=>{const g=sg,K='#1c0d0c',Q=(a,b,c,d)=>{g.fillStyle=K;g.fillRect(a,b,c,d)},ln=(w,c,...p)=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap='butt';g.beginPath();g.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)g.lineTo(p[i],p[i+1]);g.stroke()};g.save();g.translate(x,PXH);g.scale(dir*1.06,1.06);g.translate(sway,0);
    if(girl){for(let q=0;q<9;q++)Q(-8-q*.9,-34+q*3.8,16+q*1.8,4);Q(-7,-54,13,21)}else{Q(-8,-54,16,32);Q(-6,-24,5,24);Q(2,-24,5,24);Q(-6,-3,8,3);Q(2,-3,8,3)}Q(-3,-58,6,5);Q(-11,-79,21,21);Q(10,-70,2,3);
    if(girl){Q(-13,-82,23,8);Q(-14,-78,7,20);Q(-15,-60,6,30);Q(-14,-31,4,6);Q(7,-83,3,3)}else{Q(-13,-83,24,8);Q(-13,-78,6,13);Q(-9,-86,19,4);Q(8,-78,4,5)}
    const fx=lerp(18,22.5,st),fy=lerp(-43,-47,st);ln(5,K,3,-50,lerp(10,13,st),-41,fx,fy);if(fl)ln(1.7,K,fx+.5,fy+9,fx+2,fy-7);g.fillStyle=K;if(st<.98&&fl)g.fillRect(fx-1,fy-13,6,6);if(st<.98&&fl)for(let q=0;q<7;q++){const a=q/7*TAU;g.fillRect(fx+2+Math.cos(a)*3.2-2,fy-10+Math.sin(a)*3.2-2,4,4)}
    const hx=lerp(-10,-17,up),hy=lerp(-30,-33,up);ln(5,K,-4,-50,lerp(-11,-15,up),-42,hx,hy);if(kn>0){const c=`rgb(${Math.round(lerp(28,240,hot))},${Math.round(lerp(13,40,hot))},${Math.round(lerp(12,42,hot))})`;g.translate(hx,hy);g.rotate(lerp(-.1,-.42,up));g.scale(1.12,1.12*kn);g.fillStyle=c;g.fillRect(-1.6,1,3.2,6.5);g.fillRect(-5,-1,10,2.4);g.beginPath();g.moveTo(-2.7,-1);g.lineTo(2.7,-1);g.lineTo(2.3,-16);g.lineTo(0,-23);g.lineTo(-2.3,-16);g.fill()}g.restore()};
  const heart=(k,br)=>{const g=sg;for(const d of[-1,1]){g.save();g.translate(75+d*(br>0?1.5:0)+75-75+d*br*8,PXH-58+br*br*9);g.rotate(d*br*.55);g.scale(k*d,k);g.globalAlpha=1-ss(.7,1,br);g.fillStyle='#1c0d0c';g.beginPath();const z=br>0?1:0;g.moveTo(0,-8);g.bezierCurveTo(3,-15,15,-15,15,-5);g.bezierCurveTo(15,3,6,8,0,15);g.lineTo(d*2.4*z,9);g.lineTo(-d*2.2*z,3);g.lineTo(d*2.2*z,-3);g.closePath();g.fill();g.restore()}};
  // ---- words, each made of the place it stands in
  const sky=line([['ହୃଦୟର',.14]],{...WD,size:5.6,depth:15,color:IV,out:1.84,exit:'rise',outDur:.28,lit:1.0});sky.position.set(0,GY+3.4,-24);sky.rotation.x=-.62;      // standing on the roofs of the town
  const thi=line([['ଏଇ',1.42]],{...WD,size:3.7,depth:9,color:GO,out:1.9,exit:'burst',outDur:.24,lit:1.3,inDur:.22});thi.position.set(0,1.2,2.6);thi.rotation.x=-.95;thi.traverse(o=>o.layers.set(1));                 // afloat in the hole of the heart
  const emp=ON([['ଶୂନ୍ୟତାକୁ',2.42]],3.3,.66,{color:'#ffffff',out:4.5,exit:'fall',outDur:.4,inDur:.5});                                     // lit like a lamp, dies with the lamps
  const ask=line([['ଆଜି',5.72],['ପଚାରି',6.36,{color:GO}]],{...WD,size:1.5,depth:12,color:IV,out:7.42,exit:'wind',outDur:.35});ask.position.set(13.2,GY+.42,-3.55);ask.rotation.y=-PI/2+.14;   // standing on the rim of the well
  const hear=[W([['ମୁଁ',7.68],['ଯେବେ',7.92]],{at:9.6,d:5.6,fy:.62,h:.05,color:IV,out:10.3,exit:'rise'}),W([['ଶୁଣେ',9.02,{color:GO}]],{at:9.6,d:5.5,fy:.37,h:.092,color:GO,out:10.35,exit:'rise'})];
  const bet=ON([['ପ୍ରତାରଣା',11.16]],4.2,.68,{color:'#ffffff',out:12.16,exit:'burst',outDur:.3});                                       // sweet at first, then it shows its colour
  const wd=[sky,thi,emp,ask,...hear,bet,
   ON([['କିଏ',12.46]],4.6,.48,{x:-1.12,color:IV,out:15.6,exit:'fall'}),ON([['କାହାକୁ',13.48]],4.6,.48,{x:.95,color:IV,out:15.64,exit:'fall'}),ON([['ଦେଇଛି',14.8]],3.86,.58,{color:RO,out:15.6,exit:'fall',inDur:.22}),
   ON([['ପ୍ରତିଧ୍ୱନି',16.6],['କହେ',17.94,{color:GO}]],4.5,.56,{color:IV,out:18.35,exit:'rise',outDur:.35}),
   ...[0,1].map(i=>ON([['ପ୍ରତିଧ୍ୱନି',16.98+i*.34]],[3.74,3.2][i],[.39,.26][i],{color:['#eab377','#c98f5a'][i],lit:[.62,.5][i],out:18.4+i*.06,exit:'rise',outDur:.32})),
   ...[[18.82,20.05,.37,.44,.2,-1.5,IV],[20.24,21.4,.4,-1.3,.2,-1.5,IV],[21.58,22.6,.56,HX,2.36,ZF+.6,GO]].map(([a,b,z,x,y,Z,c])=>{const g=line([['ତୁମେ',a]],{...WD,size:z,depth:9,color:c,lit:Z>-2?.6:.85,edge:Z>-2?'#08181f':null,out:b,exit:'rise',outDur:.35});g.position.set(x,y,Z);return g})];
  wd.forEach(g=>add(g));wd.slice(-3).forEach(g=>g.traverse(o=>o.layers.set(1)));// the three ତୁମେ are not mirrored in the water
  const tint=(g,c,e)=>g.userData.m.forEach(m=>{m.color.copy(c);m.emissive.copy(c);m.emissiveIntensity=e}),T1=new THREE.Color,CG=new THREE.Color('#ffc977'),CA=new THREE.Color('#c3cdd2'),CI=new THREE.Color(IV),CR=new THREE.Color(RO);
  // ---- the small English line: one size on screen, hung under its word, never in the mirror
  const cap=(str,a,b,x,y,z)=>{const c=document.createElement('canvas');c.width=1400;c.height=160;const q=c.getContext('2d');q.font="italic 500 104px Cormorant";q.letterSpacing='2px';q.textAlign='center';q.fillStyle='#fff';q.fillText(str,700,106);const tx=new THREE.CanvasTexture(c);tx.anisotropy=8;const m=new THREE.Mesh(new THREE.PlaneGeometry(1,160/1400),new THREE.MeshBasicMaterial({map:tx,color:new THREE.Color(1.18,1.1,1.0),transparent:true,depthTest:false,depthWrite:false,fog:false}));m.renderOrder=99;m.frustumCulled=false;m.layers.set(1);add(m);return{m,a,b,p:new V3(x,y,z)}};
  const EN=[cap('this emptiness of my heart',.35,1.7,.9,GY+.6,-21.7),cap('this emptiness of my heart',2.62,4.5,0,2.86,ZF),cap('today, when I ask it',5.95,7.35,13.2,GY+2.7,-3.55),cap('and listen',9.1,10.2,-.44,2.5,-5.6),cap('betrayal',11.3,12.1,0,3.8,ZF),cap('who gave it to whom?',12.6,15.5,0,3.56,ZF),cap('the echo says',16.8,18.25,0,2.84,ZF),cap('you',18.95,20,.44,-.1,-1.5),cap('you',20.36,21.35,-1.3,-.1,-1.5),cap('you',21.7,22.5,HX,2.1,ZF+.6)],cv=new V3;
  const capUp=(t,cam)=>{for(const e of EN){const o=env(t,e.a,e.a+.3,e.b-.05,e.b+.12);e.m.visible=o>.01;if(!e.m.visible)continue;cv.copy(e.p).project(cam);const H=Math.tan(cam.fov*PI/360),w=2*H*.5625*(1400*(46/104)/1080);e.m.position.set(cv.x*H*.5625,cv.y*H,-1).applyMatrix4(cam.matrixWorld);e.m.quaternion.copy(cam.quaternion);e.m.scale.set(w,w,1);e.m.material.opacity=o*.96}};
  // ---- light on faces
  const key=add(new THREE.PointLight('#ffc48a',0,6.1,1.1)),rimL=add(new THREE.PointLight('#4fa8ff',0,9,1.1)),low=add(new THREE.PointLight('#ff8f3c',0,16,1.4));
  // ---- poses
  const mix=(a,b,u)=>{const o={...b};for(const k of['armL','armR'])if(a[k]&&b[k])o[k]=a[k].map((v,i)=>lerp(v,b[k][i],u));for(const k of['headX','headY','lean','tilt','wind','sit'])o[k]=lerp(a[k]||0,b[k]||0,u);return o};
  const PS=L=>t=>{let i=L.length-1;while(i>0&&t<L[i][0])i--;const a=L[i][1](t),w=L[i][2]??.3;return i&&t<L[i][0]+w?mix(L[i-1][1](t),a,ss(0,1,(t-L[i][0])/w)):a};
  const TC=t=>env(t,11.3,11.92,15.5,15.95),give=t=>[lerp(-1.0,-1.38,TC(t)),lerp(-.05,-.2,TC(t)),lerp(.6,.12,TC(t))];
  const heP=PS([[0,t=>({sit:1,face:t<3.1?'smile':'sad',armL:[-.6,.12,.3],armR:[-.6,.12,.3],headY:.42*env(t,2,2.4,4.1,4.7),headX:.3*ss(4.2,4.8,t)})],
   [5.75,t=>({sit:1,lean:.16*env(t,6.25,6.45,7.2,7.5),armL:[-1.78,-.24,1.35],armR:[-1.78,-.24,1.35],headX:-.1,face:t>6.36&&t<7.25?'shout':'sad'}),.4],
   [7.5,()=>({sit:1,armL:[-.6,.12,.3],armR:[-.6,.12,.3],face:'sad'}),.4],[8.6,t=>({sit:1,armR:[-.6,.12,.3],armL:[-2.05,.6,1.95],tilt:.16,headY:.05,headX:.03,face:t>8.95&&t<10.35?'shut':'sad'}),.4],
   [10.36,t=>({sit:0,walk:t<10.95?t*11:null,amp:.7,armL:give(t),armR:[.55,.1,.9],lean:.07*TC(t),face:t<15.45?'smile':'sad',headX:.05+.15*ss(15.4,15.7,t)}),.45],
   [15.95,t=>({sit:0,walk:t*11,amp:.7,armL:[-.2,.12,.3],armR:[-.2,.12,.3],face:'sad'}),.25],[16.2,()=>({sit:1,armL:[-.6,.12,.3],armR:[-.6,.12,.3],headX:-.05,face:'sad'}),.4],[18.5,t=>({sit:1,lean:.17,armL:[-.75,.2,.2],armR:[-.75,.2,.2],headX:.07+.05*ss(21.6,22.2,t),face:t<20.2?'open':'sad'}),.5]]);
  const sheP=PS([[0,()=>({sit:1,face:'smile',armL:[-.6,.12,.3],armR:[-.6,.12,.3],headY:-.42,wind:.2})],[10,t=>({armR:give(t),armL:[.55,.1,.9],lean:.07*TC(t),face:t<15.45?'smile':'sad',headX:.05+.15*ss(15.4,15.7,t),wind:.15})]]);
  const point=(t,a)=>({sit:1,lean:.3,armL:[-.75,.2,.2],armR:[lerp(-.75,-.5,ss(a,a+.45,t)),lerp(.2,.42,ss(a,a+.45,t)),lerp(.2,.0,ss(a,a+.45,t))],headX:.12});
  // the water changes its mind: dark for a moment, then somebody else
  const SW1=[18.62,20.12,21.46],hush=t=>t<18?0:Math.max(...SW1.map(q=>env(t,q-.16,q,q+.03,q+.36)));
  return (t,cam)=>{capUp(t,cam);{const u=ss(3.1,4.3,t);tint(emp,T1.copy(CG).lerp(CA,u),lerp(1.15,.5,u))}tint(bet,T1.copy(CI).lerp(CR,ss(11.62,11.9,t)),.85);cam1.copy(cam.position);cam0=cam.position.y;cam.layers.enable(1);poolUp(t);
   const memory=t>10.68&&t<16.32;{const u=env(t,10.38,10.98,15.95,16.55),st=Math.sin(u*PI)*.1;he.position.set(lerp(HX,-.74+.222*TC(t),u)-st*1.6,PY-.02,lerp(PZ-.02,-4.95,u));he.rotation.y=lerp(0,PI/2-.5,ss(.15,1,u))+(t>12?-1:1)*Math.sin(u*PI)*.35}he.userData.pose(t,heP(t));lay(he,t>18.62&&t<22.9?1:0);
   const hr=here(t);she.visible=hr>0&&(t<5||t>10);she.position.set(...(memory?[.74-.222*TC(t),PY,-4.95]:[-HX,PY-.02,PZ-.02]));she.rotation.y=memory?-PI/2+.5:0;she.userData.pose(t,sheP(t));cut.constant=hr>=1?1e3:she.position.x+lerp(-.75,.75,hr);
   flowers.forEach((f,i)=>{const w=i?she:he;f.scale.setScalar(Math.max(.001,env(t,10.9,11.15,15.65,15.95)));f.visible=t>10.8&&t<16;w.updateMatrixWorld();f.parent.getWorldQuaternion(f.quaternion).invert();f.position.set((i?-1:1)*.085*TC(t),.1*TC(t),.045).applyQuaternion(f.quaternion);f.quaternion.multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(0,0,(i?1:-1)*.5*TC(t))))});
   // mirror figures live only in the reflection
   const mir=t>18.62&&t<22.9;mHer.visible=mir&&t<SW1[2];mHim.visible=mir&&t>=SW1[2];for(const o of[mHer,mHim]){o.position.set(HX,PY-.02,PZ-.02);o.rotation.y=0}
   mHer.userData.fin.scale.y=ss(20.15,20.5,t)+.01;if(mHer.visible)mHer.userData.pose(t,t<SW1[1]?{sit:1,lean:.3,armL:[-.75,.2,.2],armR:[-.75,.2,.2],headX:.12,face:'smile',wind:.1}:{...point(t,20.15),face:'sad',wind:.1});if(mHim.visible)mHim.userData.pose(t,{...point(t,21.5),face:'sad'});
   WU.t.value=t;WU.hush.value=Math.max(hush(t),.85*ss(14,32,cam0));WU.calm.value=t>18.4&&t<23?.28:1;WU.rp.value.set(HX,t<10?PZ+.8:PZ+1.5,0,0);WU.pulse.value=1.1*env(t,6.5,6.8,7.6,8.8)+.8*env(t,16.5,17,18.2,18.7)+.9*Math.max(...SW1.map(q=>env(t,q-.12,q+.05,q+.1,q+.6)));
   key.position.set(HX+1.7,2.5,-.9);let ki=(3.4+1.1*env(t,2.2,2.6,3.6,4.2)+1.0*env(t,8,8.6,10.2,10.6))*(1-.62*env(t,3.9,4.7,6.4,6.9));ki=lerp(ki,1.5,env(t,10.6,11.1,15.7,16.2));ki=lerp(ki,4.6,env(t,18.5,19,22.7,23));key.intensity=ki*1.5;const mq=env(t,18.5,19,22.7,23);key.position.y=lerp(2.5,1.15,mq);key.position.z=lerp(-.9,-1.3,mq);key.position.x=lerp(HX+1.7,HX+.9,mq);if(t>5.6&&t<7.9)key.position.set(lerp(HX+1.7,HX-1.2,env(t,5.7,6.2,7.4,7.9)),2.2,lerp(-.9,-1.3,env(t,5.7,6.2,7.4,7.9)));
   rimL.position.set(HX-1.6,3.2,-5.2);rimL.intensity=2.2*(1-env(t,10.6,11,15.7,16.2));low.position.set(0,PY+.7,-3.95);low.intensity=LO(t)*5.5*(1+.05*Math.sin(t*17)+.04*Math.sin(t*29));
   pm.color.copy(TEAL).lerp(WARM,env(t,10.55,11.05,15.7,16.3));const a=LO(t);lanM.scale.setScalar(Math.max(.001,env(t,10.5,10.9,15.8,16.2)));lanM.visible=t>10.4&&t<16.3;shp.visible=a>0;if(a>0){sg.clearRect(0,0,PXW,PXH);const st=TC(t),sy=Math.sin(t*2.1)*.5*(1-st);heart(ss(11.86,12.1,t)*(1+.045*Math.sin(t*5.2)),clamp((t-14.86)/.85));fig(47,1,0,{kn:ss(11.5,11.8,t),hot:.5*ss(11.6,11.9,t)+.5*ss(12.42,12.62,t),up:ss(11.5,11.85,t),sway:sy,st,fl:t<13});fig(103,-1,1,{kn:ss(11.5,11.8,t),hot:.5*ss(11.6,11.9,t)+.5*ss(13.44,13.66,t),up:ss(11.5,11.85,t),sway:-sy,st,fl:t<13});stx.needsUpdate=true;shp.material.opacity=.86*a}
  }}}]};
