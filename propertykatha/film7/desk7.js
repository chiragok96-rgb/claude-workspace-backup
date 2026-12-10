// PropertyKatha video 6 ("stamp duty & registration fee") - the whole film on the teak desk.
// One continuous camera gliding down the desk; no cuts. window.render(t) draws the frame.
// Seven stations, one per idea: the deed, the money leaving, the stamp, the receipt,
// the government rate book, the names that pay less, the gift/inheritance, the portal.
import * as THREE from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {clamp,lerp,ss,sm,rng,makeNoise,fbmOf,cnv,pix,tex,spaced,fitFont} from '../film3/lib.js';
import {buildLand} from './land7.js';

const W=1080,H=1920,DUR=83.0,HSC=1.0;
// DUR above is AUTHORED time - every cue below was written against the old beat table.
// RDUR is real time, and authored() warps one to the other, so the picture now lands on
// the words WhisperX actually found in the voiceover instead of on the written script.
const RDUR=79.97;
const TM=[[0.03,0],[2.95,3.76],[7.96,9.99],[9.95,12.53],[12.50,16.86],[19.12,26.45],
          [26.41,31.15],[30.89,36.62],[36.84,43.03],[41.29,51.10],[42.86,54.75],
          [48.26,58.97],[50.96,61.90],[56.81,67.90],[61.93,72.40],[67.85,75.60],
          [72.53,80.00],[79.97,83.00]];
function authored(t){if(t<=TM[0][0])return TM[0][1];
  for(let i=1;i<TM.length;i++)if(t<=TM[i][0])
    return TM[i-1][1]+(TM[i][1]-TM[i-1][1])*(t-TM[i-1][0])/(TM[i][0]-TM[i-1][0]);
  return TM[TM.length-1][1]}
const out=document.getElementById('out'),O=out.getContext('2d');
const P=new URLSearchParams(location.search);
const GOLD='#e2b866',INK='#2a1d14',PAPER='#e7dabd',RED='#a8231c',GREEN='#1f6b43';

async function fonts(){const L=[['700 60px NSO','ଘର'],['500 60px NSO','ଘର'],['600 60px CG','Deed'],['600 60px CGI','Deed'],['600 30px IT','EC'],['500 30px IT','EC']];
  await Promise.all(L.map(([f,s])=>document.fonts.load(f,s)));await document.fonts.ready}
let R,scene,cam,gl,spot,hemi,land;const st={};
// the film cuts between two worlds; never hard, always through a wash
// Each world change is carried by one object that grows until it fills the lens; the swap
// happens on the frame it covers completely, so there is no dissolve and no cut to see.
const HO=[{t:3.70,to:'desk'},{t:9.90,to:'land'},
          {t:12.60,to:'desk'},{t:61.60,to:'land'},
          {t:68.00,to:'desk'}],HD=.80;
function worldAt(t){let w='land';for(const h of HO)if(t>=h.t)w=h.to;return w}
// No object carries the swap. The camera accelerates forward into a warm flare that
// goes fully opaque for ~0.10s; the world changes under the white and the push keeps
// going on the other side, so the motion never reverses and nothing enters or leaves.
function pushAt(t){for(const h of HO){const d=t-h.t;
  if(d>=-HD&&d<0)return lerp(1,.88,ss(h.t-HD,h.t,t));
  if(d>=0&&d<=HD)return lerp(1.12,1,ss(h.t,h.t+HD,t))}
  return 1}
function washAt(t){let k=0;HO.forEach(h=>{const d=Math.abs(t-h.t);
  if(d<.46)k=Math.max(k,Math.cos(d/.46*1.5708)**2)});return k}

// ------------------------------------------------- one continuous glide down the desk.
// The camera never jumps; the documents slide in and out beneath it, so a page is always
// whole in frame when its line is spoken.
const SLIDE=7.6;const F={x:0,z:0};
// Every spoken line gets its own slow push-in: the frame opens ~12% wide on the first
// word and closes to nominal by the last. Nominal is the framing that was measured safe,
// and the push only ever comes from wider, so nothing can be truncated by it. Between
// lines the camera breathes back out while the page is being swapped.
const BT=[[0,3.40],[3.76,9.60],[9.99,12.00],[12.53,16.56],[16.86,26.09],[26.45,30.85],
          [31.15,36.33],[36.62,42.73],[43.03,50.80],[51.10,54.75],[54.75,58.97],
          [58.97,61.64],[61.90,67.66],[67.90,72.40],[72.40,75.60],[75.60,79.90],[80.00,83.00]];
const ZK=(()=>{const k=[];BT.forEach(([a,b])=>{k.push([a,1.12]);k.push([Math.max(a+.45,b-.25),1.0])});
  return k.sort((p,q)=>p[0]-q[0])})();
function zoomAt(t){
  if(t<=ZK[0][0])return ZK[0][1];
  for(let i=1;i<ZK.length;i++)if(t<=ZK[i][0])
    return lerp(ZK[i-1][1],ZK[i][1],sm(ZK[i-1][0],ZK[i][0],t));
  return ZK[ZK.length-1][1]}
function camAt(t){
  const fz=lerp(.9,-5.1,sm(0,1,t/DUR));
  const fx=Math.sin(t*.13)*.17+Math.sin(t*.37+.6)*.045;
  const h=(lerp(9.30,8.60,ss(0,4.5,t))+Math.sin(t*.21+1.1)*.26-ss(75.6,82.0,t)*.55)*zoomAt(t);
  F.x=fx;F.z=fz;
  return {pos:[fx,h,fz+h*.30],tgt:[fx,0,fz+.66],fov:40}}
// a page slides in from the far side, holds dead centre while its line runs, then leaves
function slide(m,t,a,b,dz=0,dx=0,dy=0,ry=0){
  const vis=t>a-.64&&t<b+.64;m.visible=vis;if(!vis)return 0;
  const i=ss(a-.56,a-.02,t),o=ss(b+.02,b+.56,t);
  m.position.set(F.x+dx,.04+dy,F.z+dz+lerp(-SLIDE,0,i)+lerp(0,SLIDE,o));
  m.rotation.y=ry;return 1}

// ---------------------------------------------------------------- textures
function woodTex(){const n=makeNoise(5),f=fbmOf(n),n2=makeNoise(9);const off=[0,.37,.71,.13,.52,.88];
  const c=pix(1024,2048,(x,y)=>{const pl=Math.floor(x/256),px=x%256;const yy=y+off[pl%6]*2048;const g=f(px*.012+pl*7,yy*.0016,5);
    const grain=.5+.5*Math.sin(px*.33+g*10+Math.sin(yy*.004+pl)*2.0);const fine=n2(px*.8,yy*.03);
    let k=clamp(.30+.30*g+.16*grain*grain+.18*fine+.08*Math.sin(pl*2.3));if(px<2||px>253)k*=.35;return [lerp(28,74,k)|0,lerp(14,40,k)|0,lerp(7,21,k)|0]});
  const T=tex(c,1.4,3);T.wrapS=THREE.MirroredRepeatWrapping;T.center.set(.5,.5);T.rotation=Math.PI/2;return T}
