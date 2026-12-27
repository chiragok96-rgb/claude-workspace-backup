// The answering wall: a pin-art relief at the back of the empty heart. Pictures are painted once (colour + height) and pushed out of the wall.
import {THREE,rng,ss,clamp,lerp,col} from './vox.js';
export const NX=92,NY=134,C=.12,X0=-NX*C/2,Z0=-14;const Q=6;
const cv=()=>{const c=document.createElement('canvas');c.width=NX*Q;c.height=NY*Q;const g=c.getContext('2d',{willReadFrequently:true});g.scale(Q,Q);g.lineCap=g.lineJoin='round';return[c,g]};
const down=c=>{const d=document.createElement('canvas');d.width=NX;d.height=NY;const g=d.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';g.drawImage(c,0,0,NX,NY);return g.getImageData(0,0,NX,NY).data};
const lin=v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4};
// pic: arrays r,g,b (linear), a (0..1), h (0..1), index i+j*NX with j counted from the floor up
function pic(paint,relief){const[c1,g1]=cv(),[c2,g2]=cv();paint(g1);g2.fillStyle='#000';g2.fillRect(0,0,NX,NY);relief(g2);const A=down(c1),B=down(c2),n=NX*NY,o={r:new Float32Array(n),g:new Float32Array(n),b:new Float32Array(n),a:new Float32Array(n),h:new Float32Array(n)};
  for(let j=0;j<NY;j++)for(let i=0;i<NX;i++){const s=((NY-1-j)*NX+i)*4,k=j*NX+i;o.r[k]=lin(A[s]);o.g[k]=lin(A[s+1]);o.b[k]=lin(A[s+2]);o.a[k]=A[s+3]/255;o.h[k]=B[s]/255}return o}
const el=(g,x,y,a,b,f,r=0)=>{g.fillStyle=f;g.beginPath();g.ellipse(x,y,a,b,r,0,7);g.fill()},ln=(g,w,c,...p)=>{g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)g.lineTo(p[i],p[i+1]);g.stroke()};
const cu=(g,w,c,x0,y0,x1,y1,x2,y2)=>{g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo(x1,y1,x2,y2);g.stroke()};
const CX=46;
// live shadows of the two of them, and of the one thing between them. rose:0..1 -> 1 = dagger, ang = where its point is (0 = down, +90 = him/left)
export function shadows(){const[c,g]=cv();return({a,dag,ang,drop,apart,crack})=>{g.clearRect(0,0,NX,NY);g.globalAlpha=1;g.save();g.translate(CX,NY);g.scale(.68,.68);g.translate(-CX,-NY);const K='#000',R=(x,y,w,h)=>{g.fillStyle=K;g.fillRect(x,y,w,h)};const F=NY;
   if(a>0){for(const s of[-1,1]){const x=CX+s*(29+apart*8);R(x-7.5,F-73,15,15.5);if(s<0){R(x-8.5,F-76,16,6);R(x-9.5,F-74,4,11);R(x+4,F-60,5,5)}else{R(x-7,F-75.5,16,5);R(x+4,F-74,6,30);R(x+9,F-68,5,9)}R(x-2.5,F-58,5,4);R(x-5,F-55,10,23);
      if(s<0){R(x-5,F-34,10,34);R(x-2,F-4,9,4)}else for(let q=0;q<8;q++)R(x-6-q*.9,F-34+q*4.3,12+q*1.8,4.6);
      ln(g,5,K,x,F-50,x-s*6,F-37,x-s*(20-apart*6),F-31)}
    const y=F-53+drop*30;g.save();g.translate(CX,y);g.rotate(ang);g.scale(.92,.92);if(dag<1){g.globalAlpha=1-dag;g.save();g.scale(1.25,1.25);ln(g,1.7,K,0,-4,0,20);g.fillStyle=K;g.beginPath();g.moveTo(-6.5,-15);g.quadraticCurveTo(-4.6,-13.4,-3.4,-17.5);g.quadraticCurveTo(-1.5,-15,0,-18.6);g.quadraticCurveTo(1.5,-15,3.4,-17.5);g.quadraticCurveTo(4.6,-13.4,6.5,-15);g.quadraticCurveTo(7.6,-5,0,-3.4);g.quadraticCurveTo(-7.6,-5,-6.5,-15);g.fill();el(g,-4,-2.6,3.4,1,K,.5);el(g,4,-2.6,3.4,1,K,-.5);el(g,4.6,7,4.6,2,K,-.55);el(g,-4.6,11,4.6,2,K,.55);g.restore();g.globalAlpha=1}
    if(dag>0){g.globalAlpha=dag;ln(g,4,K,0,-15,0,-6);el(g,0,-16.5,2.9,2.9,K);R(-7.5,-7,15,3.4);g.fillStyle=K;g.beginPath();g.moveTo(-3.6,-4);g.lineTo(3.6,-4);g.lineTo(2.9,15);g.lineTo(0,24);g.lineTo(-2.9,15);g.fill();g.globalAlpha=1}g.restore()}g.restore();
   const D=down(c),o=new Float32Array(NX*NY);for(let j=0;j<NY;j++)for(let i=0;i<NX;i++)o[j*NX+i]=D[((NY-1-j)*NX+i)*4+3]/255*a;return o}}
