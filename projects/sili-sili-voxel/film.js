// Sili Sili Pabanare, block-world lyric film. Time = song seconds.
import {IN} from './inlay.js';import {studio} from './dolls.js';import A from './c1.js';import B from './c2.js';import C from './c3.js';
// small punch-ins (degrees of lens) on the strongest hits; never near a scene change
const H=[[1.56,.6],[2.27,.8],[5.68,.5],[9.88,.7],[10.6,.8],[11.29,.8],[12.45,.9],[13.7,1.3],[14.78,.6],[15.91,.8],[16.31,.9],[17.01,.9],[17.41,1.4],[20.95,.8],[22.11,1.0],[26.3,1.0],[26.76,1.2],[27.04,1.0],[27.24,1.0],[29.47,.8],[31.03,.8],[34.02,.45],[34.43,.45],[35.03,.7]];
const kick=t=>{let k=0;for(const[T,a]of H){const u=t-T;if(u>=0&&u<.6)k+=a*Math.exp(-u*8)*(1-u/.6)}return k};
// cinematic lens blur [time, amount]: only while we look at the couple, always 0 at a scene change and in the wide shots
const dof=[[0,0],[.8,0],[1.3,.5],[2.1,.5],[2.8,.4],[4.4,.5],[5.7,1],[8.9,1],[9.3,0],[14.6,0],[15.2,.7],[16.6,.7],[17.05,0],[28.6,0],[29.2,.5],[32.6,.6],[33.3,1],[36.4,1],[36.85,0],[40,0]];
export default{dof:IN?[[0,0],[33.2,0],[33.6,1],[36.4,1],[36.85,0],[40,0]]:dof,t0:0,dur:37.8,scripts:['en'],minSub:3,maxSub:14,kick,after:studio,takes:[...A,...B,...C]};
