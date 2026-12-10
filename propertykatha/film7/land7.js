// The outdoor half of the film. Refined low-poly, lit at golden hour: the light does the work,
// not polygon count. Same renderer as the desk so the two worlds can dissolve into each other.
import * as THREE from 'three';
import {clamp,lerp,ss,sm,rng,makeNoise,fbmOf,cnv,pix,tex,spaced,fitFont} from '../film3/lib.js';

const SUNC='#ffd59a';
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
function plateT(w,h,od,en,hot){const c=cnv(w,h),g=c.getContext('2d');
  g.fillStyle=hot?'#f4e6c4':'#e9dcbe';g.fillRect(0,0,w,h);g.strokeStyle='#a87a30';g.lineWidth=8;g.strokeRect(6,6,w-12,h-12);
  g.textAlign='center';g.fillStyle='#3a2410';fitFont(g,od,'NSO','700',Math.round(h*.46),w-60);g.fillText(od,w/2,h*.56);
  g.fillStyle='#8a5a12';g.font=`600 ${Math.round(h*.13)}px IT`;spaced(g,en,w/2,h*.85,4);return tex(c)}

const M=(c,r=.95,m=0)=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m});
function box(w,h,d,mat,x,y,z,p){const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mat);o.position.set(x,y,z);
  o.castShadow=o.receiveShadow=true;p&&p.add(o);return o}
function tree(p,x,z,s,seed,dark){const g=new THREE.Group(),R=rng(seed);
  const tr=new THREE.Mesh(new THREE.CylinderGeometry(.14*s,.30*s,3.4*s,8),M('#6b4a2c'));
  tr.position.y=1.7*s;tr.castShadow=true;g.add(tr);
  for(let i=0;i<4;i++){const r=(1.9-i*.36)*s;
    const b=new THREE.Mesh(new THREE.IcosahedronGeometry(r,0),M(dark?'#2f5733':(i%2?'#3d6b3f':'#497c45')));
    b.position.set((R()-.5)*1.1*s,(3.4+i*1.05)*s,(R()-.5)*1.1*s);b.rotation.set(R()*3,R()*3,R()*3);
    b.castShadow=true;b.receiveShadow=true;g.add(b)}
  g.position.set(x,0,z);g.scale.setScalar(.9+R()*.3);p.add(g);return g}

