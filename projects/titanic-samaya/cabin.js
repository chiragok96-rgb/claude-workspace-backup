// World 1b: her cabin. We drop in through the skylight while he draws her, then go into the drawing itself.
import {THREE,obj,V3,rng,lerp,clamp,ss,Bag,glow,mat,holdIn,reach} from './kit.js';import {phys} from './dolls.js';import {ROSE,JACK,curls,P9} from './cast.js';
import {halo,sunD,at,put} from './common.js';import {HALL} from './board.js';import {TK,ez,lin,win,inst} from './flow.js';import {CC,DROP,CE,ZS,sketch} from './w1.js';
export const PG={a:3.36,b:4.0};                                                  // the drawing takes colour and opens
const ROOMX={...HALL,sky:{...HALL.sky,top:'#e8a878',mid:'#ffcf96',low:'#ffe2b0'},sun:{...HALL.sun,dir:[-.5,.75,.75],power:1.5,at:()=>[0,1,.3]},look:{...HALL.look,bloom:.4,exposure:1.0}};ROOMX.fog=[ROOMX.fog[0],300,900];
// the page and the last camera, square on to it
const W=.565,page=(()=>{const o=new THREE.Object3D;put(o,CC,322,1112,2.85);o.rotateY(.10);o.rotateX(-.30);o.updateMatrixWorld();return o})();
const FC=(()=>{const c=new THREE.PerspectiveCamera(CC.f,9/16,.05,900),d=1.387*W/2/Math.tan(CC.f*Math.PI/360),l=page.localToWorld(V3(.02*W,.06*W,.004)),p=page.localToWorld(V3(.02*W,.06*W,.004+d));c.position.copy(p);c.lookAt(l);const up=V3(0,1,0).applyQuaternion(page.quaternion),x=V3(1,0,0).applyQuaternion(c.quaternion),y=V3(0,1,0).applyQuaternion(c.quaternion),r=Math.atan2(-up.dot(x),up.dot(y));c.rotateZ(r);c.updateMatrixWorld();return{p:p.toArray(),l:l.toArray(),r,d,M:c.projectionMatrix.clone().multiply(c.matrixWorldInverse)}})();
// from his shoulder into the paper: distance to the page shrinks evenly, like every other flight in the film
const PUSH=(()=>{const L=V3(...FC.l),a=V3(...CC.p).sub(L),b=V3(...FC.p).sub(L),da=a.length(),db=b.length(),q=new THREE.Quaternion().setFromUnitVectors(a.clone().normalize(),b.clone().normalize()),I=new THREE.Quaternion,o=[];a.normalize();for(let i=0;i<=16;i++){const u=i/16,e=ez(u),d=Math.exp(lerp(Math.log(da*.925),Math.log(db),e)),k=(da*.925-d)/(da*.925-db),v=a.clone().applyQuaternion(I.identity().slerp(q,e)).multiplyScalar(d).add(L);o.push([lerp(3.22,PG.b,u),v.toArray(),CC.l.map((c,j)=>lerp(c,FC.l[j],Math.pow(clamp(k),.85))),CC.f,FC.r*e])}return o})();
export const mkCabin=(o={})=>TK('cabin',o.from??1.8,4.1,[[o.from??1.8,ROOMX]],[...(o.drop||DROP),...PUSH],s=>{const more=o.more?.(s);
 const b=new Bag(4,mat({roughness:.7})),G=new Bag(5,glow());for(let x=-4;x<4;x+=.3)b.add(x,-.05,1,.29,.1,9,'#7a4a2c',{j:.08});b.add(0,-.12,1,9,.1,9.4,'#4a2a18');for(let i=0;i<9;i++)b.add(0,.012,.9,3.3-i*.3,.02+.004*i,3.0-i*.28,['#5e1a2a','#c9a25e','#6e2032','#6e2032','#6e2032','#c9a25e','#7a2638','#7a2638','#7a2638'][i]);
 // panelled wall with a round-topped window on the sea
 for(let x=-3.6;x<=3.6;x+=.2)for(let y=0;y<4.6;y+=.2){const in_=Math.abs(x)<1.02&&y>1.5&&(y<3||Math.hypot(x,y-3)<1.02);if(!in_)b.add(x,y+.1,-2.4,.2,.2,.12,y<1.2?'#e9ddc6':'#dfe7dc',{j:.018})}
 for(const q of[-1,1])for(let z=-2.2;z<5;z+=.4)for(let y=0;y<5;y+=.4)b.add(q*3.6,y+.2,z,.12,.4,.4,y<1.2?'#e9ddc6':'#dfe7dc',{j:.018});
 for(const q of[-1,1]){b.add(q*1.10,2.3,-2.3,.14,1.8,.2,'#d9a94e');b.add(q*1.75,1.55,-2.05,.95,.1,.1,'#d9a94e')}for(let i=0;i<=18;i++){const a=i/18*3.1416;b.add(Math.cos(a)*1.1,3+Math.sin(a)*1.1,-2.3,.2,.14,.2,'#d9a94e',{rz:a+1.571})}b.add(0,1.46,-2.25,2.4,.12,.3,'#d9a94e');b.add(0,2.7,-2.36,.06,2.6,.06,'#fff4e0');b.add(0,2.35,-2.36,2.1,.06,.06,'#fff4e0');b.add(0,4.35,-2.3,8,.1,.16,'#d9a94e');b.add(0,1.24,-2.32,8,.06,.1,'#d9a94e');
 inst(s,new THREE.BoxGeometry(1,1,1),mat({roughness:.7}),['#1f5a5c','#2a7274'],14,(i,t,O)=>{const q=i<7?-1:1,n=i%7;O.position.set(q*(1.38+n*.13)+Math.sin(t*1.6+n*.7)*.018*(7-n),2.25,-2.16+.05*(n%2));O.scale.set(.14,3.9,.12)},{shadow:true,j:.03});
 // rim of the skylight we came through
 for(const q of[-1,1]){b.add(q*2.42,CE,ZS,.24,.3,5.1,'#f4ead2');b.add(0,CE,ZS+q*2.52,5.1,.3,.24,'#f4ead2')}
 {const c=obj(q=>{for(const k of[-1,1]){q.add(k*5.05,CE,ZS,5,.24,14,'#f4ead8');q.add(0,CE,ZS+k*5.15,5.1,.24,5,'#f4ead8')}});c.castShadow=false;c.traverse(o=>o.castShadow=false);s.add(c)}
 // the sofa
 const v=new Bag(6,mat({roughness:.55})),VC='#24705c';v.add(0,.42,-1.25,2.7,.30,.95,VC,{j:.02});for(let i=0;i<14;i++){const x=-1.25+i*.193,h=.62+.30*Math.cos(x+.55);v.add(x,.60+h/2,-1.66,.19,h,.18,VC,{j:.05});v.add(x,.62+h,-1.66,.195,.06,.22,'#d9a94e')}for(let i=0;i<8;i++)v.add(-1.30-.035*i,.60+i*.075,-1.25,.24,.08,.9,VC,{j:.04});v.add(0,.25,-.79,2.76,.06,.06,'#d9a94e');for(const q of[-1,1])v.add(q*1.2,.12,-.95,.09,.24,.09,'#d9a94e');s.add(v.build());
 const cu=(x,y,z,c,rz)=>{const m=new THREE.Mesh(new THREE.SphereGeometry(1,24,16),phys({color:c,roughness:.7,clearcoat:.1}));m.scale.set(.30,.24,.14);m.position.set(x,y,z);m.rotation.z=rz;m.castShadow=true;s.add(m)};cu(-1.02,.92,-1.42,'#8c2338',.7);cu(-.80,.74,-1.22,'#f1dfc0',.25);
 b.add(1.75,.55,-1.7,.5,.06,.5,'#7a4a2a');b.add(1.75,.28,-1.7,.1,.5,.1,'#7a4a2a');for(let j=0;j<5;j++)G.add(1.75,1.0+j*.075,-1.7,.42-j*.045,.076,.42-j*.045,'#ffd894',{g:1.05});b.add(1.75,.76,-1.7,.12,.38,.12,'#d9a94e');halo(s,1.75,1.2,-1.4,1.1,'#ffb868',.3);const L=new THREE.PointLight('#ffc88a',5,7,1.4);L.position.set(1.5,2.1,-.3);s.add(L);const L2=new THREE.PointLight('#ffe2c4',7,7,1.3);L2.position.set(-.6,2.7,1.0);s.add(L2);s.add(b.build(),G.build(false));
 sunD(s,1.2,3.4,-28,1.5,'#fff0c0',1.5);s.add(obj(q=>{for(let i=0;i<40;i++)q.add(0,.4+i*.42,-30,40,.44,.2,new THREE.Color('#ffd79a').lerp(new THREE.Color('#c9808c'),Math.min(1,i/16)),{j:.006})},4,new THREE.MeshBasicMaterial({fog:false})));
 inst(s,new THREE.BoxGeometry(1,1,1),new THREE.MeshBasicMaterial({fog:false}),['#5a8ea6','#548aa4','#6397ac'],14*40,(k,t,O)=>{const i=k/40|0,j=k%40;O.position.set((j-20)*.5,1.1-i*.12+.05*Math.sin(t*2+i*1.3+j*.8),-26+i*.8);O.scale.set(.5,.1,.8)});
 inst(s,new THREE.BoxGeometry(1,1,1),new THREE.MeshBasicMaterial({fog:false}),['#ffe2a0','#fff0c4'],80,(k,t,O,R)=>{const i=k%14,f=Math.sin(t*(3+R[0]*4)+R[1]*6);if(f<-.2)return false;O.position.set(1.0+(R[2]-.5)*(1.4+i*.34),1.17-i*.12,-25.9+i*.8);O.scale.set(.5*f+.1,.06,.7)});
 s.add(obj(q=>q.add(0,-.55,-17,44,.1,28,'#5a8ea6'),4,new THREE.MeshBasicMaterial({fog:false})));
 // dust in the evening light
 inst(s,new THREE.BoxGeometry(1,1,1),new THREE.MeshBasicMaterial({transparent:true,opacity:.45,fog:false}),['#ffdf9c','#ffe9b8'],50,(i,t,O,R)=>{O.position.set((R[0]-.5)*3.6+Math.sin(t*.8+i)*.1,.8+R[1]*3+Math.sin(t*.6+i*2)*.08,-1.6+R[2]*4);O.rotation.set(t+i,t*.7+i,0);O.scale.setScalar(.005+.007*R[3])});
 const a=P9(s,ROSE,.80,.70,-1.05,0);a.rotation.order='ZYX';a.rotation.set(0,.05,1.20);curls(a,{st:{a:.10,W:[-.2,-1,.1],w:.02}});
 const J={x:.60,z:1.52,r:-1.42},j=P9(s,JACK,J.x,-.10,J.z,J.r,1.0);s.add(obj(q=>{q.add(J.x+.06,.35,J.z+.03,.56,.10,.56,'#6a3c20');for(const x of[-1,1])for(const z of[-1,1])q.add(J.x+.06+x*.2,.14,J.z+.03+z*.2,.07,.3,.07,'#5a3018')}));
 // the easel, his drawing, and over it the same picture alive
 const K=sketch(W,0),g=K.g;g.position.copy(page.position);g.quaternion.copy(page.quaternion);s.add(g);g.add(obj(q=>{q.add(0,-K.h*.545,.02,1.2*W,.03,.09,'#6a3c20');for(const x of[-1,1])q.add(x*W*.40,-K.h*.95,-.05,.034,K.h*.9,.034,'#6a3c20',{rz:x*.10})}));
 const al=new THREE.Mesh(new THREE.PlaneGeometry(W,K.h),win(`uniform mat4 F;float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
  void main(){vec4 c=F*vec4(vW,1.);vec2 q=c.xy/c.w*.5+.5;vec3 k=texture2D(g,clamp(q,.002,.998)).rgb;vec2 p=vec2(vU.x,vU.y*1.567);float w=n(p*5.)*.55+n(p*13.)*.28+n(p*44.)*.17,gr=n(p*230.);
   float d=length((p-vec2(.565,.585))*vec2(1.,.80))+(w-.5)*.34,e=mix(-.10,1.42,smoothstep(0.,.86,gu)),A=smoothstep(e+.04,e-.20,d)*on;
   vec2 o=max(-q,q-1.);float m=max(o.x*1.,o.y*1.6)+(w-.5)*.05+(gr-.5)*.02;A*=1.-smoothstep(.045,.060,m);
   float ed=smoothstep(e-.30,e-.05,d);k*=mix(vec3(1.),vec3(.80,.78,.84),ed*.6);k=mix(k,k*(.88+.20*gr),(1.-smoothstep(.55,1.,gu)));gl_FragColor=vec4(k,A);}`,{F:{value:FC.M}}));al.position.z=.006;al.renderOrder=3;g.add(al);
 const pen=obj(q=>{q.add(0,0,0,.017,.18,.017,'#2a2a2e')}),H=holdIn(j,1,pen,[.02,-.05,.07],[.9,0,.3]);
 return t=>{const wr=lin(t,[[2.0,0],[2.92,.60],[3.08,.63],[3.34,1.02]]),off=ss(3.36,3.62,t);K.PU.rv.value=wr;K.PU.dr.value=lin(t,o.dr||[[1.7,.35],[2.7,1]]);more?.(t);
  a.userData.pose(t,{face:'open',armL:[-2.2,.9,1.9],armR:[-.30,.06,.45+.04*Math.sin(t*2)],headX:.02+.02*Math.sin(t*1.3),tilt:-.80+.03*Math.sin(t*1.7),headY:.06,wind:0});
  j.userData.pose(t,{face:'smile',sit:1,armL:[-.8,.1,.6],armR:[-1.1,-.1,.8],headY:lerp(-.05,.26,ss(2.4,2.75,t)*(1-ss(3.15,3.4,t))),headX:.04,tilt:0,wind:0});
  const tip=K.wl((clamp(wr)-.5)*W*.86);reach(j,1,tip.add(V3(.07+.5*off,-.02-.1*off,.10+.1*off)),.96)}
});
export const cabin=mkCabin();