function paperBase(g,w,h,seed=1){g.fillStyle=PAPER;g.fillRect(0,0,w,h);const r=rng(seed);
  for(let i=0;i<9000;i++){g.fillStyle=`rgba(90,60,30,${r()*.05})`;g.fillRect(r()*w,r()*h,1.5,1.5)}
  const v=g.createRadialGradient(w/2,h/2,w*.3,w/2,h/2,w*.85);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(110,80,40,.18)');g.fillStyle=v;g.fillRect(0,0,w,h)}
function header(g,w,en,od,y=150){g.textAlign='center';g.fillStyle=INK;g.font='600 64px CG';spaced(g,en,w/2,y,6);
  g.fillStyle='#7a1c16';g.font='700 78px NSO';g.fillText(od,w/2,y+105);g.strokeStyle='rgba(42,29,20,.7)';g.lineWidth=3;
  g.beginPath();g.moveTo(110,y+150);g.lineTo(w-110,y+150);g.stroke();g.lineWidth=1;g.beginPath();g.moveTo(110,y+160);g.lineTo(w-110,y+160);g.stroke()}
function lines(g,w,y0,n,gap=58,pad=120){g.strokeStyle='rgba(120,100,80,.55)';g.lineWidth=3;
  for(let i=0;i<n;i++){const y=y0+i*gap;g.beginPath();g.moveTo(pad,y);g.lineTo(w-pad-(i===n-1?300:0),y);g.stroke()}}
function regStamp(g,x,y,k,label='REGISTERED'){if(k<=0)return;g.save();g.globalAlpha=Math.min(1,k)*.92;g.translate(x,y);g.rotate(-.16);
  g.strokeStyle=RED;g.fillStyle=RED;g.lineWidth=12;g.beginPath();g.ellipse(0,0,250,150,0,0,7);g.stroke();
  g.lineWidth=4;g.beginPath();g.ellipse(0,0,222,124,0,0,7);g.stroke();
  g.font='600 62px IT';g.textAlign='center';spaced(g,label,0,20,8);g.font='500 26px IT';spaced(g,'SUB-REGISTRAR OFFICE',0,70,4);g.restore()}
// a figure written on a ruled line, optionally struck through
function figure(g,w,y,txt,sub,strike,col){g.textAlign='center';g.fillStyle=col||INK;g.font='700 112px CG';g.fillText(txt,w/2,y);
  if(sub){g.font='500 30px IT';g.fillStyle='#6b5a44';spaced(g,sub,w/2,y+54,5)}
  if(strike){g.strokeStyle=RED;g.lineWidth=9;const m=g.measureText(txt).width;g.beginPath();g.moveTo(w/2-m*.62,y-34);g.lineTo(w/2+m*.62,y-34);g.stroke()}}

function deedTex(g,w,h,o){paperBase(g,w,h,4);header(g,w,'SALE DEED','ବିକ୍ରୟ ଦଲିଲ');
  g.fillStyle='#5b4632';g.font='600 34px CGI';g.textAlign='center';g.fillText('Consideration paid by the purchaser',w/2,392);
  figure(g,w,560,o.val||'Rs 10,00,000','CONSIDERATION');
  lines(g,w,700,4);
  if(o.low){g.save();g.globalAlpha=clamp(o.low);figure(g,w,1010,'Rs 6,00,000','WRITTEN IN THE DEED',true,'#8a7050');g.restore()}
  regStamp(g,w*.63,h*.50,o.reg||0)}
function demandTex(g,w,h,k){paperBase(g,w,h,11);g.textAlign='center';
  g.fillStyle=INK;g.font='600 52px CG';spaced(g,'OFFICE MEMO',w/2,150,6);
  g.strokeStyle='rgba(42,29,20,.6)';g.lineWidth=3;g.beginPath();g.moveTo(90,200);g.lineTo(w-90,200);g.stroke();
  const rows=[['STAMP DUTY  5%','\u20b9 50,000'],['REGISTRATION  2%','\u20b9 20,000']];
  rows.forEach(([a,b],i)=>{const y=330+i*150;g.textAlign='left';g.fillStyle='#6b5a44';g.font='500 34px IT';spaced(g,a,100,y,4,'left');
    g.textAlign='right';g.fillStyle=INK;g.font='600 56px CG';g.fillText(b,w-100,y+6)});
  g.strokeStyle='rgba(42,29,20,.5)';g.lineWidth=2;g.beginPath();g.moveTo(100,620);g.lineTo(w-100,620);g.stroke();
  g.textAlign='right';g.fillStyle='#8d1f18';g.font='700 92px CG';g.fillText('\u20b9 70,000',w-100,740);
  g.textAlign='left';g.fillStyle='#6b5a44';g.font='500 32px IT';spaced(g,'TOTAL PAYABLE',100,726,5,'left');
  regStamp(g,w*.52,h*.60,k,'TO GOVERNMENT')}
function receiptTex(g,w,h,k){paperBase(g,w,h,15);g.textAlign='center';
  g.fillStyle=INK;g.font='600 48px CG';spaced(g,'REGISTRATION RECEIPT',w/2,140,5);
  g.strokeStyle='rgba(42,29,20,.45)';g.lineWidth=2;for(let i=0;i<7;i++){const y=250+i*74;g.beginPath();g.moveTo(90,y);g.lineTo(w-90,y);g.stroke()}
  g.textAlign='center';g.fillStyle='#5b4632';g.font='600 34px CGI';g.fillText('Fee received at the Sub-Registrar office',w/2,560);
  regStamp(g,w*.55,h*.74,k,'RECEIVED')}
function bookTex(g,w,h,k){paperBase(g,w,h,21);header(g,w,'GOVERNMENT RATE','ସରକାରୀ ଦର');
  g.textAlign='center';g.fillStyle='#5b4632';g.font='600 34px CGI';g.fillText('Benchmark value fixed for this plot',w/2,392);
  figure(g,w,580,'Rs 10,00,000','BENCHMARK VALUE');
  g.strokeStyle='rgba(42,29,20,.35)';g.lineWidth=2;
  g.textAlign='center';g.fillStyle='#6b5a44';g.font='500 28px IT';spaced(g,'WARD 12  \u00b7  PLOT 47',w/2,700,5);
  if(k>0){g.save();g.globalAlpha=k;g.strokeStyle=GOLD;g.lineWidth=8;g.strokeRect(92,500,w-184,130);g.restore()}}
function namesTex(g,w,h,k,lit){paperBase(g,w,h,27);header(g,w,'IN WHOSE NAME','କାହା ନାଁରେ');
  g.textAlign='center';g.fillStyle='#5b4632';g.font='600 34px CGI';g.fillText('The buyer named in the deed',w/2,392);
  const NM=[['MOTHER','ମା'],['WIFE','ପତ୍ନୀ'],['DAUGHTER','ଝିଅ']];
  NM.forEach(([a,o],i)=>{const y=480+i*172,L=(lit&&lit[i])||0;
    g.fillStyle=L>.5?`rgba(122,28,22,1)`:`rgba(58,36,20,1)`;g.font=`700 ${64+10*L}px NSO`;g.fillText(o,w/2,y);
    g.fillStyle=`rgba(107,90,68,${.62+.38*L})`;g.font='600 32px CG';spaced(g,a,w/2,y+48,6);
    g.strokeStyle=`rgba(226,184,102,${L})`;g.lineWidth=6;
    g.beginPath();g.moveTo(w/2-150*L,y+74);g.lineTo(w/2+150*L,y+74);g.stroke()});
  // the payoff. The bottom third of this page used to be two stray rules on blank paper.
  const P=lit?Math.max(lit[0]||0,lit[1]||0,lit[2]||0):0;
  if(!(lit&&lit[3])){g.save();g.globalAlpha=.58+.42*P;
    g.strokeStyle='rgba(42,29,20,.4)';g.lineWidth=2;g.beginPath();g.moveTo(190,1070);g.lineTo(w-190,1070);g.stroke();
    g.textAlign='center';g.fillStyle='#6b5a44';g.font='500 32px IT';spaced(g,'STAMP DUTY',w/2,1140,6);
    g.font='700 92px CG';g.fillStyle='#9a8a74';g.fillText('7%',w/2-150,1250);
    g.strokeStyle='#9a8a74';g.lineWidth=7;g.beginPath();g.moveTo(w/2-228,1218);g.lineTo(w/2-72,1218);g.stroke();
    g.fillStyle='#8a7050';g.font='600 54px CG';g.fillText('\u2192',w/2,1244);
    g.fillStyle='#17544f';g.font='700 118px CG';g.fillText('6%',w/2+160,1258);
    g.restore()}}
function giftTex(g,w,h,o){paperBase(g,w,h,33);header(g,w,'GIFT DEED','ଦାନ ଦଲିଲ');
  g.textAlign='center';g.fillStyle='#5b4632';g.font='600 34px CGI';g.fillText('Transfer without consideration',w/2,392);
  if(o.q){g.save();g.globalAlpha=o.q;figure(g,w,600,'FREE ?','NO CONSIDERATION',false,'#8c3a18');g.restore()}
  lines(g,w,820,4)}
function mutTex(g,w,h,k){paperBase(g,w,h,39);header(g,w,'MUTATION','ମ୍ୟୁଟେସନ');
  g.textAlign='center';g.fillStyle='#5b4632';g.font='600 34px CGI';g.fillText('Inherited land — entered at the Tahsil',w/2,392);
  lines(g,w,560,5);regStamp(g,w*.56,h*.76,k,'TAHSIL')}
function endTex(g,w,h){paperBase(g,w,h,51)}
function igrTex(g,w,h){const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#1d3242');gr.addColorStop(1,'#12222d');g.fillStyle=gr;g.fillRect(0,0,w,h);
  g.fillStyle='#1b2d3a';g.fillRect(0,0,w,160);g.textAlign='left';g.fillStyle='#cfe4f2';g.font='600 46px IT';spaced(g,'IGR ODISHA',70,100,6,'left');
  g.textAlign='center';g.fillStyle='#8fb6cf';g.font='500 32px IT';spaced(g,'KNOW YOUR COST BEFORE YOU REGISTER',w/2,260,5);
  const rows=[['CONSIDERATION','Rs 10,00,000'],['BENCHMARK','Rs 10,00,000'],['STAMP DUTY  5%','Rs 50,000'],['REGISTRATION  2%','Rs 20,000']];
  rows.forEach(([a,b],i)=>{const y=400+i*150;g.fillStyle='rgba(255,255,255,.05)';g.fillRect(70,y-56,w-140,110);
    g.textAlign='left';g.fillStyle='#7fa6bf';g.font='500 30px IT';spaced(g,a,110,y,4,'left');
    g.textAlign='right';g.fillStyle='#eaf4fb';g.font='600 52px CG';g.fillText(b,w-110,y+8)});
  g.fillStyle=GOLD;g.fillRect(70,1050,w-140,120);g.textAlign='center';g.fillStyle='#231703';g.font='600 46px IT';spaced(g,'TOTAL  Rs 70,000',w/2,1122,5)}
function noteTex(g,w,h){const gr=g.createLinearGradient(0,0,w,0);gr.addColorStop(0,'#5d7a62');gr.addColorStop(.5,'#7d9a7e');gr.addColorStop(1,'#5d7a62');
  g.fillStyle=gr;g.fillRect(0,0,w,h);g.strokeStyle='rgba(20,40,24,.45)';g.lineWidth=3;g.strokeRect(10,10,w-20,h-20);
  g.textAlign='center';g.fillStyle='#e8f2e6';g.font='600 52px CG';g.fillText('500',w/2,h*.62);
  g.font='500 20px IT';spaced(g,'RESERVE NOTE',w/2,h*.82,4)}
function plateTex(g,w,h,od,en,hot){g.fillStyle=hot?'#f3e2bb':'#e7d7b2';g.fillRect(0,0,w,h);g.strokeStyle=hot?'#c08f2c':'#a87a30';g.lineWidth=10;g.strokeRect(8,8,w-16,h-16);
  g.textAlign='center';g.fillStyle='#3a2410';const s=fitFont(g,od,'NSO','700',104,w-90);g.fillText(od,w/2,h*.56);
  g.fillStyle='#8a5a12';g.font='600 30px IT';spaced(g,en,w/2,h*.84,5)}
// ---- the card layer: one idea per card, floating just above the paper and shadowing it.
// Information design borrowed from clean 2D explainers; the light, material and shadow are ours.
const TEAL='#17544f',RUST='#8c3a18',CARDBG='#fbf7ef',CARDINK='#2d2a26',CARDSUB='#8c8070',CITE='#8e8273';
function roundRect(g,x,y,w,h,r){g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);
  g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath()}
