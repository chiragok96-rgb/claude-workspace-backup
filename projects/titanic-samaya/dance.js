// Ta sathire gote dina: the one evening they had, the party below deck. Every step sits on the song's pulse (B = .2143 s from 20.17)
import {THREE,obj,V3,rng,lerp,clamp,ss,Bag,glow,mat,reach} from './kit.js';import {phys} from './dolls.js';import {ROSE,JACK,curls,P9} from './cast.js';
import {halo,canvasTex,at,E1} from './common.js';import {TK,ez,out3,inst} from './flow.js';
const PI=Math.PI,B=.21433,Z0=20.17,bt=n=>Z0+n*B,BX=new THREE.BoxGeometry(1,1,1);
export const CD={p:[-.06,1.50,6.42],l:[.02,2.40,0],f:47};
const PUB=E1({top:'#1c120c',mid:'#2e1d13',low:'#3c281a',midAt:.4,gain:.6},['#3a2618',12,36],{dir:[.35,.95,.75],color:'#ffe3bd',power:1.55,size:6},['#ffe9cf','#4a3026',.78],{bloom:.55,sat:1.10});
const DARK={...ROSE,top:'#8c1f38',sleeve:'#8c1f38',skirt:'#a32a45',hem:'#6a162c',sash:'#2c1a1e',lace:'#ffe6c4',trim:'#d9a25e',veil:'#7a1c34'};
// value and speed given at both ends
const herm=(t,t0,t1,a,b,va=0,vb=0)=>{const d=t1-t0,u=clamp((t-t0)/d),q=u*u,c=q*u;return(2*c-3*q+1)*a+(c-2*q+u)*d*va+(3*q-2*c)*b+(c-q)*d*vb};
const mix3=(A,Bb,k)=>A.map((v,i)=>lerp(v,Bb[i],k)),seqP=(t,L)=>{let v=L[0][1];for(let i=1;i<L.length;i++)v=mix3(v,L[i][1],ez((t-L[i][0])/L[i][2]));return v};
const hopp=(t,h=.06)=>{const u=((t-Z0)/B%1+1)%1;return h*Math.sin(u*PI)};
export const danceT=(FRZ)=>TK('day',19.4,FRZ+.1,[[19.4,PUB],[FRZ+.1,PUB]],[[19.4,[.78,1.62,7.3],[.10,2.34,0],47],[20.2,[.62,1.52,6.85],[.06,2.38,0],47],[21.0,[.34,1.44,6.55],[.04,2.40,0],47],[21.9,[-.02,1.44,6.42],[.02,2.40,0],47],[22.7,[-.16,1.50,6.34],[.02,2.39,0],46.8],[23.3,[-.10,1.54,6.18],[.02,2.37,0],46.6]],s=>{
 // ---- the room: painted beams, pine wall, round windows on the night, lamps that sway with the ship
 const b=new Bag(4,mat({roughness:.62})),w=new Bag(6,mat({roughness:.55})),g=new Bag(5,glow()),br=new Bag(7,mat({roughness:.3,metalness:.4}));
 for(let x=-5;x<5;x+=.34)for(let z=-5;z<5;z+=1.8)b.add(x,-.06,z+(Math.round(x/.34)%3)*.6,.332,.12,1.79,'#8f6038',{j:.13});
 for(let x=-5;x<5;x+=.42){b.add(x,.95,-4.2,.41,1.95,.1,'#7d4c2b',{j:.1});b.add(x,3.4,-4.24,.412,3.0,.08,'#a5794c',{j:.07})}b.add(0,1.96,-4.1,10,.12,.16,'#5a331c');
 for(let z=-3.7;z<3.4;z+=1.25)w.add(0,5.06,z,10,.28,.2,'#ddcfb0',{j:.04});w.add(0,5.28,0,10,.1,9,'#8f7a5c');for(const x of[-1.75,1.95])w.add(x,4.80,-.2,.12,.12,8,'#cdbd9c');
 for(const x of[-2.72,2.72]){w.add(x,2.5,-1.5,.19,5.1,.19,'#f2e8d2');for(const y of[.1,4.72])w.add(x,y,-1.5,.36,.22,.36,'#e0d2b4');for(let k=0;k<3;k++)br.add(x,1.2+k*.05,-1.5,.23,.03,.23,'#b98a3a')}
 for(const x of[-2.35,0,2.35]){const y=2.86;for(let i=-6;i<=6;i++)for(let j=-6;j<=6;j++){const r=Math.hypot(i,j);if(r<5.2)g.add(x+i*.066,y+j*.066,-4.17,.067,.067,.04,new THREE.Color(j<-1?'#0c2a50':'#17396e').lerp(new THREE.Color('#4f8cc4'),j<-1?clamp(.35-Math.abs(i-1)*.12)*((j&1)?1:.45):clamp(.30-j*.05)),{j:.06,g:.9});else if(r<6.7)br.add(x+i*.066,y+j*.066,-4.13,.067,.067,.12,'#c0913e',{j:.08})}halo(s,x,y,-3.9,1.1,'#4a90dc',.26)}
 const brl=(x,z,n=5)=>{for(let a=0;a<16;a++){const f=a/16*2*PI;for(let k=0;k<n;k++){const r=.25+.06*Math.sin((k+.5)/n*PI);b.add(x+Math.cos(f)*r,.09+k*.17,z+Math.sin(f)*r,.115,.17,.12,k===1||k===n-2?'#4a4038':'#a8703c',{ry:-f,j:.08})}}b.add(x,.17*n-.02,z,.46,.04,.46,'#8a5a30')},mug=(x,y,z)=>{w.add(x,y+.07,z,.10,.14,.10,'#d9b46a',{j:.03});w.add(x,y+.15,z,.115,.04,.115,'#fffaf0');w.add(x+.07,y+.07,z,.03,.08,.03,'#e8d9b8')};
 brl(-2.35,.25);brl(2.5,.1);brl(2.95,-.55);mug(-2.42,.86,.30);mug(-2.24,.86,.18);mug(2.44,.86,.2);mug(2.60,.86,.02);
 for(let x=-1.5;x<1.55;x+=.34)b.add(x,.35,-2.75,.33,.70,1.3,'#6e4428',{j:.1});b.add(0,.68,-2.09,3.1,.05,.06,'#c79a5a');
 s.add(b.build(),w.build(),br.build(),g.build(false));
 const lamps=[[-1.75,-1.2,0],[1.95,-1.0,1.4]].map(([x,z,ph])=>{const G=new THREE.Group();G.position.set(x,4.74,z);s.add(G);G.add(obj(q=>{q.add(0,-.16,0,.025,.34,.025,'#3a2a1c');q.add(0,-.34,0,.30,.06,.30,'#c0913e');q.add(0,-.42,0,.20,.08,.20,'#c0913e');q.add(0,-.80,0,.26,.06,.26,'#c0913e');for(const[c,d]of[[1,1],[1,-1],[-1,1],[-1,-1]])q.add(c*.105,-.60,d*.105,.025,.38,.025,'#c0913e')}));const k=new Bag(3,glow());k.add(0,-.60,0,.14,.26,.14,'#ffd58a',{g:2.0});G.add(k.build(false));const H=halo(G,0,-.60,.25,1.9,'#ffb45c',.50),L=new THREE.PointLight('#ffcf94',5.6,7,1.7);L.position.set(0,-.75,.4);G.add(L);return{G,ph}});
 const F=new THREE.PointLight('#ffe6c6',8,8,1.6);F.position.set(1.1,2.7,3.7);s.add(F);const WL=new THREE.PointLight('#ffc98a',6,7,1.7);WL.position.set(.1,3.7,-2.7);s.add(WL);const RB=new THREE.PointLight('#7ab8ff',4,6,1.6);RB.position.set(-2.4,2.4,-1.0);s.add(RB);
 inst(s,BX,new THREE.MeshBasicMaterial({color:'#ffdca4',transparent:true,opacity:.38,fog:false}),['#fff'],60,(i,t,O,R)=>{O.position.set((R[0]-.5)*5+.2*Math.sin(t*.7+i),.4+((R[1]*4+t*.12)%4),-3.4+R[2]*3.2);O.scale.setScalar(.007+.009*R[3])});
 // ---- the band and the friends
 const P=[],IR=['#1a0e08','#3a2212','#7a4c28','#5a3418','#d8b08a'],man=(x,z,ry,o,k=.98,y=0)=>{const m=P9(s,{...JACK,iris:IR,...o},x,y,z,ry,k);P.push(m);return m},lady=(x,z,ry,o,hc)=>{const m=P9(s,{...ROSE,gem:0,iris:IR,...o},x,0,z,ry,.94);curls(m,{cols:hc,len:.55,st:{a:.05}});P.push(m);return m};
 const fd=man(-.80,-2.45,.20,{hair:'#3a2416',brow:'#2c1a10',top:'#5c7a66',sleeve:'#5c7a66',low:'#3a3430',seed:3},1.02,.70),ac=man(.80,-2.45,-.18,{hair:'#9a4a22',brow:'#6a3216',top:'#d2bd92',sleeve:'#d2bd92',low:'#46485a',seed:8},1.02,.70),dm=man(.0,-2.75,0,{hair:'#241812',brow:'#1c120c',top:'#a4563a',sleeve:'#e9dcc0',low:'#3a3a44',seed:6},1.02,.70);
 const cl=[[man(-1.64,-1.15,.55,{hair:'#5a3a20',brow:'#40281a',top:'#7a8aa0',sleeve:'#e8dcc4',low:'#4a3a2c',seed:4}),0],[lady(-2.15,-1.95,.45,{hair:'#3c2415',brow:'#2c1a10',top:'#4f7f78',sleeve:'#efe2c8',skirt:'#5a8a80',hem:'#345a54',sash:'#e0b060',seed:4},['#4a2a18','#3a2012','#5c3620']),1],[lady(1.66,-1.10,-.55,{hair:'#d8a850',brow:'#8a6334',top:'#5a78a8',sleeve:'#f3e8d2',skirt:'#6a88b8',hem:'#3e5a86',sash:'#e8c070',seed:9},['#d8a850','#c48f3a','#e6bd6c']),0],[man(2.15,-1.95,-.45,{hair:'#2a1a12',brow:'#20140c',top:'#b08040',sleeve:'#f0e4cc',low:'#2f3a4c',seed:5}),1]];
 const fid=obj(k=>{for(const[x,r]of[[-.115,.088],[-.045,.066],[.02,.050],[.085,.060],[.145,.070]])k.add(x,0,0,.072,.05,r*2,'#b0571f',{j:.05});k.add(.33,.012,0,.32,.028,.036,'#2a1810');k.add(.50,.012,0,.06,.04,.05,'#8a4218');k.add(.03,.034,0,.014,.022,.09,'#f0dcb0')});fd.add(fid);fid.position.set(.12,1.235,.36);fid.rotation.set(.35,-.55,-.10);
 const bow=obj(k=>{k.add(0,.012,0,.66,.012,.012,'#8a4a22');k.add(0,-.006,0,.64,.006,.018,'#fffaf0')});fd.add(bow);
 const box=new THREE.Group();ac.add(box);const bel=[];for(let i=0;i<9;i++){const m=obj(k=>{i===0||i===8?(k.add(0,0,0,.075,.36,.24,'#a5262e'),k.add(0,.0,.122,.05,.30,.01,'#f4e6c0')):k.add(0,0,0,.040,.33-.025*(i%2),.21-.02*(i%2),i%2?'#2a2024':'#f0dcb8')});box.add(m);bel.push(m)}box.position.set(0,1.0,.37);
 const drum=obj(k=>{for(let a=0;a<20;a++){const f=a/20*2*PI;k.add(Math.cos(f)*.25,Math.sin(f)*.25,0,.085,.05,.12,'#8a4a22',{rz:f+PI/2})}for(let i=-4;i<=4;i++)for(let j=-4;j<=4;j++)if(Math.hypot(i,j)<4.4)k.add(i*.056,j*.056,.045,.057,.057,.02,'#f3e6cc',{j:.02})});dm.add(drum);drum.position.set(.16,1.02,.42);drum.rotation.set(-.1,-.35,0);
 // ---- the words: paper flags that drop open one after the other
 const fl=[],cs=[['#fff1d6','#a8242e'],['#c22f38','#fff1d6'],['#fff1d6','#1f5a54'],['#e3ab42','#5a1a1c'],['#2f7a70','#fff1d6']];
 const flag=(ch,x,y,z,W,[c,ink],rz,t0)=>{const H=W*1.42,t=canvasTex(256,364,q=>{q.fillStyle=c;q.fillRect(0,0,256,364);const R=rng(ch.charCodeAt(0)+x*99|0);q.globalAlpha=.06;q.fillStyle='#4a2210';for(let i=0;i<260;i++)q.fillRect(R()*256,R()*364,2+R()*12,1);q.globalAlpha=1;q.strokeStyle=ink;q.lineWidth=7;q.strokeRect(13,13,230,338);q.fillStyle=ink;q.font='238px Rye';q.textAlign='center';const m=q.measureText(ch).width,k=Math.min(1,206/m);q.save();q.translate(128,266);q.scale(k,1.10);q.fillText(ch,0,0);q.restore()}),G=new THREE.PlaneGeometry(W,H,5,9);G.translate(0,-H/2,0);const m=new THREE.Mesh(G,phys({map:t,roughness:.95,clearcoat:0,side:2,emissive:'#ffffff',emissiveMap:t,emissiveIntensity:.40,envMapIntensity:.15})),p=new THREE.Group();p.position.set(x,y,z);p.rotation.z=rz;p.add(m);m.castShadow=true;s.add(p);const P0=G.attributes.position.array.slice();fl.push({m,G,P0,H,t0,x})};
 const line=(ws,py,px,z0,sag,ci,gp)=>{const L=[];for(const[wd,t0]of ws){[...wd].forEach((c,i)=>L.push([c,t0+i*.05]));L.push(0)}L.pop();const n=L.length-(1-gp)*L.filter(q=>!q).length,K=at(CD,540,py,6.42-z0),st=px*K.k;let X=-n*st/2,q=0;const Y=x=>K.p.y-sag*(1-Math.pow(x/(n*st/2),2));for(const e of L){const wd=e?st:st*gp,x=X+wd/2;if(e){flag(e[0],K.p.x+x,Y(x),z0,st*.93,cs[(ci+q)%5],Math.atan(2*sag*x/Math.pow(n*st/2,2)),e[1]);q++}X+=wd}
  const C=[];for(let i=0;i<=30;i++){const x=(i/30*2-1)*n*st/2*1.42;C.push(V3(K.p.x+x,Y(x)+.004,z0-.012))}s.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(C),60,.011,6),phys({color:'#d8c090',roughness:1})));
  let x0=-n*st/2;for(const[wd,t0]of ws){const W=wd.length*st,o=new THREE.Object3D;o.position.set(K.p.x+x0+W/2,K.p.y-sag*.7-st*.66,z0);o.userData={t:t0,w:W,probe:{str:wd,a:t0+.35,b:FRZ,h:st*1.32}};s.add(o);x0+=W+st*gp}};
 line([['TA',20.24],['SATHIRE',20.60]],325,101,-.10,.12,0,.5);line([['GOTE',21.90],['DINA',22.55]],532,107,.10,.12,1,.85);
 // ---- the two of them
 const a=P9(s,DARK,0,0,0,0),j=P9(s,JACK,0,0,0,0,1.05);a.rotation.order=j.rotation.order='YXZ';const hs={a:.3,W:[0,.1,-1],w:.12};curls(a,{len:.92,st:()=>hs});
 let sk=null;a.traverse(o=>{if(o.matrixAutoUpdate===false&&!sk)sk=o});const sm=sk?.isMesh?sk:sk?.children.find(c=>c.isMesh),SG=sm?.geometry,S0=SG?.attributes.position.array.slice();
 const flare=(f,tw,sw)=>{if(!SG)return;const p=SG.attributes.position.array;for(let i=0;i<p.length;i+=3){const x=S0[i],y=S0[i+1],z=S0[i+2],v=clamp(-y/.72),r=1+f*.80*Math.pow(v,1.25),q=-tw*Math.pow(v,1.4),c=Math.cos(q)*r,n=Math.sin(q)*r;p[i]=x*c+z*n+sw*v*v;p[i+2]=-x*n+z*c;p[i+1]=y+f*.30*v*v}SG.attributes.position.needsUpdate=true;SG.computeVertexNormals()};
 const legs=(m,t,k,off)=>{const n=Math.floor((t-Z0)/B),u=((t-Z0)/B)-n,i0=((n+off)%2+2)%2;m.userData.legs.forEach((L,i)=>{const on=i===i0,e=Math.sin(PI*u);L.h.rotation.x=lerp(L.h.rotation.x,on?-1.05*e:.18*e,k);L.k.rotation.x=lerp(L.k.rotation.x,on?1.25*(1-ss(.05,.55,u))*e+.05:.12+.35*e,k)})};
 const W1=2*PI/(6*B),T1=bt(4),T2=bt(8),T3=bt(11),T4=bt(13);                                      // spin until T1, her twirl until T2, side by side until T3, into his arms by T4
 return t=>{const pu=(t-Z0)/B,bob=hopp(t);
  for(const{G,ph}of lamps){G.rotation.z=.075*Math.sin(t*1.9+ph);G.rotation.x=.04*Math.sin(t*1.5+ph)}
  for(const f of fl){const u=t-f.t0;f.m.visible=u>0;if(u<=0)continue;f.m.rotation.x=-2.7*Math.exp(-7.5*u)*Math.cos(11*u)+.05*Math.sin(t*2.1+f.x*2);const p=f.G.attributes.position.array;for(let i=0;i<p.length;i+=3){const v=-f.P0[i+1]/f.H;p[i+2]=v*v*(.045*Math.sin(t*2.6+f.x*3)+.10*Math.exp(-5*u)*Math.sin(18*u))+.012*Math.sin(v*5+f.x*7+t*2)}f.G.attributes.position.needsUpdate=true;f.G.computeVertexNormals()}
  // band
  const e2=Math.sin(pu*PI);fd.position.y=.70+bob*.35;fd.userData.pose(t,{face:'shut',tilt:-.20+.05*Math.sin(pu*PI/2),headY:.18,headX:.06,armL:[-1,.3,1],armR:[-1.2,.3,.6],wind:0,side:.05*Math.sin(pu*PI/2)});{const o=.15*Math.sin(pu*PI*.5);fid.updateMatrix();const q=V3(.03,.055,0).applyMatrix4(fid.matrix);bow.rotation.set(0,.75,.42);const d=V3(1,0,0).applyEuler(bow.rotation);bow.position.copy(q).addScaledVector(d,-o);fd.updateWorldMatrix(true,false);reach(fd,0,fd.localToWorld(q.clone().addScaledVector(d,-o-.33)),1);reach(fd,1,fd.localToWorld(V3(.40,-.03,.02).applyMatrix4(fid.matrix)),1)}
  ac.position.y=.70+bob*.35;ac.userData.pose(t,{face:'happy',tilt:.12*Math.sin(pu*PI/2),headY:-.12,armL:[-.9,.3,1],armR:[-.9,.3,1],wind:0});{const o=.052+.016*Math.sin(pu*PI*.5);bel.forEach((m,i)=>{m.position.x=(i-4)*o;m.rotation.y=(i-4)*-.03});box.rotation.z=.06*Math.sin(pu*PI/2);ac.updateWorldMatrix(true,false);for(const i of[0,1])reach(ac,i,ac.localToWorld(V3((i?1:-1)*(4*o+.06),1.0,.40)),1)}
  dm.position.y=.70+bob*.3;dm.userData.pose(t,{face:'happy',tilt:-.08*e2,armL:[-.9,.1,1.2],armR:[-.9,.3,1],wind:0});dm.updateWorldMatrix(true,false);reach(dm,1,dm.localToWorld(V3(.42,.98,.36)),1);reach(dm,0,dm.localToWorld(V3(.02+.03*e2,1.04+.10*Math.abs(e2),.60)),1);
  // friends clap on the pulse
  cl.forEach(([m,o],i)=>{const c=Math.abs(Math.sin((pu+.5*o)*PI/2)),up=ss(22.72,22.98,t)*(i%2?1:.8);m.position.y=hopp(t+o*B*.5,.035);m.userData.pose(t,{face:i===1?'smile':'happy',tilt:.07*Math.sin(pu*PI/2+i),headY:.06*Math.sin(t*2+i),wind:.05,armL:mix3([-1.35,-.42+.42*c,.75],[-2.75,.35,.2],up),armR:mix3([-1.35,-.42+.42*c,.75],[-2.75,.35,.2],up)})});
  // 1. hand in hand, round and round, leaning out
  const ph=(Math.min(t,T1)-bt(-2))*W1,cx=.0,cz=.30,out=ez((t-T1)/.36);
  const ux=-Math.cos(ph),uz=Math.sin(ph),r=.46,le=.235*(1-out);
  const roll=ez((t-T3)/(T4-T3)),jig=ez((t-T2+.05)/.22)*(1-ez((t-T3)/.25)),sway=.15*Math.sin((t-T2)/B*PI/2)*jig;
  // her path
  const RY=q=>q<T1?PI/2+(q-bt(-2))*W1:q<T3?herm(q,T1,T2+.09,PI/2+2*PI,.12+6*PI,W1,0):.12+6*PI+2*PI*ez((q-T3)/(T4-T3)),ary=RY(t);
  const aw=(RY(t)-RY(t-.02))/.02;
  const AX=lerp(lerp(cx+ux*r,-.46,out),-.31,roll)+sway,AZ=lerp(lerp(cz+uz*r,.42,out),.50,roll);
  a.position.set(AX,bob*(.35+1.0*jig)*(1-.6*roll),AZ);a.rotation.set(-le,ary,0);
  // his path
  const jry=t<T1?-PI/2+ph:herm(t,T1,T1+.42,-PI/2+2*PI,-.72+2*PI,W1,0),jr2=lerp(jry,2*PI-.14,ez((t-T2+.25)/.3));
  const JX=lerp(lerp(cx-ux*r,.62,out),.47,ez((t-T2+.2)/.3)),JX2=lerp(JX,.36,roll)+sway,JZ=lerp(lerp(cz-uz*r,.16,out),.24,ez((t-T2+.2)/.3));
  j.position.set(JX2,bob*(.35+.85*Math.max(jig,out*(1-jig)*.8))*(1-.6*roll),JZ);j.rotation.set(-le,t<T1?jry:jr2,0);
  const sp=1-ez((t-T1+.05)/.16),tilt2=Math.sin(pu*PI/2)*.13,wv_=jig*.24*Math.sin(pu*PI);
  const upA=[-2.75,.30,.25],sideA=[-.25,1.25,.25],hold=[-1.3,.05,.2];
  const eL=seqP(t,[[0,hold],[T1,upA,.22],[T1+.45,sideA,.30],[T2,[-2.70,.55,.15],.24],[T3,[-1.2,-.1,1.5],.14],[T3+.22,[-2.45,.85,.10],.26]]),eR=seqP(t,[[0,hold],[T1,upA,.22],[T1+.45,sideA,.30],[T2,[-1.0,.3,.4],.2],[T3,[-1.2,-.1,1.5],.14],[T3+.22,[-1.15,-.25,1.55],.24]]);
  eL[1]+=wv_;a.userData.pose(t,{face:t>T1+.12&&t<T2-.12?'smile':'happy',walk:t*14,amp:.35*(1-roll),wind:.15,tilt:lerp(lerp(.06,tilt2,jig),-.17,roll),headX:lerp(-.08,-.04,out),headY:lerp(0,.05,roll),armL:eL,armR:eR,side:lerp(.03*Math.sin(pu*PI/2)*jig,-.05,roll)});
  const cl2=Math.abs(Math.sin(pu*PI/2)),clap=ez((t-T1-.12)/.18)*(1-ez((t-T2+.12)/.18)),jL=mix3(seqP(t,[[0,hold],[T1,[-1.35,.35,.2],.2],[T2-.15,[-1.0,.3,.4],.22],[T3+.1,[-1.0,.75,.7],.25]]),[-1.45,-.45+.45*cl2,.70],clap),jR=mix3(seqP(t,[[0,hold],[T1,[-1.35,.35,.2],.2],[T2-.12,[-2.70,.50,.15],.24],[T3+.2,[-2.55,.72,.08],.24]]),[-1.45,-.45+.45*cl2,.70],clap);
  jR[1]+=wv_;j.userData.pose(t,{face:t<T1+.1?'happy':t<T2-.10?'open':'happy',walk:pu*PI,amp:.75*(1-roll)*(1-jig),wind:.1,tilt:lerp(lerp(-.05,tilt2,jig),.17,roll),headX:-.05,headY:lerp(0,-.05,roll),armL:jL,armR:jR,side:lerp(.03*Math.sin(pu*PI/2)*jig,.05,roll)});
  legs(j,t,clamp(jig+out*(1-jig)*.55*(1-roll)),0);legs(a,t,jig*.30,0);
  // her dress and hair follow the turn a little late
  const wv=clamp(Math.abs(aw)/11,0,1.05);flare(.10+.95*Math.pow(wv,1.2)+.12*jig*Math.abs(Math.sin(pu*PI)),aw*.055,.10*Math.sin(pu*PI/2)*jig);
  hs.a=lerp(.16,.52,Math.pow(wv,.8))+.08*jig;const dir=Math.sign(aw||1);hs.W=[dir*.55*wv+.25*Math.sin(pu*PI/2)*jig,.12+.10*wv,-1+.4*jig];hs.w=.06+.05*jig;
  // hands
  if(sp>0){const y=1.13+bob*.4,fx=Math.cos(ph),fz=-Math.sin(ph),sx=fz,sz=-fx,q=(o,d)=>V3(cx+sx*o+fx*d,y,cz+sz*o+fz*d);reach(a,1,q(.17,-.045),sp);reach(j,0,q(.17,.045),sp);reach(a,0,q(-.17,-.045),sp);reach(j,1,q(-.17,.045),sp)}
  const hh=ez((t-T2+.06)/.16)*(1-ez((t-T3-.02)/.12));if(hh>0){const H=V3((AX+JX2)/2,1.02+.10*Math.sin(pu*PI),.62);reach(a,1,H.clone().add(V3(-.04,0,0)),hh);reach(j,0,H.clone().add(V3(.04,0,0)),hh)}
  const ho=ez((t-T3-.16)/.22);if(ho>0){reach(j,0,V3(AX+.02,1.02,AZ-.20),ho);reach(a,1,V3(AX+.10,1.02,AZ+.34),ho)}}
},{tm:t=>Math.min(t,FRZ),minSub:12});
