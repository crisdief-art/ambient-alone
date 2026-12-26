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
 float px=mix(.752,.400,.5-.5*cos(TAU*p));vec2 q=vec2(px+(v.x-.5)*.3164,1.-v.y),as=vec2(1.7778,1.);
 float z=.985-.012*(.5-.5*cos(TAU*p));q=(q-vec2(.60,.58))*z+vec2(.60,.58);
 vec3 k0=K(q);float gelo=smoothstep(.79,.83,q.y);float d=clamp((q.y-.80)/.20,0.,1.);
 q+=vec2(sin(TAU*p)*.0016,cos(TAU*p)*.0005)*(max(max(k0.r,gelo),k0.g*.6)-.4);
 vec3 k=K(q);float casa=k.r;
 // arvores respirando no vento
 float alt=clamp((.76-q.y)*3.,0.,1.);float raj=.6+.4*w(.10,q.x*5.,0.);
 vec2 o=vec2((w(.23,q.x*31.+q.y*9.,0.)+.6*w(.41,q.x*67.,2.)+.35*w(.83,q.x*140.+q.y*40.,1.))*.00085*raj,0.)*k.g*(1.-casa)*alt;
 // fumaca da propria foto subindo
 vec2 e=(q-vec2(.8205,.553))*as;float up=-e.y;float zf=smoothstep(.0,.015,up)*smoothstep(.17,.10,up)*smoothstep(-.02,.0,e.x)*smoothstep(.20,.13,e.x);
 float a=fract(p*max(1.,floor(L/5.+.5))),b=fract(a+.5),A=smoothstep(0.,1.,1.-abs(2.*a-1.));vec2 vf=vec2(.020,-.024)*zf;
 vec3 c=mix(I(q+o-vf*(b-.5)),I(q+o-vf*(a-.5)),A);
 // brilhos soltos do gelo, longe da casa, ficam discretos
 float qn=smoothstep(.05,.25,c.r-c.b);c=mix(c,vec3(dot(c,vec3(.3,.6,.1)))*vec3(.95,1.,1.),qn*gelo*smoothstep(.56,.48,q.x)*.8);
 c*=1.+qn*gelo*.22*sin(w(.35,q.y*160.,0.)*2.+q.x*70.);
 // lampiao e janelas
 float lp=.45*w(.33,0.,0.)+.30*w(.87,0.,1.)+.25*w(1.9,0.,2.);float mau=smoothstep(.965,.99,sin(TAU*p*2.+1.))*(.5+.5*w(7.,0.,0.));
 float jan=smoothstep(.10,.35,c.r-c.b)*casa;c*=1.+jan*(.06*lp-.16*mau*step(abs(q.x-.716),.045));
 c+=vec3(1.,.55,.20)*(.050+.010*lp-.022*mau)*exp(-length((q-vec2(.716,.648))*as)*15.);
 c+=vec3(1.,.50,.16)*(.020+.005*lp)*(exp(-length((q-vec2(.651,.70))*as)*17.)+exp(-length((q-vec2(.792,.69))*as)*17.));
 c+=vec3(1.,.55,.20)*.05*(1.+.3*lp)*gelo*exp(-pow((q.x-.71)*9.,2.))*smoothstep(1.,.80,q.y);
 // nevoa: passa na frente da esfera e entre as arvores
 float n1=dn(vec2(q.x*3.6,q.y*5.5),vec2(-.055,.004),20.),n2=dn(vec2(q.x*7.+9.,q.y*13.),vec2(-.12,.0),13.);
 float ceu=(1.-casa)*(1.-k.g*.75)*(1.-gelo);
 float f=ceu*smoothstep(.34,.72,n1*.68+n2*.32)*(.34+.40*k.b*smoothstep(.0,.45,q.y));c=mix(c,vec3(.205,.228,.226),f);
 float base=exp(-pow((q.y-.735)/.055,2.))*(1.-casa)*smoothstep(.70,.30,q.x);c=mix(c,vec3(.22,.245,.245),base*smoothstep(.35,.7,n2)*.55);
 // neve rasteira correndo no gelo
 float per=1./(d+.16);vec2 r=vec2((q.x-.5)*per*2.2,per*4.2);float sp=dn(vec2(r.x*1.6,r.y*7.),vec2(-.55,.05),5.);float sp2=dn(vec2(r.x*4.+5.,r.y*15.),vec2(-1.3,.1),3.);
 float st=smoothstep(.50,.80,sp*.6+sp2*.4)*gelo*(.4+.6*raj);c=mix(c,vec3(.30,.335,.335)+vec3(.22,.11,.03)*exp(-pow((q.x-.71)*7.,2.))*(1.-d),st*.50);
 // luz da antena; a esfera responde, uma luz de cada vez
 float t=p*L;float n4=max(1.,floor(L/4.+.5));float u=fract(p*n4);float pu=.05+.95*smoothstep(0.,.10,u)*smoothstep(.60,.22,u);
 vec2 g=(q-vec2(.7555,.375))*as;float rr=length(g);float ex=max(c.r-max(c.g,c.b),0.)*smoothstep(.05,.02,rr);c.r-=ex*(1.-pu);c+=vec3(1.,.08,.06)*pu*(.45*exp(-rr*70.)+.09*exp(-rr*12.));
 float ex2=max(c.r-max(c.g,c.b)-.03,0.)*k.b;float n5=max(1.,floor(L/10.+.5));float fase=fract(p*n5-(q.x-.12)*1.35);float re=smoothstep(0.,.05,fase)*smoothstep(.34,.08,fase);c.r+=ex2*(re*3.2-.55);c.g+=ex2*re*.4;
 c=max(c,0.);c=mix(c,c*vec3(.95,1.02,1.04),.6);c=mix(c,c*c*(3.-2.*c),.55)*1.30;
 float gr=fract(sin(dot(gl_FragCoord.xy+floor(t*30.)*7.13,vec2(12.9898,78.233)))*43758.5453)-.5;c+=gr*.012;gl_FragColor=vec4(c,1.);}`});
const PS=new T.Scene();PS.add(new T.Mesh(new T.PlaneGeometry(2,2),post));const oc=new T.OrthographicCamera(-1,1,1,-1,0,1);
// neve em 3D de verdade: cada floco tem profundidade, e o vento varia
const S=new T.Scene(),cam=new T.PerspectiveCamera(40,W/H,.1,60);const n=1500,pos=new Float32Array(n*3),a=new Float32Array(n*4);
for(let i=0;i<n;i++){const z=1.4+Math.pow(rnd(),.75)*26;pos.set([rnd(),rnd(),z],i*3);a.set([rnd(),rnd(),rnd(),rnd()],i*4)}
const ge=new T.BufferGeometry();ge.setAttribute('position',new T.BufferAttribute(pos,3));ge.setAttribute('a',new T.BufferAttribute(a,4));
const neve=new T.Points(ge,new T.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,uniforms:U,vertexShader:`
uniform float p;attribute vec4 a;varying float o;varying float bl;void main(){float z=position.z,h=z*.80,w=h*.62;
 float fy=max(1.,floor(${L.toFixed(1)}*(.62+.5*a.x)/h+.5)),fx=floor(${L.toFixed(1)}*(1.25+.8*a.y)/w+.5);
 vec3 P;P.y=(fract(position.y-p*fy)-.5)*h;P.x=(fract(position.x+p*fx)-.5)*w+.10*sin(6.28318*(p*floor(3.+4.*a.z)+a.w))*(.4+a.z);P.z=-z;
 vec4 m=viewMatrix*vec4(P,1.);gl_Position=projectionMatrix*m;float s=(.013+.014*a.z)*2300./z;bl=smoothstep(4.5,1.6,z);gl_PointSize=max(s*(1.+bl*1.1),1.7);o=min(1.,s/1.7)*mix(.50,.13,bl)*(.45+.55*a.w)*smoothstep(28.,14.,z);}`,
fragmentShader:`varying float o,bl;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(.74,.79,.79,.85*o*smoothstep(1.,mix(.25,.0,bl),d));}`}));neve.frustumCulled=false;S.add(neve);
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const x=cv.getContext('2d');
window.draw=(t)=>{U.p.value=(t/L)%1;R.clear();R.render(PS,oc);R.render(S,cam);x.drawImage(R.domElement,0,0);return cv.toDataURL('image/jpeg',.94)};window.ready=1;
