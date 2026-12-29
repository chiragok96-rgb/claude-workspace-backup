// Image storyboard for Rajahansi: 12 pictures, one per lyric beat. t = n+.5
import {THREE,Bag,glow,gloss,mat,rng,swarm,clamp,lerp} from './vox.js';import {HER,HIM,FACES,swan,grid} from './toy.js';import {text} from './letters.js';import {house,blk,tree} from './world3.js';import old from './look4s.js';
const PI=Math.PI,TAU=PI*2,V=(x,y,z)=>new THREE.Vector3(x,y,z),she=()=>HER(FACES.doll),he=()=>HIM(FACES.dollHim),S0=new THREE.SphereGeometry(1,32,24);
const still=(t,p,l,fov)=>[{t,p,l,fov},{t:t+1,p,l,fov}];
const lamp=(s,x,y,z,c,p,d=8)=>{const l=new THREE.PointLight(c,p,d,1.7);l.position.set(x,y,z);s.add(l);return l},fill=(s,x,y,z,p=4)=>lamp(s,x,y,z,'#ffe8d6',p,7);
const put=(p,g,m,x=0,y=0,z=0,s=1,r=null)=>{const k=new THREE.Mesh(g,m);k.position.set(x,y,z);k.scale.set(...(Array.isArray(s)?s:[s,s,s]));if(r)k.rotation.set(...r);k.castShadow=k.receiveShadow=true;p.add(k);return k},grp=(p,x=0,y=0,z=0)=>{const g=new THREE.Group();g.position.set(x,y,z);p.add(g);return g};
const orb=(s,x,y,z,r,c='#fff0c8')=>{const m=new THREE.Mesh(new THREE.SphereGeometry(r,48,32),glow());m.material.color.set(c).multiplyScalar(1.2);m.position.set(x,y,z);s.add(m);return m};
const say=(s,w,x,y,z,size,maxW,o={})=>{const L=text([[w,-9,o.gold===0?(o.tc?{lit:.1,color:o.tc}:{lit:.5}):{font:'it',color:o.c||'#ffc845',lit:o.lit??.6}]],{size,maxW,depth:o.d||size*.32});L.position.set(x,y,z);if(o.ry)L.rotation.y=o.ry;if(o.rz)L.rotation.z=o.rz;s.add(L);L.userData.up(0);return L};
const gold=()=>gloss({color:'#ffc04a',metalness:.85,roughness:.2,envMapIntensity:1.5,emissive:'#6a3400',emissiveIntensity:.35});
const heartG=(()=>{const h=new THREE.Shape();h.moveTo(0,-.95);h.bezierCurveTo(-.35,-.55,-1.05,-.15,-1.05,.42);h.bezierCurveTo(-1.05,1.02,-.28,1.12,0,.55);h.bezierCurveTo(.28,1.12,1.05,1.02,1.05,.42);h.bezierCurveTo(1.05,-.15,.35,-.55,0,-.95);const g=new THREE.ExtrudeGeometry(h,{depth:.3,bevelEnabled:true,bevelThickness:.26,bevelSize:.2,bevelSegments:10,curveSegments:28});g.translate(0,0,-.15);return g})();
const heart=(p,x,y,z,k,r=null,c='#ff3355')=>put(p,heartG,gloss({color:c,roughness:.16,clearcoat:1,emissive:c,emissiveIntensity:.35}),x,y,z,k,r);
const tubeG=(pts,r,n=120)=>new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),n,r,14);
// betel leaf (flat heart with a tip) and the folded Banarasi paan
const leafG=(bend=.25)=>{const g=grid(40,40,(u,v)=>{const a=(u-.5)*2,y=v*2-1,w=.78*Math.pow(Math.max(0,1-Math.pow(Math.abs((y+.32)/(y>-.32?1.32:.68)),y>-.32?1.55:2.4)),.8),X=a*w;return[X,y-.16*(y<-.6?0:0)+(y<-.45?.22*(1-Math.min(1,Math.abs(X)/.4))*sm(-.45,-1,y):0),bend*(X*X)-.10*y*y+.012*Math.sin((y*3+Math.abs(X)*3.5)*4)]});return g};
const sm=(a,b,x)=>{const u=clamp((x-a)/(b-a));return u*u*(3-2*u)};
const green=(c='#2f9a44')=>gloss({color:c,roughness:.24,clearcoat:1,clearcoatRoughness:.12,side:THREE.DoubleSide,envMapIntensity:.7});
const paan=(p,x,y,z,k,r)=>{const g=grp(p,x,y,z);g.scale.setScalar(k);if(r)g.rotation.set(...r);
  // plump folded cone: a rounded triangle, silver varak on top, chuna drip, clove pin, cherry
  const t=new THREE.Shape();t.moveTo(0,-1);t.quadraticCurveTo(.16,-.98,.26,-.8);t.lineTo(.92,.42);t.quadraticCurveTo(1.05,.72,.72,.76);t.quadraticCurveTo(0,.98,-.72,.76);t.quadraticCurveTo(-1.05,.72,-.92,.42);t.lineTo(-.26,-.8);t.quadraticCurveTo(-.16,-.98,0,-1);
  const b=new THREE.ExtrudeGeometry(t,{depth:.24,bevelEnabled:true,bevelThickness:.20,bevelSize:.10,bevelSegments:10,curveSegments:20});b.translate(0,0,-.12);put(g,b,green('#1c7434'));
  const f=new THREE.Shape();f.moveTo(-.86,.62);f.quadraticCurveTo(0,.82,.86,.62);f.lineTo(.08,-.34);f.quadraticCurveTo(0,-.44,-.08,-.34);const fg=new THREE.ExtrudeGeometry(f,{depth:.03,bevelEnabled:true,bevelThickness:.04,bevelSize:.04,bevelSegments:6});put(g,fg,green('#2f9444'),0,.02,.30);
  const sv=gloss({color:'#eef2f6',metalness:.75,roughness:.22,envMapIntensity:1.5});const R=rng(3);for(let i=0;i<9;i++)put(g,new THREE.CircleGeometry(.07+R()*.07,7),sv,(R()-.5)*.95,.30+R()*.36,.385,1,[0,0,R()*6]);
  const ch=gloss({color:'#fffdf6',roughness:.22,clearcoat:1,emissive:'#fff',emissiveIntensity:.04});put(g,tubeG([V(-.70,.66,.36),V(-.30,.79,.42),V(.10,.81,.42),V(.48,.76,.40),V(.74,.66,.34)],.075),ch);for(const[X,L]of[[-.42,.34],[.02,.22],[.40,.42]]){put(g,tubeG([V(X,.76,.41),V(X,.76-L,.41)],.055),ch);put(g,S0,ch,X,.76-L,.41,.075)}
  put(g,S0,gloss({color:'#d3122f',roughness:.12,clearcoat:1,emissive:'#7a0010',emissiveIntensity:.3}),0,-.18,.44,.15);put(g,S0,gold(),0,-.02,.52,.035);return g};
