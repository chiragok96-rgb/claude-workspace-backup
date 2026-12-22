// Every place on the long desk, and how the things in it move. All times are seconds in the voiceover.
import * as THREE from 'three';
import * as K from './kit.js';
import {clamp,lerp,ss,sm,rng,cnv,makeNoise} from './lib.js';
const {D,V,at,grp,paper,box,cyl,std,mesh}=K;const PI=Math.PI,T=.06;
export const N1=makeNoise(77);export const wob=(t,s=0,f=.35)=>(N1(t*f+s*17.3,s*5.1)-.5)*2;
export const eo=(a,b,t)=>1-Math.pow(1-clamp((t-a)/(b-a)),3),ei=(a,b,t)=>Math.pow(clamp((t-a)/(b-a)),3);
const back=(a,b,t,s=1.4)=>{const x=clamp((t-a)/(b-a))-1;return 1+(s+1)*x*x*x+s*x*x};
export const kf=(t,k)=>{if(t<=k[0][0])return k[0].slice(1);for(let i=1;i<k.length;i++)if(t<=k[i][0]){const u=sm(k[i-1][0],k[i][0],t);return k[i].slice(1).map((v,j)=>lerp(k[i-1][j+1],v,u))}return k[k.length-1].slice(1)};
const drop=(t,T0,h=4.5,d=.42)=>{const x=(t-T0)/d;if(x<-1)return h;if(x<0)return h*(1-(x+1)*(x+1));const q=t-T0;return .1*Math.abs(Math.sin(q*13))*Math.exp(-q*8)};
export const SLAMS=[[2.22,.05],[5.08,.13],[11.88,.02],[22.66,.05],[30.98,.03],[31.4,.04],[34.12,.11],[51.8,.03]];
const memo={},src=(k,f)=>memo[k]||(memo[k]=f());
const SRC={deed0:()=>D.deed({}),deed:()=>D.deed({seal:true}),copy:()=>D.deed({seal:true,copy:true}),loan0:()=>D.loan({}),loan:()=>D.loan({stamp:true}),old:()=>D.patta({old:1}),hid:()=>D.patta({old:0,rowTint:'rgba(40,20,8,.3)'}),blank:()=>D.patta({}),gold:()=>D.patta({gold:1}),fblank:()=>D.patta({fresh:true}),fgold:()=>D.patta({gold:1,fresh:true}),empty:()=>D.patta({empty:'#a32c1e'}),p421:()=>D.patta({old:1,plot:'421'}),
 cov:()=>D.fileCover({}),rej:()=>D.fileCover({stamp:['ଖାରଜ','REJECTED']}),done:()=>D.fileCover({stamp:['ସମାପ୍ତ','CASE CLOSED'],col:'#1c7a45'}),form:()=>D.form3(),obj:()=>D.objection(),menu0:()=>D.phoneScreen('menu0'),menu:()=>D.phoneScreen('menu'),status:()=>D.phoneScreen('status'),pend:()=>D.phoneScreen('pending')};
const s$=k=>src(k,SRC[k]);const copyC=c=>{const o=cnv(c.width,c.height);o.getContext('2d').drawImage(c,0,0);return o};
// a paper whose print changes: draw(g,gm) paints on top of version A
function live(A,w,o){const a=s$(A),c=copyC(a.c),m=a.m?copyC(a.m):null;const p=paper({c,m},w,o);const mt=p.userData.mesh.material;let last='';p.show=(key,list)=>{if(key===last)return;last=key;[[c,'c'],[m,'m']].forEach(([d,q])=>{if(!d)return;const g=d.getContext('2d');g.globalAlpha=1;g.drawImage(a[q],0,0);list.forEach(([B,al,clip])=>{if(al<=0)return;g.save();if(typeof B==='function'){if(q==='c')B(g)}else{if(clip){g.beginPath();clip(g);g.clip()}g.globalAlpha=al;g.drawImage(s$(B)[q],0,0)}g.restore()})});mt.map.needsUpdate=true;if(mt.metalnessMap)mt.metalnessMap.needsUpdate=true};return p}
const pap=(k,w,o)=>paper(s$(k),w,o);
const spot=(p,px,py,up=.02)=>{const u=p.userData,x=(px/u.c.width-.5)*u.w*p.scale.x,z=(py/u.c.height-.5)*u.h*p.scale.z,c=Math.cos(p.rotation.y),s=Math.sin(p.rotation.y);return [p.position.x+x*c+z*s,p.position.y+up,p.position.z-x*s+z*c]};
const curl=(p,k)=>{p.userData.mesh.scale.z=k};
const dk=null,bl=(w,d,c)=>K.blotter(w,d,c);
const ram=(s=.7)=>at(K.figure('ram'),0,0,0,0,s);
// board-piece walk: keys [t,x,z,ry], little hops while moving
function walk(o,t,k,y=0,hop=.13,step=.3){const [x,z,r]=kf(t,k);let h=0,ti=0;for(let i=1;i<k.length;i++)if(t>k[i-1][0]&&t<k[i][0]){const d=Math.hypot(k[i][1]-k[i-1][1],k[i][2]-k[i-1][2]);if(d>.08){const n=Math.max(1,Math.round((k[i][0]-k[i-1][0])/step)),u=(t-k[i-1][0])/(k[i][0]-k[i-1][0])*n,q=u%1;h=hop*4*q*(1-q);ti=Math.sin(u*PI)*.07}}o.position.set(x,y+h,z);o.rotation.set(0,r+wob(t,x+z,.5)*.07,ti+wob(t,z,.4)*.012)}
const jump=(t,a,d,h)=>{const u=(t-a)/d;return u>0&&u<1?h*4*u*(1-u):0};
// hand stamp: swings in, slams at T0, lifts away
function strike(s,t,T0,[x,y,z],ry,{from=[2.6,4.6,.8],hov=1.35,lift=.2,rest=null}={}){const a=T0-.62,b=T0-.17,c=T0+lift;s.visible=t>a&&(rest||t<c+.5);if(!s.visible)return;let q=[0,0,0],tl=0;
  if(t<b){const u=sm(a,b,t);q=[lerp(from[0],.12,u),lerp(from[1],hov,u),lerp(from[2],.1,u)];tl=lerp(.7,.2,u)}else if(t<T0){const u=ei(b,T0,t);q=[lerp(.12,0,u),lerp(hov,0,u),lerp(.1,0,u)];tl=lerp(.2,0,u)}else if(t<c){tl=0;q=[0,-.0,0]}
  else{const u=ss(c,c+.5,t),e=rest||[from[0],from[1],from[2],.6];q=[e[0]*u,e[1]*(rest?u:u*u*.6+u*.4),e[2]*u];tl=e[3]*u;if(rest)q[1]+=wob(t,4)*.03}
  s.position.set(x+q[0],y+q[1],z+q[2]);s.rotation.set(tl*.35,ry,-tl)}