// o: {od, en, big, bigOd, amt, accent, cite, rows:[[od,val]], strike, was}
// A card is not a slide that appears whole. The accent bar draws down, the heading lands,
// the rows arrive one at a time and the figures count up to their value. p is 0..1.
// Rupee totals may count up - that reads as a total accumulating. A rate must never:
// this film's whole subject is what percentage you owe, and a viewer who pauses while
// "2%" is passing through 1% has been told something false.
function countStr(s,p){if(p>=1||typeof s!=='string'||!/\d/.test(s)||s.indexOf('%')>=0)return s;
  return s.replace(/[\d,]+/,m=>{const hc=m.indexOf(',')>=0,n=parseInt(m.replace(/,/g,''),10);
    const t=String(Math.round(n*p));if(!hc||t.length<=3)return t;
    let l3=t.slice(-3),rest=t.slice(0,-3),out='';
    while(rest.length>2){out=','+rest.slice(-2)+out;rest=rest.slice(0,-2)}
    return (rest?rest+out:out.slice(1))+','+l3})}
function cardTex(g,W,H,o,p){p=(p===undefined)?1:p;g.clearRect(0,0,W,H);const M=18,r=46,A=o.accent||RUST;
  const sh=(x,y)=>clamp((p-x)/y,0,1);
  g.save();roundRect(g,M,M,W-2*M,H-2*M,r);g.fillStyle=CARDBG;g.fill();
  g.clip();g.fillStyle=A;g.fillRect(M,M,22,(H-2*M)*sh(.02,.20)+M);g.restore();
  g.save();roundRect(g,M,M,W-2*M,H-2*M,r);g.strokeStyle='rgba(60,45,30,.22)';g.lineWidth=4;g.stroke();g.restore();
  const cx=(W+22)/2+6;g.textAlign='center';
  g.save();
  if(o.od&&p>.12){g.globalAlpha=sh(.12,.14);g.fillStyle=CARDINK;g.font='700 60px NSO';g.fillText(o.od,cx,150-8*(1-sh(.12,.14)))}
  if(o.en&&p>.22){g.globalAlpha=sh(.22,.12);g.fillStyle=CARDSUB;g.font='500 28px IT';spaced(g,o.en,cx,196,6)}
  g.globalAlpha=1;g.restore();
  if(o.rows){o.rows.forEach(([a,v,c],i)=>{const rp=sh(.36+i*.20,.17);if(rp<=0)return;
    const y=290+i*140;g.save();g.globalAlpha=rp;
    g.textAlign='left';g.fillStyle=CARDINK;g.font='500 46px NSO';g.fillText(a,80,y);
    g.textAlign='right';g.fillStyle=c||A;g.font='700 96px CG';g.fillText(countStr(v,rp),W-70,y+10);
    g.strokeStyle='rgba(60,45,30,.12)';g.lineWidth=2;g.beginPath();g.moveTo(70,y+44);g.lineTo(70+(W-140)*rp,y+44);g.stroke();g.restore()})}
  else{let y=o.en?330:290;
    if(o.was){y+=18;g.save();g.globalAlpha=sh(.34,.16);g.fillStyle='#b4a692';g.font='700 116px CG';const m=g.measureText(o.was).width;
      g.fillText(o.was,cx-170,y);g.strokeStyle=RUST;g.lineWidth=11;
      g.beginPath();g.moveTo(cx-170-m/2-14,y-38);g.lineTo(cx-170+m/2+14,y-38);g.stroke();
      g.fillStyle=CARDSUB;g.font='500 64px IT';g.fillText('\u2192',cx,y-28);
      g.globalAlpha=sh(.56,.20);g.fillStyle=A;g.font='700 150px CG';g.fillText(countStr(o.big,sh(.56,.26)),cx+180,y+12);g.restore()}
    else if(o.big&&p>.34){g.save();g.globalAlpha=sh(.34,.16);g.fillStyle=A;
      g.font=`700 ${o.bigSize||150}px ${o.bigFam||'NSO'}`;g.fillText(countStr(o.big,sh(.34,.30)),cx,y+14);g.restore()}
    if(o.amt&&p>.52){g.save();g.globalAlpha=sh(.52,.18);g.fillStyle=CARDINK;g.font='600 64px CG';
      g.fillText(countStr(o.amt,sh(.52,.28)),cx,y+96);g.restore()}}
  if(o.cite&&p>.80){g.save();g.globalAlpha=sh(.80,.16);g.textAlign='center';g.fillStyle=CITE;
    // the cite used to sit at H-54, which on a 512-high card is inside the descenders of the
    // amount line: 'NO STAMP DUTY' and 'Mutation at the Tahsil office' printed over each other.
    g.font='500 26px IT';spaced(g,o.cite,cx,H-30,3);g.restore()}}