const puff=(s,x,y,z,k,n,seed,c='#eef2ff',e='#8aa4ff',ei=.22)=>{const m=gloss({color:c,roughness:.45,clearcoat:.4,envMapIntensity:.4,emissive:e,emissiveIntensity:ei}),R=rng(seed);for(let i=0;i<n;i++){const u=n>1?i/(n-1)*2-1:0,q=put(s,S0,m,x+u*1.55*k,y+(R()-.35)*.26*k*(1-u*u),z+(R()-.5)*.4*k,(.24+.24*(1-u*u)+R()*.08)*k);q.castShadow=false}};
const petals=(s,n,cols,box,sz=.05,seed=9)=>s.add(swarm(n,cols,(i,t,o,r)=>{o.position.set(box[0]+(r[0]-.5)*box[3],box[1]+(r[1]-.5)*box[4],box[2]+(r[2]-.5)*box[5]);o.rotation.set(r[3]*6,r[4]*6,r[0]*6);o.scale.set(sz,sz*.25,sz)},{seed}));
const goose=()=>{const g=new THREE.Group(),w=gloss({color:'#fff6e6',roughness:.4,emissive:'#ffb890',emissiveIntensity:.15}),d=gloss({color:'#8a5a44',roughness:.5}),o=gloss({color:'#ff8a2a',roughness:.3});put(g,S0,w,0,0,0,[.15,.13,.32]);put(g,new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(0,.03,.24),V(0,.09,.42),V(0,.12,.60)]),20,.052,12),w);put(g,S0,w,0,.13,.63,[.065,.062,.085]);put(g,new THREE.ConeGeometry(.032,.12,14),o,0,.12,.74,1,[PI/2,0,0]);for(const s of[-1,1]){put(g,S0,gloss({color:'#140c0c'}),s*.052,.145,.655,.013);put(g,grid(20,14,(u,v)=>{const X=u*.78,c=lerp(.36,.10,u),y=.36*Math.sin(u*PI*.62);return[s*X,.05+y+.03*Math.sin(v*PI),(.5-v)*c-u*u*.16]}),gloss({color:'#fff2de',roughness:.45,side:2,emissive:'#ffb890',emissiveIntensity:.15}));put(g,grid(12,8,(u,v)=>{const a=lerp(.62,1,u),X=a*.80,y=.36*Math.sin(a*PI*.62);return[s*X,.056+y+.03*Math.sin(v*PI),(.5-v)*lerp(.24,.08,u)-a*a*.17]}),gloss({color:d.color,roughness:.5,side:2}))}put(g,S0,d,0,.02,-.33,[.08,.03,.12]);return g};
const flame=(p,x,y,z,k)=>{const g=grp(p,x,y,z);g.scale.setScalar(k);const F=(h,w,c,gn,dz)=>{const m=glow();m.color.set(c).multiplyScalar(gn);const pr=[...Array(22)].map((_,i)=>{const v=i/21;return new THREE.Vector2(w*Math.pow(Math.sin(PI*Math.pow(v,.62)),.9)*(1-v*.35)+.0001,v*h)});const q=put(g,new THREE.LatheGeometry(pr,24),m,0,0,dz);q.castShadow=false};F(.60,.17,'#ff3a12',.95,0);F(.42,.12,'#ff8a1e',1.0,.07);F(.25,.07,'#ffe27a',1.1,.14);for(let i=0;i<6;i++){const a=i/6*TAU;put(g,S0,gloss({color:'#ff5a2a',roughness:.3,emissive:'#ff3000',emissiveIntensity:.8}),Math.cos(a)*.15,.03,Math.sin(a)*.15,[.10,.035,.06],[0,-a,.35])}return g};
const T=[];const take=(o)=>{const i=T.length;T.push({from:i,to:i+1,fog:['#6a5a7a',14,70],...o,keys:still(i,...o.cam)})};
const reuse=k=>{const i=T.length,q=old.takes[k];T.push({...q,from:i,to:i+1,keys:q.keys.map((e,j)=>({...e,t:i+j}))})};
const look={bloom:.45,exposure:1.0,sat:1.12,contrast:.55};

