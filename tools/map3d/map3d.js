/* map3d: self-hosted 3D property map (Palm Jebel Ali + Dubai). No keys, no outside services. */
import {WebGLRenderer,Scene,PerspectiveCamera,ShaderMaterial,BufferGeometry,BufferAttribute,InstancedBufferGeometry,InstancedBufferAttribute,
  PlaneGeometry,SphereGeometry,Mesh,TextureLoader,CanvasTexture,Vector2,Vector3,Color,ShapeUtils,LinearMipmapLinearFilter,LinearSRGBColorSpace,NoColorSpace,BackSide,DoubleSide} from 'three';
import CSS from './map3d.css';

const MODES={day:[0,0],sunset:[1,0],night:[0,1]};
const T0={day:'Day',sunset:'Sunset',night:'Night',all:'All Dubai',fly:'Fly along',zin:'Zoom in',zout:'Zoom out',spin:'360° turn',north:'Face north',full:'Full screen',close:'Close',load:'Loading the 3D map',hint:'Drag to turn · pinch to zoom · tap a pin',hintd:'Drag to turn and tilt · right-drag to move · click a pin',frond:'Frond',open3d:'Open in 3D',err:'The 3D map could not load on this device.'};

const GLSL=`
uniform float uTime,uSun,uNight,uFog; uniform vec3 uCam,uLight,uHor,uTop;
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
vec3 grade(vec3 c,float dif){
  float l=dot(c,vec3(.3,.59,.11));
  vec3 d=c*mix(.74,1.06,dif);
  vec3 s=mix(vec3(l),c,.92)*mix(vec3(.60,.56,.70),vec3(1.13,.92,.74),dif);
  vec3 n=mix(vec3(l),c,.7)*mix(vec3(.15,.18,.28),vec3(.24,.28,.41),dif);
  return mix(mix(d,s,uSun),n,uNight);
}
vec3 haze(vec3 c,vec3 w){float d=length(w-uCam);float f=1.-exp(-pow(d/uFog,2.2));return mix(c,uHor,clamp(f,0.,1.)*.96);}
vec3 sky(vec3 r){return mix(uHor,uTop,pow(clamp(r.y,0.,1.),.55));}
`;
const VW=`varying vec2 vU;varying vec3 vW;void main(){vU=uv;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`;
const GROUND=GLSL+`
uniform sampler2D uTex;uniform float uAlpha,uEdge,uCity,uFadeIn,uSea,uBlur;varying vec2 vU;varying vec3 vW;
void main(){
  vec4 t=texture2D(uTex,uBlur>.5?clamp(vU,.03,.97):vU);vec3 c=t.rgb;if(uCity>0.){float l0=dot(c,vec3(.33));c=clamp(mix(vec3(l0),c,1.18)*1.04,0.,1.);}float a=mix(1.,t.a,uAlpha)*uFadeIn;
  float w=smoothstep(.03,.15,c.b-c.r)*smoothstep(.95,.7,c.r);
  vec3 V=uCam-vW;float D=length(V);V/=D;
  float k=smoothstep(4200.,300.,D);
  vec2 p=vW.xz;float tm=uTime;
  vec2 g=vec2(vn(p*.045+tm*.22)-vn(p*.045+vec2(3.1,0.)+tm*.22),vn(p*.05-tm*.18)-vn(p*.05+vec2(0.,2.7)-tm*.18));
  g+=.7*vec2(vn(p*.16+tm*.7)-.5,vn(p*.16+9.-tm*.6)-.5)*k;
  g+=.55*vec2(vn(p*.006+tm*.05)-.5,vn(p*.006+5.-tm*.04)-.5);
  vec3 N=normalize(vec3(g.x*.11,1.,g.y*.11));
  float fr=.03+.55*pow(1.-max(dot(N,V),0.),4.);
  float gr=(vn(p*1.9)+.6*vn(p*4.7)-.8)*smoothstep(900.,120.,D)*(1.-w);c*=1.+gr*.15;
  vec3 col=grade(c,.92);
  vec3 wat=grade(c*vec3(.94,1.05,1.08),.95);wat=mix(wat,c*vec3(1.05,.74,.86)+vec3(.07,.02,.03),uSun*(1.-uNight));
  wat=mix(wat,sky(reflect(-V,N)),fr);
  float sp=pow(max(dot(reflect(-uLight,N),V),0.),mix(220.,90.,uSun));
  wat+=mix(mix(vec3(1.,.97,.9)*.55,vec3(1.,.68,.36)*.85,uSun),vec3(.55,.65,.9)*.35,uNight)*sp;
  col=mix(col,wat,w);
  if(uCity>0.&&uNight>.01){
    float lum=dot(c,vec3(.33)),urban=(1.-w)*smoothstep(.75,.5,lum)*smoothstep(.24,.1,c.r-c.b);
    vec2 q=p/46.;vec2 i=floor(q),f=fract(q)-.5;float r=h21(i);vec2 o=(vec2(h21(i+7.),h21(i+13.))-.5)*.7;
    float dt=exp(-dot(f-o,f-o)*mix(90.,26.,smoothstep(3000.,20000.,D)))*step(.45,r);
    col+=uNight*urban*(dt*vec3(1.,.72,.40)*1.15+vec3(.22,.135,.06));
  }
  vec2 e=min(vU,1.-vU);float ed=uEdge>0.?smoothstep(0.,uEdge,min(e.x,e.y)):1.;
  if(uSea>.5){col=haze(col,vW);a*=ed;}else col=mix(uHor,haze(col,vW),ed);
  gl_FragColor=vec4(col,a);
}`;
const BV=`attribute vec3 aN;attribute vec4 aI;varying vec3 vN,vW;varying vec4 vI;uniform float uRise;
void main(){vN=aN;vI=aI;vec3 p=position;p.y*=uRise;vec4 w=modelMatrix*vec4(p,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`;
/* aI = along-wall metres, height above base of the volume, total height, seed(0..1)+kind */
const BF=GLSL+`
uniform sampler2D uTex;uniform float uRoof;uniform vec4 uMap;varying vec3 vN,vW;varying vec4 vI;
void main(){
  float kind=floor(vI.w),s=fract(vI.w);vec3 N=normalize(vN);
  vec3 V=uCam-vW;float D=length(V);V/=D;
  float H=vI.z;vec3 c,glow=vec3(0.);float refl=0.;
  vec3 wall=mix(vec3(.95,.93,.89),vec3(.86,.81,.73),fract(s*7.3));
  if(H>45.)wall=mix(vec3(.66,.73,.78),vec3(.84,.82,.78),step(.55,fract(s*5.1)));
  if(N.y>.5){
    if(uRoof>.5){c=texture2D(uTex,vec2((vW.x-uMap.x)/uMap.z,1.-(vW.z-uMap.y)/uMap.w)).rgb;c=mix(c,vec3(dot(c,vec3(.33))),.12)*1.1+.05;}
    else{c=H>45.?wall*.86:mix(wall*.98,vec3(.76,.62,.50),step(.72,fract(s*3.7))*.7);}
  }else{
    float fl=H>14.?3.7:3.5,cw=H>45.?3.:(kind>.5?4.2:3.4);
    vec2 q=vec2(vI.x/cw,vI.y/fl);vec2 i=floor(q),f=fract(q);
    float aa=clamp(fwidth(q.x)*1.6,0.,1.),ab=clamp(fwidth(q.y)*1.6,0.,1.);
    float wx=smoothstep(.08-aa,.08+aa,f.x)*smoothstep(.92+aa,.92-aa,f.x);
    float lo=kind>.5?.10:.24;
    float wy=smoothstep(lo-ab,lo+ab,f.y)*smoothstep(.82+ab,.82-ab,f.y);
    float g=wx*wy*(kind>.5?.95:(H>45.?.88:.62));float fade=smoothstep(1.2,.25,max(aa,ab)*.8);
    g=mix(.42,g,fade);
    float r=h21(i+floor(s*311.));
    vec3 gl=mix(vec3(.23,.33,.40),vec3(.38,.50,.57),r*.6+.2*N.x);
    c=mix(wall,gl,g);refl=g;
    c*=mix(.80,1.,smoothstep(0.,min(H,9.),vW.y));
    float on=step(mix(.62,.30,step(.5,kind)),r);
    float ff=smoothstep(3500.,900.,D);
    glow=mix(vec3(1.,.64,.28),vec3(1.,.80,.50),r)*mix(mix(.62*(.6+.4*s),.72*(.5+.5*h21(vec2(floor(vI.x/14.),floor(vI.y/11.)+s*90.))),ff),g*on*1.15,fade);
  }
  float dif=N.y>.5?.96:clamp(dot(N,uLight)*.75+.42,0.,1.);
  vec3 col=grade(c,dif)*(1.-.34*uNight);
  float fr=.06+.5*pow(1.-abs(dot(N,V)),3.);
  col=mix(col,sky(reflect(-V,N)*vec3(1.,1.,1.)),refl*fr*.8*(1.-.5*uNight));
  col+=glow*(uNight*.95+uSun*.34);
  gl_FragColor=vec4(haze(col,vW),1.);
}`;
const TV=`attribute vec3 aP;attribute vec3 aC;attribute float aS;varying vec2 vU;varying vec3 vW,vC;varying float vS;uniform float uRise;
void main(){vU=uv;vC=aC;vS=aS;vec3 r=vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0]),u=vec3(viewMatrix[0][1],viewMatrix[1][1],viewMatrix[2][1]);
 float h=aP.y*uRise;vec3 b=vec3(aP.x,h*.52,aP.z)+modelMatrix[3].xyz;vec3 w=b+(r*(uv.x-.5)*.92+u*(uv.y-.5))*h;vW=w;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`;
