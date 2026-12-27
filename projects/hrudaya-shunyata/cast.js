import {THREE,Bag} from './vox.js';import {toy,HER,HIM} from './people.js';
const k={t:0,p:[0,1.6,5.4],l:[0,1.05,0],fov:34};
export default {dur:9,scripts:['or'],takes:[{from:0,to:20,sky:{top:'#e9a79b',mid:'#f3c3ae',low:'#ffe3c8',midAt:.3},fog:['#f3c3ae',20,90],sun:{dir:[-.5,.8,.9],color:'#ffe6c8',power:2.6,size:5},ambient:['#ffe9e2','#c98a86',1.7],look:{bloom:.35,exposure:1.05,sat:1.05},keys:[k,{...k,t:20}],
 build(s){const b=new Bag(3);for(let x=-6;x<6;x++)for(let z=-6;z<4;z++)b.add(x+.5,-.25,z+.5,.98,.5,.98,'#d98f86',{j:.04});s.add(b.build());const h=toy(HIM),g=toy(HER);h.position.x=-.47;g.position.x=.47;s.add(h,g);
 return t=>{const e=['open','smile','sad','shout','shut'][Math.floor(t)%5];h.rotation.y=t>=5?1.2:.22;g.rotation.y=t>=5?(t>=6?2.6:-1.2):-.22;h.userData.pose(t,{face:e,armR:t>=5?[-1.1,0,.4]:null});g.userData.pose(t,{face:e==='shout'?'smile':e,wind:.3,armR:t>=5?[-1.1,0,.4]:null})}}}]};