// 1 paan stall: she offers the paan straight to us
take({sky:{top:'#26407a',mid:'#e58a6a',low:'#ffc983',midAt:.32},fog:['#e0a078',12,60],sun:{dir:[-.5,.6,.9],color:'#ffe4c0',power:2.4,size:5},ambient:['#c8c8f0','#a0684a',.85],look,cam:[[.0,1.80,5.3],[0,1.42,0],44],build(s){
  const g=new Bag(1,blk()),l=new Bag(2,glow()),R=rng(6),w1='#7a3d26',w2='#94502f';
  for(let x=-7;x<=7;x++)for(let y=-5;y<3;y++)g.add(x*.25,.10+y*.25,.62,.25,.25,.5,[w1,w2,'#86472a'][(R()*3)|0]);g.add(0,.80,.66,3.9,.10,.74,'#b5682f');g.add(0,.86,1.0,3.9,.05,.06,'#ffc04a');
  for(const x of[-1.12,1.12]){g.add(x,1.9,.55,.14,2.2,.14,w1);for(let i=0;i<5;i++)g.add(x,1.0+i*.45,.63,.07,.07,.04,'#ffc04a')}for(let i=-8;i<=8;i++){g.add(i*.22,2.98,.62,.22,.30,.62,i&1?'#fff0d8':'#d3203a');g.add(i*.22,2.78,.92,.22,.14,.05,i&1?'#fff0d8':'#d3203a')}
  // ghats and temple spires
  for(let i=0;i<6;i++)for(let x=-10;x<=10;x++)g.add(x,-.4+i*.35,-6-i*.8,1,.7,1,['#d79a72','#c98a66','#e0a87e'][(R()*3)|0]);for(const[x,h,c]of[[-5.2,4,'#e8705a'],[-2.4,3,'#ffb35a'],[2.8,3.4,'#e8705a'],[5.6,4.4,'#ffb35a']]){for(let i=0;i<h*2;i++){const w=2.0*(1-i/(h*2))+.25;g.add(x,1.9+i*.5,-11,w,.5,w,c)}l.add(x,2.1+h,-11,.16,.4,.16,'#ffe08a')}
  for(const x of[-.80,.80])l.add(x,2.45,.75,.13,.20,.13,'#ffc860',{g:1.6});s.add(g.build(),l.build(false));
  const lf=leafG(.35);for(let i=0;i<13;i++){const q=put(s,lf,green(i&1?'#2f9a44':'#43ae52'),-1.44+i*.24,2.62,.98,[.11,.15,.12],[0,0,PI+(i&1?.12:-.12)])}
  const br=gold();for(const[x,k,c]of[[-.78,.15,'#fffdf6'],[.78,.15,'#d3122f']]){put(s,new THREE.SphereGeometry(1,32,16,0,TAU,PI*.5,PI*.5),br,x,1.03,.72,[k*1.3,k,k*1.3]);put(s,S0,gloss({color:c,roughness:.3}),x,1.02,.72,[k*1.15,k*.42,k*1.15])}
  fill(s,-.2,2.0,2.9,3);lamp(s,0,2.5,1.2,'#ffb860',3,5);const a=she();a.position.set(0,.30,-.05);s.add(a);paan(s,.0,1.20,.88,.17,[-.25,0,.06]);put(s,new THREE.CylinderGeometry(.24,.20,.03,48),gloss({color:'#eef2f6',metalness:.85,roughness:.18,envMapIntensity:1.6}),0,1.02,.86);
  say(s,'Banarasi pana',0,.26,.93,.40,1.80);say(s,'se chuna laga',0,.575,.93,.17,1.5,{gold:0,d:.05});
  return t=>a.userData.pose(1.3,{lean:.10,tilt:.12,headY:.03,f:{smile:1,brow:.3},armR:[[.24,.12,.18],[.13,.10,.46],{dir:[-.5,.25,.8],palm:[0,1,.1]}],armL:[[.24,.12,.18],[.13,.10,.46],{dir:[-.5,.25,.8],palm:[0,1,.1]}],tail:.7})}});

