# builds film3.js + world3.js from film.js/world.js (the approved scenes) with clean people, vector letters and story-driven staging
import re
w=open('world.js').read()
def S(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]);return s.replace(a,b)
w=S(w,"const float S=5.;","const float S=1.;");w=S(w,"smoothstep(.44-px*.5,.48,e)","smoothstep(.478-px*.6,.49,e)");w=S(w,"(1.-.42*g)","(1.-.34*g)");w=S(w,"(hq(a)-.5)*.34","(hq(a)-.5)*.16")
open('world3.js','w').write(w)
f=open('film.js').read()
f=S(f,"import {HER,HIM} from './cast.js';","import {HER,HIM} from './people.js';import {text} from './letters.js';");f=S(f,"from './world.js'","from './world3.js'");f=S(f,"swarm,line,word,","swarm,")
f=S(f,"const box=(w,h,d,c,m)","const line=(ws,o)=>text(ws,{...o,depth:.2});\nconst box=(w,h,d,c,m)")
f=S(f,"HER({seed:3+i,vox:.026,low:","HER({seed:3+i,pleat:['#ffd257','#2fc0b0','#ff8a9e'][i],low:")
f=f.replace("o.userData.near(o.position.distanceTo(cam.position))","0").replace("minis.forEach(m=>m.userData.near(99));","")
# ---- camera
i=f.index("const keys=[");j=f.index("];",i)+2
f=f[:i]+"""const MS=.0062,BW={x:0,y:.98,z:1.55},BI={x:0,y:.98,z:1.7},mini=(b,p)=>[b.x+p[0]*MS,b.y+p[1]*MS,b.z+p[2]*MS],CUT=34/30,CUT2=43.3;
const rd=(u,f,s,y)=>{const a=P.A,b=P.B,dx=b.x-a.x,dz=b.z-a.z,L=Math.hypot(dx,dz),ex=dx/L,ez=dz/L;return[a.x+dx*u+ex*f-ez*s,y,a.z+dz*u+ez*f+ex*s]};
const T1=[[0,92,112],[0,0,4]];
const keys=[K(0,0,OPEN[0],OPEN[1],56),K(.35,0,[0,58,170],[0,14,16],56),K(CUT-.001,0,T1[0],T1[1],56),K(CUT,'A',mini(BW,T1[0]),mini(BW,T1[1]),56),K(1.95,'A',[.1,3.0,7.0],[.0,1.75,.2],52),K(3.6,'A',[0,2.7,7.2],[.0,2.0,.2],52),
 K(3.98,0,rd(.4,4.6,3.4,2.2),rd(.4,-.5,-.1,1.7),52),K(4.25,0,rd(.6,4.8,3.2,2.5),rd(.6,-.5,-.1,1.8),52),
 K(4.62,'B',[.35,7.0,-8.7],[0,7.12,-13.7],48),K(6.0,'B',[0,6.9,-9.1],[0,7.05,-13.7],48),K(6.35,'B',[0,6.4,-9.6],[0,5.5,-13.7],50),K(7.75,'B',[.3,4.6,12.2],[0,3.5,-6],52),K(8.15,'B',[.3,4.3,12.6],[0,3.2,-6],52),
"""+f[f.index(" K(8.55,0,"):j].replace("K(8.55,0,[98,17,44],[104,8,0],56),K(8.95,'C',[-1.6,4.2,19],[0,7.6,-5],58)","K(8.6,'C',[0,2.2,15],[0,.6,4],56),K(9.0,'C',[-1.0,3.8,18.6],[0,7.4,-5],58)")+f[j:]
a=f.index("K(17.27,'D'");b=f.index("K(22.7,'F'")
f=f[:a]+"""K(17.3,'D',[.6,2.5,6.6],[.1,1.3,-3],58,-.06),K(17.75,'D',[.4,.7,5.2],[.2,5.5,-6],60,-.12),
 K(18.1,'E',[-.5,1.15,6.6],[.1,4.0,-4],60),K(19.85,'E',[-.35,1.35,6.2],[.05,3.8,-4],60),K(20.25,'E',[.05,1.62,3.0],[0,1.62,0],44),K(21.95,'E',[-.03,1.6,2.7],[0,1.6,0],44),K(22.3,'E',[3.2,2.2,3.2],[7,3,-1],50),
 """+f[b:]