const TF=GLSL+`uniform sampler2D uTex;varying vec2 vU;varying vec3 vW,vC;varying float vS;
void main(){vec4 t=texture2D(uTex,vec2((vU.x+floor(vS*3.))/3.,vU.y));if(t.a<.42)discard;vec3 c=vC*(.55+t.g*.95);
 gl_FragColor=vec4(haze(grade(c,.35+.65*vU.y),vW),1.);}`;
const SV=`varying vec3 vR;void main(){vR=position;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position=p.xyww;}`;
const SF=GLSL+`varying vec3 vR;void main(){vec3 r=normalize(vR);vec3 c=mix(uHor,uTop,pow(clamp(r.y,0.,1.),.5));
 float s=max(dot(r,uLight),0.);c+=mix(vec3(1.,.95,.85)*.10,vec3(1.,.55,.25)*.5,uSun)*pow(s,14.)*(1.-uNight);
 if(uNight>.1&&r.y>.02){vec2 q=r.xz/(r.y+.25)*90.;float h=h21(floor(q));c+=uNight*step(.992,h)*.7*smoothstep(.5,.1,length(fract(q)-.5))*smoothstep(.02,.2,r.y);}
 gl_FragColor=vec4(c,1.);}`;
const LF=GLSL+`uniform vec3 uCol;uniform float uA;varying vec2 vU;varying vec3 vW;void main(){gl_FragColor=vec4(uCol,uA);}`;

const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2, clamp=(v,a,b)=>Math.min(b,Math.max(a,v)), mix=(a,b,t)=>a+(b-a)*t;
const wrap=a=>{while(a>Math.PI)a-=2*Math.PI;while(a<-Math.PI)a+=2*Math.PI;return a};
const bin=u=>fetch(u).then(r=>{if(!r.ok)throw Error(u+' '+r.status);return r.arrayBuffer()});
const E=(tag,cls,html)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;return e};
const ic={plus:'<path d="M12 5v14M5 12h14"/>',minus:'<path d="M5 12h14"/>',spin:'<path d="M20 12a8 3.4 0 1 1-3-2.6"/><path d="M17.6 6.2 17.2 9.6 20.6 10"/>',full:'<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',north:'<path d="M12 3 16 13H8z" fill="currentColor"/><path d="M12 21 8 13h8z"/>',back:'<path d="M15 5l-7 7 7 7"/>',x:'<path d="M6 6l12 12M18 6 6 18"/>'};
const svg=n=>`<svg viewBox="0 0 24 24" aria-hidden="true">${ic[n]}</svg>`;

