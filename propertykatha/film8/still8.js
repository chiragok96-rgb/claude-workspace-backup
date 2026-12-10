// node still7.js <t...>  : renders film8/world8.js stills into sb/
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const ts=process.argv.slice(2).map(Number);const dir=path.join(__dirname,'sb');fs.mkdirSync(dir,{recursive:true});
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('PAGEERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});
await p.goto('http://localhost:8140/film8/index.html');await p.waitForFunction(()=>window.READY||window.ERR,null,{timeout:300000});
const err=await p.evaluate(()=>window.ERR);if(err){console.log('ERR',err);await b.close();return}
for(const t of ts){await p.evaluate(x=>window.render(x),t);const d=await p.evaluate(()=>document.getElementById('out').toDataURL('image/png'));
 fs.writeFileSync(path.join(dir,`d_${String(Math.round(t*100)).padStart(5,'0')}.png`),Buffer.from(d.split(',')[1],'base64'));console.log('t',t)}
await b.close()})();