const setLens=(W,p,lx,lz,R,zoom,y)=>{const G=W.children[0],L=G.children[0],uv=L.geometry.attributes.uv,q=L.geometry.attributes.position,u=p.userData;for(let i=0;i<uv.count;i++)uv.setXY(i,(lx+q.getX(i)/zoom)/u.w+.5,.5-(lz-q.getY(i)/zoom)/u.h);uv.needsUpdate=true;G.position.set(lx,y,lz)};
const tubes=g=>{const r=[];g.traverse(o=>{if(o.isMesh&&o.geometry.type==='TubeGeometry')r.push(o)});return r};
const drawTube=(o,u)=>{const p=o.geometry.parameters,n=p.tubularSegments,k=p.radialSegments*6;o.visible=u>.002;o.geometry.setDrawRange(0,Math.round(n*clamp(u))*k)};
const knot=g=>{let k;g.traverse(o=>{if(o.isMesh&&o.geometry.type==='SphereGeometry')k=o});return k};
const sway=(root,amp=1)=>{const f=[],tr=[];root.traverse(o=>{if(o.isGroup&&o.children.length===1&&o.children[0].geometry&&o.children[0].geometry.type==='PlaneGeometry'&&o.children[0].geometry.parameters.heightSegments===14)f.push([o.children[0],o.children[0].rotation.x,f.length])});return t=>f.forEach(([m,r,i])=>{const g=.5+.5*N1(t*.5,3.3);m.rotation.x=r+amp*(.05*Math.sin(t*2.1+i*.9)+.04*g*Math.sin(t*3.3+i*1.7));m.rotation.z=amp*.05*Math.sin(t*1.7+i*2.3)})};
const watch=(s)=>{const w=K.model('vintage_pocket_watch',s,'x');const h={};w.traverse(o=>{if(/hour_hand/.test(o.name))h.h=o;if(/minute_hand/.test(o.name))h.m=o;if(/second_hand/.test(o.name))h.s=o});w.tick=(t,sp=1)=>{const st=Math.floor(t*4)+ss(0,.3,(t*4)%1);if(h.s)h.s.rotation.z=-st*PI/30*(sp>1?6:1);if(h.m)h.m.rotation.z=-t*.02*sp*sp;if(h.h)h.h.rotation.z=-t*.02*sp*sp/12};return w};
const emis=(o,f)=>{const r=[];o.traverse(m=>{if(m.isMesh&&m.material.emissiveIntensity!==undefined&&m.material.emissive.getHex()&&!m.material.emissiveMap)r.push([m.material,m.material.emissiveIntensity])});const u=[...new Map(r)].map(([m,v])=>[m,v,m.color.clone()]);return k=>u.forEach(([m,v,c])=>{m.emissiveIntensity=v*k;m.color.copy(c).multiplyScalar(Math.min(1,.05+.95*k))})};
const mat=(o,op)=>{o.traverse(m=>{if(m.isMesh){m.material=m.material.clone();m.material.transparent=true}});return k=>o.traverse(m=>{if(m.isMesh)m.material.opacity=k*(op||1)})};
const slabRoute=(pts,r=.055)=>{const c='#ffb740',m=std(c,.4,0,{emissive:c,emissiveIntensity:2.6}),G=new THREE.Group(),L=[];let tot=0;for(let i=1;i<pts.length;i++){const [a,b]=[pts[i-1],pts[i]],l=Math.hypot(b[0]-a[0],b[1]-a[1]);const g=new THREE.CylinderGeometry(r,r,1,10);g.translate(0,.5,0);const o=new THREE.Mesh(g,m);o.position.set(a[0],r,a[1]);o.quaternion.setFromUnitVectors(V(0,1,0),V(b[0]-a[0],0,b[1]-a[1]).normalize());const j=new THREE.Mesh(new THREE.SphereGeometry(r,12,10),m);j.position.set(a[0],r,a[1]);G.add(o,j);L.push([o,j,tot,l,a,b]);tot+=l}
  const hd=new THREE.Mesh(new THREE.SphereGeometry(r*1.9,18,14),std('#ffe2a0',.4,0,{emissive:'#ffd070',emissiveIntensity:4}));G.add(hd);const pos=d=>{for(const [,,s,l,a,b] of L)if(d<=s+l||s+l>=tot-1e-6){const u=clamp((d-s)/l);return [lerp(a[0],b[0],u),lerp(a[1],b[1],u)]}};
  G.set=(u,k=1,h=1)=>{const d=u*tot;G.visible=u>0&&k>.01;for(const [o,j,s,l] of L){const q=clamp((d-s)/l);o.visible=j.visible=q>0;o.scale.y=Math.max(.001,q*l)}m.emissiveIntensity=2.6*k;m.color.set(c).multiplyScalar(k);const p=pos(d);hd.position.set(p[0],r,p[1]);hd.visible=h>.02;hd.scale.setScalar(Math.max(.01,h));return p};G.pos=pos;G.tot=tot;return G};
const PENPX=u=>[395+u*520,770+Math.sin(u*29)*27*(1-u*.3)];
export const W={}; // station origins
export const SETS=[];const S=(n,x,z,a,b,f)=>{W[n]=[x,z];SETS.push({n,x,z,a,b,f})};

// ---------- 1,2 (and 34 again at the end): the plot on its deed
S('A',0,0,-1,4,g=>{const deed=live('deed0',3.3,{curl:[.12,.3,.12,.25]});at(deed,0,T,.35,.06);const la=K.land(2.15,2.15,{t:.4});const hs=K.house(.8);const hg=grp(hs);const L=grp(la,hg);const r=ram(.62);L.add(r);const pn=grp(K.pen());const pr=grp(pn);const st=K.roundStamper();const mat0=bl(5.4,6.4);g.add(mat0,deed,L,pr,st);const sw=sway(la,1.7);const [sx,sy,sz]=spot(deed,905,1370,.012);const glow=emis(hs);
 return(t,fr)=>{const end=t>40,down=end?0:ei(1.32,1.98,t);L.position.set(0,T+.03-down*3.1-(end?0:.3*(1-back(-.12,.62,t,1.8))),-.1);L.rotation.y=.06;L.visible=down<1;sw(t);if(fr)deed.show(!end&&t>=2.22?'s':'0',!end&&t>=2.22?[['deed',1]]:[]);
  hs.visible=end;mat0.visible=!end;hg.position.set(-.02,.41-1.35*(1-back(62.35,63.3,t,1.1)),-.12);glow(1+.12*wob(t,2,2));
  if(end){walk(r,t,[[62.9,.12,.62,.1],[63.5,.6,.7,.25],[64.2,.6,.7,.25],[65.2,.6,.7,.55]],.41,.07,.27);r.position.y+=jump(t,64.45,.34,.13)}else{walk(r,t,[[0,.12,.52,.1],[9,.12,.52,.1]],.41);r.position.y+=jump(t,.28,.34,.12)+jump(t,.68,.26,.05)}
  const roll=end?0:sm(1.55,2.15,t);pr.position.set(-1.25+roll*.1,T+.1,2.05+roll*1.05);pr.rotation.y=.3-roll*.16;pn.rotation.x=roll*9;strike(st,end?-9:t,2.22,[sx,sy,sz],.2,{from:[2.4,3.6,1.2],lift:.07})}});

// ---------- 3,4: bank and the refusal
S('B',4.4,0,2.3,7.2,g=>{const b=K.bank();const p=live('loan0',2.75,{curl:[.08,.22,.05,.16]});at(p,-.05,.005,3.9,-.05);const r=ram(.62),s=K.stamper(1.8),c1=K.coins(4,2),c2=K.coins(3,5),c3=K.coin();g.add(b,p,r,s,c1,c2,c3);const c=spot(p,600,1010,.012),gl=emis(b);
 return(t,fr)=>{const up=back(2.72,3.5,t,.7),dn=ei(4.3,4.85,t);at(b,0,-3.3*(1-up)-3.4*dn,-.6,.12+wob(t,1)*.004,1.02);b.visible=dn<1;gl(1+.1*wob(t,3,2.5)-.8*ss(4.1,4.5,t));if(fr)p.show(t>=5.08?'s':'0',t>=5.08?[['loan',1]]:[]);
  walk(r,t,[[2.9,-.7,2.6,2.9],[3.7,-.35,1.75,PI-.25],[4.05,-.35,1.75,PI-.25],[4.75,-2.7,2.0,-1.3]],0,.11,.27);curl(p,1+.9*Math.exp(-Math.max(0,t-5.08)*7)*(t>5.08?Math.sin((t-5.08)*34):0)*.6+.05*wob(t,8));
  strike(s,t,5.08,c,.2,{from:[2.9,5,-.6],hov:2.0,lift:.1});const j=jump(t,5.08,.3,.2);at(c1,-1.72,.0+j,2.5,.1);at(c2,1.62,j*.7,5.35,.3);const f=eo(5.1,5.75,t);at(c3,1.35-.15*f,.025+jump(t,5.08,.42,.5),2.45+.2*f,f*4)}});

