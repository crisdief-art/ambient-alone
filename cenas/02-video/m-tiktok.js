// Padrao Ambient Alone: video real (15 s, 2K) costurado em base/NNNN.jpg + nevasca 3D em Three.js por cima
import * as T from 'three';
const Q=new URLSearchParams(location.search),W=1080,H=1920,FPS=24,N0=+(Q.get('n')||1388),L=N0/FPS;
const R=new T.WebGLRenderer({preserveDrawingBuffer:true,antialias:false});R.setSize(W,H,false);R.outputColorSpace=T.LinearSRGBColorSpace;R.autoClear=false;
let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
const N=256,g=new Uint8Array(N*N*4);for(let i=0;i<g.length;i++)g[i]=rnd()*256;const nt=new T.DataTexture(g,N,N);nt.wrapS=nt.wrapT=T.RepeatWrapping;nt.minFilter=nt.magFilter=T.LinearFilter;nt.needsUpdate=true;

const U={im:{value:null},nt:{value:nt},p:{value:0}};
const NZ=`uniform sampler2D nt;float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return texture2D(nt,(i+f+.5)/256.).r;}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*vn(p);p=mat2(1.6,-1.2,1.2,1.6)*p+3.7;a*=.5;}return s;}`;

const post=new T.ShaderMaterial({uniforms:U,depthTest:false,depthWrite:false,vertexShader:`varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:`
#define TAU 6.2831853
#define L ${L.toFixed(4)}
varying vec2 v;uniform sampler2D im;uniform float p;${NZ}
float w(float k,float x,float h){return sin(x+TAU*floor(k*L+.5)*p+h);} // k = ciclos por segundo, sempre fecha o laco
float dn(vec2 q,vec2 vel,float per){float n=max(1.,floor(L/per+.5));float a=fract(p*n),b=fract(p*n+.5);float A=1.-abs(2.*a-1.);return mix(fb(q+vel*per*(b-.5)+vec2(37.,11.)),fb(q+vel*per*(a-.5)),smoothstep(0.,1.,A));}
void main(){
 float px=mix(.752,.400,.5-.5*cos(TAU*p));vec2 q=vec2(px+(v.x-.5)*.3164,1.-v.y),as=vec2(1.7778,1.);vec3 c=texture2D(im,vec2(q.x,1.-q.y)).rgb;float t=p*L;
 float raj=clamp(.46+.34*w(.075,-q.x*2.6,0.)+.24*w(.16,-q.x*4.3,1.3),0.,1.);
 // luz da antena pulsa
 float n4=floor(L/4.+.5),u=fract(p*n4),pu=.10+.90*smoothstep(0.,.10,u)*smoothstep(.62,.22,u);
 vec2 g=(q-vec2(.7555,.371))*as;float rr=length(g);float ex=max(c.r-max(c.g,c.b),0.)*smoothstep(.22,.05,rr);c.r-=ex*(1.-pu);c*=1.-.6*(1.-pu)*exp(-rr*rr*26000.);
 // cortinas de neve fina levadas pela rajada
 float casa=smoothstep(.585,.61,q.x)*smoothstep(.965,.94,q.x)*smoothstep(.60,.63,q.y)*smoothstep(.80,.77,q.y);
 vec2 k=vec2(q.x*1.7778-q.y*.34,q.y+q.x*.62);float a1=dn(k*vec2(2.6,6.5),vec2(-.95,-.30),5.),a2=dn(k*vec2(6.,17.)+9.,vec2(-2.7,-.9),3.),a3=dn(k*vec2(15.,52.)+21.,vec2(-7.,-2.6),2.);
 float ct=smoothstep(.42,.80,a1*.55+a2*.30+a3*.15)*(.25+.90*raj);float quente=exp(-length((q-vec2(.716,.665))*as)*6.5);
 c=mix(c,vec3(.35,.385,.385)+vec3(.30,.15,.04)*quente,clamp(ct*.46,0.,.5)*(1.-.62*casa));
 float gr=fract(sin(dot(gl_FragCoord.xy+floor(t*24.)*7.13,vec2(12.9898,78.233)))*43758.5453)-.5;c+=gr*.012;gl_FragColor=vec4(c,1.);}`});
const PS=new T.Scene();PS.add(new T.Mesh(new T.PlaneGeometry(2,2),post));const oc=new T.OrthographicCamera(-1,1,1,-1,0,1);
// neve em 3D de verdade: cada floco tem profundidade, e o vento varia
const S=new T.Scene(),cam=new T.PerspectiveCamera(40,W/H,.1,60);const n=3700,pos=new Float32Array(n*3),a=new Float32Array(n*4);
for(let i=0;i<n;i++){const z=1.4+Math.pow(rnd(),.75)*26;pos.set([rnd(),rnd(),z],i*3);a.set([rnd(),rnd(),rnd(),rnd()],i*4)}
const ge=new T.BufferGeometry();ge.setAttribute('position',new T.BufferAttribute(pos,3));ge.setAttribute('a',new T.BufferAttribute(a,4));
const neve=new T.Points(ge,new T.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,uniforms:U,vertexShader:`
uniform float p;attribute vec4 a;varying float o;varying float bl;varying vec2 dir;varying float qt;void main(){float z=position.z,h=z*.80,w=h*.62;
 float fy=max(1.,floor(${L.toFixed(1)}*(1.15+.75*a.x)/h+.5)),fx=floor(${L.toFixed(1)}*(3.3+1.7*a.y)/w+.5);
 vec3 P;P.y=(fract(position.y-p*fy)-.5)*h;P.x=(fract(position.x+p*fx)-.5)*w+.10*sin(6.28318*(p*floor(3.+4.*a.z)+a.w))*(.4+a.z)+.55*sin(6.28318*p*${Math.max(1,Math.floor(.075*L+.5)).toFixed(1)});P.y+=.05*sin(6.28318*(p*floor(4.+5.*a.w)+a.z));P.z=-z;
 vec4 m=viewMatrix*vec4(P,1.);gl_Position=projectionMatrix*m;float s=(.013+.014*a.z)*2200./z;bl=smoothstep(4.5,1.6,z);dir=normalize(vec2(4.1,1.5));vec2 sc=gl_Position.xy/gl_Position.w*.5+.5;sc.x=mix(.752,.400,.5-.5*cos(6.28318*p))+(sc.x-.5)*.3164;qt=exp(-length((vec2(sc.x,1.-sc.y)-vec2(.716,.66))*vec2(1.7778,1.))*8.)*smoothstep(3.,7.,z);gl_PointSize=max(s*(1.+bl*1.1),1.7)*2.3;o=min(1.,s/1.7)*mix(.50,.13,bl)*(.45+.55*a.w)*smoothstep(28.,14.,z);}`,
fragmentShader:`varying float o,bl,qt;varying vec2 dir;void main(){vec2 g=(gl_PointCoord-.5)*2.;float d=length(vec2(dot(g,dir),dot(g,vec2(-dir.y,dir.x))*2.5));gl_FragColor=vec4(mix(vec3(.74,.79,.79),vec3(1.,.74,.42),qt),(.85+.5*qt)*o*smoothstep(1.,mix(.25,.0,bl),d));}`}));neve.frustumCulled=false;S.add(neve);
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const x=cv.getContext('2d');
const ld=new T.TextureLoader();let ant=null;
window.draw=async(i)=>{const m=await ld.loadAsync('base/'+String(i%N0).padStart(4,'0')+'.jpg');m.colorSpace=T.NoColorSpace;m.generateMipmaps=false;m.minFilter=m.magFilter=T.LinearFilter;U.im.value=m;U.p.value=i/N0;
 R.clear();R.render(PS,oc);R.render(S,cam);if(ant)ant.dispose();ant=m;x.drawImage(R.domElement,0,0);return cv.toDataURL('image/jpeg',.94)};window.ready=1;