function makeCard(w,h,px=768,py=512){const c=cnv(px,py),g=c.getContext('2d');const T=tex(c);T.needsUpdate=true;
  const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),
    new THREE.MeshStandardMaterial({map:T,transparent:true,alphaTest:.5,roughness:.88,side:THREE.DoubleSide}));
  m.rotation.x=-Math.PI/2;m.castShadow=true;m.visible=false;scene.add(m);return {m,c,g,t:T,key:null}}
function card(o,t,a,b,dz=0,dx=0,hgt=.42,px=768,py=512){
  const i=ss(a-.42,a-.02,t),e=1-ss(b+.02,b+.42,t),k=i*e;
  const vis=t>a-.5&&t<b+.5&&k>.004;o.m.visible=vis;o.m.castShadow=k>.55;if(!vis)return;
  // contents build over the first part of the card's life, never longer than 1.7s
  paint(o,ss(a,a+(b-a)*.70,t));
  // and it keeps breathing afterwards, so the frame is never two seconds the same
  const ph=dz*1.7+dx*2.3,lf=clamp((t-a)/Math.max(.001,b-a),0,1);
  o.m.position.set(F.x+dx+Math.sin(t*.41+ph)*.06,.06+hgt*k+(1-i)*.9+(1-e)*.9,
                   F.z+dz+Math.sin(t*.29+ph+1.4)*.075);
  o.m.rotation.z=Math.sin(t*.33+ph)*.013;
  o.m.scale.setScalar(lerp(.86,1,k)*lerp(1,1.075,lf));
  o.m.material.opacity=k;o.m.material.transparent=true}
function cardDraw(o,key,opts){o.okey=key;o.opts=opts}
function paint(o,p){const k=o.okey+'|'+Math.round(p*26);if(o.key===k)return;o.key=k;
  cardTex(o.g,o.c.width,o.c.height,o.opts,p);o.t.needsUpdate=true}
// two real blocks standing on the desk: the government rate against the price written in the deed
function bar(col){const m=new THREE.Mesh(new THREE.BoxGeometry(.62,1,.62),
    new THREE.MeshStandardMaterial({color:col,roughness:.55,metalness:.05}));m.castShadow=m.receiveShadow=true;m.visible=false;scene.add(m);return m}

function canvasT(w,h,draw){const c=cnv(w,h),g=c.getContext('2d');draw(g,w,h);return {c,g,t:tex(c),key:null}}
function redraw(o,key,draw){if(o.key===key)return;o.key=key;o.g.clearRect(0,0,o.c.width,o.c.height);draw(o.g,o.c.width,o.c.height);o.t.needsUpdate=true}