// ---------- 5,6: whose name is on the patta
const LR=.88,LZ=1.45;
S('C',8.4,0,5.2,11.6,g=>{const p=live('hid',2.9,{curl:[.06,.13,.04,.1]});at(p,0,T,0,.03);const m=K.magnifier(p,0,0,{R:LR,zoom:LZ,rot:.95});p.add(m);g.add(bl(3.8,6.4,'#3b221a'),p);
 return(t,fr)=>{const a=sm(6.75,7.15,t);if(fr)p.show(a.toFixed(2),[['old',a]]);const [x,z,y]=kf(t,[[5.7,2.6,2.7,1.3],[6.45,1.0,.95,.55],[7.15,.0,-.16,.42],[9.6,.22,-.14,.44],[10.3,2.4,-.9,1.2]]);setLens(m,p,x+wob(t,3)*.03,z+wob(t,5)*.025,LR,LZ,y);m.children[0].rotation.z=.03*wob(t,6)}});

// ---------- 7: the dream
S('D',12.5,0,8.8,13.2,g=>{const p=live('fblank',2.05,{wave:.004});const o=p.userData.mesh,h=p.userData.h;o.rotation.x=-.14;o.position.set(0,h/2*Math.cos(.14),0);const r=ram(.8);const fl=K.flakes(90,q=>[-1.2+q()*2.9,q()*3,-1.2+q()*2.4,.8],5,.017);g.add(p,r,fl);
 return(t,fr)=>{const a=ss(9.85,10.6,t);if(fr)p.show(a.toFixed(2),[['fgold',a]]);at(p,.4,.0,-1.5,-.18+wob(t,2)*.02);p.rotation.x=wob(t,4,.5)*.012;fl.position.y=((t-9)*.16);fl.rotation.y=(t-10)*.07;walk(r,t,[[9.1,-.95,1.75,.9],[9.75,-.42,1.35,.75],[10.2,-.42,1.35,.75],[10.9,-.42,1.35,.3]],0,.1,.3)}});

// ---------- 8: rolled, tied, sealed
S('D2',16.5,0,10.2,15,g=>{const s=K.scroll(),[b,e1,e2,rb,se,s2]=s.children;const bd=grp(b,e1,e2);bd.position.y=.27;[b,e1,e2].forEach(o=>o.position.y-=.27);const seal=grp(se,s2);const G=grp(bd,rb,seal);const w=watch(.75),r=ram(.85),st=K.roundStamper(),c=K.coins(5,3),pn=grp(K.pen()),pr=grp(pn);g.add(bl(3.8,6.4),G,w,r,st,c,pr);
 return t=>{const u=eo(10.7,11.6,t);at(G,0,T,.15-(1-u)*2.6,.32);bd.rotation.x=(1-u)*9.6;const k=sm(11.3,11.75,t);rb.visible=k>.01;rb.geometry.setDrawRange(0,Math.round(48*k)*6);const q=t>=11.88;seal.visible=q;seal.scale.set(1,1,1);strike(st,t,11.88,[0,T+.545,.15],.3,{from:[2,3.4,-1.4],hov:1.0,lift:.06});st.scale.setScalar(.55);
  at(w,1.0,T,1.25,.4);w.tick(t);walk(r,t,[[11.2,1.0,-1.75,-.5],[11.9,.45,-1.2,-.2]],T,.1,.25);r.position.y+=jump(t,12.3,.36,.22);at(c,-.95,T,-1.35,.2);const ro=eo(10.9,12,t);pr.position.set(-1.55,T+.1,2.3-.65*ro);pr.rotation.y=.35;pn.rotation.x=-ro*5}});

// ---------- 9,10: written in gold, gone as dust
const EX=20.6,ORX=20.6,ORZ=-9;
S('E',EX,0,11.8,17.2,g=>{const p=live('blank',2.9,{curl:[.04,.08,.03,.06]});at(p,0,T,0,.03);const pn=K.pen();const pr=grp(pn);g.add(bl(3.8,6.4),p,pr);
 // cells of gold ink that become flakes
 const X0=385,Y0=668,CW=11,NX=54,NY=17;const gm=s$('gold').m.getContext('2d').getImageData(X0,Y0,CW*NX,CW*NY).data;const r=rng(12),cells=[];for(let j=0;j<NY;j++)for(let i=0;i<NX;i++){let n=0;for(let a=1;a<CW;a+=3)for(let b=1;b<CW;b+=3)if(gm[((j*CW+b)*CW*NX+i*CW+a)*4+2]>60)n++;const tr=14.5+.72*(1-i/NX)*.9+r()*.22;cells.push({i,j,n,tr})}
 const fl=[];cells.filter(c=>c.n>1).forEach(c=>{for(let k=0;k<4;k++){const [x,y,z]=spot(p,X0+(c.i+r())*CW,Y0+(c.j+r())*CW,.02);fl.push({x,y,z,tr:c.tr+r()*.05,a:r()*6.3,b:r(),c:r(),d:r(),s:.35+r()*r()*1.2,w:3+r()*7})}});
 const im=new THREE.InstancedMesh(new THREE.PlaneGeometry(1,1),std('#e8b04a',.25,1,{side:THREE.DoubleSide,emissive:'#c98018',emissiveIntensity:1.1}),fl.length);im.frustumCulled=false;im.castShadow=true;g.add(im);const o=new THREE.Object3D();
 return(t,fr)=>{if(fr){if(t<14.45){const u=clamp((t-12.92)/1.0);p.show('w'+u.toFixed(3),[['gold',1,q=>q.rect(0,0,PENPX(u)[0]+(u>=1?300:6),1680)]])}else{const live_=cells.filter(c=>c.tr>t);p.show('d'+live_.length,[['old',1],['gold',live_.length?1:0,q=>{live_.forEach(c=>q.rect(X0+c.i*CW-.5,Y0+c.j*CW-.5,CW+1,CW+1))}]])}}
  const u=clamp((t-12.92)/1.0),[px,py]=PENPX(u),tip=spot(p,px,py,.03);const io=1-eo(12.45,12.9,t),out=sm(13.98,14.5,t);pr.position.set(tip[0]+io*1.6+out*2.4,tip[1]+io*1.2+out*1.3+(t<13.95&&t>12.9?.012*Math.sin(t*60):0),tip[2]+io*.9+out*.7);pr.rotation.y=-.85+.06*Math.sin(u*40)*(1-out);pn.rotation.z=.72;pr.visible=t<14.6;
  curl(p,1+.12*wob(t,3,.8)+.8*ss(14.5,14.9,t)*Math.exp(-Math.max(0,t-14.9)*2));im.visible=t>14.48;if(im.visible){fl.forEach((f,i)=>{const q=t-f.tr;if(q<=0||q>3.4){o.scale.setScalar(0);o.position.set(0,-9,0)}else{let x=f.x+q*q*(.42+.4*f.b)+.13*Math.sin(q*3+f.a)*q,y=f.y+.75*q*(.5+f.c)-.12*q*q+.05*Math.sin(q*5+f.a),z=f.z-q*(.25+.7*f.d)+.12*Math.cos(q*2.6+f.a)*q;const k=sm(15.5+f.d*.5,16.35+f.d*.9,t);let s=.031*f.s*Math.min(1,q*9);if(k>0){const zz=ORZ+2.2-f.d*8.2;const e=1-k;x=lerp(x,(f.c-.5)*.05,k);y=lerp(y,.07,k)+Math.sin(k*PI)*(.9+f.c);z=lerp(z,zz,k);s*=1-sm(.86,1,k)*1+.7*Math.sin(k*PI)}o.position.set(x,y,z);o.rotation.set(f.a+q*f.w,f.a*2+q*f.w*.7,q*2);o.scale.set(s,s*(.6+f.c*.7),1)}o.updateMatrix();im.setMatrixAt(i,o.matrix)});im.instanceMatrix.needsUpdate=true}}});

