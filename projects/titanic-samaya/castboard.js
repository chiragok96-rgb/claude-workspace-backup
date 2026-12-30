import {THREE,K,EN,PL,obj,V3} from './kit.js';import {studio} from './dolls.js';import {ROSE,JACK,OLD,SWIM,IVORY,curls,P9,SIL} from './cast.js';
const E={sky:{top:'#b9c4d8',mid:'#dfe0e2',low:'#f3e9dc',midAt:.3,stars:0,gain:1},fog:['#eee4d8',30,110],sun:{dir:[-.5,.6,.8],color:'#ffeed8',power:2.0,size:8},ambient:['#ffffff','#c0a898',1.1],look:{bloom:.3,exposure:1.0,sat:1.06}};
const pose=(m,o)=>m.userData.pose(1.6,{face:'open',wind:.4,...o});
const B=(n,l,f)=>K(n*10,n*10+9,{...E,env:[EN(n*10,E),EN(n*10+9,E)]},[[n*10,[0,1.45,4.4],l,38],[n*10+9,[0,1.45,4.4],l,38]],s=>{s.add(obj(b=>b.add(0,-.1,0,14,.2,14,'#c9a27a')));f(s)});
export default{dur:200,fonts:[],after:studio,takes:[B(0,[0,1.05,0],s=>{const a=P9(s,ROSE,-.45,0,0,.25);curls(a);pose(a,{face:'smile'});const b=P9(s,JACK,.45,0,.1,-.2);pose(b,{armL:[-.3,.4,.6],armR:[-.2,.3,.3],tilt:.06})}),
 B(1,[0,1.05,0],s=>{const a=P9(s,SWIM,-.55,0,0,.2);curls(a);pose(a,{face:'sad'});const b=P9(s,IVORY,.45,0,.1,-.3);curls(b);pose(b,{face:'shy'})}),
 B(2,[0,1.05,0],s=>{const a=P9(s,OLD,-.55,0,0,.2);curls(a,{cols:SIL,len:.4,curl:1.3});pose(a,{face:'smile'});const b=P9(s,ROSE,.4,0,-.1,2.6);curls(b);pose(b);const c=P9(s,JACK,1.2,0,-1,2.5);pose(c)})]};
