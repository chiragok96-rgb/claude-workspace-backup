// Text safe-area check without rendering: node tools/safe.mjs [step=.1]   prints every word that leaves x 40-1040, y 250-1470 while it should be readable
import {createRequire} from 'module';import http from 'http';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
const rq=createRequire(import.meta.url);let pw;for(const p of ['/opt/node22/lib/node_modules/playwright','playwright'])try{pw=rq(p);break}catch{}
const root=path.join(path.dirname(fileURLToPath(import.meta.url)),'..'),step=+(process.argv[2]||.1),all=process.argv.includes('--all'),FF=(process.argv.find(x=>x.startsWith('--film='))||'--film=film.js').slice(7);
const mt={'.js':'text/javascript','.html':'text/html','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));if(!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)}).listen(0,'127.0.0.1');await new Promise(r=>srv.on('listening',r));
const DUR=+(fs.readFileSync(path.join(root,FF),'utf8').match(/dur:\s*([\d.]+)/)||[])[1],P=4,acc={};
await Promise.all([...Array(P)].map(async(_,j)=>{const a=DUR/P*j,b=DUR/P*(j+1),br=await pw.chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),pg=await br.newPage({viewport:{width:200,height:300}});
  await pg.goto(`http://127.0.0.1:${srv.address().port}/index.html?film=${FF}&k=.05${process.env.Q?'&'+process.env.Q:''}&a=${a}&b=${b}`);await pg.waitForFunction(()=>window.READY||window.ERR,null,{timeout:120000});const e=await pg.evaluate(()=>window.ERR);if(e)console.log(e);
  const R=await pg.evaluate(([a,b,s])=>{const o=[];for(let t=a;t<b;t+=s)for(const q of window.boxes(t))o.push([t,...q]);return o},[a,b,step]);for(const[t,n,x0,x1,y0,y1]of R)(acc[n]??=[]).push([t,x0,x1,y0,y1]);await br.close()}));
const f=x=>x.toFixed(0);for(const[n,L]of Object.entries(acc).sort((a,b)=>+a[0].split('@')[1]-+b[0].split('@')[1])){const bad=L.filter(([t,x0,x1,y0,y1])=>x0<40||x1>1040||y0<250||y1>1470);const T=L.length*step,top=Math.min(...L.map(q=>q[3])),bot=Math.max(...L.map(q=>q[4])),le=Math.min(...L.map(q=>q[1])),ri=Math.max(...L.map(q=>q[2]));
  if(bad.length||all)console.log(n.padEnd(18),`${T.toFixed(1)}s  x ${f(le)}..${f(ri)}  y ${f(top)}..${f(bot)}`,bad.length?`OUT ${bad.length}/${L.length}: `+bad.map(q=>q[0].toFixed(2)+`(${f(q[3])})`).slice(0,7).join(' '):'')}
process.exit(0);
