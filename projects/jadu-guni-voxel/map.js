// The whole island from the sky, for the storyboard only
import F from './film.js';const k=F.takes[0];export default {...F,takes:[{...k,keys:[{t:0,p:[0,255,250],l:[0,0,14],fov:52},{t:44,p:[0,255,250],l:[0,0,14],fov:52}],env:k.env.map(e=>({...e,near:500,far:1500,size:170}))}]};