// ---------------------------------------------------------------- objects
const paperMat=(t,th)=>[...Array(6)].map((_,i)=>new THREE.MeshStandardMaterial(i===2?{map:t,roughness:.82}:{color:th?'#ded2b4':'#e9e0cb',roughness:.9}));
function paper(t,w=2.1,d=2.97,th=.012){const m=new THREE.Mesh(new THREE.BoxGeometry(w,th,d),paperMat(t,th>.05));m.castShadow=m.receiveShadow=true;scene.add(m);return m}
function brass(w,h,d,T){const side=new THREE.MeshStandardMaterial({color:'#a87a30',metalness:.82,roughness:.32});
  const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),[...Array(6)].map((_,i)=>i===2&&T?new THREE.MeshStandardMaterial({map:T,metalness:.45,roughness:.42}):side));
  m.castShadow=m.receiveShadow=true;scene.add(m);return m}
function stampObj(){const gp=new THREE.Group();const wood=new THREE.MeshStandardMaterial({color:'#4a2612',roughness:.62,metalness:.02});
  const sb=new THREE.Mesh(new THREE.BoxGeometry(1.45,.26,.92),wood);sb.position.y=.19;
  const rub=new THREE.Mesh(new THREE.BoxGeometry(1.38,.07,.86),new THREE.MeshStandardMaterial({color:'#8a1a14',roughness:.7}));rub.position.y=.035;
  const sh=new THREE.Mesh(new THREE.CylinderGeometry(.14,.23,.95,32),wood);sh.position.y=.80;
  const sk=new THREE.Mesh(new THREE.SphereGeometry(.26,32,16),wood);sk.position.y=1.38;sk.scale.y=.8;
  gp.add(sb,rub,sh,sk);gp.traverse(o=>{if(o.isMesh)o.castShadow=true});scene.add(gp);return gp}

async function init(){await fonts();
  gl=cnv(W,H);R=new THREE.WebGLRenderer({canvas:gl,antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H,false);
  R.outputColorSpace=THREE.SRGBColorSpace;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=.86;R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;
  scene=new THREE.Scene();scene.background=new THREE.Color('#120a06');
  const pm=new THREE.PMREMGenerator(R);scene.environment=pm.fromScene(new RoomEnvironment(),.04).texture;
  cam=new THREE.PerspectiveCamera(40,W/H,.1,220);
  hemi=new THREE.HemisphereLight('#f0dcc0','#2e1c10',.46);scene.add(hemi);
  spot=new THREE.SpotLight('#ffcf9c',1850,0,.82,.62,2);spot.castShadow=true;spot.shadow.mapSize.set(2048,2048);spot.shadow.bias=-.0004;spot.shadow.radius=6;scene.add(spot,spot.target);
  const desk=new THREE.Mesh(new THREE.PlaneGeometry(44,44),new THREE.MeshStandardMaterial({map:woodTex(),roughness:.48,metalness:0,envMapIntensity:.35}));
  desk.rotation.x=-Math.PI/2;desk.position.z=-2;desk.receiveShadow=true;scene.add(desk);

  // the one sale deed that carries beats 1-6
  st.deed=canvasT(1024,1448,(g,w,h)=>deedTex(g,w,h,{}));st.mDeed=paper(st.deed.t,2.80,3.96,.085);
  // the office memo that lands on it with the extra 70,000
  st.memo=canvasT(1024,1448,(g,w,h)=>demandTex(g,w,h,0));st.mMemo=paper(st.memo.t,1.72,2.43,.014);
  // the money that leaves, and the treasury it goes into
  st.noteT=canvasT(512,256,noteTex);st.notes=[];
  for(let i=0;i<16;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(1.30,.022,.63),
      [...Array(6)].map((_,k)=>k===2?new THREE.MeshStandardMaterial({map:st.noteT.t,roughness:.86}):new THREE.MeshStandardMaterial({color:'#6b8a6e',roughness:.9})));
    m.castShadow=true;scene.add(m);st.notes.push(m)}
  st.ledger=brass(2.4,.44,1.6,canvasT(512,256,(g,w,h)=>plateTex(g,w,h,'ସରକାର','TREASURY',1)).t);
  // beat 5: the brass stamp, and the 5% plate
  st.stamp=stampObj();
  st.p5=brass(1.30,.17,.64,canvasT(512,256,(g,w,h)=>plateTex(g,w,h,'୫%','STAMP DUTY',1)).t);
  // beat 6: the registration receipt
  st.rec=canvasT(1024,1448,(g,w,h)=>receiptTex(g,w,h,0));st.mRec=paper(st.rec.t,2.70,3.82,.03);
  // beats 7-9: the deed with the lower figure, overruled by the government rate book
  st.deed3=canvasT(1024,1448,(g,w,h)=>deedTex(g,w,h,{low:0}));st.mDeed3=paper(st.deed3.t,2.42,3.42,.06);
  st.book=canvasT(1024,1448,(g,w,h)=>bookTex(g,w,h,0));st.mBook=paper(st.book.t,2.42,3.42,.12);
  // beats 10-12: whose name, and the coins saved
  st.names=canvasT(1024,1448,(g,w,h)=>namesTex(g,w,h,0));st.mNames=paper(st.names.t,2.80,3.96,.045);
  st.coins=[];for(let i=0;i<10;i++){const m=brass(.54,.07,.54,null);scene.add(m);st.coins.push(m)}
  // beats 13-15: gift deed, then the mutation slip
  st.gift=canvasT(1024,1448,(g,w,h)=>giftTex(g,w,h,{}));st.mGift=paper(st.gift.t,2.78,3.93,.055);
  st.mut=canvasT(1024,1448,(g,w,h)=>mutTex(g,w,h,0));st.mMut=paper(st.mut.t,2.50,3.53,.03);
  // beats 16-17: the portal
  st.igr=canvasT(1024,1448,igrTex);
  st.mIGR=new THREE.Mesh(new THREE.BoxGeometry(2.80,.11,3.96),
    [...Array(6)].map((_,i)=>i===2?new THREE.MeshStandardMaterial({map:st.igr.t,roughness:.42,emissive:'#20394a',emissiveMap:st.igr.t,emissiveIntensity:2.1}):new THREE.MeshStandardMaterial({color:'#1a1a1e',roughness:.6})));
  st.mIGR.castShadow=st.mIGR.receiveShadow=true;scene.add(st.mIGR);
  // the card layer
  st.cExtra=makeCard(2.20,1.47);st.cStamp=makeCard(2.20,1.47);st.cReg=makeCard(2.20,1.47);
  st.cNo=makeCard(2.20,1.47);st.cHigh=makeCard(2.20,1.10,768,384);st.cWomen=makeCard(2.20,1.47);
  st.cSaved=makeCard(2.20,1.47);st.cGift=makeCard(2.20,1.83,768,640);st.cInh=makeCard(2.20,1.47);
  st.cWhy=makeCard(2.20,1.47);
  st.end=canvasT(1024,1448,endTex);st.mEnd=paper(st.end.t,2.80,3.96,.085);
  st.barG=bar('#17544f');st.barW=bar('#8c3a18');
  st.barG.castShadow=st.barW.castShadow=false;
  const padM=()=>new THREE.MeshBasicMaterial({color:'#1a0c05',transparent:true,opacity:.3,depthWrite:false});
  const pad=()=>{const m=new THREE.Mesh(new THREE.CircleGeometry(.62,40),padM());m.rotation.x=-Math.PI/2;m.visible=false;scene.add(m);return m};
  st.padG=pad();st.padW=pad();
  const valT=(v,col)=>canvasT(512,224,(g,w,h)=>{g.clearRect(0,0,w,h);
    g.textAlign='center';g.fillStyle=col;fitFont(g,v,'CG','700',96,w-40);g.fillText(v,w/2,150)}).t;
  const VG='\u20b9 10,00,000',VW='\u20b9 6,00,000';
  const valM=T=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(1.05,.46),
      new THREE.MeshBasicMaterial({map:T,transparent:true}));m.visible=false;scene.add(m);return m};
  st.valG=valM(valT(VG,'#0f3c38'));st.valW=valM(valT(VW,'#7a2d10'));
  st.lblG=brass(1.06,.10,.40,canvasT(512,200,(g,w,h)=>plateTex(g,w,h,'ସରକାରୀ ଦର','GOVERNMENT RATE',1)).t);
  st.lblW=brass(1.06,.10,.40,canvasT(512,200,(g,w,h)=>plateTex(g,w,h,'ଦଲିଲ ଦାମ୍','WRITTEN IN DEED',0)).t);
  // the government rate ward model, rising out of the printed page rather than standing on dirt
  st.ward=new THREE.Group();st.ward.visible=false;scene.add(st.ward);
  st.wbase=new THREE.Mesh(new THREE.BoxGeometry(2.46,.10,2.86),
    new THREE.MeshStandardMaterial({color:'#8d7449',roughness:.95}));
  st.wbase.castShadow=st.wbase.receiveShadow=true;st.wbase.position.y=.05;st.wbase.scale.y=1;st.ward.add(st.wbase);
  st.wtiles=[];const Rw=rng(61);
  for(let r=0;r<5;r++)for(let c2=0;c2<4;c2++){const hi=(r===2&&c2===1),hh=hi?.70:.20+Rw()*.15;
    const m=new THREE.Mesh(new THREE.BoxGeometry(.42,1,.42),
      new THREE.MeshStandardMaterial({color:hi?'#17544f':'#bda279',roughness:.9}));
    m.castShadow=m.receiveShadow=true;m.position.set((c2-1.5)*.56,.10,(r-2)*.56);st.ward.add(m);
    st.wtiles.push([m,hh,hi])}
  st.wplate=makeCard(1.68,.84,640,320);st.wplate.m.rotation.x=-Math.PI/2;

  // the object that carries the camera from one world to the other
  st.carrier=new THREE.Mesh(new THREE.PlaneGeometry(1,1),
    new THREE.MeshBasicMaterial({transparent:true,depthTest:false,depthWrite:false,toneMapped:false}));
  st.carrier.renderOrder=999;st.carrier.visible=false;
  const bc=cnv(512,724),bg=bc.getContext('2d');paperBase(bg,512,724,71);
  bg.fillStyle='#e9dcbe';bg.fillRect(0,0,512,724);bg.strokeStyle='#a87a30';bg.lineWidth=14;bg.strokeRect(12,12,488,700);
  st.CT={paper:st.deed.t,note:st.noteT.t,board:tex(bc)};
  scene.add(cam);
  land=buildLand();land.cam.aspect=W/H;land.cam.updateProjectionMatrix();land.scene.add(land.cam);
  window.READY=true}