// 2 the scent takes his heart to her
take({sky:{top:'#3a1f58',mid:'#a8406a',low:'#ffb070',midAt:.36,stars:1},fog:['#b0587a',12,60],sun:{dir:[-.5,.6,.9],color:'#ffe0c8',power:2.3,size:6},ambient:['#c0a8f0','#a05a60',.85],look:{...look,bloom:.55},cam:[[0,1.95,6.4],[0,1.95,0],44],build(s){
  const g=new Bag(1,blk()),l=new Bag(2,glow()),R=rng(14);for(let x=-9;x<=9;x++)for(let z=-10;z<=2;z++)g.add(x*.6,-.1,z*.6,.6,.2,.6,['#c86a5a','#b85e54','#d47a62'][(R()*3)|0]);house(g,l,R,-5.2,0,-9,5,4,4,{});house(g,l,R,5.4,0,-10,5,4,5,{});s.add(g.build(),l.build(false));
  const P=[V(.74,1.28,.62),V(.35,1.62,.75),V(-.75,1.55,.7),V(-1.05,2.05,.3),V(-.1,2.42,.1),V(.85,2.55,-.1),V(2.6,2.75,-.5)];for(const[r,c,k,o]of[[.075,'#ffb84a',.9,0],[.030,'#fff0b0',1.2,.13],[.022,'#ff8fb0',1.1,-.13]]){const m=glow();m.color.set(c).multiplyScalar(k);const q=put(s,tubeG(P.map((p,i)=>V(p.x,p.y+o*Math.cos(i*1.3),p.z+o*Math.sin(i*1.3))),r,200),m);q.castShadow=false}
  petals(s,60,['#ffd27a','#ff8fb0','#fff0d0'],[0,2.3,.2,3.2,2.6,1.2],.035);
  fill(s,0,2.2,3,4);lamp(s,.6,1.6,1.4,'#ffb050',3,4);const a=she();a.position.set(.72,0,.0);a.rotation.y=-.42;s.add(a);const b=he();b.position.set(-1.05,1.42,-.25);b.rotation.set(-.1,.75,-.62);s.add(b);paan(s,.73,1.17,.62,.105,[-.2,-.3,0]);const h=heart(s,.02,1.98,.75,.17,[0,.1,-.12]);
  say(s,'mahaka re',0,3.20,.2,.52,2.1);say(s,'kini nei mana',0,2.86,.2,.23,1.8,{gold:0});
  return t=>{a.userData.pose(1.3,{tilt:-.10,headX:-.10,f:{gx:-.3,gy:.2,smile:1},armR:[[.24,.18,.14],[.04,.26,.40],{dir:[-.2,.6,.6],palm:[0,1,.2]}],armL:[[.25,.13,.08],[.21,.02,.14]],tail:.8});b.userData.pose(1.3,{headX:-.25,f:{happy:1,smile:1},armR:[[.28,.26,.10],[.36,.30,.26],{dir:[.5,.2,.6]}],armL:[[.28,.26,.10],[.36,.30,.26],{dir:[.5,.2,.6]}]})}}});

// 3 he sleeps, she walks in the dream cloud
take({sky:{top:'#060f30',mid:'#1c2c6c',low:'#4a4a9a',midAt:.35,stars:1},fog:['#34407c',14,60],sun:{dir:[-.4,.7,.8],color:'#d8e0ff',power:1.9,size:6},ambient:['#90a4f0','#5a4a80',.85],look:{...look,bloom:.55},cam:[[0,2.0,6.2],[0,1.80,0],44],build(s){
  const g=new Bag(1,blk()),l=new Bag(2,glow()),R=rng(24);for(let x=-7;x<=7;x++)for(let z=-5;z<=3;z++)g.add(x*.5,-.1,z*.5,.5,.2,.5,['#6a5a9a','#62528e','#7464a4'][(R()*3)|0]);for(let x=-7;x<=7;x++)g.add(x*.5,.28,-2.7,.5,.56,.3,'#8a74b0'),x&1&&g.add(x*.5,.64,-2.7,.3,.18,.3,'#8a74b0');for(let i=0;i<6;i++)house(g,l,R,-8+i*3.4,-4,-12-(i%2)*3,3,3,4+(i*7%3),{});
  // cot
  for(const x of[-1.05,1.05])for(const z of[.25,1.0])g.add(x,.24,z,.10,.48,.10,'#8a4a2c');g.add(0,.42,.25,2.1,.09,.08,'#8a4a2c');g.add(0,.42,1.0,2.1,.09,.08,'#8a4a2c');for(let i=0;i<10;i++)g.add(-.95+i*.21,.46,.62,.19,.05,.74,i&1?'#e8d8c0':'#d3505a');s.add(g.build(),l.build(false));
  const cl=gloss({color:'#fff4e4',roughness:.6,clearcoat:.2});put(s,S0,cl,-.80,.60,.62,[.30,.13,.33]);const b=he();b.position.set(.92,.72,.60);b.rotation.set(0,.0,PI/2);b.scale.setScalar(1.0);s.add(b);
  const bl=grid(60,30,(u,v)=>{const x=lerp(-.02,1.06,u),a=(v-.5)*PI;return[x,.50+.32*Math.cos(a)*(1-.25*u)+.015*Math.sin(u*22+v*4),.62+.45*Math.sin(a)]});put(s,bl,gloss({color:'#2f8f94',roughness:.6,side:2,clearcoat:.2}));
  for(const[x,y,k]of[[-.62,1.42,.07],[-.50,1.66,.11]])put(s,S0,gloss({color:'#f4f0ff',emissive:'#a8a0ff',emissiveIntensity:.4}),x,y,.6,k);
  // dream ring of cloud
  const D=new THREE.Mesh(new THREE.CircleGeometry(1.0,64),glow());D.material.color.set('#ff9fc0').multiplyScalar(.75);D.scale.set(1.18,1,1);D.position.set(.05,2.70,-.35);s.add(D);const cm=gloss({color:'#f6f2ff',roughness:.45,emissive:'#a89aff',emissiveIntensity:.3}),R2=rng(7);for(let i=0;i<24;i++){const a=i/24*TAU;const q=put(s,S0,cm,.05+Math.cos(a)*1.22,2.70+Math.sin(a)*1.02,-.2+R2()*.15,.19+R2()*.09);q.castShadow=false}puff(s,.05,1.86,.12,.72,11,5,'#f6f2ff','#a89aff',.3);
  const a=she();a.scale.setScalar(.72);a.position.set(.05,1.95,-.05);s.add(a);lamp(s,.05,2.9,1.3,'#ffd8e8',4,4);fill(s,-.8,1.4,2.4,3);
  say(s,'sapana re',.05,1.72,.85,.40,1.6,{c:'#c4124e',lit:.12});say(s,'rati hele',.05,1.36,.85,.20,1.4,{gold:0});
  return t=>{a.userData.pose(1.3,{tilt:.10,headX:.10,f:{smile:1,gy:-.3},armR:[[.27,.18,.10],[.34,.12,.26],{dir:[.5,.1,.7],palm:[0,.9,.3]}],armL:[[.25,.13,.05],[.21,.0,.12]],tailX:.6,tailY:-.1,tail:.8});b.userData.pose(1.3,{f:{lidL:1,lidR:1,smile:1},armR:[[.2,.12,.10],[.10,.12,.20]],armL:[[.2,.12,.10],[.10,.12,.20]]})}}});