/* growing vertex store for extruded volumes */
class Solid{
  constructor(){this.p=[];this.n=[];this.i=[]}
  wall(ax,az,bx,bz,y0,y1,u,H,w){const dx=bx-ax,dz=bz-az,l=Math.hypot(dx,dz);if(l<.05)return u;const nx=dz/l,nz=-dx/l;
    const v=(x,y,z,uu)=>{this.p.push(x,y,z);this.n.push(nx,0,nz);this.i.push(uu,y-y0,H,w)};
    v(ax,y0,az,u);v(bx,y0,bz,u+l);v(bx,y1,bz,u+l);v(ax,y0,az,u);v(bx,y1,bz,u+l);v(ax,y1,az,u);return u+l}
  prism(pts,y0,y1,seed,kind){
    let a=0;for(let i=0,j=pts.length-1;i<pts.length;j=i++)a+=pts[j].x*pts[i].y-pts[i].x*pts[j].y;
    if(a<0)pts=pts.slice().reverse(); /* outward normals */
    const w=kind+clamp(seed,0,.998);let u=0;const H=y1;
    for(let i=0;i<pts.length;i++){const q=pts[(i+1)%pts.length];u=this.wall(pts[i].x,pts[i].y,q.x,q.y,y0,y1,u,H,w)}
    const f=pts.length===4?[[0,1,2],[0,2,3]]:ShapeUtils.triangulateShape(pts,[]);
    for(const t of f)for(const k of t){this.p.push(pts[k].x,y1,pts[k].y);this.n.push(0,1,0);this.i.push(0,0,H,w)}
  }
  mesh(mat){const g=new BufferGeometry(),A=(n,a,s)=>g.setAttribute(n,new BufferAttribute(new Float32Array(a),s));A('position',this.p,3);A('aN',this.n,3);A('aI',this.i,4);const m=new Mesh(g,mat);m.frustumCulled=false;m.renderOrder=5;return m}
}
const rnd=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};

function treeTex(){
  const S=128,c=document.createElement('canvas');c.width=S*3;c.height=S;const x=c.getContext('2d');
  /* 0,1: palms, 2: round tree. red/green = shade */
  for(let k=0;k<2;k++){const cx=S*k+S/2+(k?-3:3),cy=S*.40;x.lineCap='round';x.strokeStyle='rgb(84,84,84)';x.lineWidth=4.5;x.beginPath();x.moveTo(S*k+S/2,S);x.quadraticCurveTo(S*k+S/2+(k?5:-5),S*.7,cx,cy);x.stroke();
    for(let j=0;j<2;j++)for(let i=0;i<11;i++){const a=(i+j*.5)/11*Math.PI*2+k*.35,L=S*(.36+.08*rnd(i+k*9+j*31)),ux=Math.cos(a)*L,uy=Math.sin(a)*L*.34,g=Math.round((j?150:88)+45*rnd(i+j*7)-30*Math.sin(a));
      let px=cx,py=cy;x.strokeStyle=`rgb(${g},${g},${g})`;
      for(let q=1;q<=12;q++){const t=q/12,X=cx+ux*t,Y=cy+uy*t-L*.52*Math.sin(t*2.1)*(j?1:.55)+L*.62*t*t;x.lineWidth=2.2;x.beginPath();x.moveTo(px,py);x.lineTo(X,Y);x.stroke();
        const l=S*.085*Math.sin(Math.min(1,t*1.15+.12)*Math.PI*.93)+2,dx=X-px,dy=Y-py,n=Math.hypot(dx,dy)||1;x.lineWidth=1.7;for(const sg of[-1,1]){x.beginPath();x.moveTo(X,Y);x.lineTo(X-dy/n*l*sg*.55+dx/n*l*.5,Y+Math.abs(dx/n)*l*.75+l*.25);x.stroke()}px=X;py=Y}}}
  const cx=S*2.5;for(let i=0;i<150;i++){const a=rnd(i)*6.28,r=Math.sqrt(rnd(i+50))*S*.36,px=cx+Math.cos(a)*r,py=S*.46+Math.sin(a)*r*.95,g=70+Math.round(150*clamp(.75-(py/S-.1),0,1));x.fillStyle=`rgb(${g},${g},${g})`;x.beginPath();x.arc(px,py,S*.075,0,7);x.fill()}
  x.fillStyle='rgb(60,60,60)';x.fillRect(cx-3,S*.75,6,S*.24);
  const t=new CanvasTexture(c);t.colorSpace=NoColorSpace;return t;
}