export function crackLine(){const R=rng(77),p=[];let x=0;for(let y=0;y<=NY+6;y+=5){x=clamp(x+(R()-.5)*13,-9,9);p.push([CX+x*(y>5?1:.4),y])}return p}
export function wall(inside){const m=new THREE.MeshStandardMaterial({roughness:.72}),box=new THREE.BoxGeometry(1,1,1),id=[],R=rng(4);for(let j=0;j<NY;j++)for(let i=0;i<NX;i++)if(inside(X0+(i+.5)*C,(j+.5)*C,Z0))id.push([i,j,R(),R()]);
  const k=new THREE.InstancedMesh(box,m,id.length),M=new THREE.Matrix4(),c=new THREE.Color();k.frustumCulled=false;k.receiveShadow=true;k.setColorAt(0,c);const cr=crackLine();
  const base=[col('#e2989a'),col('#dc8f93'),col('#e7a3a1')];
  // S={pics:[[pic,amount,height]], shade:Float32Array|null, rings:[[radius,strength]], ring centre y, crack:0..1}
  k.userData.set=S=>{id.forEach(([i,j,r1,r2],n)=>{const q=j*NX+i,b=base[(r1*3)|0];let r=b.r*(.95+.1*r2),g=b.g*(.95+.1*r2),bl=b.b*(.95+.1*r2),h=r1*.035;const x=(i+.5-CX),y=j+.5,d=Math.hypot(x,y-S.cy);let cover=0;
     for(const[P,a,H,dl]of S.pics){const u=ss(0,1,clamp(a*(1+dl)-dl*Math.min(1,d/75+r1*.12)))*P.a[q],w=.93+.14*r2;cover=Math.max(cover,u);h=lerp(h,P.h[q]*H+r1*.02,u);r=lerp(r,P.r[q]*w,u);g=lerp(g,P.g[q]*w,u);bl=lerp(bl,P.b[q]*w,u)}
     if(S.shade){const s=S.shade[q]*.82;r*=1-s;g*=1-s;bl*=1-s;h*=1-s}
     for(const[rad,st]of S.rings){const e=(d-rad)/2.6,w=Math.exp(-e*e)*st*(1-.75*ss(S.top-4,S.top+10,y));h+=w*.55;r+=w*1.25;g+=w*.98;bl+=w*.66}
     if(S.crack>0){const v=y/5,z=Math.min(cr.length-2,v|0),cx=lerp(cr[z][0],cr[z+1][0],v-z)-CX,e=Math.abs(x-cx);const cw=S.cw*Math.min(1,(S.top*S.crack-y)/14);if(cw>.05&&e<cw){const w=(1-e/cw)*(1-cover);h-=w*.5;const f=S.cg,m=(w>.45?1:.35*f)*(1-cover);r=lerp(r,3.2*f,m);g=lerp(g,1.75*f,m);bl=lerp(bl,.7*f,m)}}
     M.makeScale(C*.96,C*.96,1.6);M.setPosition(X0+(i+.5)*C,(j+.5)*C,Z0-.8+h);k.setMatrixAt(n,M);c.setRGB(r,g,bl);k.setColorAt(n,c)});k.instanceMatrix.needsUpdate=k.instanceColor.needsUpdate=true};return k}