reuse(1); // 4 moon window

// 5 nakhara: mirror
take({sky:{top:'#4a1238',mid:'#8a2a50',low:'#c8506a',midAt:.4},fog:['#7a2a4a',12,50],sun:{dir:[-.4,.6,1],color:'#ffe6d4',power:2.2,size:5},ambient:['#d8b0e0','#904a50',.85],look,cam:[[.22,1.75,6.2],[.22,1.62,0],42],build(s){
  const g=new Bag(1,blk()),l=new Bag(2,glow()),R=rng(31);for(let x=-10;x<=10;x++)for(let y=0;y<=18;y++)g.add(x*.25,y*.25,-1.5,.25,.25,.3,(x+y)&1?'#9a2f55':'#8d294c',{j:.04});for(let x=-10;x<=10;x++)for(let z=-6;z<=11;z++)g.add(x*.25,-.05,z*.25,.25,.1,.25,(x+z)&1?'#e8c8a0':'#d8b088');
  g.add(.48,.30,-.55,1.9,.60,.6,'#7a3d26');g.add(.48,.62,-.52,2.05,.07,.72,'#b5682f');for(const x of[0,.48,.96])g.add(x,.32,-.24,.40,.36,.05,'#94502f'),g.add(x,.17,-.20,.06,.06,.05,'#ffc04a');for(const x of[-1.55,1.62]){l.add(x,2.35,-1.0,.15,.22,.15,'#ffc860',{g:1.6});g.add(x,3.4,-1.0,.02,1.9,.02,'#5a2a1a')}s.add(g.build(),l.build(false));
  // mirror: a lit round opening with her reflection inside
  const M=grp(s,.48,1.68,-.55),Q=new THREE.Mesh(new THREE.CircleGeometry(.86,72),glow());Q.material.color.set('#f2b8b0').multiplyScalar(.72);Q.position.z=-.30;M.add(Q);put(M,new THREE.TorusGeometry(.88,.075,20,90),gold());for(let i=0;i<28;i++){const a=i/28*TAU;put(M,S0,i%4?gold():gloss({color:'#d3122f',roughness:.15,emissive:'#7a0010',emissiveIntensity:.4}),Math.cos(a)*1.0,Math.sin(a)*1.0,0,i%4?.036:.058)}
  const r=she();r.scale.setScalar(.95);r.position.set(.50,.40,-.72);s.add(r);const a=she();a.position.set(-.60,.0,.30);a.rotation.y=.62;s.add(a);
  // hides her lower body behind the dresser
  fill(s,-.2,2.0,2.9,4);lamp(s,.5,2.2,.4,'#ffd0b0',3,3);petals(s,26,['#ff8fb0','#ffd27a'],[0,1.9,.4,3.2,2.6,1],.04);
  say(s,'nakhara',.50,.72,-.02,.42,1.5);say(s,'se dekhai',.55,.38,-.10,.21,1.3,{gold:0});
  return t=>{a.userData.pose(1.3,{hipX:-.045,tilt:-.16,headY:.05,f:{gx:.35,smile:1,lidL:.28,lidR:.28,brow:.7},armR:[[.27,.20,.08],[.10,.44,.24],{dir:[-.2,.9,.2],palm:[0,0,-1]}],armL:[[.29,.14,-.04],[.17,-.02,.10],{dir:[-.8,-.3,.2]}],tail:.9});r.userData.pose(1.3,{tilt:.14,f:{smile:1,lidR:1,brow:.6,kiss:.6},armL:[[.27,.20,.08],[.10,.44,.24],{dir:[-.2,.9,.2],palm:[0,0,-1]}],tail:.3})}}});

