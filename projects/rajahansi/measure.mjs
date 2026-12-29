// Face proportions of each design, from its own numbers. Face length = hairline to chin.
import fs from 'fs';const t=fs.readFileSync(new URL('./toy.js',import.meta.url),'utf8');
const F=eval('({'+t.slice(t.indexOf('FACES={')+7).replace(/;\s*$/,'')+')');const HB=.42,ga=(x,s)=>Math.exp(-x*x/s/s/2),chin=-HB,hair=HB*Math.sin(.78)**.92,L=hair-chin,pc=v=>(100*v).toFixed(0)+'%';
const mw=f=>2*f.mw*(1+.28*.7);
for(const k of['oval','heart','man']){const f=F[k].face,W=2*(f.w0+(f.cb||0));console.log(k.padEnd(6),'width/length',pc(W/L),'| eye-mouth/length',pc((f.ey-f.my)/L),'| pupils/width',pc(2*f.ex/W),'| eye/width',pc(2*f.ew/W),'| nose tip',pc((hair-f.ny)/L),'down | mouth',pc((hair-f.my)/L),'down | mouth/width',pc(mw(f)/W),'| lips 1:'+(f.ll/f.lu).toFixed(1))}