f=S(f,"K(26.24,0,[-42,22,-72],[-84,4,-32],56),K(26.42,0,[-76,17,-47],[-93,1,-18],56),\n K(26.68,'G',[1.0,3.4,3.8],[0,1.1,-6],54)","K(26.5,'G',[.5,4.6,12.5],[0,1.4,-3],56),K(26.95,'G',[.7,3.2,5.2],[0,1.1,-6],54)")
a=f.index("K(42.62,'I'");b=f.index("];",a)
f=f[:a]+"K(42.55,'I',[.3,2.9,7.6],[0,1.9,0],54),K(CUT2-.001,'I',mini(BI,T1[0]),mini(BI,T1[1]),56),K(CUT2,0,T1[0],T1[1],56),K(D-.02,0,OPEN[0],OPEN[1],56)"+f[b:]
# ---- light: the bowl keeps the blue hour of the opening
f=S(f,"E(0,0,0,DK),E(.54,0,0,DK),E(.92,0,0,GD),E(1.3,'A',[-.5,.75,.6],{...GD,near:60,far:380,size:14}),","E(0,0,0,DK),E(CUT-.001,0,0,DK),E(CUT,0,0,{...DK,size:7}),E(2.0,'A',[-.5,.75,.6],{...DU,size:9}),E(3.7,'A',[-.5,.75,.6],{...DU,size:12}),")
f=S(f,"const env=[","const DU={top:'#173a66',mid:'#8a6a86',low:'#ff9d62',fog:'#a8707a',near:50,far:320,stars:.5,sun:'#ffc08a',sunP:2.5,amb:'#93a4d6',ground:'#7a4c44',ambP:1.15,size:12,dir:[-.5,.75,.6],exp:1.16};\nconst env=[")
f=S(f,"E(42.98,0,0,GD),E(43.55,0,0,DK),E(D,0,0,DK)","E(43.1,'I',[-.55,.6,.5],{...DK,size:7}),E(CUT2-.001,'I',[-.55,.6,.5],{...DK,size:7}),E(CUT2,0,0,DK),E(D,0,0,DK)")
f=S(f,"E(21.3,0,[-.5,.8,-.35],{...NT,near:150,far:520,size:110,sunP:2.4,exp:1.3}),E(22.3,0,[-.5,.8,-.35],{...NT,near:150,far:520,size:110,sunP:2.4,exp:1.3}),","E(22.0,'E',[-.4,.6,.9],{...NT,size:12,sunP:1.9}),")
f=S(f,"EYE=t=>t<1.6||t>42.9","EYE=t=>t<2.6||t>41")
# ---- title and first words
f=S(f,"J=tl(-2,{out:.98})","J=tl(-2,{out:.9})");f=S(f,"J.visible=t<1.2;J.rotation.x=-DG*lerp(8,50,ss(.05,.5,t))","J.visible=t<1.13;J.rotation.x=-DG*lerp(8,42,ss(.1,1.1,t))")
f=S(f,"J2=tl(42.95,{out:200,inDur:.45})","J2=tl(43.3,{out:200,inDur:.4})");f=S(f,"J2.visible=t>42.8","J2.visible=t>43.28")
f=S(f,"W('A',[0,.2,2.85],0,[['karidelu',1.1,g()]],{size:1.2,rx:-40*DG,out:2.15,maxW:2.5,lit:.8,ghost:0});","W('A',[0,3.1,.2],0,[['karidelu',1.2,g()]],{size:.95,out:2.12,maxW:3.0,lit:.8});")
f=S(f,"W('A',[-1.05,3.5,.2],.1,[['kale',2.18]]","W('A',[-.86,3.3,.2],.1,[['kale',2.18]]");f=S(f,"beam('A',-1.05,3.5,","beam('A',-.86,3.3,")
f=S(f,"W('A',[1.2,4.3,.2],-.1,[['mate',2.76]]","W('A',[.85,3.8,.2],-.1,[['mate',2.76]]");f=S(f,"beam('A',1.2,4.3,","beam('A',.85,3.8,")
f=S(f,"W('A',[.55,1.0,.1],0,[['haaye',3.3,g('#ff5a6e')]],{size:.9,out:3.8,maxW:1.9,lit:1.1})","W('A',[0,.5,3.0],0,[['haaye',3.3,g('#ff5a6e')]],{size:.8,out:3.8,maxW:1.9,lit:.9,rx:-.2})")
# old ring of light, flying spark, iris burst, big kajal lines and lake words go away
for key in ["  live.push(s2('A',swarm(150,","  {const k=swarm(300,['#ffd873'","  {const at0=(u)=>"]:
    a=f.index(key);b=f.index("\n",a)
    if 'at0' in key: b=f.index("\n",b+1)
    f=f[:a]+f[b+1:]