// 6 phasei: caught in the golden cage
take({sky:{top:'#0f3a4c',mid:'#2f8a86',low:'#ffd08a',midAt:.34},fog:['#5a9a90',12,56],sun:{dir:[-.5,.65,.9],color:'#ffe8c8',power:2.5,size:6},ambient:['#b0dce8','#6a7a4a',.85],look,cam:[[.05,1.95,6.5],[.05,1.92,0],44],build(s){
  const g=new Bag(1,blk()),l=new Bag(2,glow()),R=rng(41);for(let x=-10;x<=10;x++)for(let z=-9;z<=3;z++)g.add(x*.5,-.1,z*.5,.5,.2,.5,['#7fae52','#8ab85b','#76a54b'][(R()*3)|0]);for(let i=0;i<8;i++)tree(g,R,(i-3.5)*2.6,0,-9-R()*4,2+R(),1.4+R()*.7,[['#f39ab4','#f8b9c9','#ea7f9f'],['#f2a640','#f6bb5c','#e8923a']][i&1]);for(let i=0;i<30;i++){const x=(R()-.5)*5,z=-1.5-R()*2.5;g.add(x,.10,z,.035,.2,.035,'#4c8a3c');g.add(x,.24,z,.12,.09,.12,['#ff6f91','#fff1d8','#ffc531'][(R()*3)|0])}s.add(g.build(),l.build(false));
  const C=grp(s,-.42,.0,.0),G=gold(),r=.70;put(C,new THREE.CylinderGeometry(.80,.86,.24,64),gloss({color:'#c8203c',roughness:.25,clearcoat:1}),0,.12,0);for(const y of[.25,1.0,1.95])put(C,new THREE.TorusGeometry(y===.25?.78:r,.032,14,80),G,0,y,0,1,[PI/2,0,0]);for(let i=0;i<16;i++){const a=(i+.5)/16*TAU,c=Math.cos(a),z=Math.sin(a);put(C,new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(c*r,.24,z*r),V(c*r,1.1,z*r),V(c*r,1.95,z*r),V(c*r*.78,2.45,z*r*.78),V(0,2.72,0)]),60,.0175,10),G)}put(C,new THREE.TorusGeometry(.12,.03,14,40),G,0,2.86,0);heart(C,0,1.05,.76,.13);put(C,S0,G,0,1.05,.86,[.022,.03,.02]);
  const b=he();b.position.set(-.42,.24,.02);b.scale.setScalar(.92);s.add(b);const a=she();a.position.set(.76,0,.35);a.rotation.y=-.30;s.add(a);
  // key
  const K=grp(s,.33,1.40,.95);K.rotation.z=.35;K.scale.setScalar(1.25);put(K,new THREE.TorusGeometry(.075,.022,12,36),G,0,.10,0);put(K,new THREE.CylinderGeometry(.018,.018,.24,12),G,0,-.09,0);put(K,new THREE.BoxGeometry(.075,.03,.025),G,.04,-.19,0);put(K,new THREE.BoxGeometry(.055,.03,.025),G,.03,-.13,0);
  fill(s,0,2,3,4);say(s,'phasei',.05,3.16,.1,.58,2.0);say(s,'dela jebe',.05,3.72,.1,.22,1.2,{gold:0});
  return t=>{b.userData.pose(1.3,{tilt:.10,headX:.02,f:{gx:.5,open:.35,smile:.7,brow:1,sad:.4,pup:1.1},armR:[[.27,.24,.12],[.26,.34,.40],{dir:[0,1,.1]}],armL:[[.27,.24,.12],[.26,.34,.40],{dir:[0,1,.1]}]});a.userData.pose(1.3,{hipX:.04,tilt:.10,headY:-.15,f:{gx:-.3,smile:1,lidR:1,brow:.5},armR:[[.29,.16,.12],[.32,.24,.34],{dir:[0,1,.2]}],armL:[[.29,.14,-.04],[.17,-.02,.10],{dir:[-.8,-.3,.2]}],tail:1})}}});

// 7 ghaila: hit by the arrow of her glance
take({sky:{top:'#7a1838',mid:'#e0506a',low:'#ffc09a',midAt:.4},fog:['#e08080',12,56],sun:{dir:[-.45,.7,.9],color:'#fff0dc',power:2.4,size:6},ambient:['#f0c0d8','#b06a60',.9],look,cam:[[0,2.25,5.9],[0,1.72,0],44],build(s){
  const R=rng(51),g=new Bag(1,blk());for(let x=-12;x<=12;x++)for(let z=-12;z<=3;z++)g.add(x*.5,-.15,z*.5,.5,.2,.5,['#e88a90','#e07c86','#f09a9c'][(R()*3)|0]);s.add(g.build());
  // soft bed of marigold and rose
  const mg=['#ff9a1e','#ffb52e','#ff7a1a','#ff5a78','#ffd0d8'].map(c=>gloss({color:c,roughness:.45,emissive:c,emissiveIntensity:.12}));for(let i=0;i<230;i++){const a=R()*TAU,q=Math.sqrt(R())*1.55,x=Math.cos(a)*q,z=Math.sin(a)*q*.8-.1,y=.42*(1-q*q/2.6)*R()+.02,k=.10+R()*.07;const f=grp(s,x,y,z),m=mg[(R()*5)|0];put(f,S0,m,0,0,0,[k,k*.6,k]);for(let j=0;j<6;j++){const b=j/6*TAU;put(f,S0,m,Math.cos(b)*k*.75,k*.1,Math.sin(b)*k*.75,[k*.45,k*.4,k*.45])}}
  const b=he();b.position.set(-.22,.32,.05);b.rotation.set(-.30,.18,-.42);b.scale.setScalar(1.05);s.add(b);
  const A=grp(s,.06,1.36,.36);A.rotation.set(.0,-.35,-.30);const G=gold();put(A,new THREE.CylinderGeometry(.026,.026,1.15,16),G,-.62,0,0,1,[0,0,PI/2]);heart(A,-.06,0,0,.12,[0,PI/2-.4,-PI/2]);for(let i=0;i<5;i++)for(const k of[-1,1])put(A,S0,gloss({color:i&1?'#ffffff':'#ff4a6a',roughness:.3}),-1.02-i*.05,k*.075,0,[.085,.022,.05],[0,0,k*-.65]);
  for(let i=0;i<9;i++){const a=i/9*TAU;heart(s,.50+Math.cos(a)*.62,2.32+Math.sin(a)*.17,.1+Math.sin(a)*.5,.055+.02*(i&1),[0,.3*Math.cos(a),.2],i%3?'#ff3355':'#ffc845')}
  petals(s,90,['#ff9a1e','#ff5a78','#ffd0d8','#ffc531'],[0,1.9,-1.2,3.8,2.8,1.4],.05);fill(s,-.2,2.2,3,3.5);
  say(s,'ghaila',0,3.02,-.2,.62,2.1);say(s,'mu hei jaichi',0,2.62,-.2,.24,1.8,{gold:0});
  return t=>b.userData.pose(1.3,{tilt:-.16,headX:-.10,f:{happy:1,open:.35,smile:1},armR:[[.24,.20,.12],[.06,.22,.20],{dir:[-.8,.3,.1],palm:[0,0,-1]}],armL:[[.30,.32,.02],[.44,.42,.04],{dir:[.7,.6,.1]}]})}});

