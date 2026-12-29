// Look test for Rajahansi: rounded glossy people inside the block world. t 0-1 swan walk, 1-2 window, 2-3 rain, 3-4 old face beside new face
import {THREE,Bag,glow,gloss,mat,rng,swarm,clamp,lerp} from './vox.js';import {HER,HIM,swan} from './toy.js';import {HER as V1} from './toy_v1.js';import {text,TEXTS} from './letters.js';import {house,blk,tree} from './world3.js';import {lake} from './water.js';
const noText=w=>{const f=w.onBeforeRender;w.onBeforeRender=(...a)=>{const v=TEXTS.map(o=>o.visible);TEXTS.forEach(o=>o.visible=false);f(...a);TEXTS.forEach((o,i)=>o.visible=v[i])}};
const PI=Math.PI,still=(t,p,l,fov)=>[{t,p,l,fov},{t:t+1,p,l,fov}];
const moon=(s,x,y,z,r,c='#fff0c8')=>{const m=new THREE.Mesh(new THREE.SphereGeometry(r,48,32),glow());m.material.color.set(c).multiplyScalar(1.25);m.position.set(x,y,z);s.add(m);return m};
const lamp=(s,x,y,z,c,p,d=8)=>{const l=new THREE.PointLight(c,p,d,1.7);l.position.set(x,y,z);s.add(l);return l};
const diya=(g,l,x,y,z)=>{g.add(x,y+.05,z,.22,.1,.22,'#b5562c');l.add(x,y+.17,z,.07,.14,.07,'#ffc04a',{g:2.2})};
export default {dur:4,scripts:['en'],minSub:6,takes:[
 {from:0,to:1,sky:{top:'#0b2350',mid:'#3f5aa0',low:'#c98ab0',midAt:.24,stars:1},fog:['#4a64a8',14,70],sun:{dir:[-.55,.62,.75],color:'#ffe6c8',power:2.5,size:7},ambient:['#8fb0ff','#5a4a7a',.80],look:{bloom:.5,exposure:1.0,sat:1.12,contrast:.55},keys:still(0,[.42,1.35,6.6],[.40,1.62,0],44),
  build(s){const w=lake(90,s);noText(w);w.userData.U.deep.value.set('#12407e');s.add(w);const a=HER(),b=swan();a.position.set(-.12,.0,.2);a.rotation.y=.22;b.position.set(1.12,-.06,.35);b.rotation.y=-.35;b.scale.setScalar(.92);s.add(a,b);moon(s,4.0,13.6,-30,1.75);
   const g=new Bag(1,blk()),l=new Bag(2,glow()),R=rng(8);
   // ghat steps and a palace across the water
   for(let i=0;i<4;i++)for(let x=-13;x<=13;x++)g.add(x,.1+i*.45,-7-i*.8,1,.9,1,['#8f7fa8','#8575a0','#9a8ab2'][(R()*3)|0]);
   for(let x=-13;x<=13;x++)for(let y=0;y<3;y++)g.add(x,2.1+y,-10.4,1,1,1,['#7a6aa0','#716198','#8474aa'][(R()*3)|0]);for(let x=-13;x<=13;x++)g.add(x,4.55,-10.3,1,.24,1.3,'#c4523c');
   for(let i=-4;i<=4;i++){if(Math.abs(i)<2)continue;g.add(i*2.6,2.9,-9.86,1.3,2.0,.12,'#7c3f2c');l.add(i*2.6,2.8,-9.8,.95,1.6,.08,'#ffb850',{g:1.3})}
   house(g,l,R,-10.5,1.4,-17,6,5,5,{roof:['#a8412f']});house(g,l,R,11,1.4,-18,7,5,5,{roof:['#2f6f74']});tree(g,R,-5.6,1.6,-13,3.4,1.9,['#f39ab4','#f8b9c9','#ea7f9f']);tree(g,R,6.2,1.6,-13,3.2,1.9,['#f39ab4','#f8b9c9','#ea7f9f']);
   for(const[x,z]of[[-1.7,-.5],[-1.1,-3.2],[2.2,-2.6],[-2.6,-4.4],[1.2,-5]])diya(g,l,x,.02,z);s.add(g.build(),l.build(false));
   // lotus
   const pk=gloss({color:'#ff8fb4',roughness:.35,emissive:'#7a1840',emissiveIntensity:.25}),gn=gloss({color:'#2f8a5a',roughness:.4});for(const[x,z,k]of[[-1.15,1.35,1],[1.95,-.9,.9],[-1.9,-1.6,1.1]]){const f=new THREE.Group();f.position.set(x,.02,z);f.scale.setScalar(k);const d=new THREE.Mesh(new THREE.CylinderGeometry(.36,.36,.02,40),gn);f.add(d);for(let r=0;r<2;r++)for(let i=0;i<8;i++){const h=new THREE.Group(),p=new THREE.Mesh(new THREE.SphereGeometry(1,20,14),pk);h.rotation.y=(i+r*.5)/8*PI*2;p.position.set(0,.10+r*.03,.12-r*.04);p.rotation.x=.75-r*.45;p.scale.set(.05,.125,.022);p.castShadow=true;h.add(p);f.add(h)}s.add(f)}
   lamp(s,2.2,2.6,-1.4,'#8fb8ff',16,9);lamp(s,-1.8,1.2,1.8,'#ffb27a',5,6);
   const L=text([['Rajahansi',-9,{font:'it',color:'#ffc845',lit:.55}]],{size:2.2,maxW:6.1,depth:.2});L.position.set(.42,4.98,-10.1);s.add(L);const M=text([['ta chali re',-9,{lit:.5}]],{size:.95,maxW:3.9,depth:.12});M.position.set(.42,3.35,-9.84);s.add(M);
   return t=>{L.userData.up(t);M.userData.up(t);a.userData.pose(1.3,{walk:1.15,hipX:.03,headY:.18,headX:.02,tilt:.05,side:-.02,f:{gx:.35,smile:1,lidL:.10,lidR:.10,kaj:.8},armR:[[.255,.17,.0],[.37,.05,.12],{dir:[.7,-.15,.5],palm:[0,.9,.3]}],armL:[[.25,.16,.02],[.215,.015,.13],{dir:[-.35,-.55,.5]}],tailX:-.5,tailY:-.42,tailZ:-.75,tail:1.15,wind:.6})}}},
 {from:1,to:2,sky:{top:'#081a3e',mid:'#27468a',low:'#33478c',midAt:.3,stars:1},fog:['#4a5490',18,70],sun:{dir:[.45,.6,1],color:'#ffeeda',power:2.3,size:5},ambient:['#8fa8f0','#7a4a3a',.62],look:{bloom:.5,exposure:1.02,sat:1.12,contrast:.55},keys:still(1,[-.30,1.70,3.95],[.0,1.43,0],42),
  build(s){const g=new Bag(3,blk()),l=new Bag(4,glow()),R=rng(5),W=['#e9b98e','#e2ad80','#f0c79f'],wd='#6a3422',w2='#8a4a2c';
   const q=.25;for(let x=-14;x<=14;x++)for(let y=-6;y<=18;y++){const X=x*q,Y=.6+y*q;const in_=Math.abs(X)<.63&&Y>.72&&Y<2.45;if(!in_)g.add(X,Y,0,q,q,.4,W[(R()*3)|0],{j:.04})}
   // carved frame
   for(const sd of[-1,1]){g.add(sd*.66,1.55,.24,.16,1.7,.18,wd);for(let i=0;i<6;i++)g.add(sd*.66,.86+i*.27,.35,.09,.09,.05,'#ffc04a')}for(let i=-4;i<=4;i++){const X=i*.15,Y=2.44-Math.max(0,Math.abs(X)-.22)*.62;g.add(X,Y,.24,.152,.16,.18,wd);g.add(X,Y+.16,.22,.152,.2,.16,W[1]);g.add(X,Y-.13,.24,.08,.08,.10,w2)}
   g.add(0,.72,.36,1.62,.14,.55,wd);g.add(0,.60,.33,1.5,.12,.42,w2);g.add(0,.62,.60,1.66,.06,.05,'#ffc04a');for(let i=-3;i<=3;i++)g.add(i*.3,.46,.26,.12,.2,.2,wd);g.add(0,2.86,.34,1.9,.12,.62,'#b5442f');g.add(0,2.95,.30,1.7,.12,.5,'#a33a28');
   // room
   moon(s,.06,1.80,-1.5,.66,'#ffedc0');
   l.add(-.50,2.12,-1.1,.15,.21,.15,'#ffbf5a',{g:1.7});g.add(-.50,2.25,-1.1,.21,.05,.21,wd);g.add(-.50,2.65,-1.1,.02,.8,.02,wd);
   diya(g,l,.64,.79,.50);diya(g,l,-.64,.79,.50);s.add(g.build(),l.build(false));
   // jasmine vine
   const wf=gloss({color:'#fffdf4',roughness:.4,emissive:'#fff0d8',emissiveIntensity:.25}),lf=gloss({color:'#3f9a52',roughness:.45});for(let i=0;i<34;i++){const u=i/33,x=-.92+u*1.84,y=2.76-.10*Math.sin(u*PI*5)-.0,zz=.62;const m=new THREE.Mesh(new THREE.SphereGeometry(1,16,12),i%3?wf:lf);m.position.set(x,y,zz);m.scale.set(.042,.034,.034);m.castShadow=true;s.add(m)}for(const x of[-.90,.90])for(let i=0;i<7;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(1,16,12),i%3==2?lf:wf);m.position.set(x,2.72-i*.085,.62);m.scale.setScalar(.036);s.add(m)}
   lamp(s,-.7,2.0,-.75,'#ffa850',7,5);lamp(s,.7,1.4,-.8,'#ff8a50',4,4);lamp(s,1.5,2.4,1.6,'#a8c4ff',7,5);
   const a=HER();a.position.set(.02,.10,-.18);s.add(a);
   const L=text([['janha',-9,{font:'it',color:'#ffc845',lit:.55}]],{size:.36,maxW:1.0,depth:.14});L.position.set(0,.82,.69);s.add(L);
   return t=>{L.userData.up(t);a.userData.pose(1.3,{lean:.10,headY:-.12,tilt:-.14,hipX:.02,f:{gx:-.25,gy:.08,smile:1,brow:.3,kaj:.8},armR:[[.27,.10,.10],[.125,.30,.225],{dir:[-.25,.95,.05],palm:[-.4,.1,.9]}],armL:[[.27,.06,.10],[.20,.02,.30],{dir:[-.6,-.05,.6],palm:[0,1,.2]}],tail:.8})}}},
 {from:2,to:3,sky:{top:'#174a5c',mid:'#3f8088',low:'#ffc27a',midAt:.3,stars:0},fog:['#7fa8a0',12,52],sun:{dir:[-.7,.55,.6],color:'#ffdca4',power:2.6,size:7},ambient:['#a4d0e0','#6a6a4a',.80],look:{bloom:.45,exposure:1.0,sat:1.14,contrast:.55},keys:still(2,[.0,1.45,6.3],[0,1.72,0],44),
  build(s){const w=lake(80,s);w.position.y=-.02;w.userData.U.deep.value.set('#2f7a74');s.add(w);const g=new Bag(1,blk()),l=new Bag(2,glow()),R=rng(12);for(let x=-6;x<=6;x++)for(let z=-3;z<=3;z++)if(Math.hypot(x*.75,z)<3.6)g.add(x*.5,-.08,z*.5,.5,.3,.5,['#7fae52','#8ab85b','#76a54b'][(R()*3)|0]);
   for(let i=0;i<46;i++){const x=(R()-.5)*5.4,z=(R()-.5)*2.8;if(Math.abs(x)<1.05&&z>-.75||Math.hypot(x*.75,z)>2.9)continue;g.add(x,.14,z,.035,.16,.035,'#4c8a3c');g.add(x,.25,z,.12,.09,.12,['#ff6f91','#fff1d8','#ffc531','#f0567a'][(R()*4)|0])}for(let i=0;i<7;i++)tree(g,R,(i-3)*3.4+(R()-.5),.0,-17-R()*6,2.0+R(),1.5+R()*.8,[['#f39ab4','#f8b9c9','#ea7f9f'],['#f2a640','#f6bb5c','#e8923a'],['#6fae58','#80bd66']][i%3]);house(g,l,R,-5.4,0,-21,6,5,5,{});house(g,l,R,6.2,0,-22,6,5,6,{});s.add(g.build(),l.build(false));
   // glossy round clouds
   const cm=gloss({color:'#e6ecf6',roughness:.45,clearcoat:.4,envMapIntensity:.45,emissive:'#8aa4c8',emissiveIntensity:.16}),R2=rng(4);for(const[X,Y,Z,k]of[[0,3.62,-.7,.95],[-3.4,4.6,-4,1.3],[3.6,4.9,-4.5,1.3]])for(let i=0;i<15;i++){const u=i/14*2-1,m=new THREE.Mesh(new THREE.SphereGeometry(1,28,20),cm);m.position.set(X+u*1.75*k,Y+(R2()-.35)*.4*(1-u*u)*k,Z+(R2()-.5)*.6);m.scale.setScalar((.26+.30*(1-u*u)+R2()*.1)*k);m.castShadow=false;s.add(m)}
   s.add(swarm(420,['#eafcff','#c4f0ff'],(i,t,o,r)=>{const y=3.3-((r[1]*3.4+t*6)%3.4);o.position.set((r[0]-.5)*3.6,y,(r[2]-.5)*3.0-.2);o.rotation.z=.05;o.scale.set(.007,.13+.08*r[3],.007)},{m:glow(),gain:1.1}));
   const a=HER(),b=HIM();a.position.set(-.42,.07,.1);a.rotation.y=.42;b.position.set(.60,.07,-.05);b.rotation.y=-.62;b.scale.setScalar(1.05);s.add(a,b);lamp(s,2,2.6,-1.6,'#ffe0a0',12,8);lamp(s,-2,2.2,-1.4,'#9fe8ff',10,8);
   const L=text([['megha',-9,{font:'it',color:'#ffc845',lit:.55}]],{size:.80,maxW:1.9,depth:.16});L.position.set(0,2.98,.45);s.add(L);const M=text([['jhari jauchi',-9,{lit:.5}]],{size:.30,maxW:1.6,depth:.12});M.position.set(0,2.56,.45);s.add(M);
   return t=>{L.userData.up(t);M.userData.up(t);a.userData.pose(1.3,{hipX:-.035,headY:-.10,headX:-.10,tilt:.12,f:{happy:1,open:.45,smile:1},armR:[[.27,.27,.10],[.33,.45,.20],{dir:[.25,.8,.3],palm:[-.2,.2,1]}],armL:[[.28,.27,.06],[.40,.42,.12],{dir:[.5,.7,.2],palm:[0,.3,1]}],tailX:-.6,tailY:-.25,tailZ:-.7,tail:1.0,wind:.8});b.userData.pose(1.3,{headY:-.12,tilt:-.08,lean:.03,f:{gx:-.35,open:.12,smile:.8,brow:.6,pup:1.15},armL:[[.24,.20,.07],[.075,.235,.215],{dir:[-.6,.6,.1],palm:[-.1,-.2,-1]}]})}}},
 {from:3,to:4,sky:{top:'#123a5a',mid:'#c98a6a',low:'#ffbe78'},fog:['#c99a70',10,60],sun:{dir:[-.5,.7,.8],color:'#ffe0b8',power:2.5,size:4},ambient:['#a8c4e8','#8a5a44',1.2],look:{bloom:.35,exposure:1.0,sat:1.1},keys:still(3,[0,1.35,4.7],[0,1.28,0],44),
  build(s){const g=new Bag(1,blk()),l=new Bag(2,glow());for(let x=-9;x<9;x++)for(let z=-9;z<3;z++)g.add(x,-.5,z,1,1,1,'#c98a62');house(g,l,rng(4),-6.5,0,-15,6,5,5.2,{});house(g,l,rng(9),6.5,0,-15,6,5,8,{});s.add(g.build(),l.build(false));const a=V1(),b=HER();a.position.set(-.46,.0,0);b.position.set(.46,.0,0);s.add(a,b);lamp(s,2,2.6,-1.6,'#9fc8ff',10,8);
   return t=>{a.rotation.y=.15;b.rotation.y=-.15;a.userData.pose(1.3,{f:{smile:1}});b.userData.pose(1.3,{f:{smile:1}})}}}]};