// ---------- 11,12,13: the long road (town at night)
export const TX=7.5,OAZ=-9.6,OTZ=-15;
S('F',ORX,ORZ,15.2,24.6,g=>{const cell=2.5;const near=(x,z,X,Z,r)=>Math.hypot(x-X,z-Z)<r;const sk=(x,z)=>(Math.abs(x)<1.3&&z>-10&&z<9)||near(x,z,0,OAZ-.4,2.9)||near(x,z,TX,OTZ-1.4,3.4)||(Math.abs(z+5)<.6&&x>-1&&x<8)||(Math.abs(x-TX)<.6&&z>-13&&z<-4)||near(x,z,TX,OTZ+4.2,3.2)||z>1||x<-13||x>21;const rows=[];for(let k=0;k>=-15;k--){const m=(()=>{try{return K.town({skip:(x,z)=>Math.abs(z-k*cell)>.1||sk(x,z),seed:30-k})}catch(e){return null}})();if(m&&m.geometry.attributes.position){m.userData.k=-k;rows.push(m);g.add(m)}}
 const d=pap('deed',2.0,{emis:.16,curl:[.05,.12,.05,.1]}),r=ram(.75),R1=slabRoute([[0,2.2],[0,-6.6]],.06),R2=slabRoute([[0,-5],[TX,-5],[TX,-11.4]],.06);
 const O1=K.office('ସବ୍-ରେଜିଷ୍ଟ୍ରାର','SUB-REGISTRAR OFFICE'),O2=K.office('ତହସିଲ','TAHASIL OFFICE',{col:'#f0d9ae'});at(O1,0,0,OAZ-.4,.08,1.05);at(O2,TX,0,OTZ-1.4,-.06,1.25);const e1=emis(O1),e2=emis(O2);const L1=new THREE.PointLight('#ffb050',0,0,1.6),L2=new THREE.PointLight('#ffb050',0,0,1.6),L3=new THREE.PointLight('#ffb858',0,0,1.6);L2.position.set(TX,1.9,OTZ+1.7);L1.position.set(0,1.6,OAZ+2.6);
 const fm=pap('form',1.05,{curl:[.1,.18,.05,.12],emis:.12});const fg=grp(fm);g.add(d,r,R1,R2,O1,O2,L1,L2,L3,fg);
 const cu=new THREE.CatmullRomCurve3([V(0,.3,OAZ+2.5),V(0,.3,-6.0),V(.9,.32,-5.05),V(3.7,.34,-5),V(6.6,.32,-5.05),V(TX,.3,-6),V(TX,.3,-9),V(TX,.3,OTZ+3.1)],false,'catmullrom',.4);
 return t=>{const dn=u=>ei(22.05+u,22.62+u,t);rows.forEach(m=>{const k=m.userData.k,u=back(15.75+k*.055,16.45+k*.055,t,1.0),q=dn((k%5)*.03);m.visible=u>.01&&q<1;m.scale.y=Math.max(.001,u);m.position.y=-2.2*q});
  const uo=back(16.75,17.5,t,.7),uq=back(19.2,20.0,t,.7);O1.position.y=-3*(1-uo)-3.2*dn(0);O2.position.y=-3.4*(1-uq)-3.6*dn(.06);O1.visible=dn(0)<1&&uo>0;O2.visible=dn(.06)<1&&uq>0;
  const fli=(a)=>{const q=t-a;return .03+.97*ss(0,.36,q)*(1-.3*Math.exp(-Math.pow((q-.24)/.055,2)))};const f1=fli(18.0)*(1-ss(22,22.4,t)),f2=fli(21.18)*(1-ss(22.05,22.5,t));e1(f1*(1+.05*wob(t,1,2)));e2(f2*(1+.05*wob(t,2,2)));L1.intensity=11*f1;L2.intensity=12*f2;L1.visible=t>17.9&&t<22.4;L2.visible=t>21.15&&t<22.6;
  {const e=eo(15.35,16.15,t);at(d,-3.6*(1-e),.03+.9*(1-e)*(1-e),3.6,.04+.5*(1-e));d.rotation.z=.2*(1-e);d.visible=t>15.35}
  const h1=R1.set(sm(16.45,18.12,t),1-ss(22,22.4,t),1-ss(18.1,18.4,t));L3.visible=t>16.4&&t<22.3;const u2=sm(19.62,21.1,t);const h2=R2.set(u2,1-ss(22,22.4,t),(1-ss(21.1,21.4,t))*ss(19.62,19.8,t));const h=t<19.6?h1:h2;L3.position.set(h[0],1.0,h[1]);L3.intensity=7*(t<19.6?ss(16.65,17.1,t)*(1-ss(18.2,18.9,t)):ss(19.62,19.9,t)*(1-ss(21.1,21.6,t)));
  walk(r,t,[[16.2,-.0,2.1,PI],[16.6,0,2.0,PI],[18.4,0,-1.6,PI],[30,0,-1.6,PI]],.07,.13,.26);r.visible=t>15.9;r.position.y+=drop(t,16.35,5,.5);
  const em=sm(18.55,19.35,t),tr=sm(19.62,21.4,t),lf=sm(22.1,22.5,t),ld=ei(22.72,22.98,t);const c=cu.getPointAt(tr*.9999),dz=lerp(OAZ+.55,OAZ+2.5,em);const X=TX+.72,Z=OTZ+4.2+1.2;fg.visible=t>18.53;const bob=.05*Math.sin(t*3.1);
  if(t<19.62){fg.position.set(0,lerp(.12,.3,em)+bob*em,dz);fg.rotation.set(.12,.0,.05*Math.sin(t*2.6))}else{fg.position.set(lerp(c.x,X,lf),lerp(c.y+bob,2.0,lf)*(1-ld)+(.42)*ld,lerp(c.z,Z,lf));const lean=Math.sin(tr*PI);fg.rotation.set(lerp(.14,0,lf),lerp(.1*lean,-.18,lf),-.16*lean*Math.sin(tr*PI*2)*(1-ld)+.0)}
  curl(fm,1+.35*Math.sin(t*4.2)*(1-ld)+.3*wob(t,2)+.8*Math.exp(-Math.max(0,t-22.98)*7)*(t>22.98?1:0))}});