a=f.index("  live.unshift({userData:{up:t=>{const u=clamp((t-.54)/.95)");b=f.index("\n",a);f=f[:a]+"  live.unshift({userData:{up:t=>{WAVE.a.value=0;W0.glint.rotation.y=EYE(t)?PI:0}}});"+f[b:]
f=S(f,"const dusk=t=>t<2?1-ss(.54,.92,t):ss(43.0,43.55,t)","const dusk=t=>1")
f=S(f,"r>=p+1.5","r>=p+1.5",4) if f.count("r>=p+1.5")==4 else f
f=S(f,"const a=E?(t<1.6?1-ss(1.04,1.18,t):clamp((t-42.95-q[2]*.4)*6)):clamp((t-20.95-q[2]*.8)*4)*(1-ss(42.3,42.8,t))","const a=E?1:0")
f=S(f,"const a=EYE(t)?(t<1.6?1-ss(1.0,1.14,t):clamp((t-43.0)*4)):0","const a=EYE(t)?1:0")
a=f.index("  lid(18.0,");b=f.index("\n",a);f=f[:a]+f[b+1:]
f=S(f,"2.4*ss(.42,.56,t)*(1-ss(.7,.95,t))","0*t")
f=S(f,"T=t<2?t:t-D","T=t<3?t:t-D")
# the brass bowl with the whole town inside
f=S(f,"  // ===== the two of them","""  // ===== the brass bowl: the opening town floats in it, very small
  const MW=new THREE.Group();{const mm=new Map(),mc=m=>{if(!mm.has(m)){const k=m.clone();k.onBeforeCompile=THREE.Material.prototype.onBeforeCompile;mm.set(m,k)}return mm.get(m)};const src=[];s.children.forEach(c=>{if(c===W0.sea||Object.values(pl).includes(c)||c.userData.w)return;c.updateMatrixWorld(true);c.traverse(k=>{if(k.isInstancedMesh)src.push(k)})});
   for(const k of src){k.computeBoundingSphere();if(k.boundingSphere.radius>330)continue;const q=new THREE.InstancedMesh(k.geometry,mc(k.material),k.count);q.instanceMatrix=k.instanceMatrix;if(k.instanceColor)q.instanceColor=k.instanceColor;q.matrixAutoUpdate=false;q.matrix.copy(k.matrixWorld);q.frustumCulled=false;q.castShadow=true;q.receiveShadow=true;q.userData.src=k;MW.add(q)}
   const wt=new THREE.Mesh(new THREE.CircleGeometry(196,72),gloss({color:'#2f7f96',roughness:.12,envMapIntensity:.9}));wt.rotation.x=-PI/2;wt.position.y=-.6;MW.add(wt);MW.scale.setScalar(MS);s.add(MW)}
  const bowl=(()=>{const g=new THREE.Group(),br=gloss({color:'#e0a03a',metalness:.8,roughness:.42,envMapIntensity:1.0,emissive:'#5a2c00',emissiveIntensity:.25}),V=(x,y)=>new THREE.Vector2(x,y);const m=new THREE.Mesh(new THREE.LatheGeometry([V(.02,-.62),V(.5,-.6),V(.95,-.42),V(1.2,-.14),V(1.26,.05),V(1.36,.09),V(1.36,.14),V(1.2,.14),V(1.18,-.02)],64),br);m.castShadow=m.receiveShadow=true;g.add(m);const ft=new THREE.Mesh(new THREE.CylinderGeometry(.5,.68,.3,48),br);ft.position.y=-.74;ft.castShadow=true;g.add(ft);for(let i=0;i<28;i++){const a=i/28*TAU,q=new THREE.Mesh(new THREE.BoxGeometry(.11,.11,.05),i&1?gloss({color:'#c8202f',roughness:.3}):gloss({color:'#17958c',roughness:.3}));q.position.set(Math.cos(a)*1.2,-.12,Math.sin(a)*1.2);q.rotation.set(0,PI/2-a,PI/4);g.add(q)}s.add(g);return g})();
  const orb=new THREE.Mesh(new THREE.IcosahedronGeometry(.09,3),glow());orb.material.color=new THREE.Color('#ffe08a').multiplyScalar(2.2);s.add(orb);const orbL=new THREE.PointLight('#ffc060',0,7,1.6);s.add(orbL);
  // a line of light (her thread) and the black stroke of kajal
  const tube=(mt,r0,n=60)=>{const g=new THREE.BufferGeometry(),R=8,P0=new Float32Array((n+1)*(R+1)*3),N=new Float32Array(P0.length),I=[];for(let i=0;i<n;i++)for(let j=0;j<R;j++){const a=i*(R+1)+j,b=a+R+1;I.push(a,b,a+1,b,b+1,a+1)}g.setIndex(I);g.setAttribute('position',new THREE.BufferAttribute(P0,3));g.setAttribute('normal',new THREE.BufferAttribute(N,3));const k=new THREE.Mesh(g,mt);k.frustumCulled=false;s.add(k);k.userData.set=(pts,rad)=>{const c=new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(...p)));const u=new THREE.Vector3(0,1,0);for(let i=0;i<=n;i++){const p=c.getPoint(i/n),t=c.getTangent(i/n),a=new THREE.Vector3().crossVectors(t,u).normalize(),b=new THREE.Vector3().crossVectors(a,t),r=rad?rad(i/n):r0;for(let j=0;j<=R;j++){const q=j/R*TAU,x=Math.cos(q),y=Math.sin(q),o=(i*(R+1)+j)*3;for(let e=0;e<3;e++){const d=a.getComponent(e)*x+b.getComponent(e)*y;N[o+e]=d;P0[o+e]=p.getComponent(e)+d*r}}}g.attributes.position.needsUpdate=g.attributes.normal.needsUpdate=true};return k};
  const fk=koel(.95);s.add(fk);const fw=[-1,1].map(q=>{const G=new THREE.Group(),w=box(.62,.05,.42,'#1b3a52',mat({roughness:.35}));w.position.x=q*.36;G.add(w);G.position.set(q*.2,.08,0);fk.add(G);return G});const thM=glow();thM.color=new THREE.Color('#ffd070').multiplyScalar(1.9);const thread=tube(thM,.018),kj=tube(gloss({color:'#0d090b',roughness:.3}),.07);
  const stick=box(.022,.022,.34,'#c98a3a');s.add(stick);
  // ===== the two of them""")