reuse(0); // 8 swan walk

// 9 nia: fire flowers open where she steps
take({sky:{top:'#12081e',mid:'#4a1430',low:'#b8401e',midAt:.30,stars:1},fog:['#5a1c2c',10,44],sun:{dir:[-.4,.6,.9],color:'#ffd8b8',power:1.9,size:6},ambient:['#a88ae0','#a04428',.72],look:{...look,bloom:.6},cam:[[.2,1.85,6.6],[.08,1.72,0],44],build(s){
  const R=rng(61),g=new Bag(1,blk()),l=new Bag(2,glow());for(let x=-9;x<=9;x++)for(let z=-16;z<=4;z++)g.add(x*.5,-.1,z*.5,.5,.2,.5,['#5a3a58','#523350','#634262'][(R()*3)|0]);for(const sd of[-1,1])for(let i=0;i<6;i++){g.add(sd*2.6,.9,-i*1.6-.5,.4,2.0,.4,'#7a3a3a');g.add(sd*2.6,1.98,-i*1.6-.5,.6,.16,.6,'#b5682f');l.add(sd*2.6,2.16,-i*1.6-.5,.18,.22,.18,'#ffb040',{g:1.7})}house(g,l,R,0,0,-13,7,4,5,{});s.add(g.build(),l.build(false));
  const st=[[.42,.85,1.0],[.05,.35,.92],[.62,-.35,.88],[.18,-1.0,.84],[.55,-1.7,.80],[.25,-2.4,.76],[.6,-3.1,.72],[.62,-3.9,.7]];st.forEach(([x,z,k],i)=>{if(i<1)return;flame(s,x,0,z,k*1.05)});lamp(s,.4,.6,.0,'#ff7a30',6,4);lamp(s,.7,.6,-2,'#ff6a20',8,5);
  s.add(swarm(70,['#ffb040','#ff6a20','#ffe08a'],(i,t,o,r)=>{o.position.set((r[0]-.4)*3.2,r[1]*3.0,(r[2]-.6)*3.5);o.scale.setScalar(.012+.018*r[3])},{m:glow(),gain:1.3}));
  const a=she();a.position.set(-.38,.03,.85);a.rotation.y=-.32;s.add(a);const b=he();b.position.set(1.20,.0,-.35);b.rotation.y=-.75;b.scale.setScalar(.95);s.add(b);fill(s,-.6,1.9,3.2,3.5);
  say(s,'nia',.05,2.62,-.5,.90,1.9,{c:'#ff8a2a'});say(s,'lagi jauchi',.05,2.30,-.4,.25,1.8,{gold:0});
  return t=>{a.userData.pose(1.3,{walk:1.2,hipX:.04,headY:.22,tilt:.06,f:{gx:.3,smile:1,lidL:.12,lidR:.12},armR:[[.27,.15,.0],[.34,.02,.10],{dir:[.7,-.3,.4]}],armL:[[.25,.16,.02],[.24,.0,.12],{dir:[.1,-.8,.4]}],tailX:.5,tailY:-.35,tailZ:-.8,tail:1.1,wind:.6});b.userData.pose(1.3,{lean:-.06,f:{gx:-.4,open:.5,smile:.6,brow:1,pup:1.15},armR:[[.26,.24,.10],[.10,.42,.24],{dir:[-.4,.8,.1]}],armL:[[.26,.24,.10],[.10,.42,.24],{dir:[-.4,.8,.1]}]})}}});

