// node render7.js <worker> <nworkers> [ranges]   ranges like "3.0-4.5,9.2-10.7" in seconds
// Renders to film7/frames/f_NNNNN.png (frame index = round(t*FPS)); skips files already there.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const FPS=30,DUR=79.97;
(async()=>{const [wi,nw]=process.argv.slice(2,4).map(Number);
const rs=(process.argv[4]||`0-${DUR}`).split(',').map(r=>r.split('-').map(Number));
const want=[];for(const [a,b] of rs)for(let i=Math.round(a*FPS);i<=Math.round(b*FPS);i++)if(!want.includes(i))want.push(i);
want.sort((x,y)=>x-y);
const dir=path.join(__dirname,'frames');fs.mkdirSync(dir,{recursive:true});
const br=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await br.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('PAGEERR',e.message));
await p.goto('http://localhost:8131/film7/index.html');
await p.waitForFunction(()=>window.READY||window.ERR,null,{timeout:300000});
const err=await p.evaluate(()=>window.ERR);if(err){console.log('ERR',err);await br.close();process.exit(1)}
let n=0;
for(let k=wi;k<want.length;k+=nw){const i=want[k];
  const f=path.join(dir,`f_${String(i).padStart(5,'0')}.png`);if(fs.existsSync(f))continue;
  await p.evaluate(t=>window.render(t),i/FPS);
  const d=await p.evaluate(()=>document.getElementById('out').toDataURL('image/png'));
  fs.writeFileSync(f,Buffer.from(d.split(',')[1],'base64'));
  if(++n%40===0)console.log('w'+wi,i)}
console.log('w'+wi,'done',n);await br.close()})();