export function mount(root,cfg){
  if(root._m3d)return root._m3d;
  if(!document.getElementById('m3d-css')){const s=E('style');s.id='m3d-css';s.textContent=CSS;document.head.append(s)}
  const T={...T0,...cfg.t},base=cfg.assets||'/map3d/',touch=matchMedia('(pointer:coarse)').matches,small=Math.min(screen.width,screen.height)<700||touch,calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
  const box=E('div','m3d'),cv=E('canvas','m3d-c'),pins=E('div','m3d-pins'),ui=E('div','m3d-ui');box.append(cv,pins,ui);
  const loadEl=E('div','m3d-load',`<i></i><span>${T.load}</span>`);box.append(loadEl);
  let R;
  try{R=new WebGLRenderer({canvas:cv,antialias:!small||devicePixelRatio<2,powerPreference:'high-performance',preserveDrawingBuffer:!!cfg.keep})}catch(e){root.classList.add('m3d-fail');return null}
  root.replaceChildren(box);
  R.outputColorSpace=LinearSRGBColorSpace;let pr=Math.min(devicePixelRatio||1,small?1.75:2);R.setPixelRatio(pr);
  const sc=new Scene(),cam=new PerspectiveCamera(36,1,1,1e5),maxTex=R.capabilities.maxTextureSize,L=new TextureLoader();
  const U={uTime:{value:0},uSun:{value:0},uNight:{value:0},uFog:{value:2e4},uCam:{value:new Vector3},uLight:{value:new Vector3(.5,.7,.4).normalize()},uHor:{value:new Color},uTop:{value:new Color}};
  const mat=(v,f,u,o)=>new ShaderMaterial({vertexShader:v,fragmentShader:f,uniforms:{...U,...u},...o});
  const tex=u=>new Promise((ok,no)=>L.load(base+u,t=>{t.colorSpace=NoColorSpace;t.minFilter=LinearMipmapLinearFilter;t.anisotropy=Math.min(8,R.capabilities.getMaxAnisotropy());ok(t)},undefined,()=>no(Error(u))));
  const dome=new Mesh(new SphereGeometry(1,32,16),mat(SV,SF,{},{side:BackSide,transparent:true,depthTest:false,depthWrite:false}));dome.frustumCulled=false;dome.renderOrder=-10;sc.add(dome);
  const treeT=treeTex();
  const ground=(t,x,z,w,h,o={})=>{const g=new PlaneGeometry(w,h);g.rotateX(-Math.PI/2);const m=new Mesh(g,mat(VW,GROUND,{uTex:{value:t},uAlpha:{value:o.alpha?1:0},uEdge:{value:o.edge||0},uCity:{value:o.city||0},uSea:{value:o.sea?1:0},uBlur:{value:o.blur?1:0},uFadeIn:{value:o.fade?0:1}},{transparent:true,depthTest:false,depthWrite:false}));m.position.set(x+w/2,0,z+h/2);m.renderOrder=o.order||0;m.frustumCulled=false;return m};
  const trees=(arr)=>{ /* arr: [x,h,z,r,g,b,s]… */
    const n=arr.length/7,g=new InstancedBufferGeometry(),q=new PlaneGeometry(1,1);g.index=q.index;g.setAttribute('position',q.attributes.position);g.setAttribute('uv',q.attributes.uv);
    const p=new Float32Array(n*3),c=new Float32Array(n*3),s=new Float32Array(n);for(let i=0;i<n;i++){const o=i*7;p.set([arr[o],arr[o+1],arr[o+2]],i*3);c.set([arr[o+3],arr[o+4],arr[o+5]],i*3);s[i]=arr[o+6]}
    g.setAttribute('aP',new InstancedBufferAttribute(p,3));g.setAttribute('aC',new InstancedBufferAttribute(c,3));g.setAttribute('aS',new InstancedBufferAttribute(s,1));g.instanceCount=n;
    const m=new Mesh(g,mat(TV,TF,{uTex:{value:treeT},uRise:{value:1}},{side:DoubleSide,transparent:true}));m.frustumCulled=false;m.renderOrder=6;return m};
  const bmat=(o={})=>mat(BV,BF,{uTex:{value:o.tex||null},uRoof:{value:o.tex?1:0},uMap:{value:o.map||{x:0,y:0,z:1,w:1}},uRise:{value:o.rise??1}},{side:DoubleSide,transparent:true});
  const ribbon=(pts,w,y,col)=>{const p=[],n=pts.length;for(let i=0;i<n;i++){const a=pts[(i-1+n)%n],b=pts[i],c=pts[(i+1)%n],dx=c[0]-a[0],dz=c[1]-a[1],l=Math.hypot(dx,dz)||1;b.o=[-dz/l*w,dx/l*w]}
    for(let i=0;i<n;i++){const a=pts[i],b=pts[(i+1)%n],v=(q,s)=>p.push(q[0]+q.o[0]*s,y,q[1]+q.o[1]*s);v(a,-1);v(b,-1);v(b,1);v(a,-1);v(b,1);v(a,1)}
    const g=new BufferGeometry();g.setAttribute('position',new BufferAttribute(new Float32Array(p),3));g.setAttribute('uv',new BufferAttribute(new Float32Array(p.length/3*2),2));
    const m=new Mesh(g,mat(VW,LF,{uCol:{value:new Color().setStyle(col,LinearSRGBColorSpace)},uA:{value:.95}},{side:DoubleSide,transparent:true,depthTest:false}));m.renderOrder=3;m.frustumCulled=false;return m};

  /* ---------- scenes ---------- */
  const scenes={};let cur=null,sel=null,mark=null;
  const K=.78,PX=3125,PY=3000,wx=x=>(x-PX)*K,wz=y=>(y-PY)*K;
  async function pja(){
    const [b,isl,buf,fr]=await Promise.all([tex('pja/base.webp'),tex(small||maxTex<4096?'pja/isl-s.webp':'pja/isl.webp'),bin(base+'pja/villas.bin'),fetch(base+'pja/fronds.json').then(r=>r.json())]);
    const G=[],add=m=>{sc.add(m);G.push(m);return m},W=6360*K,H=6800*K,x0=wx(0),z0=wz(0);
    const px=E('canvas');px.width=px.height=1;const pc=px.getContext('2d');pc.fillStyle='#1c657c';pc.fillRect(0,0,1,1);const pt=new CanvasTexture(px);pt.colorSpace=NoColorSpace;
    add(ground(pt,-4e4,-4e4,8e4,8e4,{order:-1}));add(ground(b,wx(-4000),wz(-2400),14255*K,10083*K,{edge:.09,sea:1,order:0}));add(ground(isl,x0,z0,W,H,{order:1}));
    const h=new Uint32Array(buf,0,4);let o=16;const V=new Uint16Array(buf,o,h[0]*6);o+=h[0]*12;const PH=new Uint16Array(buf,o,h[1]*2);o+=h[1]*4;const PP=new Uint16Array(buf,o,h[2]*2);o+=h[2]*4;const TP=new Uint16Array(buf,o,h[3]*2);o+=h[3]*4;const TC=new Uint8Array(buf,o,h[3]*3);
    const S=new Solid();
    for(let i=0;i<h[0];i++){const q=i*6,x=wx(V[q]/4),z=wz(V[q+1]/4),hl=V[q+2]/16*K,hd=V[q+3]/16*K,a=(V[q+4]-20000)/5000,c=Math.cos(a),s=Math.sin(a),r=rnd(i);
      const bx=(l,d,ox=0,oy=0)=>[[-1,-1],[1,-1],[1,1],[-1,1]].map(([u,v])=>{const lx=u*l+ox,ly=v*d+oy;return new Vector2(x+lx*c-ly*s,z+lx*s+ly*c)});
      const side=r>.5?1:-1;
      S.prism(bx(hl*.97,hd*.95),0,4.6,r,1);S.prism(bx(hl*.80,hd*.84,hl*.12*side),4.6,8.6,r,1);S.prism(bx(hl*.46,hd*.56,-hl*.16*side),8.6,11.8,r,1)}
    let k=0;for(let i=0;i<h[1];i++){const n=PH[i*2],w=PH[i*2+1],ht=(w&32767)/10,pts=[];for(let j=0;j<n;j++,k++)pts.push(new Vector2(wx(PP[k*2]),wz(PP[k*2+1])));if(n>2)S.prism(pts,0,ht,rnd(i+9e3),0)}
    add(S.mesh(bmat({tex:isl,map:{x:x0,y:z0,z:W,w:H}})));
    const tr=[];for(let i=0;i<h[3];i++){if(small&&i%5===4)continue;const r=rnd(i+77),g=[TC[i*3]/255,TC[i*3+1]/255,TC[i*3+2]/255];tr.push(wx(TP[i*2]),9+r*5,wz(TP[i*2+1]),g[0]*.40+.16,g[1]*.40+.24,g[2]*.3+.10,(i%6===5?2:i%2)/3+.01)}
    add(trees(tr));
    const F={};for(const f in fr)F[f]={axis:fr[f].axis.map(p=>[wx(p[0]),wz(p[1])]),edge:fr[f].edge.map(p=>[wx(p[0]),wz(p[1])])};
    /* full-resolution photo tiles, only near the camera */
    const cells=[],cw=1590*K,ch=1700*K;for(let r=0;r<4;r++)for(let c=0;c<4;c++)cells.push({n:`pja/c${r}${c}.webp`,x:x0+c*cw,z:z0+r*ch});
    const near=()=>{if(cur!==s||cs.d>1500)return;const R0=cs.d*.75+260;for(const c of cells){const dx=Math.max(c.x-cs.x,0,cs.x-c.x-cw),dz=Math.max(c.z-cs.z,0,cs.z-c.z-ch),d=Math.hypot(dx,dz);c.d=d;
        if(d<R0&&!c.s){c.s=1;tex(c.n).then(t=>{c.m=ground(t,c.x,c.z,cw,ch,{order:2,fade:1});c.m.visible=cur===s;sc.add(c.m);G.push(c.m);fades.push(c.m.material.uniforms.uFadeIn);wake()}).catch(()=>{c.s=0})}}
      const on=cells.filter(c=>c.m).sort((a,b)=>b.d-a.d);while(on.length>(small?5:16)){const c=on.shift();if(c.d<R0)break;sc.remove(c.m);G.splice(G.indexOf(c.m),1);c.m.material.uniforms.uTex.value.dispose();c.m.geometry.dispose();c.m=null;c.s=0}};
    const list=[...Object.keys(F).sort().map(f=>{const a=F[f].axis,m=a[Math.floor(a.length*.62)];const info=(cfg.fronds||{})[f]||{};return{id:'frond-'+f,label:f,round:1,x:m[0],z:m[1],pr:info.hot?3:2,title:`${T.frond} ${f}`,frond:f,...info}}),
      ...(cfg.pjaPins||[]).map(p=>({...p,x:wx(p.px),z:wz(p.py),pr:1}))];
    const s={G,near,list,F,home:{x:0,z:-150,d:small?6900:6100,az:.42,el:.74},lim:{r:3800,min:210,max:12500},floor:.13};
    return s;
  }
  const DX=30000,DZ=21000;
  async function dubai(){
    const [b,city]=await Promise.all([tex(small||maxTex<4096?'dubai/base-s.webp':'dubai/base.webp'),bin(base+'dubai/city.bin')]);
    const G=[],add=m=>{sc.add(m);G.push(m);return m};
    const bc=E('canvas');bc.width=16;bc.height=12;const bx=bc.getContext('2d');bx.imageSmoothingQuality='high';bx.drawImage(b.image,0,0,16,12);const bt=new CanvasTexture(bc);bt.colorSpace=NoColorSpace;
    const far=add(ground(bt,-DX-60000,-DZ-42000,180000,126000,{city:1,order:-1,blur:1})),fu=far.geometry.attributes.uv;for(let i=0;i<fu.count;i++)fu.setXY(i,fu.getX(i)*3-1,fu.getY(i)*3-1);
    add(ground(b,-DX,-DZ,60000,42000,{edge:.05,sea:1,city:1,order:0}));
    const vol=(buf,ox,oz,size,o)=>{const h=new Uint32Array(buf,0,2),H=new Uint16Array(buf,8,h[0]*2),P=new Uint16Array(buf,8+h[0]*4,h[1]*2),k=size/65535,S=new Solid();let j=0;for(let i=0;i<h[0];i++){const n=H[i*2],pts=[];for(let q=0;q<n;q++,j++)pts.push(new Vector2(ox+P[j*2]*k,oz+P[j*2+1]*k));if(o.skip&&o.skip(pts[0]))continue;S.prism(pts,0,H[i*2+1]/10*(o.up||1),rnd(i),0)}return S.mesh(bmat(o))};
    const cityM=add(vol(city,-DX,-DZ,60000,{up:1.15}));
    const list=(cfg.places||[]).map(p=>({...p,x:p.at[0]-DX,z:p.at[1]-DZ,size:p.at[2],pr:p.hot?3:2}));
    const s={G,list,cityM,home:{x:-4600,z:5600,d:37000,az:-.30,el:.80},tallHome:{x:-3600,z:4600,d:43000,az:-1.12,el:.92},lim:{r:26000,min:420,max:66000},floor:.12,near(){}};
    s.load=async p=>{if(p.patch||p.go||p.nopatch)return;p.patch=1;const x=p.x-p.size/2,z=p.z-p.size/2;
      try{const [t,b,tr]=await Promise.all([tex(`dubai/${p.id}.webp`),bin(`${base}dubai/${p.id}.bin`),bin(`${base}dubai/${p.id}-t.bin`)]);
        const g=ground(t,x,z,p.size,p.size,{alpha:1,order:2,fade:1,city:1});
        const m=vol(b,x,z,p.size,{up:1.12,rise:.02});const q=new Uint16Array(tr),a=[],k=p.size/65535;
        for(let i=0;i<q.length/2;i++){if(small&&i%2)continue;const r=rnd(i),v=.75+.5*rnd(i+500);a.push(x+q[i*2]*k,6+r*5,z+q[i*2+1]*k,.28*v,.37*v,.20*v,(i%5<3?2:i%2)/3+.01)}
        const w=trees(a);w.material.uniforms.uRise.value=.02;
        for(const e of[g,m,w]){e.visible=cur===s;add(e)}fades.push(g.material.uniforms.uFadeIn);rises.push(m.material.uniforms.uRise,w.material.uniforms.uRise);wake()}catch(e){p.patch=0}};
    return s;
  }
  const make={pja,dubai};
  async function go(name,view,instant){
    loadEl.classList.add('on');close();
    if(!scenes[name])scenes[name]=await make[name]();
    if(cur)for(const m of cur.G)m.visible=false;
    cur=scenes[name];cur.name=name;for(const m of cur.G)m.visible=true;
    build();cs=null;const h=home();
    if(instant||calm)cs={...h};else{cs={...h,d:h.d*1.5,az:h.az-.5,el:Math.min(1.25,h.el+.35)};fly(h,2600)}
    if(view)pick(view);
    loadEl.classList.remove('on');box.dataset.scene=name;wake();
  }
  const home=()=>{const a=box.clientWidth/box.clientHeight,h={...(a<.9&&cur.tallHome||cur.home)};h.d*=a<1?clamp(.95/a,1,1.75):clamp(1.55/a,.8,1.1);h.d=Math.min(h.d,cur.lim.max);return h};

  /* ---------- camera ---------- */
  let cs=null,tw=null,vel={az:0,el:0},auto=!calm,touched=false,fades=[],rises=[],run=null;
  function fly(to,ms=2200,done){const a={...cs},daz=wrap((to.az??a.az)-a.az),dist=Math.hypot(to.x-a.x,to.z-a.z);tw={a,to:{...a,...to},daz,t:0,ms:calm?1:ms,hump:clamp(dist/Math.max(a.d,to.d)*.35,0,.8),done};wake()}
  function lim(){const l=cur.lim,r=Math.hypot(cs.x,cs.z);cs.d=clamp(cs.d,l.min,l.max);cs.el=clamp(cs.el,cur.floor,1.5);if(r>l.r){cs.x*=l.r/r;cs.z*=l.r/r}}
  const V3=new Vector3;let off=0;
  function place(){
    const c=Math.cos(cs.el),px=cs.x+Math.sin(cs.az)*c*cs.d,pz=cs.z+Math.cos(cs.az)*c*cs.d,py=Math.sin(cs.el)*cs.d+(cs.y||0);
    const W=box.clientWidth,H=box.clientHeight,want=!card.hidden&&W<640?card.offsetHeight*.42:0;off+=(want-off)*(frozen||calm?1:.08);if(Math.abs(off)>.5)cam.setViewOffset(W,H,0,off,W,H);else cam.clearViewOffset();
    cam.position.set(px,py,pz);cam.near=Math.max(1.5,cs.d*.03);cam.far=cs.d*4+7e4;cam.updateProjectionMatrix();cam.lookAt(cs.x,cs.y||0,cs.z);cam.updateMatrixWorld();
    U.uCam.value.copy(cam.position);U.uFog.value=Math.max(cur.name==='pja'?8200:11000,cs.d*2.3);
  }
  const DAYH=[.80,.88,.93],DAYT=[.36,.60,.84],SETH=[.98,.76,.58],SETT=[.42,.47,.68],NIH=[.12,.17,.29],NIT=[.03,.05,.13];
  let mode=MODES[cfg.mode]?cfg.mode:'day',lit=[...MODES[mode]];
  function light(){const [s,n]=lit;U.uSun.value=s;U.uNight.value=n;const m=(a,b,c)=>a.map((v,i)=>mix(mix(v,b[i],s),c[i],n));U.uHor.value.setRGB(...m(DAYH,SETH,NIH),LinearSRGBColorSpace);U.uTop.value.setRGB(...m(DAYT,SETT,NIT),LinearSRGBColorSpace);
    const L=cur&&cur.name==='pja'?[.45,mix(.75,.26,s),.62]:[mix(.62,-.75,s),mix(.72,.27,s),mix(.35,-.35,s)];U.uLight.value.set(...L).normalize()}

  /* ---------- UI ---------- */
  const top=E('div','m3d-top'),back=E('button','m3d-btn m3d-back',svg('back')+`<span>${T.all}</span>`),seg=E('div','m3d-seg'),rail=E('div','m3d-rail'),card=E('div','m3d-card'),hint=E('div','m3d-hint',touch?T.hint:T.hintd),cred=E('div','m3d-cred');
  back.type='button';back.onclick=()=>{if(cur.name==='pja'&&cfg.start!=='pja'||cfg.places&&cur.name==='pja')go('dubai');else{close();fly(home(),2400)}};
  seg.setAttribute('role','group');for(const m of['day','sunset','night']){const b=E('button',m===mode?'on':'',T[m]);b.type='button';b.dataset.m=m;b.setAttribute('aria-pressed',m===mode);b.onclick=()=>setMode(m);seg.append(b)}
  const setMode=m=>{mode=m;for(const b of seg.children){const o=b.dataset.m===m;b.classList.toggle('on',o);b.setAttribute('aria-pressed',o)}box.dataset.mode=m;if(calm)lit=[...MODES[m]];wake()};box.dataset.mode=mode;
  const rb=(n,l,f)=>{const b=E('button','m3d-btn',svg(n));b.type='button';b.title=l;b.setAttribute('aria-label',l);b.onclick=()=>{touched=true;f(b)};rail.append(b);return b};
  rb('plus',T.zin,()=>fly({...cs,d:cs.d*.55},500));rb('minus',T.zout,()=>fly({...cs,d:Math.min(cur.lim.max,cs.d*1.8)},500));
  const spinB=rb('spin',T.spin,()=>{auto=!auto;run=null;spinB.classList.toggle('on',auto);wake()});spinB.classList.toggle('on',auto);
  const northB=rb('north',T.north,()=>{auto=false;spinB.classList.remove('on');fly({...cs,az:north()},900)});
  const north=()=>cur.name==='pja'?-.489*1:0;
  const fs=rb('full',T.full,()=>{if(box.classList.contains('m3d-fs')){box.classList.remove('m3d-fs');document.documentElement.classList.remove('m3d-lock');if(document.fullscreenElement)document.exitFullscreen().catch(()=>{})}else{box.classList.add('m3d-fs');document.documentElement.classList.add('m3d-lock');box.requestFullscreen&&box.requestFullscreen().catch(()=>{})}size()});
  document.addEventListener('fullscreenchange',()=>{if(!document.fullscreenElement&&box.classList.contains('m3d-fs')){box.classList.remove('m3d-fs');document.documentElement.classList.remove('m3d-lock');size()}});
  addEventListener('keydown',e=>{if(e.key==='Escape'){if(box.classList.contains('m3d-fs'))fs.click();else close()}});
  card.setAttribute('role','dialog');card.hidden=true;if(cfg.rtl)card.dir='rtl';top.append(back,seg);ui.append(top,rail,card,hint,cred);
  let els=[];
  function build(){pins.replaceChildren();els=cur.list.map(p=>{const b=E('button','m3d-pin'+(p.round?' rd':'')+(p.hot?' hot':''),p.round?`<b>${p.label}</b>${p.tag?`<i>${p.tag}</i>`:''}`:`<b>${p.label||p.title}</b>${p.tag?`<i>${p.tag}</i>`:''}`);b.type='button';b.setAttribute('aria-label',p.title);b.onclick=e=>{e.stopPropagation();choose(p)};pins.append(b);return{p,b,w:0}});
    back.hidden=!(cur.name==='pja'&&cfg.places);cred.innerHTML=(cfg.credits||{})[cur.name]||'';cred.hidden=!cred.innerHTML}
  function close(){if(mark){sc.remove(mark);mark=null}sel=null;card.hidden=true;run=null;box.classList.remove('has-card');for(const e of els)e.b.classList.remove('on')}
  function choose(p){
    touched=true;hint.classList.add('off');close();sel=p;for(const e of els)e.b.classList.toggle('on',e.p===p);auto=false;spinB.classList.remove('on');
    const wide=box.clientWidth>760;
    if(p.go){fly({x:p.x,z:p.z,d:9000,el:.95,az:north()},2300,()=>go(p.go));return}
    let to;
    if(p.frond){const f=cur.F[p.frond],a=f.axis,m=a[Math.floor(a.length/2)],e=a[a.length-1],q=a[0],dx=e[0]-q[0],dz=e[1]-q[1],ln=Math.hypot(dx,dz);const az=Math.atan2(dx,dz);to={x:m[0]+dx*.05,z:m[1]+dz*.05,d:ln*(wide?1.12:1.75),az,el:.5};mark=ribbon(f.edge,3.2,1.5,'#f1c46a');sc.add(mark)}
    else to={x:p.x,z:p.z,d:p.d||(p.size?p.size*(wide?.62:.86):900),az:p.az??cs.az*.6,el:p.el??.62};
    cur.load&&cur.load(p);fly(to,2600,()=>{if(sel===p&&!calm&&!p.frond){auto=true;spinB.classList.add('on')}});
    const rows=(p.rows||[]).map(([k,v])=>`<div><dt>${k}</dt><dd>${v}</dd></div>`).join('');
    card.innerHTML=`<button type="button" class="m3d-x" aria-label="${T.close}">${svg('x')}</button><h3>${p.title}</h3>${p.sub?`<p>${p.sub}</p>`:''}${rows?`<dl>${rows}</dl>`:''}<div class="m3d-cta">${p.frond?`<button type="button" class="m3d-a fly">${T.fly}</button>`:''}${(p.links||[]).map((l,i)=>`<a class="m3d-a${l.wa?' m3d-wa':''}" href="${l.href}"${/^https?:/.test(l.href)?' target="_blank" rel="noopener"':''}>${l.t}</a>`).join('')}</div>${p.note?`<small>${p.note}</small>`:''}`;
    card.querySelector('.m3d-x').onclick=()=>{close();fly(home(),2200)};const fb=card.querySelector('.fly');if(fb)fb.onclick=()=>flyFrond(p.frond);
    card.hidden=false;box.classList.add('has-card');
    try{window.gtag&&gtag('event','map3d_open',{place:p.id})}catch(e){}
    root.dispatchEvent(new CustomEvent('map3d:select',{detail:{id:p.id},bubbles:true}));
  }
  const pick=id=>{const p=cur.list.find(p=>p.id===id);if(p)choose(p)};
  function flyFrond(f){const a=cur.F[f].axis,ln=[0];for(let i=1;i<a.length;i++)ln.push(ln[i-1]+Math.hypot(a[i][0]-a[i-1][0],a[i][1]-a[i-1][1]));const at=s=>{let i=1;while(i<a.length-1&&ln[i]<s)i++;const t=clamp((s-ln[i-1])/(ln[i]-ln[i-1]),-.5,1.6);return[mix(a[i-1][0],a[i][0],t),mix(a[i-1][1],a[i][1],t)]};const L=ln[ln.length-1];
    const st=s=>{const p=at(s),q=at(Math.max(0,s-90)),r=at(s+60);return{x:p[0],z:p[1],az:Math.atan2(q[0]-r[0],q[1]-r[1]),d:210,el:.30}};
    fly(st(40),1900,()=>{run={s:40,L,st}})}

  /* pin layout: near ones win, no overlaps */
  function layout(){
    const w=box.clientWidth,h=box.clientHeight,used=[];
    const o=els.map(e=>{V3.set(e.p.x,e.p.round?14:cs.d*.006,e.p.z);const d=V3.distanceTo(cam.position);V3.project(cam);return{e,x:(V3.x*.5+.5)*w,y:(-V3.y*.5+.5)*h,d,ok:V3.z<1}}).sort((a,b)=>(b.e.p===sel)-(a.e.p===sel)||b.e.p.pr-a.e.p.pr||a.d-b.d);
    for(const q of o){const b=q.e.b;if(!q.e.w){b.classList.remove('dot');q.e.w=b.offsetWidth;q.e.h=b.offsetHeight}const W=q.e.w/2+3,H=q.e.h+5;
      let ok=q.ok&&q.x>-W&&q.x<w+W&&q.y>14&&q.y<h+10&&(!run||q.e.p===sel);
      if(ok)for(const u of used)if(Math.abs(u.x-q.x)<u.W+W&&q.y>u.y-u.H&&q.y-H<u.y){ok=q.e.p.round&&cur.name==='pja'&&Math.abs(u.x-q.x)>u.W*1.2;if(!ok)break}
      const dot=!ok&&!q.e.p.round&&!run&&q.ok&&q.x>8&&q.x<w-8&&q.y>60&&q.y<h-8;if(ok)used.push({x:q.x,y:q.y,W,H});b.style.transform=`translate3d(${q.x.toFixed(1)}px,${q.y.toFixed(1)}px,0) translate(-50%,-100%)`;b.classList.toggle('hid',!ok&&!dot);b.classList.toggle('dot',dot);b.tabIndex=ok||dot?0:-1}
    northB.firstChild.style.transform=`rotate(${(cs.az-north())}rad)`;
  }

  /* ---------- input ---------- */
  const P=new Map;let pinch=null,down=null,active=false;
  const hitG=(x,y)=>{const r=cv.getBoundingClientRect();V3.set((x-r.left)/r.width*2-1,-(y-r.top)/r.height*2+1,.5).unproject(cam).sub(cam.position);if(V3.y>-1e-3)return null;const t=-cam.position.y/V3.y;return[cam.position.x+V3.x*t,cam.position.z+V3.z*t]};
  const pan=(dx,dy)=>{const k=cs.d*.0011*(700/box.clientHeight),s=Math.sin(cs.az),c=Math.cos(cs.az);cs.x-=(dx*c+dy*s/Math.sin(Math.max(cs.el,.35)))*k;cs.z-=(-dx*s+dy*c/Math.sin(Math.max(cs.el,.35)))*k};
  const stop=()=>{touched=true;auto=false;run=null;tw=null;spinB.classList.remove('on');hint.classList.add('off')};
  cv.addEventListener('pointerdown',e=>{if(!cs)return;active=true;P.set(e.pointerId,[e.clientX,e.clientY]);try{cv.setPointerCapture(e.pointerId)}catch(_){}down=P.size===1?{x:e.clientX,y:e.clientY,t:performance.now(),b:e.button||e.shiftKey?1:0}:null;pinch=null;vel.az=vel.el=0;wake()});
  cv.addEventListener('pointermove',e=>{const p=P.get(e.pointerId);if(!p)return;const dx=e.clientX-p[0],dy=e.clientY-p[1];p[0]=e.clientX;p[1]=e.clientY;
    if(P.size===1){if(down&&Math.hypot(e.clientX-down.x,e.clientY-down.y)<5)return;if(!tw||touched)stop();else stop();if(down)down.m=1;if(down&&down.b)pan(dx,dy);else{const k=2.6/box.clientWidth**.5/14;vel.az=-dx*k;vel.el=dy*k*.8;cs.az+=vel.az;cs.el+=vel.el}}
    else if(P.size===2){stop();const [a,b]=[...P.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]),g=Math.atan2(b[1]-a[1],b[0]-a[0]),mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2;if(pinch){cs.d*=pinch.d/Math.max(d,1);cs.az+=wrap(g-pinch.g);pan(mx-pinch.x,my-pinch.y)}pinch={d,g,x:mx,y:my}}
    lim();wake()});
  const up=e=>{if(!P.has(e.pointerId))return;P.delete(e.pointerId);pinch=null;if(e.type==='pointerup'&&down&&!down.m&&performance.now()-down.t<450)tap(e.clientX,e.clientY);if(P.size===0)down=null;wake()};
  cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);cv.addEventListener('contextmenu',e=>e.preventDefault());cv.addEventListener('pointerleave',()=>{active=false});
  cv.addEventListener('wheel',e=>{if(!(active||e.ctrlKey||box.classList.contains('m3d-fs'))||!cs)return;e.preventDefault();stop();cs.d*=Math.exp(clamp(e.deltaY,-120,120)*.0016*(e.ctrlKey?3:1));lim();wake()},{passive:false});
  function tap(x,y){const g=hitG(x,y);if(!g)return;let best=null,bd=1e9;
    if(cur.F){for(const f in cur.F)for(const p of cur.F[f].axis){const d=Math.hypot(p[0]-g[0],p[1]-g[1]);if(d<bd){bd=d;best=f}}if(bd<85&&(!sel||sel.frond!==best))return pick('frond-'+best)}
    else{for(const p of cur.list){const d=Math.hypot(p.x-g[0],p.z-g[1]);if(d<bd){bd=d;best=p}}if(best&&bd<best.size*.5&&best!==sel)return choose(best)}
    stop();fly({...cs,x:g[0],z:g[1],d:Math.max(cur.lim.min*1.4,cs.d*.72)},800)}

  /* ---------- loop ---------- */
  let vis=true,raf=0,last=0,slow=0,cnt=0,frozen=!!cfg.frozen;
  const size=()=>{const w=box.clientWidth,h=box.clientHeight;if(!w||!h)return;R.setSize(w,h,false);cam.aspect=w/h;for(const e of els)e.w=0;wake()};
  new ResizeObserver(size).observe(box);
  new IntersectionObserver(e=>{vis=e[0].isIntersecting;if(vis)wake()},{rootMargin:'80px'}).observe(box);
  document.addEventListener('visibilitychange',()=>{if(!document.hidden)wake()});
  const wake=()=>{if(!raf&&!frozen)raf=requestAnimationFrame(tick)};
  function step(dt){
    U.uTime.value+=dt;
    if(tw){tw.t+=dt*1000/tw.ms;const t=ease(Math.min(1,tw.t)),{a,to}=tw;cs.x=mix(a.x,to.x,t);cs.z=mix(a.z,to.z,t);cs.d=Math.exp(mix(Math.log(a.d),Math.log(to.d),t)+Math.sin(Math.PI*t)*tw.hump);cs.el=mix(a.el,to.el,t);cs.az=a.az+tw.daz*t;if(tw.t>=1){const d=tw.done;tw=null;d&&d()}}
    else if(run){run.s+=dt*62;if(run.s>run.L){run=null}else{const q=run.st(run.s);cs.x+=(q.x-cs.x)*Math.min(1,dt*3);cs.z+=(q.z-cs.z)*Math.min(1,dt*3);cs.az+=wrap(q.az-cs.az)*Math.min(1,dt*1.6);cs.d=q.d;cs.el=q.el}}
    else if(auto&&!P.size)cs.az+=dt*.045;
    else if(!P.size&&(Math.abs(vel.az)>1e-5||Math.abs(vel.el)>1e-5)){cs.az+=vel.az;cs.el+=vel.el;const k=Math.pow(.02,dt);vel.az*=k;vel.el*=k}
    lim();const g=MODES[mode],k=1-Math.exp(-dt*3.2);lit[0]+=(g[0]-lit[0])*k;lit[1]+=(g[1]-lit[1])*k;
    fades=fades.filter(u=>(u.value=Math.min(1,u.value+dt*1.6))<1);rises=rises.filter(u=>(u.value=Math.min(1,u.value+dt*.75))<1);
  }
  function draw(){light();place();R.render(sc,cam);layout()}
  function tick(t){raf=0;if(!vis||document.hidden||!cur||!cs){last=0;return}
    const dt=last?Math.min(.05,(t-last)/1000):.016;if(last){const ms=t-last;slow=slow*.94+ms*.06;if(++cnt>50&&slow>30&&pr>.9){pr=Math.max(.85,pr*.82);R.setPixelRatio(pr);size();cnt=0;slow=16}}last=t;
    step(dt);draw();if(cnt%12===0)cur.near();cnt++;
    if(!calm||tw||run||P.size||fades.length||rises.length||Math.abs(vel.az)>1e-4)wake();else last=0}
  const api={go,pick,setMode,close,get state(){return{...cs}},get scene(){return cur&&cur.name},cfg,
    shot:async(v,m)=>{if(m){setMode(m);lit=[...MODES[m]]}tw=null;run=null;auto=false;if(v)Object.assign(cs,v);cur.near();for(let i=0;i<40;i++){await new Promise(r=>setTimeout(r,100));if(i>14&&!fades.length)break;for(const u of[...fades,...rises])u.value=1;fades=[];rises=[]}for(const u of[...fades,...rises])u.value=1;U.uTime.value=7;draw();draw()},settle:()=>{let n=0;while(tw&&n++<9)step(1);auto=false}};
  root._m3d=api;size();
  api.ready=go(cfg.start||'dubai',cfg.open,cfg.instant).catch(e=>{console.warn('map3d',e);root.classList.add('m3d-fail');loadEl.innerHTML=`<span>${T.err}</span>`;loadEl.classList.add('on')});
  return api;
}
