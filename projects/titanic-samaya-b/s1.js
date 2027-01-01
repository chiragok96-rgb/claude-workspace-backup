// 1 Ankichi mun (the drawing from the sky)  2 Chhabi tara (she steps out)  3 Hate ranga tuli dhari (sign painters)  4 Kemiti chiribi taku (the tear)
import {THREE,obj,V3,rng,lerp,clamp,ss,Bag,glow,mat,swarm,holdIn,wpos,reach} from './kit.js';import {phys,gold} from './dolls.js';import {ROSE,JACK,curls,P9} from './cast.js';
import {halo,sunD,clouds,canvasTex,plane} from './common.js';import {titanic} from './ship.js';import {sea} from './sea.js';import {TK,ez,mk,lin,zoomKeys,win,inst,GUEST} from './flow.js';
import * as B from './base.js';const {PI,TAU,POR,tm,pl,grain,pencil,wordP,rowP,tipOf,seeM,rod,acts,keysOf,PAPER,BOW,HULL,DUSK,NIGHT}=B;
export const END=40.1667;
// ---------------------------------------------------------------- 1
export const SHIP={x:4,z:37,ry:PI+.10,k:.225};
const sheetAt=(()=>{const a=SHIP.ry,l=99*SHIP.k;return[SHIP.x+Math.sin(a)*l,5.15,SHIP.z+Math.cos(a)*l]})(); // the page that lies on her foredeck
export const J1={a:1.80,b:2.22};
export const NOISE='float hh(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}float nn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1,0)),f.x),mix(hh(i+vec2(0,1)),hh(i+vec2(1,1)),f.x),f.y);}\n';
export const STAIN=`vec2 D=(P-vec2(${SHIP.x}.,${SHIP.z+4}.))/vec2(25.,45.);float dd=length(D)+.34*(nn(P*.055+3.)-.5)+.20*(nn(P*.14)-.5)+.07*(nn(P*.5)-.5);float ed=dd-gr;`;
// the camera before the first word, used again by the last frame of the film
export const airCam=t=>{const h=A0.h*Math.exp(-.42*t);return{p:[0,h,h*A0.z/A0.h],l:A0.l}};export const GR0=.56;
// the camera over the drawing: height falls by the same factor every moment
export const A0={h:240,z:80,l:[1.2,0,14]};
const K1=(()=>{const o=[];for(let i=0;i<=16;i++){const t=lerp(-.9,1.48,i/16),h=A0.h*Math.exp(-(t<0?.42*t:.42*t-.255*ss(.35,1.35,t)));o.push([t,[lerp(0,.4,clamp(t)),h,h*A0.z/A0.h],[1.2,0,lerp(14,4,ez(t/1.1))],50,0])}
 const e=o.at(-1);return[...o.slice(0,-1),...zoomKeys({t:1.48,A:sheetAt,r:e[1].map((v,i)=>v-sheetAt[i]),l:e[2],f:50},{t:J1.b+.02,A:sheetAt,r:[0,3.4,.42],l:sheetAt,f:50},18,u=>u*u*(1.6-.6*u))]})();
