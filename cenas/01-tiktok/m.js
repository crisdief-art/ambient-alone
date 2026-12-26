import * as T from 'three';
const W=1080,H=1920,L=+(new URLSearchParams(location.search).get('v')||20);
const R=new T.WebGLRenderer({preserveDrawingBuffer:true,antialias:false});R.setSize(W,H,false);R.outputColorSpace=T.LinearSRGBColorSpace;R.autoClear=false;
let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
const N=256,g=new Uint8Array(N*N*4);for(let i=0;i<g.length;i++)g[i]=rnd()*256;const nt=new T.DataTexture(g,N,N);nt.wrapS=nt.wrapT=T.RepeatWrapping;nt.minFilter=nt.magFilter=T.LinearFilter;nt.needsUpdate=true;
const ld=new T.TextureLoader();const [im,mk]=await Promise.all(['cena.jpg','mask.png'].map(f=>ld.loadAsync(f)));for(const x of[im,mk]){x.colorSpace=T.NoColorSpace;x.generateMipmaps=false;x.minFilter=x.magFilter=T.LinearFilter;x.wrapS=x.wrapT=T.MirroredRepeatWrapping}
const U={im:{value:im},mk:{value:mk},nt:{value:nt},p:{value:0}};
const NZ=`uniform sampler2D nt;float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return texture2D(nt,(i+f+.5)/256.).r;}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*vn(p);p=mat2(1.6,-1.2,1.2,1.6)*p+3.7;a*=.5;}return s;}`;
const post=new T.ShaderMaterial({uniforms:U,depthTest:false,depthWrite:false,vertexShader:`varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:`
#define TAU 6.2831853
#define L ${L.toFixed(1)}
varying vec2 v;uniform sampler2D im,mk;uniform float p;${NZ}
vec3 I(vec2 q){return texture2D(im,vec2(q.x,1.-q.y)).rgb;}
vec3 K(vec2 q){return texture2D(mk,vec2(q.x,1.-q.y)).rgb;}
float w(float k,float x,float h){return sin(x+TAU*floor(k*L+.5)*p+h);} // k = ciclos por segundo, sempre fecha o laco
// ruido que anda e fecha o laco: duas fases que se revezam
float dn(vec2 q,vec2 vel,float per){float n=max(1.,floor(L/per+.5));float a=fract(p*n),b=fract(p*n+.5);float A=1.-abs(2.*a-1.);return mix(fb(q+vel*per*(b-.5)+vec2(37.,11.)),fb(q+vel*per*(a-.5)),smoothstep(0.,1.,A));}
void main(){
 float px=mix(.243,.722,.5-.5*cos(TAU*p));vec2 q=vec2(px+(v.x-.5)*.3164,1.-v.y);
 // camera: empurra devagar e volta; o perto anda mais que o longe
 float z=.985-.012*(.5-.5*cos(TAU*p));q=(q-vec2(.45,.55))*z+vec2(.45,.55);
 float hz=.658;float sea=smoothstep(hz-.002,hz+.012,q.y);float d=clamp((q.y-hz)/(1.-hz),0.,1.);
 vec3 k0=K(q);float near=max(k0.r,sea*d);
 q+=vec2(sin(TAU*p)*.0016,cos(TAU*p)*.0006)*(near-.35);
 vec3 k=K(q);float ilha=k.r;
 vec3 c;
 // mar
 float persp=1./(d*1.25+.05);vec2 s=vec2((q.x-.45)*persp*9.,persp*5.);
 float amp=sea*(1.-ilha)*(.15+.85*d);
 vec3 raw=I(q);float gelo=smoothstep(.30,.52,dot(raw,vec3(.33)))*smoothstep(-.02,.06,raw.b-raw.r);
 float big=w(.22,s.x*.9+s.y*2.2,0.)+.7*w(.31,-s.x*1.3+s.y*3.1,1.7)+.5*w(.17,s.x*.4+s.y*1.2,4.);
 float hi=w(.55,s.x*5.1+s.y*9.,0.)+w(.7,-s.x*7.3+s.y*13.,2.1)+.8*w(.9,s.x*11.+s.y*21.,.7)+.6*w(1.1,-s.x*17.+s.y*17.,3.3);
 float hx=w(.47,s.x*4.3+s.y*12.,1.1)+w(.8,-s.x*9.+s.y*7.,4.4);
 vec2 o=vec2(hx*.0011*(1.-gelo*.85)+big*.0009,big*.0024+hi*.00105*(1.-gelo*.85))*amp;
 // ceu: nuvens andando
 float ceu=(1.-sea)*(1.-k.g)*(1.-k.b)*smoothstep(.43,.30,q.y);
 float a=fract(p*max(1.,floor(L/20.+.5))),b=fract(a+.5),A=smoothstep(0.,1.,1.-abs(2.*a-1.));
 vec2 vel=vec2(.030,-.004)*(.6+.8*vn(q*vec2(5.,7.)));
 vec3 c1=I(q+o-vel*(a-.5)*ceu),c2=I(q+o-vel*(b-.5)*ceu);c=mix(c2,c1,A);
 // brilho das cristas e reflexo quente cintilando
 float cr=smoothstep(1.2,3.2,hi+big*.5)*amp*(1.-gelo);c*=1.+cr*.35;c-=c*smoothstep(1.,3.2,-hi-big*.5)*amp*.22*(1.-gelo);
 float quente=smoothstep(.06,.30,c.r-c.b);c*=1.+quente*sea*(1.-ilha)*(.32*sin(hi*1.7+hx));
 // janelas: lampiao respirando
 float lp=.5*w(.35,0.,0.)+.3*w(.9,0.,1.)+.2*w(1.7,0.,2.);
 float jan=smoothstep(.10,.35,c.r-c.b)*smoothstep(.55,.57,q.y)*smoothstep(.645,.63,q.y)*step(q.x,.37);c*=1.+jan*.07*lp;
 vec2 as=vec2(1.7778,1.);c+=vec3(1.,.52,.16)*(.030+.008*lp)*exp(-length((q-vec2(.302,.602))*as)*13.)+vec3(1.,.52,.16)*.018*exp(-length((q-vec2(.222,.601))*as)*16.);
 // nevoa em camadas
 float far=(1.-ilha)*smoothstep(.98,.40,q.y);
 float n1=dn(vec2(q.x*4.2,q.y*7.),vec2(-.050,.004),20.),n2=dn(vec2(q.x*8.+9.,q.y*15.),vec2(-.11,.0),14.);
 float band=exp(-pow((q.y-.60)/.13,2.))+.75*exp(-pow((q.y-.20)/.13,2.))*k.b;
 float f=far*(1.-k.g*.55)*band*smoothstep(.36,.72,n1*.65+n2*.35)*.62;c=mix(c,vec3(.255,.335,.415),f);
 float lo=sea*(1.-ilha)*smoothstep(.80,.66,q.y)*smoothstep(.45,.75,n2)*.30;c=mix(c,vec3(.24,.32,.40),lo);
 // fumaca da chamine
 {vec2 e=(q-vec2(.2335,.485))*as;float up=-e.y;float x=e.x-up*up*2.2-up*.25-.012*(dn(vec2(up*16.,3.),vec2(-1.2,0.),6.)-.5)*step(0.,up)*up*40.;float wd=.005+up*.24;float sm=smoothstep(0.,.012,up)*smoothstep(.20,.03,up)*exp(-x*x/(wd*wd));sm*=.35+.9*dn(vec2(e.x*13.,e.y*11.),vec2(-.2,1.3),4.);c=mix(c,vec3(.47,.53,.59),clamp(sm*.40,0.,.6));}
 // luzes vermelhas
 float t=p*L;float n4=max(1.,floor(L/4.+.5));float u=fract(p*n4);float pu=.06+.94*smoothstep(0.,.10,u)*smoothstep(.60,.22,u);float u2=fract(u+.5);float pt=.25+.75*smoothstep(0.,.10,u2)*smoothstep(.62,.25,u2);
 vec2 bc=vec2(.1618,.1755);vec2 e=(q-bc)*as;float zona=exp(-e.y*e.y*900.)*smoothstep(.62,.0,abs(e.x));float exc=max(c.r-max(c.g,c.b*.72),0.);
 c.r-=exc*zona*(1.-pu);c.gb-=max(c.gb-vec2(.32,.36),0.)*exp(-dot(e,e)*9000.)*(1.-pu);
 float r=length(e);c+=vec3(1.,.10,.08)*pu*(.16*exp(-r*26.)+.05*exp(-r*7.));
 float ex2=max(c.r-max(c.g,c.b),0.)*smoothstep(.50,.505,q.x)*step(q.y,.46);c.r-=ex2*(1.-pt);c.r+=ex2*pt*.35;
 c+=vec3(.9,.10,.08)*pu*.05*sea*(1.-ilha)*exp(-pow((q.x-.163)*22.,2.))*smoothstep(.2,2.5,hi)*d;
 float gr=fract(sin(dot(gl_FragCoord.xy+floor(t*30.)*7.13,vec2(12.9898,78.233)))*43758.5453)-.5;c+=gr*.012;
 gl_FragColor=vec4(c,1.);}`});
const PS=new T.Scene();PS.add(new T.Mesh(new T.PlaneGeometry(2,2),post));const oc=new T.OrthographicCamera(-1,1,1,-1,0,1);
// neve em 3D de verdade: cada floco tem profundidade, e o vento varia
const S=new T.Scene(),cam=new T.PerspectiveCamera(40,W/H,.1,60);const n=1300,pos=new Float32Array(n*3),a=new Float32Array(n*4);
for(let i=0;i<n;i++){const z=1.4+Math.pow(rnd(),.75)*26;pos.set([rnd(),rnd(),z],i*3);a.set([rnd(),rnd(),rnd(),rnd()],i*4)}
const ge=new T.BufferGeometry();ge.setAttribute('position',new T.BufferAttribute(pos,3));ge.setAttribute('a',new T.BufferAttribute(a,4));
const neve=new T.Points(ge,new T.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,uniforms:U,vertexShader:`
uniform float p;attribute vec4 a;varying float o;varying float bl;void main(){float z=position.z,h=z*.80,w=h*.62;
 float fy=max(1.,floor(${L.toFixed(1)}*(.55+.45*a.x)/h+.5)),fx=floor(${L.toFixed(1)}*(.75+.5*a.y)/w+.5);
 vec3 P;P.y=(fract(position.y-p*fy)-.5)*h;P.x=(fract(position.x+p*fx)-.5)*w+.10*sin(6.28318*(p*floor(3.+4.*a.z)+a.w))*(.4+a.z);P.z=-z;
 vec4 m=viewMatrix*vec4(P,1.);gl_Position=projectionMatrix*m;float s=(.013+.014*a.z)*2300./z;bl=smoothstep(4.5,1.6,z);gl_PointSize=max(s*(1.+bl*1.1),1.7);o=min(1.,s/1.7)*mix(.50,.13,bl)*(.45+.55*a.w)*smoothstep(28.,14.,z);}`,
fragmentShader:`varying float o,bl;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(.74,.82,.90,o*smoothstep(1.,mix(.25,.0,bl),d));}`}));neve.frustumCulled=false;S.add(neve);
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const x=cv.getContext('2d');
window.draw=(t)=>{U.p.value=(t/L)%1;R.clear();R.render(PS,oc);R.render(S,cam);x.drawImage(R.domElement,0,0);return cv.toDataURL('image/jpeg',.94)};window.ready=1;