# honey reaches the root of the mango tree
f=S(f,"  const strings=(p,x,z,","  live.push(s2('C',swarm(46,['#ffa726','#ffb02e'],(i,t,o)=>{const u=i/45,a=clamp((t-8.15)/.75*1.1-u);if(a<=0||t>10.6)return false;const z=lerp(15,-5.6,u);o.position.set(Math.sin(z*.32)*.55,.17,z);o.scale.set(.62*Math.min(1,a*9),.1,.5)},{m:honey,j:.02})));\n  const strings=(p,x,z,")
# Luniya on the top step, under the arches
f=S(f,"W('B',[0,3.08,2.3],0,[['Luniya'","W('B',[0,8.02,-14.2],0,[['Luniya'");f=S(f,"W('B',[0,2.5,2.36],0,[['otharu'","W('B',[0,7.5,-14.15],0,[['otharu'")
f=S(f,"beam('B',0,2.42,2.18,2.4,{dn:2.3","beam('B',0,7.44,-14.2,2.4,{dn:2.3");f=S(f,"beam('B',0,3.04,2.18,2.4,{dn:.56","beam('B',0,7.98,-14.25,2.4,{dn:.5")
f=S(f,"led2.position.y=3.04*k;ledge.position.y=2.42*k","led2.position.y=5.1+2.88*k;ledge.position.y=5.1+2.34*k")
f=S(f,"const q=[-.03,1.085-15*(.002+u*.0052)-f*f*4,4.41]","const q=[0,6.36-15*(.002+u*.0052)-f*f*4,-13.27]")
f=S(f,"put('B',box(.8,.49,1.04,'#e2b887'),0,.12,4.2);","")
for n,a,b in [("meetha","[0,4.25,-10.2]","[0,3.72,-10.0]")]: pass
a=f.index("else if(t<8.45){");b=f.index("   else if(t<13.1)")
f=f[:a]+"""else if(t<8.45){const k=ss(4.6,5,t),cl=ss(5.82,5.98,t)*(1-ss(6.4,6.6,t)),mv=ss(6.35,6.8,t);lp=['B',.8,7.9,-11.6,7,1];set(she,'B',0,5.17,-13.6,0);set(he,'B',1.45,.15,5.2,-2.8);A={f:{kiss:.35*k*(1-mv),gloss:(t-4.72)/.6>0&&t<5.32?(t-4.72)/.6:t>5.5&&t<5.95?(t-5.5)/.45:0,smile:.8,lidL:cl,lidR:cl,happy:mv},armR:[-1.25,-.25,1.3],armL:[-.3,.12,.4],tilt:.07};Bp={f:{open:.6},headX:-.3,armR:[-1.5,-.2,.5],armL:[-1.5,-.2,.5]};cam.userData.foc=[4,.5*ss(4.6,4.8,t)*(1-ss(6.1,6.35,t))]}
"""+f[b:]
# opening scene
a=f.index("   if(t<4.35){lp=['A'");b=f.index("   else if(t<8.45)")
f=f[:a]+"""   if(t<3.72){const fl=ss(2.15,2.9,t),st=t<2.1?1:1-ss(2.05,2.3,t);lp=['A',0,2.6,3.2,3,ss(1.13,1.3,t)];she.visible=he.visible=t>=CUT;set(she,'A',-1.0,.1,.15,.42);set(he,'A',1.05,.1+fl*1.0+Math.sin(t*2.4)*.06*fl,.0,-.4+Math.sin(t)*.1*fl);
     A={armR:[-1.5+Math.sin(t*5)*.12,.1+Math.cos(t*5)*.12,.1],armL:L4([-1.15,-.15,1.1],[-1.0,.7,.8],fl),lean:.1*st,headX:.06*st,f:{smile:1,gx:.35,lidR:t>1.75&&t<2.15?1:0,open:.35*fl}};Bp={armR:[-.4*fl,.2+1.1*fl,.2],armL:[-.4*fl,.2+1.1*fl,.2],headX:.1*(1-fl),f:{open:.75*fl,smile:.5,brow:fl,gx:-.3}}}
   else if(t<4.45){const u=lerp(.2,.76,(t-3.72)/.73),h=Math.atan2(P.B.x-P.A.x,P.B.z-P.A.z),a=rd(u,1.0,.25,.15),b=rd(u,-1.6,-.1,1.05+Math.sin(t*6)*.08);she.position.set(...a);he.position.set(...b);she.rotation.y=h;he.rotation.y=h;A={walk:t*13,armL:[1.0,.5,.2],armR:[-.5,.3,.3],headY:.35,f:{happy:1,open:.5,smile:1},wind:1.4};Bp={lean:.5,armR:[-1.6,.2,.1],armL:[-1.6,-.05,.1],f:{open:.8,smile:.9,heart:1},headX:-.35}}
"""+f[b:]
# he drops to the ground and looks up at the eyes; she draws her kajal
a=f.index("else if(t<21.38){lp=['E'");b=f.index("   else if(t<26.45)")
f=f[:a]+"""else if(t<22.32){lp=['E',-.3,2.0,5.2,t<20?6:4];const c=ss(19.95,20.2,t);he.visible=t<20.05;set(he,'E',.72,.1,2.3,2.75);set(she,'E',t<20?-.6:0,.1,t<20.05?1.0:0,0);const w=wink(t),g0=gaze(t),kd=ss(20.3,20.9,t),k2=ss(21.1,21.6,t),hx=Math.sin(t*9)*.05;A={armR:L4([-1.15,-.25,1.0],[-2.0,-.42,1.25],c),armL:[-1.15,-.25,1.0],noBlink:1,tilt:g0*.07*(1-c),f:{gx:g0*(1-c),lidR:w,smile:1,kaj:.45*kd+.75*k2}};Bp={sit:1,headX:-.5,lean:-.12,armR:[.6,.5,0],armL:[.6,.5,0],f:{open:.8}}}
"""+f[b:]
f=S(f,"beam('E',0,2.17,-.4,1.25,{on:20.2,off:20.98,h:.05,d:.12,c:'#f0c064'});W('E',[0,2.2,-.35],0,[['Kajala ra',20.36,g('#ffd257')]],{size:.5,maxW:1.05,out:20.98,ghost:0});","W('E',[0,2.33,-.3],0,[['Kajala ra',20.36,g('#ffd257')]],{size:.42,maxW:1.15,out:22.0,lit:.8});W('E',[0,.99,.6],0,[['mota gara',21.15]],{size:.2,maxW:.84,out:22.0,lit:.6});")
f=S(f,"set(she,'F',-.55,.2,.1,.32)","set(she,'F',-.55,.2,.1,.32)")
# star comes only when it is sung; words sit on the stairs
f=S(f,"set(she,'H',0,1.3,-2.0,0)","set(she,'H',0,1.65,-2.3,0)");f=S(f,"A={sit:1,armR:[-1.1,-.2,1.0+h*.2],armL:[-1.1,-.2,1.0+h*.2],","A={armR:L4([-.2,.15,.2],[-1.1,-.2,1.1],h),armL:L4([-.2,.15,.2],[-1.1,-.2,1.1],h),")
f=S(f,"W('H',[-.32,.95,3.2],0,[['mora',32.75],['haaye',33.33,{...g('#ff4a62'),lit:.95}]],{size:.85,rx:-15*DG,out:34.4,maxW:2.4})","W('H',[-1.25,1.2,.1],0,[['mora',32.75]],{size:.66,out:34.4});W('H',[-.55,.42,1.8],0,[['haaye',33.33,{...g('#ff4a62'),lit:.9}]],{size:.72,out:34.4})")
f=S(f,"star.rotation.z=Math.sin(t*1.2)*.06;","{const q=ss(31.44,32.3,t);star.visible=t>31.42;star.position.y=lerp(-1.6,3.75,q)}star.rotation.z=Math.sin(t*1.2)*.06;")
f=S(f,"if(t<30||t>35.2)return false","if(t<32||t>35.2)return false")
# per-frame placement of the bowl, orb, thread, kajal stroke
f=S(f,"led2.visible=ledge.visible=t<6.75;","""{const inA=t<4.4,on=inA?t>=CUT&&t<3.9:t>39&&t<CUT2,b=inA?BW:BI,k=inA?'A':'I';MW.visible=bowl.visible=on;if(on){MW.children.forEach(q=>{if(q.userData.src)q.visible=q.userData.src.visible});const q=at(k,[b.x,b.y,b.z]);MW.position.set(...q);MW.rotation.y=P[k].ry;bowl.position.set(q[0],q[1]-.01,q[2])}const real=t<CUT||t>=CUT2;W0.glint.visible=true;
     for(const k of EYEM)k.userData.off=!real;
     TAKE.ao=on&&(t<1.5||t>42.9)?0:1;
     const w0=new THREE.Vector3(),hd=(o,i)=>{o.updateMatrixWorld(true);o.userData.parts.arms[i].hd.getWorldPosition(w0);return[w0.x,w0.y,w0.z]};orb.visible=t>=1.35&&t<3.72;orbL.intensity=orb.visible?.55:0;if(orb.visible){const u=ss(1.95,2.3,t),a=hd(she,1),c=he.position.clone();a[1]+=.16;const q=[lerp(a[0],c.x,u),lerp(a[1],c.y+.95,u)+Math.sin(u*PI)*.5,lerp(a[2],c.z+.35,u)];orb.position.set(...q);orbL.position.set(...q);orb.scale.setScalar(1+.15*Math.sin(t*14))}
     thread.visible=t>2.3&&t<4.45;if(thread.visible){const a=hd(she,t<3.72?0:0),c=[he.position.x,he.position.y+.95,he.position.z];const d=[0,1,2].map(i=>c[i]-a[i]);thread.userData.set([0,.12,.3,.5,.7,.88,1].map((u,i)=>[a[0]+d[0]*u+Math.sin(u*9+t*5)*.12*Math.sin(u*PI),a[1]+d[1]*u+Math.sin(u*PI)*.35+Math.sin(u*12-t*7)*.08*Math.sin(u*PI),a[2]+d[2]*u]))}
     fk.visible=t>25.9&&t<27.6;if(fk.visible){const u=(t-25.9)/1.7,q=at('G',[lerp(1.0,-1.9,u),lerp(4.4,1.6,ss(0,1,u)),lerp(9.5,-7.4,u)]);fk.position.set(...q);fk.rotation.set(.1,P.G.ry+PI+.15,Math.sin(t*3)*.15);fw.forEach((w,i)=>w.rotation.z=(i?1:-1)*(.25+Math.sin(t*22)*.7))}
     if(t>3.72&&t<4.45){lamp.position.set(...rd(.2+.56*(t-3.72)/.73,3.2,1.6,3));lamp.intensity=10}
     stick.visible=t>20.1&&t<22.1;if(stick.visible){const h=hd(she,1);const c=at('E',[.34,1.66,.42]);stick.position.set((h[0]+c[0])/2,(h[1]+c[1])/2,(h[2]+c[2])/2);stick.lookAt(...c)}
     kj.visible=t>21.7&&t<26.3;if(kj.visible){if(t<22.32)kj.userData.set([[.36,1.8,.36],[.9,1.95,.5],[2,2.1,.4],[3.6,2.6,0],[6,2.7,-.6],[9,3.2,-1]].map(p=>at('E',p)),u=>.03+.05*Math.sin(Math.min(1,u*2)*PI/2));else kj.userData.set([[-9,3.4,-2.2],[-4,2.1,-1.9],[-1.6,1.45,-1.3],[.2,1.6,-.6],[1.5,1.72,.0],[2.9,1.6,-.2],[4.2,2.2,-.8]].map(p=>at('F',p)),u=>.05+.05*Math.sin(u*PI))}}
   led2.visible=ledge.visible=t<6.75;""")
