// Jack and Rose. One set of features, four outfits for her, one for him.
import {hair,THREE,V3} from './kit.js';import {doll,phys} from './dolls.js';
export const AUB=['#a03c17','#80290c','#b24d1f','#6c210a','#bd5a24'],SIL=['#dcd6cf','#f0ebe4','#c9c2bb','#ffffff','#e2dcd4'];
const HER={girl:1,era:1,skin:'#ffdccb',hair:'#d4622c',brow:'#8a4524',iris:['#10282e','#1e4a50','#3c8a8c','#2c6a72','#a6ecd8'],shoe:'#f3e4d0',seed:5};
export const ROSE={...HER,cloth:'velvet',long:1,top:'#24488c',sleeve:'#24488c',skirt:'#2a529c',hem:'#1b3670',lace:'#fff0d8',sash:'#8c2338',veil:'#f3e6d2',trim:'#c9a25e'};                       // the bow
export const SWIM={...HER,cloth:'chiffon',top:'#e6d3ea',sleeve:'#dfe0f4',skirt:'#d9c6e6',hem:'#a9b8e8',lace:'#ffffff',sash:'#8fa4e0',veil:'#e9e6fb',trim:'#fff',seed:5};                          // the night
export const IVORY={...HER,cloth:'lace',top:'#fff4e2',sleeve:'#fff4e2',skirt:'#fff1dc',hem:'#ffe9cc',lace:'#ffffff',sash:'#e9cf9c',veil:'#fff8ec',trim:'#d9b878',gem:0};                          // the staircase
export const OLD={...HER,old:1,skin:'#f9dcca',hair:'#efe9e2',brow:'#c9bfb6',cloth:'plain',long:1,top:'#a9c4e6',sleeve:'#a9c4e6',skirt:'#a9c4e6',hem:'#93b2da',lace:'#ffffff',sash:'#e8eef8',veil:'#e8eef8',gem:0,seed:9};
export const JACK={era:1,skin:'#f8cfae',hair:'#dcab60',brow:'#8a6334',iris:['#0c1e3a','#1c4470','#3f86c4','#2c649c','#bfe4ff'],top:'#f3ead8',sleeve:'#f3ead8',low:'#6a4f38',vest:'#5a3a24',shoe:'#3a2416',seed:7,st:{a:.28,chin:.27,cheek:.0,brow:.08,mouth:-.182,eye:{w:.063,h:.05,y:.0}}};
// loose curls. W = where the wind pulls (head space), a 0 hangs .. 1 blown
export const curls=(w,o={})=>hair(w.userData.head,t=>({a:.06,L:.8,W:[.2,-.1,-1],c:0,w:.05,T:t,...(typeof o.st==='function'?o.st(t):o.st)}),{m:14,len:o.len||.98,cols:o.cols||AUB,curl:o.curl??1.1,seed:4});
export const P9=(s,o,x,y,z,ry=0,k=1)=>{const m=doll(o,'D');m.position.set(x,y,z);m.rotation.y=ry;m.scale.setScalar(k);s.add(m);return m};