// 10 banahansi: wild geese carry her beauty through the sunset clouds
take({sky:{top:'#3a4a9a',mid:'#f08a8a',low:'#ffd090',midAt:.42},fog:['#f0a890',14,60],sun:{dir:[-.5,.6,.9],color:'#ffecd0',power:2.4,size:6},ambient:['#d0c8f8','#d08a70',.9],look:{...look,bloom:.5},cam:[[0,1.85,6.4],[0,2.0,0],44],build(s){
  orb(s,.0,2.35,-9,2.1,'#ffe0a0');puff(s,0,.18,.0,1.15,15,3,'#fff2ec','#ff9a8a',.22);puff(s,-1.5,-.1,.9,.8,11,8,'#fff2ec','#ff9a8a',.22);puff(s,1.6,-.15,.7,.85,11,12,'#fff2ec','#ff9a8a',.22);puff(s,-3.6,2.6,-5,1.2,11,18,'#ffe0dc','#ff8a8a',.25);puff(s,3.8,3.4,-6,1.3,11,22,'#ffe0dc','#ff8a8a',.25);puff(s,3.0,.9,-4,1.2,11,25,'#ffe0dc','#ff8a8a',.25);
  for(const[x,y,z,k,ry]of[[-1.05,1.95,.55,.92,.75],[1.05,2.25,.2,.85,-.55],[-1.55,2.75,-1.6,.8,.6],[1.65,2.85,-1.8,.8,-.6],[1.18,1.15,.75,.80,-.8]]){const q=goose();q.position.set(x,y,z);q.scale.setScalar(k);q.rotation.set(-.12,ry,x*.10);s.add(q)}
  const a=she();a.position.set(0,.50,.1);s.add(a);fill(s,-.2,2.3,3,4);
  say(s,'Banahansi',0,3.20,.1,.52,2.35);say(s,'ta rupa re',0,2.84,.1,.24,1.6,{gold:0,tc:'#8a1f3c'});
  return t=>a.userData.pose(1.3,{lift:0,tilt:.10,headX:-.06,f:{smile:1,gy:.15},armR:[[.29,.28,.04],[.47,.36,.06],{dir:[.9,.3,.1],palm:[0,1,.3]}],armL:[[.29,.28,.04],[.47,.36,.06],{dir:[.9,.3,.1],palm:[0,1,.3]}],tailX:.9,tailY:.15,tailZ:-.3,tail:1.2,wind:.9})}});

reuse(2); // 11 cloud rains

// 12 loop: the last rain drop lands on the betel leaf; we enter it and are back at the stall
take({sky:{top:'#0c3a30',mid:'#1f6a4c',low:'#7ab86a',midAt:.4},fog:['#2a6a50',10,40],sun:{dir:[-.5,.7,.8],color:'#fff4d8',power:2.6,size:4},ambient:['#b0e8d0','#4a7a4a',.85],look:{...look,bloom:.5},cam:[[0,2.1,5.0],[0,1.70,0],42],build(s){
  const L=grp(s,0,1.02,.05);L.rotation.set(-1.12,0,PI-.12);L.scale.setScalar(1.9);put(L,leafG(.20),green('#2a8f40'));const vn=green('#8ad884'),zz=(x,y)=>.20*x*x-.10*y*y+.012;put(L,tubeG([...Array(9)].map((_,i)=>{const y=-.72+i*.2;return V(0,y,zz(0,y))}),.012),vn);for(const sd of[-1,1])for(let i=0;i<4;i++){const y0=-.55+i*.30;put(L,tubeG([0,.33,.66,1].map(u=>{const x=sd*u*(.56-.09*i),y=y0+u*.34;return V(x,y,zz(x,y))}),.006),vn)}put(L,tubeG([V(0,-.72,-.04),V(.04,-1.0,-.02),V(.14,-1.25,.1)],.022),vn);
  const m2=green('#247a3a');for(const[x,y,z,k,r]of[[-2.0,2.6,-3,1.5,.6],[2.1,2.9,-3.4,1.6,-.7],[-2.2,.1,-2,1.4,1.0],[2.3,.3,-2.2,1.4,-1.0]])put(s,leafG(.25),m2,x,y,z,k,[-.4,0,r]);
  const wm=new THREE.MeshPhysicalMaterial({color:'#dff6ff',roughness:.03,metalness:0,transparent:true,opacity:.09,clearcoat:1,envMapIntensity:1.8,envMap:gloss().envMap,depthWrite:false});const D=put(s,S0,wm,0,2.03,.42,[.90,.90,.90]);D.castShadow=false;D.renderOrder=5;put(s,new THREE.TorusGeometry(.885,.013,10,120),(()=>{const m=glow();m.color.set('#e8fbff');return m})(),0,2.03,.42).castShadow=false;const hi=glow();hi.color.set('#fff');const h1=put(s,S0,hi,-.42,2.58,1.0,[.14,.085,.03],[0,0,.6]);h1.castShadow=false;put(s,S0,hi,-.60,2.36,1.02,[.045,.035,.02]).castShadow=false;
  for(const[x,y,z,k]of[[.95,1.0,.95,.09],[-.95,.86,1.0,.12],[.72,.72,1.35,.07],[-.6,1.75,-.6,.08]]){const q=put(s,S0,wm.clone(),x,y+.05,z,[k,k*.8,k]);q.material.opacity=.45;put(s,S0,hi,x-k*.35,y+.05+k*.4,z+k*.7,k*.2).castShadow=false}
  const a=she();a.scale.setScalar(.70);a.position.set(0,1.34,.30);s.add(a);paan(s,0,1.96,.74,.10,[-.25,0,.05]);
  s.add(swarm(60,['#eafcff','#c4f0ff'],(i,t,o,r)=>{o.position.set((r[0]-.5)*4,r[1]*4.2,-1-r[2]*2.5);o.scale.set(.007,.16,.007)},{m:glow(),gain:1.0}));fill(s,0,2.4,3,4);
  return t=>a.userData.pose(1.3,{tilt:.10,f:{smile:1},armR:[[.24,.12,.18],[.11,.10,.40],{dir:[-.5,.25,.8],palm:[0,1,.1]}],armL:[[.24,.12,.18],[.11,.10,.40],{dir:[-.5,.25,.8],palm:[0,1,.1]}],tail:.5})}});
export default {dur:T.length,scripts:['en'],minSub:1,takes:T};
