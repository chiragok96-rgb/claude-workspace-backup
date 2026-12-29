// Round 3: the two researched face structures (oval, heart) and him. t = n+.5
import {THREE,mat} from './vox.js';import {HER,HIM,FACES} from './toy.js';
const ex=[[1.3,{tilt:-.05,f:{smile:1,open:0}}],[1.3,{tilt:.05,f:{happy:1,smile:1,open:.0}}],[1.3,{tilt:-.04,f:{smile:.6,open:.7}}]];
const O=FACES.oval,H=FACES.heart,mk=[[O,0,0],[H,0,0],[O,.6,0],[H,.6,0],[O,.15,1],[H,.15,1],[O,-.2,2],[H,-.2,2],['him',0,0],['him',.1,2]];
export default {dur:10,scripts:['en'],minSub:1,takes:mk.map((f,i)=>({from:i,to:i+1,sky:{top:'#0f2c46',mid:'#1f5560',low:'#3f7f7c',midAt:.4},fog:['#3f7f7c',20,90],sun:{dir:[-.42,.55,1],color:'#ffe9cf',power:2.15,size:3},ambient:['#c4d2ee','#b07a66',1.15],look:{bloom:.32,exposure:1.0,sat:1.05,contrast:.5},keys:[{t:i,p:[0,1.52,4.4],l:[0,1.50,0],fov:16.5},{t:i+1,p:[0,1.52,4.4],l:[0,1.50,0],fov:16.5}],
 build(s){for(const[c,p,x,y,z]of[['#9fd0ff',9,1.7,2.3,-1.5],['#ffb070',5,-1.8,1.5,-1.2]]){const l=new THREE.PointLight(c,p,12,1.6);l.position.set(x,y,z);s.add(l)}const o=f[0]=='him'?HIM(FACES.man):HER(f[0]);if(f[0]=='him')o.position.y=.08;s.add(o);return t=>{o.rotation.y=f[1];o.userData.pose(...ex[f[2]])}}}))};