f=f.replace("takes:[{from:0,","takes:[TAKE={from:0,").replace("export default {dur","let TAKE;export default {dur")
f=S(f,"for(let i=0;i<8;i++)b.add(2.9-i*.36,1.75+Math.sin(i*.7)*.06,-.1,.4,.17,.2,'#6b4630');for(let i=0;i<9;i++)b.add(3,i*.9,-.4,.9,.95,.9,'#6b4630');for(let i=0;i<70;i++)b.add(3+(R()-.5)*4,7.2+R()*3,-.6+(R()-.5)*3,.8,.7,.8,['#2f7a4a','#3f8a3c','#2a6e50'][i%3]);","")
f=S(f,"{m:gloss({color:'#ffffff',roughness:.25}),shadow:true,j:.2});s.add(k);live.push(k)}","{m:gloss({color:'#ffffff',roughness:.25}),shadow:true,j:.2});s.add(k);live.push(k);EYEM.push(k)}")
f=S(f,"{m:gloss({color:'#ffffff',roughness:.25}),shadow:true});s.add(k);live.push(k)}","{m:gloss({color:'#ffffff',roughness:.25}),shadow:true});s.add(k);live.push(k);EYEM.push(k)}")
f=S(f,"let TAKE;","let TAKE;const EYEM=[];")
f=S(f,"for(const k in pl){const g=pl[k].position","EYEM.forEach(k=>k.visible=!k.userData.off);for(const k in pl){const g=pl[k].position")
f=S(f,"if(q.userData.src)q.visible=q.userData.src.visible","if(q.userData.src)q.visible=EYEM.includes(q.userData.src)||q.userData.src.visible")
f=S(f,"[['Luniya',4.38,g('#ff5a78')]],{size:.78,maxW:2.1","[['Luniya',4.38,g('#ff5a78')]],{size:.7,maxW:1.75")
f=S(f,"[['otharu',5.3],['tora',6.08]],{size:.46,maxW:2.0","[['otharu',5.3],['tora',6.08]],{size:.4,maxW:1.7")
f=S(f,"o.visible=t>t0&&t<43.6;","o.visible=i>0&&t>t0&&t<43.6;")
f=S(f,"lp=['D',0,2.6,2.6,16]","lp=['D',0,2.9,3.2,6]");f=S(f,"lp=['G',.4,2.3,q[2]+2.3,12]","lp=['G',.4,2.6,q[2]+2.6,5]");f=S(f,"lerp(y,2.15+Math.sin(a*2)*.25,sw)","lerp(y,2.7+Math.sin(a*2)*.2,sw)")
open('film3.js','w').write(f)