// ---------- 14: the case file lands
const GX=ORX+TX,GZ=ORZ+OTZ+4.2;
S('G',GX,GZ,22,26.6,g=>{const f=K.caseFile({flat:1}),pn=grp(K.pen()),pr=grp(pn);const fg=grp(f);g.add(fg,pr);
 return t=>{const e=sm(22.0,22.62,t),y=.9*(1-ei(22.3,22.66,t))+(t>22.66?.06*Math.abs(Math.sin((t-22.66)*14))*Math.exp(-(t-22.66)*8):0);fg.position.set(-.05+4.4*(1-e),y,-.05-.4*(1-e));fg.rotation.set(0,.07-.35*(1-e),-.1*clamp(y));fg.visible=t>21.9;f.userData.cover.children[0].scale.z=1+3*Math.exp(-Math.max(0,t-22.66)*5)*(t>22.66?1:0);const u=eo(22.9,24,t);pr.position.set(-1.2,.1,3.4-.85*u);pr.rotation.y=.2;pn.rotation.x=-u*6-(t-23)*.12}});

// ---------- 15,16: the case to change the name; opened is not changed
S('H',GX+4.3,GZ,23.3,29.9,g=>{const p=pap('empty',2.9,{curl:[.05,.12,.04,.08]});const a=paper(D.slip('ହରି ବାବୁ'),1.5,{curl:[0,.5,.3,0]}),b=paper(D.slip('ରାମ ବାବୁ',true),1.5,{curl:[.02,.05,.02,.04]});const f=K.caseFile({t:.16,flat:1});f.scale.setScalar(.75);const r=ram(.78);g.add(bl(3.8,6.4),p,a,b,f,r);
 const rim=box(1.7,.012,.46,std('#a32c1e',.6,0,{emissive:'#ff3a1c',emissiveIntensity:0,transparent:true,opacity:0}),0,0,0);g.add(rim);
 return t=>{const m=sm(26.25,26.95,t);at(p,.18*m,T+.2*m,.55*m,.03-.06*m);curl(p,1+.15*wob(t,2,.7));const u=sm(24.45,25.35,t),o=sm(25.35,26.1,t);a.position.set(.35+.1*u+2.6*o,T+.03+.75*u+1.0*o,-.17-.5*u-.9*o);a.rotation.set(-.25*u,.1+.1*u+.5*o,.42*u+.4*o);curl(a,.05+1.5*u);a.visible=o<1;
  const v=eo(24.75,25.55,t),x=sm(26.3,26.95,t);b.position.set(.27+(1-v)*1.9+.2*x,T+.1+.3*v+(1-v)*.9+2.4*x+.05*Math.sin(t*2.6)*v,.02+(1-v)*2.2+2.4*x);b.rotation.set(.24*v+.5*x,-.04,.03*Math.sin(t*2.1)+.3*x);b.visible=x<1&&t>24.6;
  at(f,-.72-(1-sm(26.4,27.1,t))*3,T,-1.72,.14,.75);f.visible=t>26.35;walk(r,t,[[26.7,-2.0,2.5,1.0],[27.5,-.62,2.02,.5],[28.0,-.62,2.02,.5],[28.6,-.62,2.02,1.1]],T+.2,.12,.27);
  const [cx,cy,cz]=spot(p,748,769,.02);rim.position.set(cx,cy,cz);rim.rotation.y=p.rotation.y;const pu=ss(27.0,27.4,t)*(.5+.5*Math.sin((t-27)*6));rim.material.opacity=.16*pu;rim.material.emissiveIntensity=.8*pu;rim.visible=t>27}});

// ---------- 17: 412 is not 421
S('I',GX+8.5,GZ,28.2,31.6,g=>{const a=live('deed',2.2,{curl:[.05,.05,0,.05]}),b=live('p421',2.2,{curl:[.03,.12,.05,.05]});const pc=grp((()=>{const q=grp(cyl(.05,.05,1.5,std('#a32c1e',.4),0,.16,0,8),mesh(new THREE.ConeGeometry(.05,.16,8).rotateX(PI).translate(0,.08,0),std('#d9b98a',.8)),cyl(.052,.052,.07,K.M.gold(),0,1.64,0,16));q.rotation.z=-.75;q.rotation.x=.35;return q})());g.add(bl(4,6.6,'#3b221a'),a,b,pc);
 const E1=[492,970,118,70],E2=[458,416,118,70],pt=([x,y,rx,ry],u)=>{const n=-1.2+u*7.2;return [x+Math.cos(n)*(rx+u*7),y+Math.sin(n)*(ry+u*4)]};const ring=(e,u)=>q=>{q.strokeStyle='#c4281a';q.lineCap=q.lineJoin='round';q.lineWidth=12;q.beginPath();for(let i=0;i<=60*u;i++){const [x,y]=pt(e,i/60);i?q.lineTo(x,y):q.moveTo(x,y)}q.stroke()};
 return(t,fr)=>{const u=eo(28.65,29.35,t),v=eo(28.8,29.5,t);at(a,-.5-3.2*(1-u),T,-1.0,.1+.4*(1-u));at(b,.5+3.4*(1-v),T+.16,1.5,-.07-.5*(1-v));const p=clamp((t-29.44)/.32),q=clamp((t-29.86)/.32);if(fr){a.show('a'+p.toFixed(2),p>0?[[ring(E1,p),1]]:[]);b.show('b'+q.toFixed(2),q>0?[[ring(E2,q),1]]:[])}
  const A=spot(a,...pt(E1,p),.03),B=spot(b,...pt(E2,q),.03),m=sm(29.74,29.87,t),i=1-eo(28.95,29.42,t),o=sm(30.22,30.7,t);pc.position.set(lerp(A[0],B[0],m)+i*2.2+o*2.2,lerp(A[1],B[1],m)+Math.sin(m*PI)*.35+i*1.6+o*1.4,lerp(A[2],B[2],m)-i*.6-o*.6)}});

// ---------- 18: objection
S('J',GX+8.5,GZ+8.6,29.8,33.2,g=>{const f=K.caseFile({t:.2,flat:1}),o=pap('obj',1.95,{curl:[.12,.2,.04,.16]}),h=K.figure('hari');h.scale.setScalar(.85);at(f,0,T,-.1,-.05,.98);g.add(bl(4,6.4,'#2f2622'),f,o,h);
 return t=>{const e=sm(30.42,30.96,t),y=1.1*(1-ei(30.6,30.98,t));at(o,-.12-3.8*(1-e),T+.27+y,.35+.5*(1-e),.13+.5*(1-e));o.rotation.z=.1*Math.sin(t*9)*clamp(y);o.visible=t>30.3;curl(o,1+2.2*clamp(y)+.7*Math.exp(-Math.max(0,t-30.98)*8)*(t>30.98?1:0)+.1*wob(t,3));
  const u=clamp((t-30.95)/.45);walk(h,t,[[30.3,2.6,-1.4,-.9],[30.95,1.75,-1.1,-.7]],T,.14,.32);if(u>0){h.position.set(lerp(1.75,.82,u),lerp(T,T+.25,u)+Math.sin(u*PI)*.55,lerp(-1.1,-.95,u));h.rotation.y=lerp(-.7,-.3,sm(0,1,u))+.12*Math.sin((t-31.4)*2.4)*ss(31.4,31.8,t)}}});