export const aerial=(id,from,to,tmf)=>TK(id,from,to,[[from,PAPER]],K1,s=>{const W=210,H=380,q=8;const Z0=12;
 const tex=canvasTex(W*q,H*q,(g,w,h)=>{grain(g,w,h);const X=x=>(x+W/2)*q,Y=z=>(z-Z0+H/2)*q,R=rng(5);for(let i=0;i<1250;i++){const x=R()*W-W/2,z=R()*H-H/2+Z0,L=3+R()*7;if(z<2&&z>-66&&Math.abs(x)<45)continue;pl(g,Array.from({length:7},(_,k)=>[X(x+L*(k/6-.5)),Y(z+.45*Math.sin(k*1.9+i))]),2.3,.42,i)}
  for(const[x,z,k]of[[-34,-64,1],[-25,-70,.7],[27,-66,.8]])pl(g,[[-4,-1.4],[-2,-2.2],[0,0],[2,-2.2],[4,-1.4]].map(([a,b])=>[X(x+a*k),Y(z+b*k)]),3.4,.9,x);
  // the pencilled course line behind the ship
  for(let i=0;i<14;i++)pl(g,[[X(4.6+i*.35),Y(66+i*4.6)],[X(4.8+i*.35),Y(68.4+i*4.6)]],3,.7,i)});
 sea(s,{cell:.9,rough:1,deep:'#1c7c94',sun:[-.4,.5,-.6],sunC:'#ffe0a0',sunP:3,lod:260,mirror:.45});
 const U={gr:{value:0}},pm=new THREE.MeshStandardMaterial({map:tex,transparent:true,roughness:1,emissive:'#fff',emissiveMap:tex,emissiveIntensity:.12});
 pm.onBeforeCompile=x=>{Object.assign(x.uniforms,U);x.fragmentShader=`uniform float gr;${NOISE}`+x.fragmentShader.replace('#include <map_fragment>',`vec2 P=vec2((vMapUv.x-.5)*${W}.,(.5-vMapUv.y)*${H}.+${Z0.toFixed(1)});${STAIN}vec4 sc=texture2D(map,vMapUv);vec3 wc=vec3(.10,.42,.56);float wash=(1.-smoothstep(0.,.20,ed))*.55+(1.-smoothstep(.0,.035,ed))*.35;sc.rgb=mix(sc.rgb,sc.rgb*wc*1.5,clamp(wash,0.,.9));sc.a=smoothstep(-.015,.012,ed);diffuseColor*=sc;`).replace('#include <emissivemap_fragment>','totalEmissiveRadiance*=diffuseColor.rgb;')};
 const kp=plane(s,W,H,pm,0,1.2,Z0,-PI/2);kp.renderOrder=2;
 const sh=titanic({mast:0});sh.scale.setScalar(SHIP.k);sh.position.set(SHIP.x,1.4,SHIP.z);sh.rotation.y=SHIP.ry;s.add(sh);
 // her bow wave and wake
 const R=rng(4),fw=new THREE.Group();fw.position.set(SHIP.x,0,SHIP.z);fw.rotation.y=.10;s.add(fw);fw.add(swarm(900,['#fffaf0','#eef8f8'],(i,t,O,r)=>{const d=i&1?-1:1,u=(Math.pow(r[0],.8)+t*.35+4)%1;if(i<700){O.position.set(d*(1.0+u*10+(r[1]-.5)*(.6+u*2.2)),1.0,-28+u*60)}else O.position.set((r[1]-.5)*4*(1+u),1.0,29+u*17);const k=(.25+.75*r[2]*r[2])*(1-.5*u);O.scale.set(k,.3,k)},{m:mat({roughness:.8}),seed:4}));
 // the page on the foredeck: the next place is already on it
 const pg=new THREE.Mesh(new THREE.PlaneGeometry(2.9,4.9),win('void main(){vec3 w=vec3(.93,.84,.66);vec2 q=abs(vU-.5);w*=1.-.25*step(.47,max(q.x,q.y));gl_FragColor=vec4(mix(w,G(vec2(0.)),on*smoothstep(.05,.55,gu)),1.);}'));pg.rotation.set(-PI/2,0,SHIP.ry-PI);pg.position.set(...sheetAt);s.add(pg);
 const fl=new THREE.Group();fl.rotation.x=-PI/2;fl.position.y=1.28;s.add(fl);const dk=(g,str,z,wl)=>{g.fillStyle='#35343a';for(let i=0;i<3;i++){g.globalAlpha=.62;g.fillText(str,(i-1)*z*.010,(i%2)*z*.008)}g.globalAlpha=1};
 const o={f:'Reenie',res:16,draw:dk,lit:.02,ro:4},w=[wordP(fl,'Ankichi',{...o,h:42,w:78,x:1,y:41,t:.68,dur:.46}),wordP(fl,'mun',{...o,h:42,w:62,x:-12,y:12,t:1.30,dur:.26})];
 const p=pencil(46,1.9);p.rotation.order='YXZ';p.rotation.set(.72,0,-.86);s.add(p);const lift=V3();
 // gulls between us and the paper
 const gl=[[-30,92,40,1.5],[33,120,20,1.3],[22,70,62,1],[-18,128,70,1.2]].map(([x,y,z,k])=>{const g=new THREE.Group();g.add(obj(b=>{b.add(0,0,0,.9,.5,2.4,'#ffffff');b.add(0,.1,-1.3,.5,.4,.6,'#f2b84a')}));const w=[-1,1].map(d=>{const q=new THREE.Group();q.add(obj(b=>{b.add(d*1.5,0,0,2.6,.18,1.1,'#ffffff');b.add(d*3.2,0,.15,1.4,.16,.7,'#8f98a6')}));g.add(q);return q});s.add(g);return{g,w,x,y,z,k}});
 const cl=clouds(s,[[-46,62,24,9],[50,80,-34,10],[44,54,70,8]],{c:'#ffffff',c2:'#e9dcc6',seed:9});cl.material.transparent=true;cl.material.opacity=.94;
 return t=>{U.gr.value=mk(t,[[-.9,.50],[0,.56],[1.35,.93],[1.6,1.0],[2.05,1.5]]);s.updateMatrixWorld(true);w.forEach(k=>k.userData.up(t));const T=tipOf(w,t),e=ss(1.58,1.95,t),b=ss(-.25,.62,t);p.position.copy(T.p);p.position.y+=.2+T.up*2.5+(1-b)*40+e*46;p.position.x+=e*58+(1-b)*70;p.rotation.z=-.86+.05*Math.sin(t*26)*(1-e);p.visible=t>-.45;
  gl.forEach(({g,w,x,y,z,k},i)=>{g.position.set(x+t*7*(i%2?-1:1),y,z-t*9);g.rotation.y=PI+(i%2?.5:-.5);g.scale.setScalar(k);w.forEach((q,j)=>q.rotation.z=(j?1:-1)*(.25+.45*Math.sin(t*9+i*2)))});cl.position.x=t*2.4}
},{tm:tmf,upv:[0,1,0]});
// ---------------------------------------------------------------- 2
export const J2={a:3.66,b:4.20};
const W2=3.75,H2=5.2,OUT=3.04;
export const page=TK('page',1.5,4.3,[[1.5,BOW]],[[1.45,[.05,2.45,6.4],[.05,2.62,-.7],43],[2.2,[.03,2.20,7.4],[.02,2.36,0],44],[2.7,[0,1.86,7.72],[0,2.08,0],44],[3.3,[0,1.78,7.55],[0,2.03,0],44],[4.3,[.03,1.74,7.2],[.02,2.02,0],44]],s=>{
 sea(s,{cell:.4,rough:1,deep:'#1f6f8c',sun:[-.3,.12,-1],sunC:'#ffc880',sunP:4,lod:40,y:-7});
 s.add(obj(b=>{for(let x=-7;x<=7;x+=.34)for(let z=-4;z<6;z+=2.2){const zz=z+((Math.round(x/.34)*3)%4)*.55;b.add(x,-.06,zz,.33,.12,2.18,'#c79f74',{j:.08})}b.add(0,-.16,1,15,.1,13,'#4a3526')},4,mat({roughness:.7})));
 s.add(obj(b=>{for(let x=-7;x<=7;x+=1.2)b.add(x,.55,-3.6,.08,1.15,.08,'#f6f0e4');for(const y of[.3,.6,.88])b.add(0,y,-3.6,14,.045,.045,'#f6f0e4');b.add(0,1.16,-3.6,14,.09,.14,'#a4703e')}));
 sunD(s,-46,17,-190,13,'#fff2c8',2);halo(s,-46,17,-188,70,'#ffba6c',.6);clouds(s,[[-40,30,-170,9],[34,16,-180,12],[48,34,-190,10]],{c:'#ffe8cc',c2:'#ee9f8c'});
 const q=300,LN=[];const X=x=>(x+W2/2)*q,Y=y=>(H2-y)*q;
 // pencil lines in the order he draws them: the rail and the sea, then her outline
 const back=canvasTex(W2*q,H2*q,(g,w,h)=>{grain(g,w,h,'#f7ecd6');for(let i=0;i<46;i++){const R=rng(i+9),x=R()*W2-W2/2,y=.35+R()*1.0;pl(g,Array.from({length:6},(_,k)=>[X(x+.35*(k/5-.5)),Y(y+.02*Math.sin(k*2+i))]),3.6,.4,i)}for(const y of[.62,1.0,1.4])pl(g,[[X(-1.8),Y(y)],[X(1.8),Y(y+.03)]],6,.5,y*9);for(let x=-1.7;x<1.8;x+=.55)pl(g,[[X(x),Y(.1)],[X(x+.01),Y(1.42)]],5.5,.45,x*7)});
 const HX=.42,fig=canvasTex(W2*q,H2*q,(g,w,h)=>{const O=(a,b,c,d,n=40,s0=0,s1=TAU)=>Array.from({length:n+1},(_,i)=>{const t=lerp(s0,s1,i/n);return[X(HX+a+Math.sin(t)*c),Y(b+Math.cos(t)*d)]});
   g.globalAlpha=1;const L=(P,k=8,a=.85,sd=3)=>{pl(g,P,k,a,sd);pl(g,P,k*1.4,.3,sd+5)};
   L(O(0,2.02,.34,.37));                                        // face
   L(O(0,2.06,.43,.47,40,-2.1,2.1),9);                          // hair over the head
   for(const d of[-1,1])for(let i=0;i<5;i++)pl(g,Array.from({length:14},(_,k)=>[X(HX+d*(.34+.05*i*.9+.05*Math.sin(k*1.1+i))),Y(1.98-k*.068)]),5,.7,i*3+d);   // curls
   for(const d of[-1,1]){L(O(d*.14,2.02,.055,.07,16),6);pl(g,[[X(HX+d*.14-.07),Y(2.14)],[X(HX+d*.14+.07),Y(2.15)]],5,.8,d+4)}L(O(0,1.86,.07,.03,12,PI*.6,PI*1.4),5);
   const S=[[-.26,1.56],[-.40,1.42],[-.47,1.10],[-.50,.92]],D=[[-.24,1.56],[-.17,1.05],[-.62,.05],[.62,.05],[.17,1.05],[.24,1.56]];L(D.map(([a,b])=>[X(HX+a),Y(b)]),9);for(const d of[-1,1])L(S.map(([a,b])=>[X(HX+a*d),Y(b)]),8);for(let i=0;i<7;i++)pl(g,[[X(HX-.13+i*.045),Y(1.0)],[X(HX-.46+i*.155),Y(.1)]],4.5,.5,i);pl(g,[[X(HX-.18),Y(1.05)],[X(HX+.18),Y(1.05)]],8,.8,3);
   for(let i=0;i<60;i++){const R=rng(i+70),y=.15+R()*1.9,x=.55+R()*.28;pl(g,[[X(HX+x),Y(y)],[X(HX+x+.16),Y(y+.13)]],3.6,.38,i)}});
 const pad=new THREE.Group();pad.position.set(0,.05,-.75);pad.rotation.x=-.07;s.add(pad);plane(pad,W2,H2,tm(back,{emissiveIntensity:.16}),0,H2/2,.05);
 const UF={rv:{value:0}},fm=tm(fig,{transparent:true,depthWrite:false,emissiveIntensity:.0,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});fm.onBeforeCompile=x=>{Object.assign(x.uniforms,UF);x.fragmentShader='uniform float rv;\n'+x.fragmentShader.replace('#include <alphamap_fragment>','{float k=1.-vMapUv.y+.03*sin(vMapUv.x*60.);float a0=.40,a1=1.0;diffuseColor.a*=1.-smoothstep(rv-.03,rv,(k-a0)/(a1-a0));}')};plane(pad,W2,H2,fm,0,H2/2,.055);
 pad.add(obj(b=>{b.add(0,H2/2,-.05,W2+.16,H2+.12,.12,'#5a3422');for(let i=0;i<4;i++)b.add(.03*i-.03,H2/2-.02*i,.01*i,W2,H2,.01,'#efe0c4');for(let x=-W2/2+.18;x<W2/2;x+=.24)b.add(x,H2+.05,.02,.05,.26,.2,'#c9a25e')}));
 const o={f:'Aurore',res:300,col:'#2c2a30',lit:.02,z:.07},w=[wordP(pad,'Chhabi',{...o,h:1.16,w:3.0,x:0,y:3.72,t:2.02,dur:.56}),wordP(pad,'tara',{...o,h:1.1,w:1.9,x:.1,y:2.94,t:3.08,dur:.30})];
 const p=pencil(3.6,.15);p.rotation.order='YXZ';s.add(p);
 const a=P9(s,ROSE,HX,0,-.66,0,1.02);curls(a,{st:t=>({a:lerp(.05,.28,ss(2.9,3.3,t)),W:[-.9,.1,.1],w:.12})});const j=P9(s,JACK,-1.02,0,.95,.95,.98);
 const sm=obj(b=>{b.add(0,0,0,.04,.42,.04,'#c8322f');b.add(0,.24,0,.03,.07,.03,'#e9c493');b.add(0,.29,0,.014,.04,.014,'#222')});holdIn(j,1,sm,[0,.02,.06],[1.1,0,.1]);
 // scraps of paper that fly when she comes out
 const bits=swarm(70,['#fff6e0','#f2e2c2','#e9d3a6'],(i,t,O,r)=>{const u=t-OUT-.02;if(u<0||u>1.4)return false;const an=i/70*TAU,v=1-Math.exp(-u*4);O.position.set(HX+Math.cos(an)*(.45+1.5*r[0]*v),1.1+Math.sin(an)*(1.0+1.1*r[1]*v)-u*u*.9,-.55+v*(.6+1.3*r[2]));O.rotation.set(u*6*r[0]+i,u*7*r[1],i);const k=(.05+.08*r[3]??.08)*(1-ss(.8,1.4,u));O.scale.set(k,k*.7,.008)},{shadow:true,seed:8,m:mat({side:2})});s.add(bits);
 return t=>{s.updateMatrixWorld(true);w.forEach(k=>k.userData.up(t));UF.rv.value=lin(t,[[2.15,0],[3.02,1.04]]);const T=tipOf(w,t),e=ss(3.38,3.7,t);p.position.copy(T.p);p.position.z+=.02+T.up*.25+e*.6;p.position.x+=e*3.4;p.position.y+=e*1.6;p.rotation.set(.95,0,-.95-.95*ss(2.56,2.72,t)*(1-ss(2.98,3.08,t))+.05*Math.sin(t*30)*(1-e));p.visible=t<3.8;
  // flat on the page, then round and alive
  const u=clamp((t-OUT)/.46),g=u<=0?0:1-Math.pow(1-u,3);a.visible=u>0;a.position.set(lerp(HX,.50,g),0+.10*Math.sin(u*PI),lerp(-.60,.42,g));a.scale.set(1.02,1.02*(1+.05*Math.sin(u*PI)),Math.max(.03,1.02*g));
  a.userData.pose(t,acts(t,[[0,{face:'open',armL:[-.1,.2,.2],armR:[-.1,.2,.2],wind:.2}],[3.22,{face:'smile',armL:[-.55,.62,.25],armR:[-1.0,.35,.6],headY:-.3,tilt:-.06,wind:.5},.3],[3.52,{face:'happy',armL:[-.9,.50,.1],armR:[-.5,.5,.5],headY:-.45,tilt:-.1,wind:.6,twist:-.2},.3]]));
  const dr=clamp(1-Math.abs(t-2.5)/.6);j.userData.pose(t,acts(t,[[0,{face:'smile',armL:[-.5,.05,1.2],armR:[-1.45+.22*Math.sin(t*17)*dr,-.05+.2*Math.cos(t*13)*dr,.35],headY:.05,headX:-.18,wind:.4}],[3.06,{face:'shout',armL:[-1.2,.5,.9],armR:[-1.1,.45,.9],headY:0,headX:-.1,lean:-.14,wind:.4},.16],[3.5,{face:'happy',armL:[-.9,.1,1.0],armR:[-1.45,-.1,.15],headY:0,headX:-.05,wind:.4},.3]]))}
});
// ---------------------------------------------------------------- 3
export const J3={a:6.90,b:7.44};
const CAN=[.22,.90,1.10];
const K3=[[3.55,[-.45,2.9,10.3],[-.12,3.2,0],43],[4.2,[-.22,2.82,10.8],[-.05,3.1,0],43],[5.3,[.05,2.76,10.9],[.02,3.06,0],43],[6.55,[.25,2.72,10.75],[.08,3.02,0],43],...zoomKeys({t:6.66,A:CAN,r:[.26-CAN[0],2.72-CAN[1],10.66-CAN[2]],l:[.08,3.01,0],f:43},{t:J3.b+.02,A:CAN,r:[0,.30,.05],l:CAN,f:43},16,u=>u*u*(1.7-.7*u)).slice(1)];
export const paintT=TK('hull',3.5,7.5,[[3.5,HULL],[5.9,HULL],[7.3,DUSK]],K3,s=>{sea(s,{cell:.16,rough:.8,deep:'#1f6f8c',lod:18,y:-1.3,sun:[-.4,.3,.8]});
 const b=new Bag(4,mat({roughness:.5}));for(let y=-3;y<15;y++)for(let x=-6;x<=6;x++){const Y=y*.42-.2;b.add(x*1.3+(y&1)*.65,Y,-.2,1.29,.41,.4,(x+y)%3?'#2c3450':'#343d5c',{j:.08});for(const q of[-.55,-.2,.2,.55])b.add(x*1.3+(y&1)*.65+q,Y+.15,.015,.05,.05,.04,'#56608a')}for(let x=-6;x<6;x+=.5)for(let j=0;j<3;j++)b.add(x,-1.2+j*.2,.02,.5,.2,.1,'#9a3428',{j:.1});
 b.add(0,6.12,.05,16,.16,.16,'#e8b84a');for(let x=-7;x<=7;x+=1)for(let j=0;j<2;j++)b.add(x+j*.5,6.42+j*.42,-.2,.99,.41,.4,'#f6f0e4',{j:.03});
 b.add(.1,.42,.85,4.7,.12,.62,'#b98a54');for(const q of[-1,1])b.add(.1+q*2.2,.42,.85,.14,.2,.74,'#8a6236');s.add(b.build());const rp=mat({color:'#e6d2a4'});for(const q of[-1,1]){const m=new THREE.Mesh(new THREE.CylinderGeometry(.035,.035,8,8),rp);m.position.set(.1+q*2.2,4.4,.85);m.castShadow=true;s.add(m)}
 const l0=new THREE.PointLight('#ffd8a8',26,14,1.5);l0.position.set(-3,4.5,5);s.add(l0);
 // sign-painter letters: cream edge, full colour, one dark drop
 const sp=(cols)=>(g,str,z,W)=>{const c=g.createLinearGradient(0,0,W,0);cols.forEach((k,i)=>c.addColorStop(i/(cols.length-1||1),k));g.fillStyle='#0c0e16';for(let d=1;d<=14;d++)g.fillText(str,d*z*.0032,d*z*.0032);g.fillStyle=g.strokeStyle='#fff3d8';g.lineWidth=z*.05;g.strokeText(str,0,0);g.fillStyle=c;g.fillText(str,0,0)};
 const fr=new THREE.Group();fr.position.set(0,0,.07);s.add(fr);const o={f:'Slab',res:240,lit:.22,rough:.5,w:3.95},A_=rowP(fr,[['HATE',4.10,{draw:sp(['#c9283c','#c9283c'])}],['RANGA',4.80,{draw:sp(['#d23a30','#f08a2c','#fbc24a'])}]],{...o,h:.98,y:4.06,dur:.50}),B_=rowP(fr,[['TULI',5.42,{draw:sp(['#2476b8','#2476b8'])}],['DHARI',6.02,{draw:sp(['#2476b8','#1f9aa8','#35b59a'])}]],{...o,h:.98,y:3.0,dur:.48});
 // paint that runs down after each letter
 const R0=rng(7),DP=[];for(const[q,c,y]of[[A_[0],['#c9283c'],4.06],[A_[1],['#d23a30','#f08a2c','#fbc24a'],4.06],[B_[0],['#2476b8'],3.0],[B_[1],['#2476b8','#1f9aa8','#35b59a'],3.0]])for(let i=0;i<5;i++){const u=(i+.3+.4*R0())/5;DP.push({x:q.position.x+(u-.5)*q.userData.W,y:y+.02,t:q.userData.t+q.userData.dur*u+.15,L:.10+.26*R0(),c:c[Math.min(c.length-1,(u*c.length)|0)],w:.022+.018*R0()})}
 DP.unshift({x:0,y:-9,t:1e9,L:.1,c:'#2476b8',w:.01});s.add(swarm(DP.length*2,DP.flatMap(d=>[d.c,d.c]),(i,t,O)=>{const d=DP[i>>1],u=clamp((t-d.t)/1.1);if(u<=0)return false;const L=d.L*(1-Math.pow(1-u,2));if(i&1){O.position.set(d.x,d.y-L,.085);O.scale.set(d.w*1.7,d.w*2,d.w*1.5)}else{O.position.set(d.x,d.y-L/2,.08);O.scale.set(d.w,L,d.w)}},{m:mat({roughness:.95}),j:.02}));
 const a=P9(s,{...ROSE,veil:'#a32c44'},-1.0,.48,1.02,PI-.55,.92);curls(a,{st:{a:.3,W:[-.9,.1,.2],w:.12}});const j=P9(s,JACK,1.08,.48,.95,PI+.5,.95);
 // long-handled brushes: his writes the first line, hers the second
 const br=c=>{const g=new THREE.Group(),r=rod(.032,'#b9783f');s.add(r);g.add(obj(b=>{b.add(0,-.05,0,.16,.12,.10,'#d9b25a');b.add(0,.09,0,.17,.18,.09,c);b.add(0,.20,0,.14,.06,.07,c)}));s.add(g);return{g,r,set:(A,B)=>{r.userData.set(A,B);g.position.copy(B);g.quaternion.copy(r.quaternion)}}};
 const bj=br('#e2304a'),ba=br('#2f86d8');const P_=V3(),Q_=V3(),H1=V3(),H2_=V3();
 const use=(k,who,L,t,t0,t1,rest,hand)=>{const T=tipOf(L,clamp(t,L[0].userData.t,t1)),on=ss(t0-.35,t0,t)*(1-ss(t1,t1+.35,t));P_.copy(rest[0]);Q_.copy(rest[1]).lerp(T.p.clone().add(V3(0,-.05,.10+.15*T.up)),on);P_.lerp(V3(hand[0]+(Q_.x-hand[0])*-.12,hand[1]-.28,hand[2]+.25),on);k.set(P_,Q_);H1.copy(P_).lerp(Q_,lerp(.22,.20,on));H2_.copy(P_).lerp(Q_,lerp(.36,.36,on));return on};
 // five cans; we leave through the blue one
 const cans=[[-1.9,1.0,'#e2304a',.15],[-.38,1.12,'#f4a92c',.15],[CAN[0],CAN[2],'#2f86d8',.21],[1.95,1.02,'#27a58c',.15]];for(const[x,z,c,r]of cans){const h=r*1.9,m=new THREE.Mesh(new THREE.CylinderGeometry(r,r*.94,h,28,1,true),phys({color:'#d5d9e0',metalness:.5,roughness:.35,side:2}));m.position.set(x,.48+h/2,z);m.castShadow=true;s.add(m);const t=new THREE.Mesh(new THREE.TorusGeometry(r,.014,8,36),phys({color:'#eef1f5',metalness:.6,roughness:.3}));t.rotation.x=PI/2;t.position.set(x,.48+h,z);s.add(t);const d=new THREE.Mesh(new THREE.CircleGeometry(r*.98,32),c==='#2f86d8'?win('void main(){vec2 p=vU-.5;float d=length(p)*2.;float rp=.5+.5*sin(d*16.-gu*26.);vec3 c=mix(vec3(.02,.13,.42),vec3(.10,.38,.82),.35+.3*rp*exp(-d*.5)+.3*smoothstep(.2,-.3,p.y+p.x*.5));c+=vec3(.5,.6,.7)*smoothstep(.10,.0,abs(length(p-vec2(-.12,.16))-.16))*.25;float e=smoothstep(.10,.75,gu);vec2 o=normalize(p+1e-4)*sin(d*16.-gu*26.)*.03*(1.-e);float m=on*smoothstep(e*1.5-.35,e*1.5-.75,d*.6-.0)*step(.001,gu);gl_FragColor=vec4(mix(c,G(o),clamp(on*smoothstep(0.,1.,e*2.2-d*.9),0.,1.)),1.);}'):phys({color:c,roughness:.12,clearcoat:1}));d.rotation.x=-PI/2;d.position.set(x,.48+h*.92,z);s.add(d);s.add(obj(b=>{b.add(x+r*.6,.48+h*.66,z+r*.82,.035,h*.5,.02,c);b.add(x+r*.2,.48+h*.78,z+r*.99,.03,h*.3,.02,c)}))}
 return t=>{s.updateMatrixWorld(true);[...A_,...B_].forEach(k=>k.userData.up(t));l0.intensity=lerp(26,12,ss(6.2,7.2,t));
  const oj=ss(3.9,4.15,t)*(1-ss(5.32,5.6,t)),oa=ss(5.1,5.4,t)*(1-ss(6.52,6.8,t));
  j.rotation.y=lerp(PI+.5,.25-.35,ss(5.35,5.75,t))+0;j.position.x=lerp(.95,1.12,ss(3.9,5.3,t));a.rotation.y=mk(t,[[3.6,.55],[4.9,.55],[5.25,PI-.5],[6.5,PI-.5],[6.9,.15]]);
  j.userData.pose(t,acts(t,[[0,{face:'smile',headX:-.35,wind:.4}],[5.4,{face:'happy',headX:-.28,headY:-.5,armL:[-.9,.25,1.1],wind:.4},.35]]));a.userData.pose(t,acts(t,[[0,{face:'smile',headX:-.25,headY:-.1,wind:.6}],[5.2,{face:'smile',headX:-.35,wind:.6},.3],[6.6,{face:'happy',headX:-.05,headY:.3,tilt:.1,wind:.5},.3]]));
  const hj=[lerp(.95,1.12,ss(3.9,5.3,t)),1.55,1.15];use(bj,j,A_,t,4.10,5.30,[V3(1.62,.5,1.12),V3(1.50,2.2,1.05)],hj);{const A=H1.clone(),C=H2_.clone();reach(j,0,A,1-ss(5.3,5.55,t));reach(j,1,C)}
  use(ba,a,B_,t,5.40,6.50,[V3(-1.48,.5,1.15),V3(-1.42,2.1,1.1)],[-.95,1.5,1.2]);{const A=H1.clone(),C=H2_.clone();reach(a,0,t>5.1&&t<6.7?A:C);reach(a,1,t>5.1&&t<6.7?C:A,ss(4.95,5.15,t)*(1-ss(6.6,6.8,t)))}}
});
// ---------------------------------------------------------------- 4
export const J4={a:10.36,b:10.94};
const ZG=[[.10,0],[-.14,.10],[.10,.22],[-.08,.36],[.07,.50],[-.05,.64],[.04,.79],[0,1]],TOP=6.1;
const Kt=[[6.95,[-.35,2.7,7.4],[0,3.2,0],45],[7.45,[-.2,2.62,8.3],[0,3.08,0],45],[8.3,[0,2.52,8.95],[0,2.98,0],45],[9.9,[.02,2.50,8.72],[0,2.98,0],45],...zoomKeys({t:10.2,A:[0,5.35,-.2],r:[.02,-2.84,8.80],l:[0,3.0,0],f:45},{t:J4.b+.02,A:[0,5.35,-.2],r:[0,0,.35],l:[0,5.35,-.3],f:45},14,u=>u*u*(1.7-.7*u))];
export const tearT=(t)=>({y:lin(t,[[8.50,TOP+.02],[8.62,5.45],[8.80,5.30],[8.92,4.62],[9.12,4.52],[9.24,3.95],[9.75,3.80],[9.95,3.34],[10.3,3.22],[10.55,3.08]]),g:lin(t,[[8.5,0],[8.95,.55],[9.3,.80],[9.9,.95],[10.22,1.0],[10.62,2.9],[10.94,5.0]])});
export const tear=TK('tear',6.9,11,[[6.9,NIGHT]],Kt,s=>{const c=.34,R=rng(7),ic=new Bag(5,mat({roughness:.35,emissive:'#7ac4f4',emissiveIntensity:.22}));for(let x=-9;x<=9;x++)for(let y=0;y<28;y++){const h=9.4-Math.abs(x)*.55-R()*.8;if(y*c>h)continue;ic.add(x*c,y*c,-3-R()*.5,c,c,c*2,new THREE.Color('#79b4e0').lerp(new THREE.Color('#ffffff'),.25+.6*R()),{j:.03})}s.add(ic.build());const L=new THREE.PointLight('#58b8ff',9,8,1.4);L.position.set(0,4.6,-1.3);s.add(L);
 const see=new THREE.Mesh(new THREE.PlaneGeometry(14,16),seeM());see.position.set(0,5,-1.1);see.renderOrder=3;s.add(see);
 s.add(obj(b=>{for(let x=-7;x<=7;x+=.34)for(let z=-3;z<5;z+=2.2){const zz=z+((Math.round(x/.34)*3)%4)*.55;b.add(x,-.06,zz,.33,.12,2.18,'#7d6a5c',{j:.08})}b.add(0,-.16,1,15,.1,11,'#4a3526')},4,mat({roughness:.7})));
 const W=4.7,H=TOP,q=300,X=x=>(x+W/2)*q,Y=y=>(H-y)*q;
 // one canvas for the sheet and its words, so that the words really tear with it
 const cv=document.createElement('canvas');cv.width=W*q;cv.height=H*q;const g=cv.getContext('2d');const base=document.createElement('canvas');base.width=cv.width;base.height=cv.height;{const g=base.getContext('2d');grain(g,base.width,base.height,'#f8eed9');g.globalCompositeOperation='multiply';const im=POR.image,iw=2.7*q,ih=iw*im.height/im.width,v=document.createElement('canvas');v.width=iw;v.height=ih;const k=v.getContext('2d');k.drawImage(im,0,0,iw,ih);k.globalCompositeOperation='destination-in';const G=k.createRadialGradient(iw/2,ih*.45,iw*.30,iw/2,ih*.45,iw*.60);G.addColorStop(0,'#000');G.addColorStop(1,'rgba(0,0,0,0)');k.fillStyle=G;k.fillRect(0,0,iw,ih);g.globalAlpha=.9;g.drawImage(v,X(.38)-iw/2,Y(2.98),iw,ih)}
 const WD=[['Kemiti',0,4.72,1.12,3.3,7.50,.44],['chiribi',0,3.92,1.15,3.5,8.52,.42],['taku',1.02,3.16,1.05,1.55,9.88,.30]].map(([s,x,y,z,mw,t,d])=>{g.font=`${z*q}px CavB`;const w=g.measureText(s).width,k=Math.min(1,mw*q/w);return{s,x,y,z,t,d,w:w*k,k}});
 const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=16;let sig='';const ink=t=>{const u=WD.map(o=>clamp((t-o.t)/o.d)),n=u.map(v=>v.toFixed(2)).join();if(n===sig)return;sig=n;g.globalAlpha=1;g.drawImage(base,0,0);WD.forEach((o,i)=>{if(!u[i])return;g.save();g.beginPath();const x0=X(o.x)-o.w/2-20;g.rect(x0,0,(o.w+40)*u[i],cv.height);g.clip();g.translate(X(o.x)-o.w/2,Y(o.y));g.scale(o.k,1);g.font=`${o.z*q}px CavB`;g.fillStyle='#2a2930';g.fillText(o.s,0,0);g.restore()});tx.needsUpdate=true};
 const pm=tm(tx,{emissiveIntensity:.20}),nx=22,ny=110,sides=[-1,1].map(sd=>{const G=new THREE.BufferGeometry(),n=(nx+1)*(ny+1),I=[],U=new Float32Array(n*2);for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i,b=a+1,c=a+nx+1,d=c+1;sd>0?I.push(a,b,c,b,d,c):I.push(a,c,b,b,c,d)}const P=new Float32Array(n*3);G.setAttribute('position',new THREE.BufferAttribute(P,3));G.setAttribute('uv',new THREE.BufferAttribute(U,2));G.setIndex(I);for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){const y=j/ny*H,k=(j*(nx+1)+i)*2,e=zx(y);U[k]=(lerp(e,sd*W/2,i/nx)+W/2)/W;U[k+1]=y/H}const m=new THREE.Mesh(G,pm);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;m.position.set(0,.05,-.2);s.add(m);const fz=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1),mat({color:'#fff',emissive:'#fff',emissiveIntensity:.3}),ny);fz.frustumCulled=false;s.add(fz);return{sd,G,P,fz}});
 function zx(y){const u=clamp((TOP-y)/(TOP-3.0));for(let i=0;i<ZG.length-1;i++)if(u<=ZG[i+1][1])return lerp(ZG[i][0],ZG[i+1][0],(u-ZG[i][1])/(ZG[i+1][1]-ZG[i][1]))+.018*Math.sin(y*41)+.012*Math.sin(y*97);return 0}
 const O=new THREE.Object3D,EP={};const bend=t=>{const T=tearT(t);for(const{sd,G,P,fz}of sides){for(let j=0;j<=ny;j++){const y=j/ny*H,o=clamp((y-T.y)/Math.max(.2,TOP-T.y)),g=T.g*(.06*Math.sqrt(o)+.50*Math.pow(o,2.4))*(y>T.y?1:0),e=zx(y)*ss(3.02,3.1,y);for(let i=0;i<=nx;i++){const u=i/nx,k=(j*(nx+1)+i)*3;P[k]=lerp(e,sd*W/2,u)+sd*g*(1-u*.35)*.62;P[k+1]=y;P[k+2]=Math.pow(1-u,3)*g*1.1+.03*Math.sin(y*2+sd+t*2)+.05*u*u+(T.g>0?.012*Math.sin(t*47+y*3)*ss(0,.3,T.g)*(1-ss(9.3,9.8,t)*.6):0)}if(j<ny){const k=j*(nx+1)*3;if(y>T.y-.02){O.position.set(P[k],P[k+1]+.05,P[k+2]-.19);O.scale.set(.030+.022*Math.sin(j*2.7)**2,H/ny*1.3,.03)}else O.scale.set(0,0,0);O.updateMatrix();fz.setMatrixAt(j,O.matrix)}}fz.instanceMatrix.needsUpdate=true;G.attributes.position.needsUpdate=true;G.computeVertexNormals()}return T};
 s.add(obj(b=>{for(const[y,w,o]of[[.22,1.25,0],[.62,1.05,.06],[1.0,.92,-.04]]){b.add(-1.02+o,y,.62,w,.36,.8,'#a8743f',{ry:o});for(const q of[-.3,.3])b.add(-1.02+o+q*w,y,1.03,.07,.34,.03,'#7c5228',{ry:o})}}));
 const j=P9(s,JACK,-.92,1.18,.62,.3,1.0);
 const l2=new THREE.PointLight('#ffd9a0',10,9,1.5);l2.position.set(-2,3,3.6);s.add(l2);
 // splinters of ice that come through the tear
 s.add(swarm(80,['#dff2ff','#bfe4fa','#ffffff'],(i,t,O,r)=>{const t0=8.55+i/80*1.9+r[0]*.1,u=t-t0;if(u<0)return false;const T=tearT(t0),x0=(r[1]-.5)*.25,y0=Math.min(5.9,T.y+.3+r[2]*.8),vx=(r[0]-.5)*2.2,vz=.9+r[1]*1.7,y=Math.max(.06,y0+.6*u-4.2*u*u);const f=y<=.06?Math.sqrt((y0)/4.2):u;O.position.set(x0+vx*Math.min(u,f),y,.1+vz*Math.min(u,f));const k=.04+.10*r[2]*r[2];O.rotation.set(Math.min(u,f)*7+i,i,Math.min(u,f)*5);O.scale.set(k,k*.8,k)},{seed:12,shadow:true,m:mat({roughness:.3,emissive:'#5aa8e0',emissiveIntensity:.25})}));
 return t=>{ink(t);const T=bend(t);L.intensity=4+10*ss(8.5,9.5,t);const cl=ss(8.72,9.0,t)*(1-ss(10.30,10.5,t));j.rotation.y=mk(t,[[7,.25],[8.5,.25],[8.85,1.15]]);j.position.y=1.18+.05*Math.sin(t*38)*cl*.25;
  j.userData.pose(t,acts(t,[[0,{face:'open',armL:[-.5,.25,.9],armR:[-.5,.25,.9],headY:.5,headX:.05,wind:.3}],[7.5,{face:'sad',armL:[-.85,.75,.7],armR:[-.85,.75,.7],headY:-.1,tilt:.14,wind:.3},.3],[8.5,{face:'shout',armL:[-1.6,.3,.3],armR:[-1.6,.3,.3],headY:.1,headX:-.35,lean:-.1,wind:.5},.18],[9.0,{face:'sad',headX:-.10,lean:.10,armL:[-1.6,.2,.2],armR:[-1.6,.2,.2],wind:.6},.25],[10.3,{face:'shout',headX:-.4,lean:-.12,armL:[-2.3,.5,.2],armR:[-2.3,.5,.2],wind:.8},.2]]));
  if(cl>0){const y=clamp(T.y+.06,2.75,3.3),w=.05*Math.sin(t*33);reach(j,0,V3(-.08+w*.3,y-.02,.12),cl);reach(j,1,V3(.07+w*.3,y-.22,.14),cl)}}
});
