// World 1: the sky over the ship, and the bow
import {THREE,obj,V3,rng,lerp,clamp,ss,Bag,glow,mat,holdIn,reach,wpos,tr} from './kit.js';import {phys} from './dolls.js';import {ROSE,JACK,curls,P9} from './cast.js';
import {halo,sunD,clouds,canvasTex,plane,at,put,sheet,stroke} from './common.js';import {titanic,deckY,hb} from './ship.js';import {sea} from './sea.js';import {coat} from './inlay.js';
import {GOLDEN,BOW,POR,YD} from './board.js';import {TK,ez,out3,mk,lin,zoomKeys,win,inst,petalG,words,drawW,layout} from './flow.js';
export const SC=.27,DZ=31,DY=18.75,END=40.18;                                   // aerial scale; the glass dome on her deck
const m2=p=>p.map(x=>x*SC),mk2=K=>K.map(([t,p,l,f,r])=>[t,m2(p),m2(l),f,r]);
// ---- the flight in ship metres. RISE: out of the dome (t<0 = the last second of the film). APEX: the words. DIVE: to the bow
export const HY=DY-10.5;                                                        // height of the hall floor in ship metres
const FL=[0,HY+.6,DZ],apR=[36,233,-620],apL=[0,0,-200];
export const RISE=zoomKeys({t:-.97,A:FL,r:[0,8.45,-2.2],l:[0,HY+.6,DZ-.36],f:47,dw:e=>ss(.30,1.02,e),lk:(k,e)=>Math.pow(k,2.2)},{t:.62,A:[0,0,DZ],r:apR,l:apL,f:50},26,u=>ez(Math.pow(u,.86)));
const Y1=YD(126),PA=[-.25,Y1+1.35,127.55],C1={p:[.1,Y1+2.25,124.9],l:[.1,YD(128)+.72,130.6],f:52};
const DIVE=zoomKeys({t:1.86,A:PA,r:[34.4-PA[0],229-PA[1],-572-PA[2]],l:[0,1,-186],f:50},{t:2.62,A:PA,r:C1.p.map((x,i)=>x-PA[i]),l:C1.l,f:52},20,u=>u*u*(3-2*u));
export const aer=(id,from,to,tm)=>TK(id,from,to,[[from,GOLDEN]],mk2([...RISE,[1.25,[35.1,231,-581],[0,.5,-193],50],...DIVE]),s=>{
 // foam: her own wake writes the two words (value in green = the moment it is written)
 const rect=[0,-34,120,150],q=13,W=rect[2]*q,H=rect[3]*q,ft=canvasTex(W,H,(g,w,h)=>{g.fillStyle='#000';g.fillRect(0,0,w,h);g.translate(w/2,h/2);g.rotate(Math.PI);g.translate(-w/2,-h/2);const Z=z=>h-(z-(rect[1]-rect[3]/2))*q,X=x=>w/2-(x-rect[0])*q; // canvas y runs from the ship to the camera
   g.lineCap='round';const st=-36.6;for(const sd of[-1,1])for(const[a,b,lw,e,ze]of[[3.4,21,2.6,.95,-44],[3.0,17,1.6,.8,-36],[1.8,8,2.2,.75,-52]]){const G=g.createLinearGradient(0,Z(36),0,Z(ze));G.addColorStop(0,`rgba(255,0,0,${e})`);G.addColorStop(.35,`rgba(255,0,0,${e*.55})`);G.addColorStop(1,'rgba(255,0,0,0)');g.strokeStyle=G;g.lineWidth=lw*q;g.beginPath();g.moveTo(X(0),Z(36.8));g.quadraticCurveTo(X(sd*a*1.5),Z(24),X(sd*b),Z(ze));g.stroke()}
   const G=g.createLinearGradient(0,Z(st),0,Z(-52));G.addColorStop(0,'rgb(255,0,0)');G.addColorStop(1,'rgb(120,0,0)');g.strokeStyle=G;g.lineWidth=3*q;g.beginPath();g.moveTo(X(0),Z(st+1));g.lineTo(X(0),Z(-50));g.stroke();
   for(const[str,cx,z,sz,sy,a,b]of[['Ankichi',4.4,-68,42,1.75,.10,.50],['mun',7,-92.5,24,1.5,.55,.90]]){const c=document.createElement('canvas');c.width=w;c.height=h;const k=c.getContext('2d');k.translate(X(cx),Z(z));k.scale(1,sy);k.font='100px Hotel';const z1=sz*q/k.measureText(str).width*100;k.font=`${z1}px Hotel`;k.textAlign='center';const wd=k.measureText(str).width;const gr=k.createLinearGradient(-wd/2,0,wd/2,0);gr.addColorStop(0,`rgb(255,${a*255|0},0)`);gr.addColorStop(1,`rgb(255,${b*255|0},0)`);k.strokeStyle='#000';k.lineWidth=2.2*q;k.lineJoin='round';k.strokeText(str,0,0);k.fillStyle=gr;k.fillText(str,0,0);k.strokeStyle=gr;k.lineWidth=.35*q;k.strokeText(str,0,0);g.drawImage(c,0,0)}},0);
 const S=sea(s,{cell:.62,rough:1.05,deep:'#1b5872',sun:[.18,.20,.95],sunC:'#ffc070',sunP:3.6,foam:ft,rect,lod:200});
 const sh=titanic({dome:0});sh.scale.setScalar(SC);s.add(sh);
 sunD(s,60,36,330,17,'#fff0c0',2.2);halo(s,60,36,326,140,'#ffb060',.75);clouds(s,[[120,44,300,17],[-70,40,320,22],[-150,54,290,18],[14,66,340,12],[-34,78,300,10],[150,80,280,13]],{});
 // the dome in her deck: while we leave, the hall is seen in it; later it is only a warm window
 const D=new THREE.Mesh(new THREE.CircleGeometry(3.75,48),win('void main(){vec3 w=vec3(1.5,1.12,.62);gl_FragColor=vec4(mix(w,G(vec2(0.)),on*(1.-smoothstep(.62,.95,gu))),1.);}'));D.rotation.x=-Math.PI/2;D.position.set(0,DY+.22,DZ);sh.add(D);sh.add(domeRing(0,DY,DZ));
 // roses' petals and puffs of cloud on the way up and down
 inst(s,petalG,new THREE.MeshStandardMaterial({side:2,roughness:.7,emissive:'#7a1024',emissiveIntensity:.35}),['#d8203c','#b3142e','#ef5a6c','#f6c9c4'],150,(i,t,O,R)=>{const k=clamp((t+.86)/1.9);if(t>1.5)return false;const d=Math.exp(lerp(2.3,5.1,R[0])),a=R[1]*6.283+t*.5;const f=d/60;O.position.set((Math.cos(a)*(.12+.42*R[2])*d)*SC,(HY+8+d*.80+Math.sin(t*2+i)*d*.02)*SC,(DZ-d*(.42+.5*R[3])*d/ (d+20)+Math.sin(a)*.3*d)*SC);O.rotation.set(R[3]*6+t*2.2,R[4]*6+t*1.4,R[5]*6);O.scale.setScalar(d*.013*SC*(1-ss(1.0,1.5,t)))});
 const cl=clouds(s,[[-52,30,-28,6.5],[60,34,-18,7.5],[-40,43,18,5.5],[78,24,34,7]],{c:'#fff1dc',c2:'#f0b8a0',seed:9});cl.material.transparent=true;cl.material.opacity=.92;
 return t=>{S.userData.U.rv.value=lin(t,[[.66,.05],[.70,.10],[1.42,.50],[1.60,.54],[1.90,.92],[1.92,9]]);cl.position.x=t*1.2}
},{tm,upv:[0,1,0]});
// white-and-gold frame of the dome with its ribs, in ship metres
export const domeRing=(x,y,z,R=3.75)=>{const b=new Bag(4,mat({roughness:.5}));for(let i=0;i<56;i++){const a=i/56*6.2832;b.add(x+Math.cos(a)*(R+.14),y,z+Math.sin(a)*(R+.14),.36,.5,.46,i%2?'#f4ead2':'#fff6e2',{ry:-a});b.add(x+Math.cos(a)*(R-.06),y+.1,z+Math.sin(a)*(R-.06),.12,.3,.46,'#e3b455',{ry:-a})}return b.build()};
// ---------- the bow
export const C2={p:[-1.62,YD(133)+1.40,137.15],l:[.18,YD(131)+1.98,131],f:48};
const bz=130.1,rz=131.7;
export const bow=TK('bow',1.7,7.8,[[1.7,GOLDEN],[2.4,BOW],[6.4,BOW],[7.6,{...BOW,sky:{...BOW.sky,top:'#3a4a8c',mid:'#c07a80',low:'#e0a078'}}]],[...DIVE.filter(k=>k[0]>1.6),
  [3.0,[.06,C1.p[1]-.03,124.98],C1.l,51.5],[3.46,[.0,C1.p[1]-.04,125.1],[.09,C1.l[1]+.03,130.6],51],
  [3.80,[-1.15,Y1+2.42,126.8],[0,YD(130)+1.6,130.7],52],[4.08,[-2.75,YD(131)+2.2,131.1],[0,YD(130)+1.75,130.9],53],[4.36,[-2.75,YD(133)+1.85,135.0],[.02,YD(131)+1.8,131],51],[4.70,[-1.95,YD(133)+1.55,136.9],[.12,C2.l[1],131],49],
  [5.6,C2.p,C2.l,48],[6.7,[-1.46,C2.p[1]-.06,137.1],[.2,C2.l[1]+.03,131],47.6],[7.6,[-1.05,C2.p[1]-.12,136.7],[.3,C2.l[1]+.10,131],46]],s=>{
 sea(s,{cell:.5,rough:1,deep:'#1f5f80',sun:[.1,.12,1],sunC:'#ffc880',sunP:5,lod:46});const sh=titanic({from:-70,bow:1,name:1});s.add(sh);
 sunD(s,-84,74,520,24,'#fff2c8',2.1);halo(s,-84,74,515,180,'#ffba6c',.7);clouds(s,[[-190,30,470,34],[170,40,480,44],[60,150,500,28],[210,170,470,30],[-150,190,500,26]],{c:'#ffe8cc',c2:'#ee9f8c'});
 clouds(s,[[-150,46,-260,30],[130,30,-280,34],[-40,130,-330,24]],{c:'#ffe8cc',c2:'#ee9f8c',seed:7});
 // her: at the rail, then turning with the camera to face the wind
 const a=P9(s,ROSE,0,YD(bz)+.12,bz,Math.PI);const hs={a:.5,W:[1,.12,-.1],w:.16};curls(a,{st:t=>{const u=ss(3.6,4.5,t);return{a:.5+.1*u,W:[lerp(1,-.5,u),.12,lerp(-.1,-1,u)],w:.16}}});
 const b=P9(s,JACK,.8,0,127.6,Math.PI-.5,.98);
 const pen=obj(b=>{b.add(0,0,0,.026,.2,.026,'#c98a3c');b.add(0,-.12,0,.018,.05,.018,'#2a2a2e')}),H=holdIn(b,0,pen,[.02,-.05,.07],[.9,0,-.5]);
 // the page: her picture comes up under his hand, then the two words in his writing
 const w=.66,h=w*1.567,g=new THREE.Group();s.add(g);g.add(obj(b=>{b.add(0,0,-.03*w,1.1*w,h+.1*w,.045*w,'#8a5a34');b.add(0,h*.54,0,.27*w,.05*w,.06*w,'#c9a25e')}));put(g,C1,322,1190,2.9);g.rotateX(-.10);g.rotateY(.20);
 const cap=coat(w,.3*w,[['Chhabi tara',.145*w,0,0,.9*w,'#6a1f34']],{font:'Aurore',wear:.05}),PM=new THREE.MeshStandardMaterial({map:POR,side:2,roughness:.95,emissive:'#fff',emissiveMap:POR,emissiveIntensity:.22}),PU={dr:{value:0},cp:{value:cap},rv:{value:0}};PM.onBeforeCompile=q=>{Object.assign(q.uniforms,PU);q.fragmentShader='uniform float dr,rv;uniform sampler2D cp;float hh(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}float nn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1,0)),f.x),mix(hh(i+vec2(0,1)),hh(i+vec2(1,1)),f.x),f.y);}\n'+q.fragmentShader.replace('#include <map_fragment>',`vec3 im=texture2D(map,vMapUv).rgb,pa=vec3(.90,.86,.78);float d2=dot(vMapUv,vec2(.5,.86)),ha=nn(vec2((vMapUv.x+vMapUv.y)*70.,(vMapUv.x-vMapUv.y)*5.));float o=1.36-d2+ha*.34,ln=smoothstep(o-.02,o-.30,1.9-dr*1.75),cl=smoothstep(o+.25,o-.1,2.45-dr*1.75);float gy=dot(im,vec3(.3,.6,.1));vec3 pn=mix(vec3(.20,.14,.12),pa,smoothstep(.03,.62,gy));vec3 K=mix(pa,mix(pn,im,1.-cl*0.-step(cl,0.)*1.),1.);ln=1.-smoothstep(o-.30,o,1.9-dr*1.9+.0);cl=1.-smoothstep(o-.30,o,2.35-dr*1.9);K=mix(pa,mix(pn,im,cl),ln);vec2 cu=vec2(vMapUv.x,((vMapUv.y-.5)*1.567+.655)/.3+.5);if(cu.y>0.&&cu.y<1.){vec4 c=texture2D(cp,cu);K=mix(K,c.rgb,c.a*(1.-smoothstep(rv-.02,rv,cu.x)));}diffuseColor.rgb=K;`).replace('#include <emissivemap_fragment>','totalEmissiveRadiance*=diffuseColor.rgb;')};
 plane(g,w,h,PM,0,0,.004);const wl=x=>{g.updateWorldMatrix(true,false);return g.localToWorld(V3(x,-.655*w+.03,.03))};
 // the brush, always pointing at the wet end of the stroke
 const br=obj(b=>{b.add(0,.1,0,.045,.62,.045,'#a8683a');b.add(0,.44,0,.07,.12,.07,'#e0b45a');for(let i=0;i<4;i++)b.add(0,.53+i*.05,0,.085-.014*i,.055,.085-.014*i,['#7a2030','#c8243c','#e23b48','#f0565a'][i%4])});s.add(br);
 const SD=15,ST_=[[[[-120,420],[200,360],[520,392],[830,346],[1200,384]],206,['#b81f3c','#d8344a','#e8564a'],3,4.12,5.34],[[[-120,612],[260,566],[560,606],[860,556],[1200,600]],186,['#ef8a2e','#f7ac3e','#ffc95a'],5,5.40,6.44],[[[-120,800],[240,768],[560,806],[840,752],[1200,790]],128,['#2456a8','#3f82c8','#6fb3dc'],7,6.50,7.10]].map(([P,wd,c,sd,t0,t1])=>{const y0=Math.min(...P.map(p=>p[1]))-wd*.8,hh=Math.max(...P.map(p=>p[1]))-y0+wd*.8,m=sheet(s,C2,SD,[-120,y0,1320,hh],g=>stroke(g,P,wd,c,sd,{n:60}),{res:1}),U={rv:{value:0}};m.material.onBeforeCompile=q=>{Object.assign(q.uniforms,U);q.fragmentShader='uniform float rv;float hq(float p){return fract(sin(p*91.7)*4375.5);}\n'+q.fragmentShader.replace('#include <alphamap_fragment>','float bq=floor(vMapUv.y*46.);diffuseColor.a*=1.-smoothstep(rv-.012,rv,vMapUv.x+.07*hq(bq)+.03*sin(vMapUv.y*7.));')};const cv=new THREE.CatmullRomCurve3(P.map(([x,y])=>V3(x,y,0)));return{m,U,cv,t0,t1}});
 words(s,C2,SD-.2,[{w:[['Hate',4.12],['ranga',4.82]],y:425,size:182,font:'Kaush',cx:535,max:850},{w:[['tuli',5.44],['dhari',6.04]],y:640,size:186,font:'Kaush',cx:520,max:780}],(g,o)=>{g.shadowColor='rgba(80,20,30,.45)';g.shadowBlur=20;drawW(g,o,'#fff6e2');g.shadowBlur=0;drawW(g,o,'#fff6e2')},{dur:.42,up:1.05,dn:.55});
 const fill=new THREE.PointLight('#ffe2c4',0,9,1.3);fill.position.set(-1.3,YD(133)+2.5,135.6);s.add(fill);
 // gulls
 inst(s,new THREE.BoxGeometry(1,1,1),mat({color:'#fff',roughness:.9}),['#ffffff','#f2f0ee','#e8e6ea'],7*3,(i,t,O,R)=>{const n=i/3|0,p=i%3,x=(n*37%11-5)*2.2+Math.sin(t*.5+n)*2-1.5,y=YD(130)+3.6+(n*53%7)*.9+Math.sin(t*1.1+n*2)*.4,z=116-(n*29%9)*3.4+t*1.6,f=Math.sin(t*7+n*1.7)*.55;if(t<4)return false;O.position.set(x,y,z);if(!p)O.scale.set(.16,.13,.62);else{const q=p===1?-1:1;O.rotation.z=q*f;O.position.x+=q*.42*Math.cos(f);O.position.y+=.42*Math.sin(f)*1;O.scale.set(.78,.04,.24)}});
 return(t,cam)=>{const u=ss(3.55,4.42,t),yS=lerp(YD(bz)+.12,YD(rz)+.30,ss(3.9,4.35,t)),zS=lerp(bz,rz,ss(3.75,4.4,t));
  a.position.set(lerp(0,-.06,u),yS,zS);a.rotation.y=lerp(-Math.PI,-.05,u);const arm=ss(3.95,4.45,t),fl=Math.sin(t*2.1)*.05;
  const sp=ST_.find(q=>t<q.t1+.05)||ST_[2],pu=clamp((t-sp.t0)/(sp.t1-sp.t0)),fr=sp.cv.getPoint(clamp((lerp(-.02,1.03,pu)*1320)/1320));
  a.userData.pose(t,{face:t<4.05?'smile':t<4.75?'happy':t<6?'smile':'happy',armL:[.12,lerp(.35,1.5,arm)+fl,.1],armR:[.12,lerp(.35,1.62,arm)+fl,.05],tilt:lerp(.08,.06,u)+.03*Math.sin(t*1.7),wind:lerp(.7,1.15,u),headY:lerp(.02,-.12,u),headX:-.04*arm});
  // him: draws, then comes to hold her
  const wk=ss(3.36,4.24,t),bx=lerp(.80,.52,wk),bzz=lerp(127.62,rz-.36,wk);const P0=at(C1,835,1835,3.35).p;b.position.set(lerp(P0.x,.50,wk),lerp(P0.y,yS+.02,ss(4.0,4.4,t)),lerp(P0.z,rz-.40,wk));b.rotation.y=lerp(Math.PI-.5,Math.PI*2-.14,wk)-Math.PI*2*0;b.scale.setScalar(lerp(.98,1.06,wk));
  const dr=t<3.40;b.userData.pose(t,dr?{armL:[-.5,.05,1.0],armR:[-1.15,-.25,.55],face:t>3.05?'happy':'smile',headY:lerp(.18,-.12,ss(2.9,3.2,t)),headX:-.04,tilt:-.1,wind:.6}:wk<1?{walk:t*11,amp:.8*Math.sin(wk*Math.PI),face:'smile',wind:.6}:{armL:[-.8,.1,1.2],armR:[-.45,1.6,.05],headY:-.30,tilt:.12+.03*Math.sin(t*1.6),headX:.02,lean:.04,face:t<5.3?'smile':'happy',wind:.8});
  if(dr){const wr=lin(t,[[2.0,0],[2.92,.60],[3.08,.63],[3.38,1.02]]);PU.rv.value=wr;PU.dr.value=lin(t,[[1.9,0],[3.2,1]]);reach(b,0,wl((clamp(wr)-.5)*w*.86).add(V3(-.03,.05,-.10)),.96)}g.visible=t<4.25;H.visible=dr;
  // the brush follows the paint
  fill.intensity=7*ss(4.0,4.8,t);br.visible=t>4.0;if(br.visible){const tp=at(C2,clamp(fr.x,-60,1130),fr.y,SD-.4).p,hand=wpos(a.userData.hand[1],[0,-.05,0]);const lift=clamp((950-fr.y)/700);const tgt=V3(-.06+.95*lerp(.55,1,clamp(fr.x/1080)),yS+1.25+.55*lift,zS+.12);reach(a,1,tgt,arm);const hp=wpos(a.userData.hand[1],[0,-.4,0]),v=tp.clone().sub(hp).normalize();br.position.copy(hp).addScaledVector(v,-.05);br.scale.setScalar(.01+1.54*ss(4.02,4.34,t));v.x-=.34;v.y+=.10;v.normalize();br.quaternion.setFromUnitVectors(V3(0,1,0),v);if(wk>=1)reach(b,1,hp.clone().add(V3(-.10,-.06,-.12)),ss(4.4,4.7,t))}
  for(const q of ST_){const v=clamp((t-q.t0)/(q.t1-q.t0));q.U.rv.value=lerp(-.02,1.2,v);q.m.visible=t>q.t0}}
});