// ---------- 19: stuck for months
S('K',GX+12.7,GZ+8.6,31.2,35.2,g=>{const f=K.caseFile({thread:true});at(f,0,T,0,.05,.78);const tb=tubes(f),kn=knot(f);const mo=['ବୈଶାଖ','ଜ୍ୟେଷ୍ଠ','ଆଷାଢ଼','ଶ୍ରାବଣ','ଭାଦ୍ରବ','ଆଶ୍ୱିନ'],po=[[-1.2,.06,-1.6,.3],[1.25,.06,-1.35,-.2],[-1.3,.07,.3,-.16],[1.3,.07,.35,.2],[-.95,.08,1.95,.16],[.1,.08,-2.1,-.1]];const lv=mo.map((m,i)=>paper(D.leaf(m,i+1),.8,{curl:[.05,.2,.05,.14],seed:i}));const w=watch(.8);g.add(bl(4,6.6,'#2f2622'),f,...lv,w);
 return t=>{tb.forEach((o,i)=>{const s=i<4?31.95+Math.floor(i/2)*.32:32.65+(i-4)*.05;drawTube(o,sm(s,s+(i<4?.42:.4),t))});const k=back(32.55,32.75,t);kn.visible=k>.02;kn.scale.set(1.3*Math.max(.01,k),.8*Math.max(.01,k),Math.max(.01,k));
  lv.forEach((p,i)=>{const T0=32.4+i*.2,q=1-eo(T0-.6,T0,t),y=1.5*q,[x,Y,z,r]=po[i],sd=i===5?0:x>0?1:-1;at(p,x+sd*2.6*q+(sd?0:1.6*q),Y+y,z+(i===5?-1.2*q:.6*q),r+1.4*q*(sd||1));p.rotation.z=.35*Math.sin(t*8+i*2)*q;p.rotation.x=.25*Math.cos(t*7+i)*q;curl(p,1+2.5*q+.2*wob(t,i,.9));p.visible=t>T0-.6});at(w,.75,T,1.95,.3+.03*wob(t,1));w.tick(t,7)}});

// ---------- 20: rejected
S('L',GX+12.7,GZ,33.1,37,g=>{const f=K.caseFile({flat:1});const cv=f.userData.cover;const lv=live('cov',2.5,{curl:[0,.01,.01,0],wave:.004});lv.position.copy(cv.position);f.remove(cv);f.add(lv);at(f,0,T,0,.04,.95);const s=K.stamper(1.75),r=ram(.8),q=grp(r);g.add(bl(4,6.6,'#2f2622'),f,s,q);
 return(t,fr)=>{const T0=34.12;if(fr)lv.show(t>=T0?'s':'0',t>=T0?[['rej',1]]:[]);strike(s,t,T0,[-.02,T+.37,.62],.2,{from:[-2.9,4.8,-.6],hov:1.9,lift:.08});const a=clamp((t-T0)/.42),b=t-T0-.42;const an=a*a*1.5-(b>0?.16*Math.abs(Math.sin(b*11))*Math.exp(-b*6):0);r.position.y=-.0;q.position.set(.2+.1*a,T+.24*a*Math.sin(Math.min(1.5,an)),2.1+.15*a);q.rotation.set(0,.5*a-.2*(1-a),0);r.rotation.set(0,wob(t,1)*.06+(b>0?.25*Math.sin(b*4)*Math.exp(-b*1.6):0),-0);q.rotation.z=-an}});

// ---------- 21: no name
S('M',GX+17,GZ,34.4,38.6,g=>{const p=pap('empty',2.45,{wave:.004});const o=p.userData.mesh,h=p.userData.h;o.rotation.x=-.08;o.position.set(0,h/2,0);const r=ram(.66);const du=K.flakes(70,q=>[-3+q()*6,.05+q()*2.4,-1+q()*3.4,.7],8,.012);du.material=std('#c9b8a0',.9);g.add(p,r,du);
 return t=>{const u=back(34.95,35.7,t,.8);at(p,.12,-3.6*(1-u),-.6,-.06+.02*wob(t,2));p.rotation.x=.014*wob(t,5,.7);du.position.x=((t-35)*.5);walk(r,t,[[35.0,-1.25,2.7,2.5],[36.3,-.55,1.25,PI-.35]],0,.1,.3)}});

// ---------- 22: hard to sell
S('N',GX+21.7,GZ,36.1,41,g=>{const l=K.land(2.1,1.9,{t:.36});const s=K.signMesh(D.plate('ବିକ୍ରି ପାଇଁ','FOR SALE',{W:900,H:430,bg:'#8f3524',fg:'#fbe8bd'}).c,.95);const b=grp(cyl(.03,.03,.8,std('#4a3020'),-.36,0,0),cyl(.03,.03,.8,std('#4a3020'),.36,0,0),box(1.0,.5,.03,std('#4a2015'),0,.5,.02),at(s,0,.75,.042));const r=ram(.72),by=K.figure('buyer');by.scale.setScalar(.74);const c1=K.coins(5,1),c2=K.coins(3,4),c3=K.coin(),cg=grp(at(c1,-.55,0,.3),at(c2,-.25,0,.6));g.add(l,b,r,by,cg,c3);const sw=sway(l,1.3);
 return t=>{sw(t);const u=back(36.35,37.05,t,.7);at(l,-.12,-3.0*(1-u),-.75,.08);const y=-1.25*(1-back(36.95,37.4,t,1.5));at(b,.05,.34+y-3*(1-u),-.35,.08);b.rotation.z=.05*Math.sin((t-37.3)*9)*Math.exp(-Math.max(0,t-37.3)*2.5);walk(r,t,[[36.6,-1.0,1.6,.8],[37.2,-.72,1.0,.6],[38.2,-.72,1.0,.6],[38.6,-.62,1.15,.95]],0,.1,.28);
  const bk=[[36.7,1.5,1.9,-1.0],[37.35,1.0,1.45,-.7],[37.6,1.0,1.45,-.7],[37.9,1.0,1.45,2.0],[39.1,3.6,2.3,1.5]];walk(by,t,bk,0,.11,.27);const cs=kf(t,[[36.7,1.6,1.8],[37.35,.97,1.45],[37.8,.97,1.45],[39.1,3.4,2.25]]);cg.position.set(cs[0],0,cs[1]);const ro=clamp((t-37.8)/1.3);at(c3,cs[0]+.15-(t>37.85?.12:0),.2,cs[1]+.62,0);c3.rotation.set(PI/2,0,-ro*11-(t-37)*.0)}});

// ---------- 23: morning, three tasks
const Y0=GX+27;
const marker=n=>{const c=cnv(256,256),x=c.getContext('2d');x.fillStyle='#c9a04c';x.fillRect(0,0,256,256);x.strokeStyle='#5d2a1c';x.lineWidth=8;x.beginPath();x.arc(128,128,112,0,7);x.stroke();x.fillStyle='#4a1f12';x.font='700 160px NSL';x.textAlign='center';x.fillText(n,128,184);const t=new THREE.CanvasTexture(c);t.colorSpace='srgb';const m=std('#d9a94e',.28,1),f=new THREE.MeshStandardMaterial({map:t,roughness:.38,metalness:.55});const o=mesh(new THREE.CylinderGeometry(.35,.37,.16,72),[m,f,m]);o.rotation.y=PI/2;return grp(o)};
S('O',Y0,GZ,38.3,43,g=>{const d=pap('deed',2.3,{curl:[.05,.12,.04,.08]}),ms=['1','2','3'].map(marker),r=ram(.8);g.add(d,...ms,r);
 return t=>{const u=eo(38.5,39.4,t);at(d,-.1-(1-u)*2.4,.0,-1.35,.12+.4*(1-u));curl(d,1+.15*wob(t,1,.8));ms.forEach((m,i)=>{const T0=39.36+i*.17,e=eo(T0-.75,T0,t),b=t-T0,tl=b<0?1:Math.max(0,1-Math.pow(b/.2,2)),dx=3.6*(1-e),bb=b-.2,k=PI/2*tl+(bb>0?.09*Math.abs(Math.sin(bb*17))*Math.exp(-bb*8):0);at(m,-.86+i*.86+dx,.08+.28*Math.sin(k),1.1-.2*tl);m.rotation.x=k;m.children[0].rotation.y=PI/2-dx/.36;m.visible=t>T0-.75});walk(r,t,[[38.7,2.4,-.3,-.9],[39.35,.98,-.15,-.35]],0,.12,.25);r.position.y+=jump(t,40.0,.32,.14)}});