// ---------------------------------------------------------------- per-frame
function update(t){
  const c=camAt(t);cam.position.set(...c.pos);cam.lookAt(...c.tgt);cam.fov=c.fov;cam.updateProjectionMatrix();
  // The key swings across the desk on a slow cycle. A page is never lit the same way for
  // two seconds together, so the frame keeps changing even when nothing is sliding.
  const lx=Math.sin(t*.62)*3.0+Math.sin(t*.23+2.1)*1.1, lz=Math.cos(t*.47+.8)*2.2;
  spot.position.set(c.pos[0]+3.4+lx,c.pos[1]+4.6+Math.sin(t*.35)*1.3,c.pos[2]-1.6+lz);
  spot.target.position.set(F.x+lx*.16,0,F.z+lz*.14);
  spot.intensity=1850*(1+Math.sin(t*.62+1.0)*.10);

  // B1-B6  the sale deed
  slide(st.mDeed,t,0.0,26.20);
  redraw(st.deed,'d'+(ss(3.9,5.6,t)>.5?1:0)+(ss(19.6,20.4,t)>.5?1:0),
    (g,w,h)=>deedTex(g,w,h,{extra:ss(3.9,5.6,t)*(1-ss(11.6,12.3,t)),reg:ss(19.6,20.4,t)}));
  // B2  the extra seventy thousand, on a card above the deed
  cardDraw(st.cExtra,'x',{od:'ଆହୁରି ଦେବାକୁ ହେବ',en:'EXTRA AT REGISTRY',big:'\u20b9 70,000',bigFam:'CG',bigSize:120,
    accent:RUST,cite:'Stamp duty + registration fee'});
  card(st.cExtra,t,4.20,9.50,.72);

  // B2-B3  the memo, then the money leaving for the treasury
  // dx was .34, which left a 0.34-wide strip of the deed showing past the memo's left edge -
  // just wide enough to show the first glyph of the deed's 'Rs 10,00,000' and nothing else.
  // Centred, the memo covers that line completely; the 4 deg yaw still reads as two sheets.
  slide(st.mMemo,t,6.60,11.60,-1.02,.0,.10,-.07);
  redraw(st.memo,'m'+(ss(8.6,9.4,t)>.5?1:0),(g,w,h)=>demandTex(g,w,h,ss(8.6,9.4,t)));
  const fly=ss(9.95,11.95,t);
  st.notes.forEach((m,i)=>{const r=((i*37)%100)/100;const k=clamp((fly-r*.32)/.68);
    m.visible=fly>.01&&t<12.5&&k<.985;
    m.position.set(F.x+lerp(-.55+r*1.1,-.10,k),.16+k*k*1.5,F.z+lerp(.7,-1.9,k));
    m.rotation.set(k*.7+r*.25,r*1.2+k*1.1,k*.45+(r-.5)*.3)});
  st.ledger.visible=t>10.1&&t<12.5;st.ledger.position.set(F.x-.10,.22,F.z-2.15);
  st.ledger.scale.setScalar(lerp(.55,.84,ss(10.1,11.1,t)));

  // B4  the question that opens the explanation
  cardDraw(st.cWhy,'y',{od:'ହେଲେ କାହିଁକି?',en:'BUT WHY',big:'?',bigFam:'CG',bigSize:190,
    accent:RUST,cite:'Two separate government charges'});
  card(st.cWhy,t,13.30,16.40,.72);

  // B5  the stamp comes down on the deed
  const sk=ss(16.62,18.4,t),press=ss(18.9,19.5,t)*(1-ss(19.5,19.9,t));
  // The stamp used to spawn at y=9.2 with the camera at ~8.9, so it filled the lens as a
  // dark silhouette on its first frame. It now enters from 3.4, below the camera, and
  // the exit stops short of the lens too.
  // It leaves to the right rather than upward: straight up means straight into the lens.
  const sx=ss(19.90,21.30,t);
  st.stamp.visible=t>16.62&&t<21.55;
  // it used to switch on at full size 3.4 units above the desk - a 15.0 frame delta, the
  // single worst pop in the film. It now grows in over a third of a second while descending.
  st.stamp.scale.setScalar(.72*ss(16.62,16.98,t));
  st.stamp.position.set(F.x+.34+sx*3.6,lerp(4.10,.70,Math.pow(sk,.78))-.34*press+sx*.85,F.z+.30-sx*.5);
  st.stamp.rotation.z=sx*.5;
  st.p5.visible=false;st.p5.position.set(F.x-1.02,.10,F.z+1.68);
  st.p5.scale.setScalar(lerp(.4,1,ss(20.1,20.9,t)));

  // B5  the five percent card
  cardDraw(st.cStamp,'s',{od:'ଷ୍ଟାମ୍ପ ଡ୍ୟୁଟି',en:'STAMP DUTY',big:'5%',bigFam:'CG',bigSize:168,amt:'\u20b9 50,000',
    accent:RUST,cite:'Indian Stamp Act, 1899'});
  card(st.cStamp,t,20.10,26.00,.86,-.50);

  // B6  the registration receipt
  slide(st.mRec,t,26.45,30.95);
  redraw(st.rec,'r'+(ss(28.3,29.3,t)>.5?1:0),(g,w,h)=>receiptTex(g,w,h,ss(28.3,29.3,t)));

  // B6  the two percent card
  cardDraw(st.cReg,'g',{od:'ରେଜିଷ୍ଟ୍ରେସନ ଫି',en:'REGISTRATION FEE',big:'2%',bigFam:'CG',bigSize:168,amt:'\u20b9 20,000',
    accent:RUST,cite:'Registration Act, 1908, s.78'});
  card(st.cReg,t,27.40,30.80,.72);

  // B7-B9  the lower figure, then the government rate book on top of it
  slide(st.mDeed3,t,31.15,44.60,-.26,-.22,0,.05);
  redraw(st.deed3,'l'+(ss(32.3,33.5,t)>.5?1:0),(g,w,h)=>deedTex(g,w,h,{low:ss(32.3,33.5,t)}));
  const win=ss(45.6,48.4,t);
  slide(st.mBook,t,36.62,44.80,.28,.24,.07+win*.30,-.04);
  redraw(st.book,'b'+(ss(44.0,45.4,t)>.5?1:0),(g,w,h)=>bookTex(g,w,h,ss(44.0,45.4,t)));

  // B8  the ward model grows out of the rate book, one plot standing taller
  const wr=ss(36.80,38.60,t)*(1-ss(42.50,43.30,t));
  st.ward.visible=wr>.004;st.ward.position.set(F.x+.18,.14,F.z-.04);
  st.wbase.scale.y=Math.max(wr,.001);st.wbase.position.y=.05*wr;
  st.wtiles.forEach(([m,hh,hi],i)=>{let k=wr*ss(36.80+i*.055,37.70+i*.055,t);
    if(hi)k*=1+ss(40.20,41.60,t)*1.05;
    m.scale.y=Math.max(hh*k,.001);m.position.y=.10*wr+hh*k/2});
  cardDraw(st.wplate,'wp',{od:'ଏ ପ୍ଲଟର ସରକାରୀ ଦର',en:'BENCHMARK FOR THIS PLOT',big:'\u20b9 10,00,000',
    bigFam:'CG',bigSize:112,accent:TEAL,cite:'Collector\u2019s valuation'});
  card(st.wplate,t,39.60,42.40,1.42,.00,.46,640,320);st.wplate.m.rotation.x=-Math.PI/2;

  // B7  writing a lower price buys nothing
  cardDraw(st.cNo,'n',{od:'କମ୍ ଦାମ୍ ଲେଖିଲେ ଲାଭ ନାହିଁ',en:'NO GAIN',big:'ନା',bigSize:150,
    accent:RUST,cite:'Indian Stamp Act, s.47-A'});
  card(st.cNo,t,33.10,36.20,.76,-.22);
  // B9  two real blocks: the government rate against the price written in the deed
  const bv=ss(45.00,46.60,t)*(1-ss(50.30,50.80,t)),wv=ss(45.70,47.30,t)*(1-ss(50.30,50.80,t));
  const hg=2.80*bv,hw=1.68*wv;
  // The bars used to cast a hard black slab across the desk and sat in the top third with
  // half the frame empty wood below. castShadow is off (the contact pads carry the weight
  // instead) and the pair is pushed toward the lens so it fills the frame.
  const BZ=.90;
  st.barG.visible=bv>.02;st.barG.scale.set(1,Math.max(hg,.001),1);st.barG.position.set(F.x-.62,hg/2,F.z+BZ);
  st.barW.visible=wv>.02;st.barW.scale.set(1,Math.max(hw,.001),1);st.barW.position.set(F.x+.62,hw/2,F.z+BZ);
  st.padG.visible=bv>.02;st.padG.position.set(F.x-.62,.012,F.z+BZ);st.padG.material.opacity=.34*bv;
  st.padW.visible=wv>.02;st.padW.position.set(F.x+.62,.012,F.z+BZ);st.padW.material.opacity=.34*wv;
  st.lblG.visible=bv>.4;st.lblG.position.set(F.x-.62,.06,F.z+BZ+.64);
  st.lblW.visible=wv>.4;st.lblW.position.set(F.x+.62,.06,F.z+BZ+.64);
  st.valG.visible=bv>.55;st.valG.position.set(F.x-.62,hg+.70,F.z+BZ+.02);
  st.valW.visible=wv>.55;st.valW.position.set(F.x+.62,hw+.78,F.z+BZ+.02);
  [st.valG,st.valW].forEach(m=>m.rotation.x=-1.08);
  cardDraw(st.cHigh,'h',{od:'ଯେଉଁଟା ବଡ଼, ସେଇଟା ଲାଗିବ',en:'THE HIGHER VALUE APPLIES',
    accent:TEAL,cite:'Collector\u2019s benchmark valuation'});
  card(st.cHigh,t,47.40,50.60,-1.75,0,.42,768,384);

  // B10-B12  whose name, and what it saves
  slide(st.mNames,t,51.10,61.70);
  const NL=[ss(55.70,56.25,t),ss(56.45,57.00,t),ss(57.20,57.75,t)];
  // the 7% -> 6% block on the page is the lower third's content UNTIL the card carries it;
  // showing both at once was the same number printed twice in one frame.
  NL[3]=ss(55.00,55.60,t)>.5?1:0;
  redraw(st.names,'n'+NL.map(x=>x>.5?1:0).join(''),(g,w,h)=>namesTex(g,w,h,0,NL));
  st.coins.forEach((m,i)=>{const k=0;m.visible=false;
    m.position.set(F.x+1.02,.05+i*.072,F.z+1.62);m.scale.setScalar(lerp(.3,1,k))});

  // B11-B12  seven becomes six, and what that saves
  cardDraw(st.cWomen,'w',{od:'ମା, ପତ୍ନୀ ବା ଝିଅଙ୍କ ନାଁରେ',en:'BOUGHT IN HER NAME',was:'7%',big:'6%',bigFam:'CG',
    accent:TEAL,cite:'Odisha state concession for women'});
  card(st.cWomen,t,55.60,58.80,1.38);
  cardDraw(st.cSaved,'v',{od:'ଦଶ ଲକ୍ଷରେ ବଞ୍ଚିଲା',en:'SAVED',big:'\u20b9 10,000',bigFam:'CG',bigSize:124,accent:TEAL});
  card(st.cSaved,t,59.30,61.50,1.38);

  // B13-B14  gift deed
  slide(st.mGift,t,61.90,72.30);
  redraw(st.gift,'g'+(ss(63.9,65.0,t)>.5?1:0)+(ss(68.2,69.4,t)>.5?1:0),
    (g,w,h)=>giftTex(g,w,h,{q:ss(63.9,65.0,t)*(1-ss(67.8,68.6,t)),ans:ss(68.2,69.4,t)}));
  // B14  who gets what rate on a gift deed
  cardDraw(st.cGift,'f',{od:'ଦାନ ଦଲିଲରେ ବି',en:'GIFT DEED IS NOT FREE',
    rows:[['ପୁଅକୁ','7%',RUST],['ଝିଅ / ବୋହୂଙ୍କୁ','6%',TEAL]],cite:'Odisha stamp duty schedule'});
  card(st.cGift,t,68.30,72.20,.62,0,.42,768,640);

  // B15  inheritance
  slide(st.mMut,t,72.40,75.50);
  redraw(st.mut,'u'+(ss(73.6,74.6,t)>.5?1:0),(g,w,h)=>mutTex(g,w,h,ss(73.6,74.6,t)));
  cardDraw(st.cInh,'i',{od:'ଉତ୍ତରାଧିକାରରେ ଜମି',en:'INHERITED LAND',big:'0%',bigFam:'CG',bigSize:168,amt:'NO STAMP DUTY',
    accent:TEAL,cite:'Mutation at the Tahsil office'});
  card(st.cInh,t,73.40,75.40,.72);

  // B16-B17  the portal
  slide(st.mIGR,t,75.60,79.60,0,0,.01);
  slide(st.mEnd,t,79.90,DUR+1);
  return c}

