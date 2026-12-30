// The ocean: a real mirror broken into block-sized facets, with sun glitter and foam. foam = canvas texture laid on the world rectangle [x,z,w,d] (letters can be written in it).
import {THREE,col} from './vox.js';import {Reflector} from '/node_modules/three/examples/jsm/objects/Reflector.js';
export function sea(scene,{cell=.3,rough=1,deep='#123a5a',sun=[0,.2,-1],sunC='#ffd08a',sunP=3,foam=null,rect=[0,0,1,1],rad=420,lod=26,mirror=.9,y=0,q=540}={}){
  const T1=new THREE.DataTexture(new Uint8Array([0,0,0,0]),1,1);T1.needsUpdate=true;
  const m=new Reflector(new THREE.CircleGeometry(rad,64),{textureWidth:q,textureHeight:Math.round(q*16/9),clipBias:.003,multisample:0,shader:{name:'sea',uniforms:{color:{value:null},tDiffuse:{value:null},textureMatrix:{value:null},t:{value:0},deep:{value:new THREE.Color(deep)},fc:{value:new THREE.Color},fn:{value:new THREE.Vector2(20,200)},sd:{value:new THREE.Vector3(...sun).normalize()},sc:{value:col(sunC)},sp:{value:sunP},cl:{value:cell},rg:{value:rough},ld:{value:lod},mr:{value:mirror},fm:{value:foam||T1},fr:{value:new THREE.Vector4(...rect)}},
   vertexShader:'uniform mat4 textureMatrix;varying vec4 u;varying vec3 w;varying float d;void main(){u=textureMatrix*vec4(position,1.);vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;p=viewMatrix*p;d=length(p.xyz);gl_Position=projectionMatrix*p;}',
   fragmentShader:`uniform sampler2D tDiffuse,fm;uniform vec3 deep,fc,sd,sc;uniform vec2 fn;uniform vec4 fr;uniform float t,cl,rg,ld,mr,sp;varying vec4 u;varying vec3 w;varying float d;
    float h1(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
    float H(vec2 p){p/=cl;return (sin(p.x*.31+t*1.1+sin(p.y*.17)*1.4)*.5+sin(p.y*.43-t*1.4+p.x*.12)*.36+sin((p.x+p.y)*.83+t*2.1)*.16+sin((p.x-p.y*1.3)*1.27-t*2.6)*.11);}
    void main(){float l=exp2(floor(max(0.,log2(d/ld))+h1(floor(w.xz/cl*.25))*.35)),c=cl*l;vec2 g=(floor(w.xz/c)+.5)*c;float r=h1(floor(w.xz/c));
     float e=cl*1.2,h0=H(g);vec2 s=vec2(H(g+vec2(e,0.))-h0,H(g+vec2(0.,e))-h0)*.55*rg;s+=(vec2(r,h1(g+3.))-.5)*.16*rg;s/=(1.+l*.16);vec3 n=normalize(vec3(-s.x,1.,-s.y)),V=normalize(cameraPosition-w);
     vec4 q=u;q.xy+=s*u.w*vec2(.16,.30);vec3 R=texture2DProj(tDiffuse,q).rgb;float f=mix(.10,1.,pow(1.-clamp(dot(V,n),0.,1.),2.6));vec3 body=deep*(1.05+h0*.38+(r-.5)*.24);vec3 k=mix(body,R,clamp(f*mr,0.,1.));
     vec3 h=normalize(V+sd);float gl=pow(max(dot(n,h),0.),240.);k+=sc*sp*gl*step(.28,r);float ca=smoothstep(.72,1.1,h0+(r-.5)*.5)*rg;k+=sc*.05*ca;
     vec2 uv=(w.xz-fr.xy)/fr.zw+.5;if(uv.x>0.&&uv.x<1.&&uv.y>0.&&uv.y<1.){vec2 gu=((floor(w.xz/cl)+.5)*cl-fr.xy)/fr.zw+.5;float a=texture2D(fm,vec2(gu.x,1.-gu.y)).r;float o=smoothstep(.30,.62,a+(h1(floor(w.xz/cl)+7.)-.5)*.42);k=mix(k,mix(vec3(.62,.74,.8),vec3(1.12,1.03,.93),.45+.55*a)*(1.+.12*(r-.5)),o*.94);}
     k=mix(k,fc,smoothstep(fn.x,fn.y,d));gl_FragColor=vec4(k,1.);}`}});
  m.getRenderTarget().texture.type=THREE.HalfFloatType;m.rotation.x=-Math.PI/2;m.position.y=y;const U=m.material.uniforms;m.userData.up=t=>{U.t.value=t;if(scene.fog){U.fc.value.copy(scene.fog.color);U.fn.value.set(scene.fog.near,scene.fog.far)}};m.userData.U=U;scene.add(m);return m}