// ---------- 24,25,26: one phone, three screens
S('P',Y0+4.3,GZ,39.9,49,g=>{const ph=K.phone(s$('menu0'));const scr=ph.children[1],mt=scr.material,c=copyC(s$('menu0').c),q=c.getContext('2d');const tx=new THREE.CanvasTexture(c);tx.colorSpace='srgb';tx.anisotropy=4;mt.map=mt.emissiveMap=tx;let last='';const d=pap('deed',2.2,{curl:[.02,.1,.02,.1]}),f=K.caseFile({thread:true}),r=ram(.8);const pg=grp(ph);g.add(pg,d,f,r);
 return(t,fr)=>{if(fr){const key=t<41.3?'a':t<42.0?'b'+t.toFixed(2):t<43.1?'c':t<45.4?'d'+t.toFixed(2):t<46.6?'e'+t.toFixed(2):'f';if(key!==last){last=key;const w=900,h=1900,sl=sm(43.32,43.75,t);q.globalAlpha=1;q.drawImage(s$('menu0').c,0,0);q.globalAlpha=ss(41.35,41.8,t);q.drawImage(s$('menu').c,0,0);q.globalAlpha=1;const rp=clamp((t-43.08)/.35);if(rp>0&&rp<1){q.fillStyle=`rgba(185,138,53,${.45*(1-rp)})`;q.beginPath();q.arc(450,1045,60+rp*330,0,7);q.fill()}if(sl>0){const x=w*(1-sl);q.fillStyle=`rgba(30,14,6,${.35*sl})`;q.fillRect(0,0,w,h);q.save();q.shadowColor='rgba(0,0,0,.4)';q.shadowBlur=40;q.drawImage(s$('status').c,x,0);q.restore();const pd=ss(45.75,46.15,t);if(pd>0){q.globalAlpha=pd;q.drawImage(s$('pend').c,0,0);q.globalAlpha=1;const g2=.5+.5*Math.sin((t-46.1)*7);q.strokeStyle=`rgba(255,190,90,${.8*g2*(1-ss(46.5,46.6,t))})`;q.lineWidth=14;q.beginPath();q.roundRect(100,1050,700,310,40);q.stroke()}}tx.needsUpdate=true}}
  const u=eo(40.0,40.85,t),m=sm(45.4,46.15,t);const tap=.035*Math.exp(-Math.max(0,t-43.08)*9)*(t>43.08?1:0);pg.position.set(-.03-.42*m,.0+.03*m+(1-u)*.5-tap+.012*(1+Math.sin(t*1.7)),.18+.62*m+(1-u)*3.2);pg.rotation.set(.0-tap*.4+.05*m,.06-.13*sm(43.3,43.9,t)+.15*m+(1-u)*.5,.008*Math.sin(t*1.3));
  at(d,1.75+1.4*sm(43.2,44,t),0,-.75,-.3);curl(d,1+.2*wob(t,4,.8));walk(r,t,[[43.3,-2.5,-1.1,.9],[44.05,-1.2,-.55,.5],[45.3,-1.2,-.55,.5],[45.95,-2.6,-.9,-.6]],0,.12,.26);r.visible=t>43&&t<46;const v=eo(45.45,46.3,t);at(f,.52+(1-v)*3.4,0,-1.45,-.12-.5*(1-v),.76);f.visible=t>45.4}});

// ---------- 27: a copy of the deed
S('Q',Y0+8.7,GZ,46.8,51,g=>{const a=pap('deed',2.3,{curl:[.04,.1,.03,.06]}),b=pap('copy',2.3,{curl:[.03,.14,.05,.12]}),pn=grp(K.pen()),pr=grp(pn);g.add(a,b,pr);
 return t=>{const u=eo(47.2,48.0,t),v=back(48.05,48.85,t,.5);at(a,-.42-(1-u)*2.2,0,-.55,.08+.3*(1-u));at(b,lerp(-.38,.42,v),.03+.45*Math.sin(clamp(v)*PI)*.9+.02*v,lerp(-.5,.95,v),lerp(.08,-.1,v));b.visible=t>48.02;b.rotation.z=-.18*Math.sin(clamp(v)*PI);curl(b,1+2*Math.sin(clamp(v)*PI)+.2*wob(t,2,.9));const ro=eo(48.2,49.2,t);pr.position.set(-1.3,.1,3.5-.75*ro);pr.rotation.y=.3;pn.rotation.x=-ro*7}});

// ---------- 28: ask at the Tahasil
S('R',Y0+15.4,GZ-1,48.6,52.6,g=>{const G=mesh(new THREE.PlaneGeometry(13,44),K.pbr('red_laterite_soil_stones',4.4,15,{color:'#e2a07c',transparent:true}));const al=cnv(256,256),x=al.getContext('2d'),q=x.createLinearGradient(0,0,256,0);[[0,'#000'],[.2,'#fff'],[.8,'#fff'],[1,'#000']].forEach(a=>q.addColorStop(...a));x.fillStyle=q;x.fillRect(0,0,256,256);const at_=new THREE.CanvasTexture(al);G.material.alphaMap=at_;G.rotation.x=-PI/2;G.position.y=.012;G.castShadow=false;G.renderOrder=1;const of=K.office('ତହସିଲ','TAHASIL OFFICE',{hot:false,col:'#f4e3bf'});const ps=[at(K.palm(2.6,2),-2.4,0,-2.4,1),at(K.palm(2.35,5),2.5,0,-2.6,2),at(K.palm(1.5,8),2.25,0,-.5,.5)];const pg=grp(...ps);const sh=grp();for(let i=0;i<7;i++)sh.add(at(K.model('shrub_02',.8+i%3*.25,'y'),[-1.9,-1.5,1.75,2.1,-2.6,2.9,1.35][i],0,[-.1,.35,-.2,1.3,1.0,-1.2,.2][i],i,.62));const r=ram(.72),p=pap('copy',.42);g.add(G,at(of,0,0,-1,.08,1.15),pg,sh,r,p);const sw=sway(pg,1.4);
 const bm=new THREE.MeshBasicMaterial({color:'#5a3a24',side:THREE.DoubleSide,fog:false});const birds=[0,1,2,3,4].map(i=>{const w=()=>{const e=new THREE.BufferGeometry();e.setAttribute('position',new THREE.Float32BufferAttribute([0,0,.05,0,0,-.05,.26,0,-.03],3));return new THREE.Mesh(e,bm)};const a=w(),b=w();b.scale.x=-1;const o=grp(a,b);o.userData=[a,b];g.add(o);return o});
 return t=>{G.material.opacity=ss(48.75,49.25,t)*(1-ss(50.95,51.4,t));sw(t);sh.children.forEach((s,i)=>{s.rotation.z=.03*Math.sin(t*2.2+i)});walk(r,t,[[48.9,-.95,4.6,2.7],[50.7,-.42,2.3,PI-.35]],.012,.09,.3);const c=r.position;p.position.set(c.x+.3,c.y+.5+.015*Math.sin(t*3),c.z-.16);p.rotation.set(1.1,.2,0);birds.forEach((o,i)=>{o.position.set(-3.4+(t-49)*1.05-i*.42+(i%2)*.2,4.15+.18*Math.sin(t*1.1+i)+(i%3)*.17,-7-i*.4);o.rotation.y=.4;const f=.55*Math.sin(t*13+i*1.9);o.userData[0].rotation.z=f;o.userData[1].rotation.z=-f})}});

