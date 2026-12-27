import {createRequire} from 'module';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
const {chromium}=createRequire(import.meta.url)('/opt/node22/lib/node_modules/playwright');const D=path.dirname(fileURLToPath(import.meta.url));
const img=t=>'data:image/jpeg;base64,'+fs.readFileSync(`${D}/frames/s_${t.toFixed(2).padStart(6,'0')}.jpg`).toString('base64');
const F=n=>'data:font/woff2;base64,'+fs.readFileSync(`${D}/../node_modules/@fontsource/${n}`).toString('base64');
const P=[
[.95,'0:00','ରୂପର ତୋ','Of your beauty…','High above a blooming valley at sunrise. A golden kadamba flower falls, and the camera falls with it.','Dive follows the flower to the lake'],
[1.95,'0:01','ଶୃଙ୍ଗାର','…the adornment','The flower lands in her hair. That is her ornament.','Slides back and around her'],
[3.8,'0:03','କରୁଛି ଅଧୀର','makes me restless','He stands in his boat, unable to look away. His heartbeat rocks the boat and ripples the lake.','Drops low over the water'],
[5.0,'0:04','ତୁ କୋଉ','Which one are you…','The lake breaks open and thousands of stones fly up, with their reflection below.','Low orbit while it builds'],
[6.05,'0:05','କୋଣାର୍କ','…which Konark?','The Sun Temple stands complete. The flower becomes the centre of its wheel.','Flies through the wheel’s spokes'],
[7.5,'0:06','ମୁଁ ଜାଣିପାରେନା','I cannot tell','Inside, every stone dancer has her face. The real one is running out into the light.','Runs out after her'],
[9.42,'0:09','ଅଳତା ତୁ ନାଇଲେ','When you wear alta…','She lifts her saree a little. Where her red alta feet touch the grass, the red starts to spread.','Shoots straight up'],
[10.25,'0:10','(rising)','…the red spreads','Block by block the ground turns red and small hibiscus burst open around them.','Keeps rising'],
[11.5,'0:11','ପୃଥିବୀ ମନ୍ଦାର','the earth becomes a hibiscus','From the sky you see it: the whole meadow is one giant mandara flower, with the two of them at its heart.','Dives off the petal into the trees'],
[12.98,'0:12','ତୁ କୋଉ ଫଗୁଣଟେ','Which spring are you?','They run through a tunnel of pink, gold and orange blossom, petals flying past.','Roller-coaster run through the tunnel'],
[15.2,'0:14','ବୁଝିହୁଏନା','I cannot understand','The music goes quiet, so the world does too. Sunset, tall grass, the flower glowing between them.','Slow drift, then looks up'],
[17.5,'0:16','ଆଲୋ ମୋର ମେଘ କଦମ୍ବ','O my cloud-kadamba','Chorus. A cloud that is also a tree, hung with golden kadamba. Night falls and the first rain comes.','Swings past the trunk to the river'],
[19.08,'0:18','ବଢ଼ାନି ମୋ','Don’t raise…','The river pulls their boat into a crystal cave.','Races behind the boat'],
[19.62,'0:19','ମନ ବେଗ','…the speed of my heart','Faster and faster, crystals flying by, to the light at the end.','Bursts out over the waterfall'],
[21.7,'0:20','ଆଲୋ ମୋର ମେଘ କଦମ୍ବ','O my cloud-kadamba','The boat does not fall. It floats up, in front of a huge moon, among kadamba lamps.','Glides around the boat'],
[22.5,'0:22','ଓ… ଓ… ଓ…','O… O… O…','Each “O” hangs in the sky with a ring of flowers, and bursts into sparks as they pass.','Flies through the rings'],
[25.6,'0:24','ଆଲୋ ମୋର ମେଘ କଦମ୍ବ','O my cloud-kadamba','They land on a cloud. A wedding mandap builds itself around them out of light.','Circles, then moves in close'],
[27.7,'0:26','ତୋ ସାଥେ ଯୋଡ଼ିଲି ଭାଗ୍ୟ','I joined my fate with yours','Her pallu and his gamucha tie into the wedding knot (gaṇṭhi), with the kadamba in their hands.','Pulls back and does not stop'],
[30.35,'0:28','ଆଲୋ ମୋର ମେଘ କଦମ୍ବ','O my cloud-kadamba','Flying backwards over everything we passed: cloud tree, blossom tunnel, hibiscus.','Still the same single take'],
[31.8,'0:30','ଓ… ଓ… ଓ…','O… O… O…','The first view again, but now changed by their love. The flower is back, ready to fall. It loops.','Joins the first frame']];
const css=`@font-face{font-family:Od;font-weight:800;src:url(${F('noto-sans-oriya/files/noto-sans-oriya-oriya-800-normal.woff2')})}@font-face{font-family:It;font-weight:500;src:url(${F('inter-tight/files/inter-tight-latin-500-normal.woff2')})}@font-face{font-family:It;font-weight:800;src:url(${F('inter-tight/files/inter-tight-latin-800-normal.woff2')})}@font-face{font-family:It;font-weight:500;unicode-range:U+0100-1EFF;src:url(${F('inter-tight/files/inter-tight-latin-ext-500-normal.woff2')})}
*{box-sizing:border-box;margin:0}body{width:1080px;background:#fbf4e8;color:#33201c;font:500 21px/1.4 It,Od;padding:44px 40px 40px}h1{font:800 44px/1.1 It}header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:28px}header span{color:#8a6a55}
.g{display:grid;grid-template-columns:1fr 1fr;gap:36px 32px}.c img{width:100%;display:block;border-radius:14px}.m{display:flex;gap:12px;align-items:baseline;margin-top:14px;color:#8a6a55}.m b{font:800 26px It;color:#b3202f}.o{font:800 31px/1.35 Od,It;color:#b3202f}.e{font:800 22px/1.3 It;margin-bottom:6px}.n{margin-top:8px;color:#0f6f66;font-weight:800;font-size:19px}
.strip{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}.strip div{position:relative}.strip img{width:100%;display:block;border-radius:8px}.strip b{position:absolute;left:8px;top:8px;background:#fbf4e8;border-radius:6px;padding:1px 9px;font:800 20px It}`;
const b=await chromium.launch(),pg=await b.newPage({viewport:{width:1080,height:800},deviceScaleFactor:1.5});
const shot=async(n,h)=>{await pg.setContent(`<style>${css}</style>${h}`);await pg.evaluate(()=>document.fonts.ready);await pg.screenshot({path:`${D}/${n}.jpg`,quality:90,type:'jpeg',fullPage:true})};
await shot('00_whole_film',`<header><h1>Megha Kadamba: the whole flight</h1><span>31.8 s, one take</span></header><div class=strip>${P.map((p,i)=>`<div><img src="${img(p[0])}"><b>${i+1}</b></div>`).join('')}</div>`);
for(let k=0;k<5;k++)await shot(`0${k+1}_scenes_${k*4+1}-${k*4+4}`,`<header><h1>Scenes ${k*4+1}–${k*4+4}</h1><span>Megha Kadamba storyboard, ${k+1} of 5</span></header><div class=g>${P.slice(k*4,k*4+4).map((p,i)=>`<div class=c><img src="${img(p[0])}"><div class=m><b>${k*4+i+1}</b><span>${p[1]}</span></div><div class=o>${p[2]}</div><div class=e>${p[3]}</div><div>${p[4]}</div><div class=n>Camera: ${p[5]}</div></div>`).join('')}</div>`);await b.close();