export function buildLand(){
  const sc=new THREE.Scene();
  sc.background=skyTex();sc.fog=new THREE.Fog('#f2dcbc',110,500);
  const cam=new THREE.PerspectiveCamera(34,1080/1920,.1,500);
  sc.add(new THREE.HemisphereLight('#ffe8c6','#7d6240',.84));
  const sun=new THREE.DirectionalLight(SUNC,3.0);sun.position.set(-34,30,26);sun.castShadow=true;
  sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.0007;sun.shadow.radius=5;
  const sh=sun.shadow.camera;sh.left=-54;sh.right=54;sh.top=54;sh.bottom=-54;sh.near=1;sh.far=170;sc.add(sun,sun.target);

  const soil=soilTex(),grass=grassTex();
  const ground=new THREE.Mesh(new THREE.PlaneGeometry(700,700),new THREE.MeshStandardMaterial({map:soil,roughness:.99}));
  ground.rotation.x=-Math.PI/2;ground.receiveShadow=true;sc.add(ground);
  // depth: neighbouring field strips, a far tree line, hazy hills
  const R0=rng(77);
  for(let i=0;i<9;i++){const w=26+R0()*26,d=16+R0()*20;
    const f=new THREE.Mesh(new THREE.PlaneGeometry(w,d),
      new THREE.MeshStandardMaterial({color:['#8d7a4e','#6f7f48','#9b8355','#5f7442'][i%4],roughness:.99}));
    f.rotation.x=-Math.PI/2;f.position.set((R0()-.5)*180,.02,-40-i*17-R0()*14);f.receiveShadow=true;sc.add(f)}
  for(let i=0;i<26;i++)tree(sc,(R0()-.5)*230,-95-R0()*70,1.5+R0()*1.4,200+i,true);
  for(let i=0;i<7;i++){const h=new THREE.Mesh(new THREE.ConeGeometry(52+R0()*46,20+R0()*20,5),
      new THREE.MeshStandardMaterial({color:'#aab49a',roughness:1,fog:true}));
    h.position.set((R0()-.5)*420,0,-230-R0()*70);h.rotation.y=R0()*6;sc.add(h)}

  const track=new THREE.Mesh(new THREE.PlaneGeometry(260,7.5),
    new THREE.MeshStandardMaterial({color:'#b08b5c',roughness:.99}));
  track.rotation.x=-Math.PI/2;track.position.set(0,.03,19);track.receiveShadow=true;sc.add(track);
  [[-.9,17.2],[1.0,20.8]].forEach(([c,z])=>{const r=new THREE.Mesh(new THREE.PlaneGeometry(260,.55),
    new THREE.MeshStandardMaterial({color:'#8e6c43',roughness:.99}));
    r.rotation.x=-Math.PI/2;r.position.set(0,.05,z+c);sc.add(r)});
  const Rf=rng(131);
  for(let i=0;i<180;i++){const sx=.22+Rf()*.5;
    const b=new THREE.Mesh(new THREE.IcosahedronGeometry(sx,0),M(Rf()<.5?'#56713f':'#6a8248'));
    b.position.set((Rf()-.5)*150,sx*.5,13+Rf()*26);b.scale.y=.6;b.castShadow=true;b.receiveShadow=true;sc.add(b)}

  // ---- the plot
  const plot=new THREE.Group();sc.add(plot);
  const pad=new THREE.Mesh(new THREE.BoxGeometry(17,.34,13),new THREE.MeshStandardMaterial({map:grass,roughness:.98}));
  pad.position.y=.17;pad.receiveShadow=true;pad.castShadow=true;plot.add(pad);
  const Rg=rng(91);
  for(let i=0;i<70;i++){const sx=.20+Rg()*.30;const b=new THREE.Mesh(new THREE.IcosahedronGeometry(sx,0),M(Rg()<.5?'#3f6b3c':'#4d7b43'));
    b.position.set((Rg()-.5)*16,.34+sx*.3,(Rg()-.5)*12);b.scale.y=.55;b.castShadow=true;plot.add(b)}
  [[-8.4,-6.4],[8.4,-6.4],[-8.4,6.4],[8.4,6.4]].forEach(([x,z])=>{
    box(.46,1.5,.46,M('#f2ead7',.88),x,.75,z,plot).rotation.y=.22;
    box(.56,.16,.56,M('#b4421f',.85),x,1.55,z,plot)});
  // the house: low pitch, deep overhang, plinth and steps
  const H=new THREE.Group();H.position.set(.5,0,-2.6);plot.add(H);
  box(9.1,.55,6.8,M('#d8c8a6',.97),0,.48,0,H);
  box(7.9,3.1,5.6,M('#efe4cd',.94),0,2.3,0,H);
  const roof=new THREE.Mesh(new THREE.ConeGeometry(7.1,1.75,4),new THREE.MeshStandardMaterial({map:tileTex(),roughness:.92}));
  roof.position.y=4.72;roof.rotation.y=Math.PI/4;roof.castShadow=true;roof.receiveShadow=true;H.add(roof);
  box(8.8,.24,6.5,M('#8d6a44',.95),0,3.92,0,H);
  box(1.6,2.2,.22,M('#7a5330',.75),0,1.85,2.85,H);
  [[-2.65],[2.65]].forEach(([x])=>{box(1.4,1.05,.18,M('#b9d2d8',.30,.12),x,2.72,2.85,H);
    box(1.6,.16,.24,M('#c8b48e',.9),x,3.32,2.89,H)});
  [-3.5,-1.2,1.2,3.5].forEach(x=>{const p=new THREE.Mesh(new THREE.CylinderGeometry(.16,.19,2.7,12),M('#e8dcc2',.92));
    p.position.set(x,1.7,4.05);p.castShadow=true;H.add(p)});
  box(8.4,.24,2.8,M('#ded0b2',.96),0,3.12,4.05,H);
  box(8.6,.30,3.0,M('#cbba98',.97),0,.36,4.15,H);
  box(3.4,.18,.7,M('#c2b092',.97),0,.20,5.5,H);
  // path and gate
  box(2.2,.06,7.0,M('#bb9464',.99),.5,.37,4.6,plot);
  const gate=new THREE.Group();gate.position.set(.5,0,6.6);plot.add(gate);
  [-1.65,1.65].forEach(x=>box(.33,2.6,.33,M('#eee2c8',.88),x,1.30,0,gate));
  const npC=cnv(512,180);
  const nameplate=box(2.6,.72,.10,new THREE.MeshStandardMaterial({map:tex(npC),roughness:.5}),0,2.20,0,gate);
  [[-13,5,1.35,3],[13.5,2,1.2,8],[-12,-9,1.05,12],[14,-8,1.3,17],[-16,11,1.15,23],[15,11,.95,29]]
    .forEach(([x,z,s,sd])=>tree(sc,x,z,s,sd));

  // beat 1 is about paying ten lakh, so the money has to be on screen
  const cash=[];const sold=new THREE.Group();sold.position.set(-5.4,0,7.6);sold.rotation.y=.26;plot.add(sold);
  [-2.1,2.1].forEach(x=>box(.28,2.6,.28,M('#e8dcc4',.9),x,1.30,0,sold));
  box(4.7,1.9,.14,new THREE.MeshStandardMaterial({map:plateT(768,320,'\u20b9 10,00,000','PRICE PAID',1),roughness:.5}),0,2.65,0,sold);
  for(let i=0;i<12;i++)cash.push(box(2.3,.10,1.15,M('#7d9a7e',.9),-1.9+(i%3)*.10,.42+i*.105,8.0+(i%2)*.09,plot));

  // ---- the registry office, far up-field
  const reg=new THREE.Group();reg.position.set(3,0,-84);reg.visible=false;sc.add(reg);
  box(54,.5,40,M('#c9b58f',.97),0,.25,14,reg);
  box(44,.9,.9,M('#e4d7ba',.94),0,.45,33,reg);
  [[-21],[21]].forEach(([x])=>box(.9,.9,38,M('#e4d7ba',.94),x,.45,14,reg));
  box(30,2.0,18,M('#e2d4b8',.94),0,1.0,0,reg);
  [0,1,2].forEach(i=>box(26-i*1.2,.55,2.0+i*1.4,M('#dccfb0',.95),0,.28+i*.5,10.5+i*1.1,reg));
  box(26,11,15,M('#f2e8d2',.92),0,7.5,0,reg);
  const ped=new THREE.Mesh(new THREE.ConeGeometry(16.5,4.4,4),new THREE.MeshStandardMaterial({map:tileTex(),roughness:.92}));
  ped.position.y=15.2;ped.rotation.y=Math.PI/4;ped.castShadow=true;reg.add(ped);
  for(let i=-5;i<=5;i++)if(i){const p=new THREE.Mesh(new THREE.CylinderGeometry(.62,.70,9.4,14),M('#f8f0de',.88));
    p.position.set(i*2.5,6.7,7.9);p.castShadow=true;reg.add(p)}
  box(19,2.2,.34,M('#2f4a46',.7),0,13.0,8.0,reg);
  box(17.4,1.8,.14,new THREE.MeshStandardMaterial({map:plateT(1024,200,'ସରକାରୀ ରେଜିଷ୍ଟ୍ରୀ କାର୍ଯ୍ୟାଳୟ','REGISTRY OFFICE',1),roughness:.5}),0,13.0,8.2,reg);
  const noteC=cnv(256,128),ng=noteC.getContext('2d');
  (()=>{const gr=ng.createLinearGradient(0,0,256,0);gr.addColorStop(0,'#5d7a62');gr.addColorStop(.5,'#89a78a');gr.addColorStop(1,'#5d7a62');
    ng.fillStyle=gr;ng.fillRect(0,0,256,128);ng.strokeStyle='rgba(20,40,24,.5)';ng.lineWidth=4;ng.strokeRect(6,6,244,116);
    ng.textAlign='center';ng.fillStyle='#eaf3e8';ng.font='600 40px CG';ng.fillText('500',128,78)})();
  const nmat=new THREE.MeshStandardMaterial({map:tex(noteC),roughness:.86,side:THREE.DoubleSide});
  const notes=[];for(let i=0;i<30;i++){const m=new THREE.Mesh(new THREE.PlaneGeometry(2.6,1.3),nmat);
    m.castShadow=true;m.visible=false;sc.add(m);notes.push(m)}

  // ---- the ward map, a model of the area rather than a page
  const map=new THREE.Group();map.position.set(0,0,-4);map.visible=false;sc.add(map);
  box(14.0,.8,14.0,M('#b9a37d',.96),0,.40,0,map);
  const tiles=[],Rm=rng(5);
  for(let r=0;r<5;r++)for(let c2=0;c2<4;c2++){const hi=(r===2&&c2===1),h=hi?2.2:.7+Rm()*.6;
    tiles.push([box(2.2,h,2.2,M(hi?'#2f6b62':'#ddcba6',.94),(c2-1.5)*3.0,.8+h/2,(r-2)*3.0,map),h,hi])}
  const mplate=box(6.2,1.7,.12,new THREE.MeshStandardMaterial({map:plateT(768,200,'ସରକାରୀ ଦର','GOVERNMENT RATE',1),roughness:.5}),-1.55,4.6,-3.1,map);
  mplate.rotation.x=-.16;

  // ---- camera: one slow move inside each land window
  // One direction per window. The old second window climbed 8 units while its target fell
  // 32, which read as the frame bouncing; the fourth pulled backwards and up, which read
  // as a zoom out after a zoom in. Both are now a single forward push.
  const WIN=[[0.00,3.70,[0,17.0,62],[0,14.6,50],[0,3.0,-2],[0,3.2,-4]],
             [9.90,12.60,[1,20.0,44],[1.6,16.5,16],[1,7.0,-40],[1.6,7.6,-58]],
             [36.40,43.00,[0,25.0,37],[4,20.0,33],[0,1.6,-4],[0,2.2,-4]],
             [61.60,68.00,[0,15.0,46],[1.4,11.9,31],[.5,3.4,0],[.6,1.0,-2]]];
  function at(t){let w=WIN[0];for(const x of WIN)if(t>=x[0]-.6)w=x;
    const u=sm(0,1,clamp((t-w[0])/(w[1]-w[0])));
    return [[lerp(w[2][0],w[3][0],u),lerp(w[2][1],w[3][1],u),lerp(w[2][2],w[3][2],u)],
            [lerp(w[4][0],w[5][0],u),lerp(w[4][1],w[5][1],u),lerp(w[4][2],w[5][2],u)]]}
  function npDraw(od,en){const g=npC.getContext('2d');g.clearRect(0,0,512,180);
    g.fillStyle='#f3e8cf';g.fillRect(0,0,512,180);g.strokeStyle='#a87a30';g.lineWidth=8;g.strokeRect(6,6,500,168);
    g.textAlign='center';g.fillStyle='#3a2410';fitFont(g,od,'NSO','700',68,452);g.fillText(od,256,102);
    g.fillStyle='#8a5a12';g.font='600 22px IT';spaced(g,en,256,146,4);nameplate.material.map.needsUpdate=true}
  let npKey='';
  function update(t){
    sold.visible=t<4.4;cash.forEach(m=>m.visible=t<4.4);
    const [p,q]=at(t);cam.position.set(...p);cam.lookAt(...q);
    sun.target.position.set(q[0],0,q[2]);sun.position.set(q[0]-34,22,q[2]+26);
    const fly=ss(9.90,12.40,t);reg.visible=t>9.4&&t<13.0;
    notes.forEach((m,i)=>{const r=i/29,q=((i*37)%100)/100,k=clamp((fly-r*.42)/.58);
      m.visible=fly>.01&&k<.995;
      m.position.set(lerp(-5.5+q*11,3.6,k)+Math.sin(k*5+i)*1.6,
                     lerp(1.8,15,Math.sin(k*3.14)*.72+k*.62)+q*2.2,
                     lerp(7,-96,k));
      m.rotation.set(-.6+k*.9+q,q*6+k*3.2,k*1.4+q*.8);
      const sc2=lerp(1,.55,k);m.scale.setScalar(sc2)});
    map.visible=t>36.0&&t<43.6;
    tiles.forEach(([o,h,hi],i)=>{let k=ss(36.4+i*.05,37.2+i*.05,t);if(hi)k*=1+ss(40.2,41.8,t)*.62;
      o.scale.y=Math.max(k,.001);o.position.y=.8+h*o.scale.y/2});
    mplate.visible=t>38.6;mplate.position.y=4.6+ss(38.6,39.6,t)*.8;
    const nk=t<61.0?'a':'b';
    if(nk!==npKey){npKey=nk;nk==='a'?npDraw('କ୍ରେତାଙ୍କ ନାଁରେ','IN THE BUYER’S NAME')
                                   :npDraw('ମା’ଙ୍କ ନାଁରେ','IN HIS MOTHER’S NAME')}
    plot.visible=!map.visible;
  }
  return {scene:sc,cam,update}}