// ---------------------------------------------------------------- 2D post
function post(t){O.save();const g=O.createRadialGradient(540,1000,480,540,1000,1300);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(10,5,2,.55)');O.fillStyle=g;O.fillRect(0,0,W,H);
  const FL=[16.86,26.45,31.15,51.10,72.40,75.60];
  let fl=0;FL.forEach(f=>{if(t>f)fl=Math.max(fl,Math.exp(-(t-f)*5.5)*.12*Math.min(1,(t-f)/.03))});
  const wq=washAt(t);
  // A whip, not a flash. The frame is smeared forward along the camera's own axis and a
  // little warm light is lifted into it; the world changes at peak smear. The picture is
  // never blank and the motion never reverses, so it reads as one continuous push.
  if(wq>.004){
    if(!st.bl){st.bl=document.createElement('canvas');st.bl.width=W;st.bl.height=H;
               st.b2=document.createElement('canvas');st.b2.width=W;st.b2.height=H}
    const B2=st.bl.getContext('2d');B2.clearRect(0,0,W,H);B2.drawImage(O.canvas,0,0);
    // average 16 forward-scaled copies into a second buffer, then CROSSFADE that over the
    // frame. Adding them with 'lighter' straight onto O left the sharp frame underneath,
    // which is why the swap still read as a cut with a bright halo on it.
    const C2=st.b2.getContext('2d');C2.clearRect(0,0,W,H);
    C2.save();C2.globalCompositeOperation='lighter';
    const N=16,amt=wq*1.15;
    for(let i=1;i<=N;i++){const z=1+amt*i/N;
      C2.globalAlpha=1/N;C2.drawImage(st.bl,-(z-1)*W/2,-(z-1)*H/2,W*z,H*z)}
    C2.restore();
    O.save();O.globalAlpha=Math.min(1,wq*1.25);O.drawImage(st.b2,0,0);O.restore();
    O.globalAlpha=1;
    const wa=wq*wq*wq*.26;
    O.fillStyle=`rgba(255,238,206,${wa})`;O.fillRect(0,0,W,H)}
  if(fl>.003){O.fillStyle=`rgba(255,236,200,${fl})`;O.fillRect(0,0,W,H)}O.restore()}
window.render=async function(t){t=authored(clamp(t,0,RDUR));const w=worldAt(t);
  const ac=(w==='land')?land.cam:cam;
  st.carrier.visible=false;
  if(w==='land'){land.update(t);R.toneMappingExposure=1.02}
  else{update(t);R.toneMappingExposure=.86}
  const pz=pushAt(t);if(pz!==1){ac.fov*=pz;ac.updateProjectionMatrix()}
  if(w==='land')R.render(land.scene,land.cam);else R.render(scene,cam);
  O.clearRect(0,0,W,H);O.globalAlpha=1;O.drawImage(gl,0,0);
  post(t);return true};
window.DUR=RDUR;
init().then(()=>{window.render(parseFloat(P.get('t')||'6'))}).catch(e=>{console.error(e);window.ERR=String(e&&e.stack||e)});