// ---------- 29: case closed
S('T',Y0+21,GZ,50.6,54.4,g=>{const f=K.caseFile({thread:true});const cv=f.userData.cover,lv=live('cov',2.5,{curl:[0,.01,.01,0],wave:.004});lv.position.copy(cv.position);f.remove(cv);f.add(lv);at(f,0,0,-.25,.05,.86);const tb=tubes(f),kn=knot(f);const lo=K.tube([[-1.6,.03,1.2],[-1.35,.03,1.75],[-.8,.03,1.55],[-.5,.03,2.0],[.1,.03,2.15],[.45,.03,1.85],[.15,.03,1.75],[.35,.03,2.25],[1.1,.03,2.05],[1.75,.03,1.55]],.03);const s=K.stamper(1.6);g.add(f,lo,s);
 return(t,fr)=>{const T0=51.8;if(fr)lv.show(t>=T0?'s':'0',t>=T0?[['done',1]]:[]);tb.forEach((o,i)=>{const a=i<4?51.12+(i%2)*.06:50.9;drawTube(o,1-sm(a,a+.42,t))});const k=1-sm(50.92,51.12,t);kn.visible=k>.02;kn.scale.set(1.3*Math.max(.01,k),.8*Math.max(.01,k),Math.max(.01,k));const v=eo(51.1,51.8,t);drawTube(lo,v);lo.position.set(.04*wob(t,3),0,-.4*(1-v));strike(s,t,T0,[0,.35,.3],.2,{from:[2.9,4.6,-.6],hov:1.3,lift:.08})}});

// ---------- 30: his own name, and this time it stays
S('U',Y0+25.1,GZ,51.5,57.4,g=>{const p=live('fblank',2.5,{curl:[.05,.14,.04,.1]}),r=ram(.72);const R=rng(6),fl=[...Array(700)].map(()=>[R(),R(),R(),R(),R()]);const im=new THREE.InstancedMesh(new THREE.PlaneGeometry(1,1),std('#f0bc55',.25,1,{side:THREE.DoubleSide,emissive:'#e09a28',emissiveIntensity:1.2}),fl.length);im.frustumCulled=false;g.add(p,r,im);const o=new THREE.Object3D();
 return(t,fr)=>{const u=sm(53.0,54.15,t),px=395+u*560;if(fr)p.show(u.toFixed(3),u>0?[['fgold',1,q=>q.rect(0,0,u>=1?1200:px,1680)]]:[]);const e=eo(51.9,52.75,t);at(p,.05,.35*(1-e),.15-(1-e)*3.4,.04-.3*(1-e));curl(p,1+1.5*(1-e)+.18*wob(t,2,.8));walk(r,t,[[52.6,-1.8,2.4,.9],[53.4,-.5,1.55,.35]],.03,.12,.27);r.position.y+=jump(t,54.2,.36,.24)+jump(t,54.62,.28,.1);
  fl.forEach((f,i)=>{const tr=53.0+f[0]*1.15,q=t-tr;const pos=spot(p,395+f[0]*540,690+f[1]*140,.03);const L=1+f[2]*1.6;if(q<0||q>L)o.scale.setScalar(0);else{const a=f[3]*6.3;o.position.set(pos[0]+Math.sin(a+q*2)*.18*q+(f[4]-.5)*.5*q,pos[1]+.55*q*(.4+f[2]),pos[2]+Math.cos(a+q)*.14*q+.05*q);o.rotation.set(a+q*5,a+q*4,q*3);const s=.027*(.35+f[4])*Math.sin(Math.min(1,q/L)*PI);o.scale.set(s,s,1)}o.updateMatrix();im.setMatrixAt(i,o.matrix)});im.instanceMatrix.needsUpdate=true}});

// ---------- 31: not at loan time
S('V',Y0+29.3,GZ,54.3,58.4,g=>{const p=pap('loan',2.6,{curl:[.1,.25,.08,.2]}),w=watch(1.0);g.add(bl(3.8,6.6,'#2f2622'),p,w);return t=>{at(p,0,T,-.1,.13+.02*(t-55.8));curl(p,1+.3*wob(t,3,1.2));at(w,.6,T,1.5,.3+.05*Math.sin((t-55)*3));w.tick(Math.min(t,55.95),3)}});

// ---------- 32: check the patta right after registry
S('X',Y0+33.5,GZ,55.4,61,g=>{const p=pap('fgold',2.45,{curl:[.03,.1,.03,.1]}),d=pap('deed',2.3,{curl:[.05,.05,.03,.03]});const m=K.magnifier(p,0,0,{R:.8,zoom:1.38,rot:-1.0});p.add(m);g.add(d,p);
 return t=>{const u=eo(55.8,56.55,t),v=eo(55.9,56.75,t);at(d,-.5-(1-u)*1.2,0,-1.2,.12);at(p,.15,.12,1.0+(1-v)*2.6,-.04-.3*(1-v));curl(p,1+(1-v)+.12*wob(t,2,.8));const [x,z,y]=kf(t,[[56.2,2.6,-2.4,1.3],[57.25,.02,-.17,.38],[58.95,.24,-.16,.38],[59.8,-3.2,.6,1.0]]);setLens(m,p,x+wob(t,3)*.025,z+wob(t,5)*.02,.8,1.38,y);m.children[0].rotation.z=.03*wob(t,6)}});

// ---------- 33: save
S('Y',Y0+37.9,GZ,58.2,63.6,g=>{const s=new THREE.Shape(),w=.36,h=1.35;s.moveTo(-w,h/2);s.lineTo(w,h/2);s.lineTo(w,-h/2);s.lineTo(0,-h/2+.42);s.lineTo(-w,-h/2);s.closePath();const r=mesh(new THREE.ExtrudeGeometry(s,{depth:.025,bevelEnabled:true,bevelSize:.012,bevelThickness:.012,bevelSegments:3}),new THREE.MeshPhysicalMaterial({color:'#8a1c12',roughness:.42,sheen:1,sheenColor:new THREE.Color('#ff9a70'),sheenRoughness:.4}));r.rotation.x=-PI/2;const rg=grp(r);const p=pap('fgold',2.2,{curl:[0,.1,0,.08]}),f=K.caseFile({t:.2,flat:1}),rr=ram(.62);g.add(at(f,0,0,0,.06,.95),p,rg,rr);
 return t=>{const y=drop(t,59.3,3.6,.6);at(p,0,.27+y,.02,.06+.2*clamp(y/3));curl(p,1+2*clamp(y/3)+.2*wob(t,2,.8));const u=clamp((t-60.35)/.62),e=1-Math.pow(1-u,3),b=t-60.97;at(rg,.62,.36+.5*(1-e),lerp(-3.6,.98,e)+(b>0?.05*Math.sin(b*15)*Math.exp(-b*6):0),-.06);rg.rotation.x=-.12*(1-e)+(b>0?.03*Math.sin(b*12)*Math.exp(-b*5):0)+.006*wob(t,3,.8);walk(rr,t,[[60.6,-2.2,2.7,.9],[61.3,-.95,2.2,.45]],0,.11,.25);rr.position.y+=jump(t,61.5,.3,.12)}});
W.Z=[Y0+44,GZ];
