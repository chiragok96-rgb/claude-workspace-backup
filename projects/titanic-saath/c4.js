// Version 4, "bin bole baatein tumse karun": the great tear with him in it becomes the round window between them, and the camera drifts past while they write.
import {THREE,V3,lerp,clamp,ss} from './kit.js';import {inst} from './flow.js';import {GUEST} from './vox.js';import {ez,zoomKeys} from './flow.js';import {mkEye,HG,HI} from './a4.js';import {mkDrops,BIG,TL0} from './b4.js';import {cv} from './b1.js';import {W} from './song.js';
const D=Math.PI/180,T23=Math.tan(23*D),RP=1.5;
export const IN34={a:30.70,b:31.06};
// the tear and the window share one path on the screen: middle and radius in frame pixels
const RL=cv([[30.0,300],[TL0,BIG[2]+8],[30.80,318],[31.05,352],[31.40,384],[32.4,412],[34,442],[36,486],[37.6,520]],Math.log),RR=t=>Math.exp(RL(t)),CY=cv([[30.0,BIG[1]],[TL0,BIG[1]],[31.4,806],[32.4,798],[36,806],[37.6,812]]),CX=cv([[30.0,540],[TL0,540],[31.4,540],[34,530],[37.6,512]]);
export const S4=t=>[CX(t),CY(t),RR(t)];
const AZ=cv([[30.4,-25],[31.2,-21.5],[32.4,-12],[33.6,0],[35,14],[36.3,26],[37.6,36]]),EL=cv([[30.4,3],[31.4,1.5],[33,-5],[35,-3.5],[36.4,1],[37.6,5]]);
export const W4=t=>{const[x,y,r]=S4(t),u=r/RP,d=1920/(2*T23*u),a=AZ(t)*D,e=EL(t)*D,z=V3(Math.sin(a)*Math.cos(e),Math.sin(e),Math.cos(a)*Math.cos(e)),X=V3(Math.cos(a),0,-Math.sin(a)),Y=V3().crossVectors(z,X),o=X.multiplyScalar((540-x)/u).addScaledVector(Y,-(960-y)/u);return{p:z.multiplyScalar(d).add(o).toArray(),l:o.toArray()}};
const w=W4(37.55),keys=[...[...Array(143)].map((_,i)=>{const t=30.45+i*.05,c=W4(t);return[t,c.p,c.l,46]}).filter(k=>k[0]<=37.56),...zoomKeys({t:37.62,A:HG.l,r:W4(37.62).p.map((v,i)=>v-HG.l[i]),l:W4(37.62).l,f:46},{t:HI.b,A:HG.l,r:HG.p.map((v,i)=>v-HG.l[i]),l:HG.l,f:46},16,u=>ez(Math.pow(u,1.15))),[39.4,HG.p,HG.l,46]];
export const drops4=mkDrops({S:S4});
// the finger writing and its places come from the first film; the last line sits a little higher, clear of his hair
const HAND=[['bin',368,572,160,W.bin-.04,W.bin+.42],['bole',652,572,160,W.bole-.04,W.bole+.62],['baatein',540,710,180,W.baatein-.04,W.baatein+1.25],['tumse',330,850,140,W.tumse-.04,W.tumse+.72],['karun',712,850,140,W.karun2-.06,W.karun2+.42]];
export const glass4=mkEye({id:'glass',from:30.45,keys,hand:HAND,x:{inset:'him',insetTo:32.2,minSub:t=>t<31.4?6:3},build:(s,{px,py})=>{
 // what is not said aloud: warm sparks that drift out of his side of the glass, past her, towards us
 inst(s,new THREE.IcosahedronGeometry(1,2),new THREE.MeshBasicMaterial({color:new THREE.Color(2.3,1.45,.62),transparent:true,opacity:.92,fog:false}),['#fff'],64,(i,t,O,q)=>{const T=3.2+2.4*q[0],u=((t-31.6)/T+q[1])%1,b=t-u*T;if(b<31.2||t>38.25)return false;const k=Math.sin(Math.PI*u),z=.08+u*(.4+2.0*q[2]);O.position.set(px(760)-u*(1.2+2.2*q[3])+.22*Math.sin(t*1.1+i),py(1040)+(q[4]-.42)*3.4*Math.pow(u,.8)+.25*u+.10*Math.sin(t*1.6+i*2),z);O.scale.setScalar((.009+.020*q[2]*q[4])*Math.pow(k,.6)*(1-ss(37.5,38.2,t))+.0001)},{seed:9});
 // for a moment the window still shows what the tear showed; then her breath covers it
 const m=new THREE.Mesh(new THREE.CircleGeometry(RP+.02,96),new THREE.ShaderMaterial({transparent:true,uniforms:{kp:GUEST.kp,al:{value:1}},vertexShader:'varying vec2 b;void main(){b=position.xy/1.5;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform sampler2D kp;uniform float al;varying vec2 b;void main(){vec2 q=b*(.80+.20*dot(b,b));vec3 k=texture2D(kp,clamp(vec2(.5+q.x*.43,.600+q.y*.2451),.004,.996)).rgb;float r=length(b);k*=.96-.40*pow(r,6.);k=mix(k,k*.62+vec3(1.,.43,.07)*.30,.60*al);k+=vec3(1.,.72,.35)*.25*smoothstep(.80,1.,r);gl_FragColor=vec4(k*1.06,al);}'}));m.position.z=-.012;m.renderOrder=2;s.add(m);
 return t=>{const a=1-ss(31.75,32.15,t);m.material.uniforms.al.value=a;m.visible=a>.003}}});
