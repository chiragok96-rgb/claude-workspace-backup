import {createRequire} from 'module';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
const {chromium}=createRequire(import.meta.url)('/opt/node22/lib/node_modules/playwright');const D=path.dirname(fileURLToPath(import.meta.url));
const img=t=>'data:image/jpeg;base64,'+fs.readFileSync(`${D}/frames/s_${t.toFixed(2).padStart(6,'0')}.jpg`).toString('base64');
const F=n=>'data:font/woff2;base64,'+fs.readFileSync(`${D}/../node_modules/@fontsource/${n}`).toString('base64');
const A='This <i>emptiness</i> of my heart',B='when I ask it today, and <i>listen</i>',C='who <i>betrayed</i> whom?',E='the <i>echo</i>',S='<i>says</i>',Y='<i>you</i>';
// time, word, romanised, meaning, picture, camera, line of small English in the frame, low?
const P=[
[.9,'ହୃଦୟର','Hrudayara','of the heart','A giant heart stands in a still sea and beats. A gold crack runs down it.','Slow drift in',A],
[1.95,'ଏଇ','Ei','this','The heart cracks open at the gold line. We go into <u>this</u> one.','Flies in through the opening',A],
[3.55,'ଶୂନ୍ୟତାକୁ','Śūnyatāku','(to) emptiness','A swing made for two. As the word is sung, she crumbles into dust beside him.','Holds close on the two',A],
[4.45,'ଶୂନ୍ୟତାକୁ','(held note)','emptiness','Her seat is empty. The room grows huge around one small man.','Pulls back so the emptiness grows',A],
[6.1,'ଆଜି','Āji','today','Behind him, the days he has counted on the wall. The newest mark lights up gold: today.','Comes back to him',B],
[7.4,'ପଚାରି','Pachāri','I ask','He shouts his question. You see the voice leave his mouth, hit the wall and become a “?”.','Beside his shoulder, looking where he shouts',B],
[8.35,'ମୁଁ ଯେବେ','Mu̐ jebe','when I…','Hand on his own chest: “I”. His question is still rippling away on the wall.','Turns to his face',B],
[9.7,'ଶୁଣେ','Śuṇe','…listen','Eyes shut, hand behind his ear. The sound rings come back and shrink into the ear.','Leans in, very slow',B],
[11.45,'ପ୍ରତାରଣା','Pratāraṇā','betrayal (1)','A lamp. She is back, as a memory, with one rose between them. On the wall: the rose’s shadow…','Glides back to see the wall',C],
[11.95,'ପ୍ରତାରଣା','Pratāraṇā','betrayal (2)','…turns into a dagger. The rose in front is still a rose. Only the shadow tells the truth.','Holds still',C],
[13.1,'କିଏ','Kie','who','The dagger’s shadow swings like a compass needle and points at him.','Almost still',C],
[14.15,'କାହାକୁ','Kāhāku','to whom','It swings round and points at her. Nobody knows who hurt whom.','Almost still',C],
[15.4,'ଦେଇଛି','Deichi','has given','The dagger drops. The rose loses its petals and the heart’s wall splits from floor to roof.','Slow push in',C],
[17.15,'ପ୍ରତିଧ୍ୱନି','Pratidhwani','echo','The lamp is out and she is gone. Rings spread on the wall, and the word itself repeats, smaller and fainter.','Low, behind him, looking up',E],
[18.45,'କହେ','Kahe','says','The wall pushes out into her face, and the lips open to speak.','Backs away from the giant face',S,1],
[19.45,'ତୁମେ','Tume','you (1)','She says it first: “You.”','Holds',Y,1],
[20.95,'ତୁମେ','Tume','you (2)','Her face sinks back. Her hand, in bangles, comes out and points straight down at him.','Small pull back',Y,1],
[22.05,'ତୁମେ','Tume','you (3)','An echo is always your own voice. The last face is his own, with one tear.','Small push in',Y,1],
[23.22,'(music)','','','We leave the way we came, past the empty swing. The heart starts to close.','Flies backwards',''],
[23.9,'(loop)','','','The heart is whole again and beating: the same picture as frame 1, so the reel loops.','Lands on the first frame','']];
const css=`@font-face{font-family:Od;font-weight:800;src:url(${F('noto-sans-oriya/files/noto-sans-oriya-oriya-800-normal.woff2')})}@font-face{font-family:It;font-weight:500;src:url(${F('inter-tight/files/inter-tight-latin-500-normal.woff2')})}@font-face{font-family:It;font-weight:800;src:url(${F('inter-tight/files/inter-tight-latin-800-normal.woff2')})}@font-face{font-family:It;font-weight:500;unicode-range:U+0100-1EFF;src:url(${F('inter-tight/files/inter-tight-latin-ext-500-normal.woff2')})}@font-face{font-family:Co;font-style:italic;font-weight:600;src:url(${F('cormorant-garamond/files/cormorant-garamond-latin-600-italic.woff2')})}
*{box-sizing:border-box;margin:0}body{width:1080px;background:#f7efe6;color:#2b1518;font:500 21px/1.42 It,Od;padding:44px 40px 40px}h1{font:800 42px/1.1 It}header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:28px}header span{color:#80594f}
.f{position:relative;container-type:inline-size}.f img{width:100%;display:block;border-radius:14px}.en{position:absolute;left:0;right:0;top:13.7%;text-align:center;color:#fff3e2;font:500 4cqw/1 It;text-shadow:0 0 1.6cqw #0009,0 .2cqw .5cqw #0008}.en.low{top:66.2%;left:71%;right:auto}.en.low i{font-size:7cqw}.en i{font:italic 600 5.3cqw/1 Co;color:#ffcf73}
.g{display:grid;grid-template-columns:1fr 1fr;gap:36px 32px}.m{display:flex;gap:12px;align-items:baseline;margin-top:14px;color:#80594f}.m b{font:800 26px It;color:#a5122a}.o{font:800 30px/1.35 Od,It;color:#a5122a}.o span{font:500 21px It;color:#80594f}.e{font:800 22px/1.3 It;margin-bottom:6px}.n{margin-top:8px;color:#1f4a52;font-weight:800;font-size:19px}
.strip{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}.strip .f img{border-radius:8px}.strip b{position:absolute;left:8px;top:8px;background:#f7efe6;border-radius:6px;padding:1px 9px;font:800 20px It}`;
const fr=(p,b='')=>`<div class=f><img src="${img(p[0])}">${p[6]?`<div class="en ${p[7]?'low':''}">${p[6]}</div>`:''}${b}</div>`;
const b=await chromium.launch(),pg=await b.newPage({viewport:{width:1080,height:800},deviceScaleFactor:1.5});
const shot=async(n,h)=>{await pg.setContent(`<style>${css}</style>${h}`);await pg.evaluate(()=>document.fonts.ready);await pg.screenshot({path:`${D}/${n}.jpg`,quality:90,type:'jpeg',fullPage:true})};
await shot('00_whole_film',`<header><h1>Hrudayara Ei Shunyata: the whole film</h1><span>23.9 s, one take</span></header><div class=strip>${P.map((p,i)=>fr(p,`<b>${i+1}</b>`)).join('')}</div>`);
for(let k=0;k<5;k++)await shot(`0${k+1}_scenes_${k*4+1}-${k*4+4}`,`<header><h1>Scenes ${k*4+1}–${k*4+4}</h1><span>Hrudayara Ei Shunyata, page ${k+1} of 5</span></header><div class=g>${P.slice(k*4,k*4+4).map((p,i)=>`<div>${fr(p)}<div class=m><b>${k*4+i+1}</b><span>${p[0].toFixed(1)} s</span></div><div class=o>${p[1]} <span>${p[2]}</span></div><div class=e>${p[3]}</div><div>${p[4]}</div><div class=n>Camera: ${p[5]}</div></div>`).join('')}</div>`);await b.close();
