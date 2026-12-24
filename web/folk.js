/* Ζωντανοί τρισδιάστατοι άνθρωποι (WebGL2). Όλοι ζωγραφίζονται μαζί σε έναν κρυφό καμβά
   και μετά κάθε ένας μπαίνει στη σκηνή με τη σειρά του. Μοντέλα: folk3d.js */
const FK=(()=>{
const SI=Math.sin(50*Math.PI/180),CO=Math.cos(50*Math.PI/180),cv=document.createElement('canvas');let gl=null,U={},ok=0,buf,parts={},CW=0,CH=0;
const VS=`#version 300 es
layout(location=0)in vec3 p;layout(location=1)in vec2 wa;layout(location=2)in vec4 n;layout(location=3)in vec4 c;
uniform vec4 A[3],B[3],V;out vec3 N,P,W,C;out float ao;flat out int mi;
void main(){vec3 q=p*3.2767;vec4 h=vec4(q,1.);float w=wa.x;vec3 a=vec3(dot(A[0],h),dot(A[1],h),dot(A[2],h)),b=vec3(dot(B[0],h),dot(B[1],h),dot(B[2],h));W=mix(a,b,w);
vec3 na=vec3(dot(A[0].xyz,n.xyz),dot(A[1].xyz,n.xyz),dot(A[2].xyz,n.xyz)),nb=vec3(dot(B[0].xyz,n.xyz),dot(B[1].xyz,n.xyz),dot(B[2].xyz,n.xyz));N=mix(na,nb,w);P=q;C=c.rgb;ao=wa.y;mi=int(n.w*127.+.5);
gl_Position=vec4(W.x*V.x+V.z,(W.y*${SI.toFixed(5)}+W.z*${CO.toFixed(5)})*V.y+V.w,(W.y*${CO.toFixed(5)}-W.z*${SI.toFixed(5)})*.16,1.);}`;
const FS=`#version 300 es
precision highp float;in vec3 N,P,W,C;in float ao;flat in int mi;uniform vec3 c2;uniform int pt;uniform float gz;out vec4 o;
float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float vo(vec3 x){vec3 i=floor(x),f=fract(x);float d=9.;for(int a=-1;a<2;a++)for(int b=-1;b<2;b++)for(int c=-1;c<2;c++){vec3 g=vec3(a,b,c),q=i+g;vec3 r=g+vec3(h3(q),h3(q+19.7),h3(q+41.3))-f;d=min(d,dot(r,r));}return sqrt(d);}
vec3 L2(vec3 c){return pow(c,vec3(2.2));}
void main(){vec3 n=normalize(N);vec3 v=vec3(0.,-${CO.toFixed(5)},${SI.toFixed(5)});vec3 c=L2(C);float ro=.85,sp=.03,sh=.0,wr=.18;float al=1.;
float e=length(fwidth(P));
if(mi==4){if(pt==1){float s=fract(P.z*8.2),w=e*8.2;c=mix(c,L2(c2),smoothstep(.56-w,.56+w,s)*(1.-smoothstep(1.-w,1.,s)));}
else{float d=vo(P*(pt==2?7.:11.)),w=e*8.;float k=pt==2?1.-smoothstep(.27-w,.27+w,d):(1.-smoothstep(.36-w,.36+w,d))*smoothstep(.17-w,.17+w,d);c=mix(c,L2(c2),k);}}
float hh=0.,hs=0.;
if(mi==2){hh=ns(P*vec3(30.,30.,7.));c*=.55+.8*hh;hs=.016;ro=.45;sp=.05;sh=.12;}
else if(mi==0||mi==4){hh=ns(P*9.);c*=.86+.26*hh;hs=.012;sh=.32;}
else if(mi==1){hh=ns(P*24.);c*=.95+.1*hh;hs=.0012;ro=.5;sp=.04;wr=.42;}
else if(mi==3){ro=.16;sp=.06;}
else if(mi==5){ro=.22;sp=.9;}
else if(mi==6){al=.42;sh=.4;}
if(hs>0.){vec3 dx=dFdx(W),dy=dFdy(W);float hx=dFdx(hh),hy=dFdy(hh);vec3 r1=cross(dy,n),r2=cross(n,dx);float dt=dot(dx,r1);vec3 g=sign(dt)*(hx*r1+hy*r2);n=normalize(abs(dt)*n-hs*clamp(e*0.+1.,0.,1.)*g);}
if(dot(n,v)<0.)n=normalize(n-1.02*dot(n,v)*v);
vec3 k=normalize(vec3(-.52,-.5,.72)),f=normalize(vec3(.72,-.45,.42));float nk=dot(n,k),d1=max(0.,(nk+wr)/(1.+wr)),d2=max(0.,dot(n,f)*.6+.4);
float a=ao*ao*.35+ao*.65;float low=smoothstep(-.1,.9,W.z/gz)*.45+.55;
vec3 K=vec3(1.,.9,.79)*2.9,F=vec3(.62,.76,1.)*.42,S=mix(vec3(.42,.32,.26),vec3(.72,.76,.84),n.z*.5+.5)*.9;
float ka=mix(a,1.,.45);vec3 di=K*d1*ka+(F*d2+S)*a*low;
if(mi==1)di+=vec3(.42,.1,.04)*smoothstep(-.35,.1,nk)*smoothstep(.55,.0,nk)*a;
vec3 h1=normalize(k+v),h2=normalize(f+v);float pw=2./(ro*ro*ro*ro+.0005);float nv=max(.02,dot(n,v)),fr=pow(1.-nv,5.);
float s1=pow(max(0.,dot(n,h1)),pw)*(pw+8.)/25.*step(0.,nk),s2=pow(max(0.,dot(n,h2)),pw*.5)*(pw*.5+8.)/25.*.25;
vec3 col=c*di*(mi==5?.22:1.);vec3 r=reflect(-v,n);vec3 env=mix(vec3(.3,.2,.13),vec3(.95,.95,1.),smoothstep(-.3,.8,r.z))*.8;env+=vec3(1.,.85,.6)*2.*smoothstep(.75,.95,dot(r,k));
float F0=sp+(1.-sp)*fr*(1.-ro*.8);
col+=(mi==5?c*1.5:vec3(1.))*(min(s1,30.)*sp*K*.33+min(s2,20.)*sp*F)*a;if(mi==5)col+=c*env*1.25*a;else if(mi==3)col+=env*F0*a*.7;
col+=(c*.6+.12)*sh*pow(1.-nv,2.5)*(d1+.45)*a*1.3;
col*=.6;float lu=dot(col,vec3(.3,.59,.11));col=mix(vec3(lu),col,.9);float pk=max(col.r,max(col.g,col.b));vec3 t1=(col*(2.51*col+.03))/(col*(2.43*col+.59)+.14);float tp=(pk*(2.51*pk+.03))/(pk*(2.43*pk+.59)+.14);col=mix(t1,mix(col/max(pk,1e-4)*tp,vec3(tp),smoothstep(.6,2.2,pk)*.55),.6);col=pow(clamp(col,0.,1.),vec3(1./2.2));o=vec4(col*al,al);}`;
function init(){const q=cv.getContext('webgl2',{alpha:true,antialias:true,premultipliedAlpha:true,depth:true,powerPreference:'high-performance'});if(!q)return false;gl=q;
 const sh=(t,s)=>{const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(x));return x},p=gl.createProgram();gl.attachShader(p,sh(gl.VERTEX_SHADER,VS));gl.attachShader(p,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));gl.useProgram(p);
 for(const k of['A','B','V','c2','pt','gz'])U[k]=gl.getUniformLocation(p,k);
 if(!buf){const s=atob(F3.b);buf=new Uint8Array(s.length);for(let i=0;i<s.length;i++)buf[i]=s.charCodeAt(i);F3.b=''}
 parts={};for(const k in F3.i){const[a,n,b,m]=F3.i[k],va=gl.createVertexArray();gl.bindVertexArray(va);const vb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bufferData(gl.ARRAY_BUFFER,buf.subarray(a,a+n*16),gl.STATIC_DRAW);const ib=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,buf.subarray(b,b+m*2),gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,3,gl.SHORT,true,16,0);gl.enableVertexAttribArray(1);gl.vertexAttribPointer(1,2,gl.UNSIGNED_BYTE,true,16,6);gl.enableVertexAttribArray(2);gl.vertexAttribPointer(2,4,gl.BYTE,true,16,8);gl.enableVertexAttribArray(3);gl.vertexAttribPointer(3,4,gl.UNSIGNED_BYTE,true,16,12);parts[k]={va,m}}
 gl.bindVertexArray(null);gl.enable(gl.DEPTH_TEST);gl.enable(gl.SCISSOR_TEST);gl.clearColor(0,0,0,0);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);CW=CH=0;ok=1;return true}
cv.addEventListener('webglcontextlost',e=>{e.preventDefault();ok=0});cv.addEventListener('webglcontextrestored',()=>{try{init()}catch(_){ok=0}});
try{init()}catch(e){console.log('3D: '+e.message);ok=0}
/* πίνακες 3×4 */
const I=[1,0,0,0,0,1,0,0,0,0,1,0],mul=(a,b)=>{const r=Array(12);for(let i=0;i<3;i++)for(let j=0;j<4;j++)r[i*4+j]=a[i*4]*b[j]+a[i*4+1]*b[4+j]+a[i*4+2]*b[8+j]+(j===3?a[i*4+3]:0);return r},
 tr=(x,y,z)=>[1,0,0,x,0,1,0,y,0,0,1,z],sc=(x,y=x,z=x)=>[x,0,0,0,0,y,0,0,0,0,z,0],rx=a=>{const c=Math.cos(a),s=Math.sin(a);return[1,0,0,0,0,c,-s,0,0,s,c,0]},ry=a=>{const c=Math.cos(a),s=Math.sin(a);return[c,0,s,0,0,1,0,0,-s,0,c,0]},rz=a=>{const c=Math.cos(a),s=Math.sin(a);return[c,-s,0,0,s,c,0,0,0,0,1,0]},
 M=(...m)=>m.reduce(mul),ap=(m,p)=>[m[0]*p[0]+m[1]*p[1]+m[2]*p[2]+m[3],m[4]*p[0]+m[5]*p[1]+m[6]*p[2]+m[7],m[8]*p[0]+m[9]*p[1]+m[10]*p[2]+m[11]];
const sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],nm=a=>{const l=Math.hypot(...a)||1;return[a[0]/l,a[1]/l,a[2]/l]},dt=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
/* κομμάτι που κρέμεται στο -Z: από το a προς το b, με το μπροστά του (-Y) προς το f */
const bone=(a,b,f)=>{const z=nm(sub(a,b));let y=nm([-(f[0]-z[0]*dt(f,z)),-(f[1]-z[1]*dt(f,z)),-(f[2]-z[2]*dt(f,z))]);const x=cr(y,z);return[x[0],y[0],z[0],a[0],x[1],y[1],z[1],a[1],x[2],y[2],z[2],a[2]]};
/* αγκώνας / γόνατο: h ώμος, t χέρι, p προς τα πού λυγίζει */
function ik(h,t,l1,l2,p){let d=sub(t,h),D=Math.hypot(...d);const mx=(l1+l2)*.995;if(D>mx){const k=mx/D;t=[h[0]+d[0]*k,h[1]+d[1]*k,h[2]+d[2]*k];d=sub(t,h);D=mx}D=Math.max(D,.12);const u=nm(d),a=(l1*l1-l2*l2+D*D)/(2*D),q=Math.sqrt(Math.max(0,l1*l1-a*a)),k=dt(p,u),n=nm([p[0]-u[0]*k,p[1]-u[1]*k,p[2]-u[2]*k]),e=[h[0]+u[0]*a+n[0]*q,h[1]+u[1]*a+n[1]*q,h[2]+u[2]*a+n[2]*q];return[e,t,n]}
const ST={},TAU=Math.PI*2,cl=(v,a,b)=>v<a?a:v>b?b:v,wrap=a=>{a=(a+Math.PI)%TAU;return(a<0?a+TAU:a)-Math.PI},ea=(r,d)=>1-Math.exp(-r*d),ang=(x,y)=>Math.atan2(x,y/SI);
let last=0,lastT=0,tick=0,Q=1,qn=0,slow=.016;
/* e: {id,n,o,me,big,rot?,talk?} · κρατάει τη στάση από καρέ σε καρέ, ώστε όλα να δένουν ομαλά */
function anim(e,rd,gd,P,T,re){const o=e.o,m=F3.m[e.n],me=e.me,dead=me?!!o.dead:o.st==='ko';let s=ST[e.id];const X=e.x,Y=e.y;
 if(!s||s.n!==e.n||Math.hypot(X-s.x,Y-s.y)>1.2||re){const r=e.rot!==undefined?e.rot:me?Math.PI:P?ang(P.x-X,P.y-Y):0;s=ST[e.id]={n:e.n,x:X,y:Y,rot:r,hy:0,ph:Math.random(),amp:0,mx:0,my:-1,H:[.45,-.05,.8],O:[.45,-.05,.8],lean:0,roll:0,tw:0,k:dead?1:0,sw:9,kind:0,act:0,st:o.st,hold:o.hold,bl:1+Math.random()*3,sx:0,dr:0,tray:0,hp:0}}
 s.seen=tick;const d=e.rot!==undefined?rd:me?rd:Math.min(.05,gd+rd*.05),dx=X-s.x,dy=(Y-s.y)/SI,dist=Math.hypot(dx,dy);s.x=X;s.y=Y;
 const v=d>0?dist/Math.max(d,.004):0,mv=v>.35&&!dead&&o.st!=='stun';if(dist>.0008){const q=ea(16,d);s.mx+=(dx/dist-s.mx)*q;s.my+=(dy/dist-s.my)*q}
 /* προς τα πού κοιτάει */
 let to=s.rot,rate=me?13:8,look=0;
 if(e.rot!==undefined)to=e.rot;else if(dead);else if(me){if(o.act>s.act+.02){s.sw=0;s.kind=s.hold&&s.hold!==o.hold?1:2;s.aim=ang(o.ax,o.ay);if(!o.ax&&!o.ay)s.aim=s.rot}if(s.sw<.3&&s.aim!==undefined){to=s.aim;rate=26}else if(Math.hypot(o.mx||0,o.my||0)>.08)to=ang(o.mx,o.my);else if(mv)to=ang(dx,dy*SI)}
 else if(o.st==='dash'&&o.d)to=ang(o.d[0],o.d[1]);else if(o.wd&&(o.blind>0&&!(o.hit>0)||o.st==='run'||e.n==='ti'&&(o.st==='help'||o.pt&&o.st==='go')))to=ang(o.wd[0],o.wd[1]);else if(P)to=ang(P.x-X,P.y-Y);
 if(o.st==='stun'){rate=0;look=0}
 const df=wrap(to-s.rot),tn=df*ea(rate,d);s.rot=wrap(s.rot+tn);s.hy+=((o.st==='stun'?Math.sin(T*5)*.35:cl(wrap(to-s.rot)*.9,-.9,.9))-s.hy)*ea(18,d);
 /* βήματα */
 const turn=Math.abs(tn)/Math.max(d,.004);const am=mv?cl(v/2.6,.35,1):turn>1.2&&!dead?.3:0;s.amp+=(am-s.amp)*ea(12,d);const stride=.12+.2*s.amp;s.ph=(s.ph+(dist/m.z+Math.abs(tn)*.22)/(4*stride))%1;
 /* αλλαγές */
 if(!me&&s.st==='wind'&&o.st!=='wind'&&!dead){s.sw=0;s.kind=e.n==='br'?2:1}if(!me&&o.hit>(s.hit||0)+.05&&s.sw>.3){s.sw=0;s.kind=2}
 s.act=o.act||0;s.st=o.st;s.hold=o.hold;s.hit=o.hit||0;s.sw+=me?rd:gd;const sw=s.sw,wind=!me&&o.st==='wind',boxer=e.n==='br';
 const c=Math.cos(s.ph*TAU),A=s.amp;let H=[m.hx+.11,-.06-c*.32*A,.74+.1*A],O=[m.hx+.11,-.06+c*.32*A,.74+.1*A],r=13,lean=.1*A,tw=-c*.16*A,roll=0,it=null,iv=0,pH=[.34,.95,-.1],pO=pH;
 if(e.dance){H=[.22,-.5,1.3];O=[.3,-.52,1.12]}else if(e.prop&&!wind&&!o.arm){it=e.prop;if(it==='camera'){H=[.1,-.47,1.16];O=[.12,-.47,1.12]}else if(it==='case')H=[m.hx+.13,-.05-c*.18*A,.8];else if(it==='money'){H=[.16,-.42,1.12];O=[.2,-.42,1.02]}else H=it==='stick'?[.5,-.34,.98]:it==='mic'?[.1,-.46,1.42]:it==='fan'?[.34,-.46,1.32]:[.5,-.36,1.0]}else if(boxer||e.n==='ku'&&o.st!=='wind'){H=[.3,-.44+c*.06*A,1.2];O=[.3,-.4-c*.06*A,1.16]}
 if(me){const h=o.hold||(o.calm?'basil':o.hero==='bouzouki'&&!o.nop?'bouzouki':null);if(h&&!(o.sw>0)){it=h;iv=o.pv;if(h==='chair'){H=[.3,-.1,1.95];O=[.3,-.1,1.95]}else if(h==='bill')H=[.66,-.34,1.28];else H=[.4,-.46,1.12-c*.02*A]}}
 else if(o.arm&&!wind){it=o.arm;iv=o.av;H=[.42,-.4,1.12]}
 if(e.tray)H=[.26,-.5,1.12];
 if(wind&&e.prop==='camera'){r=15;it='camera';H=[.1,-.46,1.6];O=[.13,-.46,1.56];lean=.1;pH=[.8,.3,-.5];pO=pH}else if(wind){r=15;if(boxer){H=[.52,.34,1.28];O=[.2,-.5,1.3];tw=.75;lean=-.12;pH=[.6,.6,.4]}else if(o.mv==='dash'){H=[.5,.4,.95];O=[.5,.4,.95];lean=.5}else{it=o.arm||e.prop||'plate';iv=o.av;if(o.mv==='spin'){H=[.86,-.05,1.45];O=[.5,-.3,1.2];tw=.8;lean=.1}else if(it==='anchor'||it==='mic'){H=[.62,-.1,1.7];O=[.3,-.5,1.3];tw=.5;lean=-.15}else if(it==='chair'){H=[.3,.12,1.95];O=[.3,.12,1.95];lean=-.22}else{H=[.5,.2,1.86];O=[.2,-.56,1.3];tw=.6;lean=-.14;pH=[.9,.5,.1]}}}
 if(o.st==='dash'){H=[.24,-.6,1.32];O=[.24,-.6,1.32];lean=.5;r=20}
 if(o.st==='sing'){H=[.06,-.44,1.46];O=[.62,-.2,1.85+Math.sin(T*6)*.12];lean=-.12;roll=Math.sin(T*4)*.12}if(o.sp>0){s.rot=T*17;H=[.7,-.35,1.3];O=[.7,-.1,1.3]}
 if(sw<.34&&!dead){const q=sw<.13?1:1-(sw-.13)/.21;r=sw<.13?38:12;if(s.kind===1){H=[.06,-.62,1.12];O=[.5,.2,.95];tw=-.75*q;lean=.3*q}else{H=[.02,-.66,1.36];O=[.32,-.2,1.2];tw=-.7*q;lean=.24*q}pH=[.7,-.1,-.6]}
 if(o.st==='help'){lean=.85;H=[.2,-.62+Math.sin(T*9)*.05,.62];O=[.24,-.6-Math.sin(T*9)*.05,.6];r=9}
 if(o.st==='stun'){H=[.52,-.12+Math.sin(T*6)*.1,.84];O=[.52,-.12-Math.sin(T*6)*.1,.84];lean=.16+Math.sin(T*5)*.1;roll=Math.cos(T*5)*.14;r=8}
 if(o.drunk){roll=Math.sin(T*3)*.2;lean=.1+Math.cos(T*2.3)*.12}
 if(e.talk){H=[.3+Math.sin(T*7)*.08,-.5,1.35+Math.sin(T*9)*.12];lean=.12;r=10}
 if(dead){H=[.86,.1,1.5];O=[.8,-.05,1.1];r=9;lean=0;tw=0}
 const q=ea(r,d),q2=ea(12,d);for(let i=0;i<3;i++){s.H[i]+=(H[i]-s.H[i])*q;s.O[i]+=(O[i]-s.O[i])*q}s.lean+=(lean-s.lean)*q2;s.roll+=(roll-s.roll)*q2;s.tw+=(tw-s.tw)*ea(sw<.13?34:12,d);
 if(dead)s.k=Math.min(1,s.k+(me?Math.max(gd,rd*.35):Math.max(gd,rd*.05))/.42);else s.k=me||re?0:Math.max(0,s.k-Math.max(gd,rd*.05)/.45);
 s.bl-=rd;if(s.bl<-.13)s.bl=1.5+Math.random()*3.5;
 /* στήσιμο */
 const k=s.k,fall=k<.75?(k/.75)**2:1+Math.sin((k-.75)/.25*Math.PI)*.045,z=m.z,breath=Math.sin(performance.now()/520+e.n.length)*.006;
 const root=M(tr(Math.sin(s.rot)*.72*fall*z,-Math.cos(s.rot)*.72*fall*z,(Math.sin(Math.min(1,k/.75)*Math.PI)*.3+.25*fall)*z),rz(s.rot),rx(-1.53*fall),sc(z)),bob=(Math.abs(Math.sin(s.ph*TAU))*.05-.035)*A;
 const hips=M(root,tr(Math.sin(s.ph*TAU)*.025*A,0,bob),rz(c*.1*A)),chest=M(hips,tr(0,0,.92+breath),rx(s.lean),ry(s.roll),rz(s.tw-c*.1*A),tr(0,0,-.92)),head=M(chest,tr(0,-.01,1.6),rz(cl(s.hy-s.tw*.8,-1.1,1.1)),rx(-.24-s.lean*.75+.24*fall),tr(0,-.02,.28));
 const g=[];const F=(mt,v)=>[mt[0]*v[0]+mt[1]*v[1]+mt[2]*v[2],mt[4]*v[0]+mt[5]*v[1]+mt[6]*v[2],mt[8]*v[0]+mt[9]*v[1]+mt[10]*v[2]];
 const put=(key,a,b)=>g.push([key,a,b||a]);const N=e.n;put(N+'.torso',hips,chest);put(N+'.head',head);const shut=k>.3||s.bl<0;put(N+(shut?'.lids':'.eyes'),head);put(N+(k||wind||sw<.34||o.st==='dash'||o.st==='sing'||o.st==='stun'||e.talk?'.m1':'.m0'),head);
 let hand;for(const sd of[1,-1]){const t=sd>0?s.H:s.O,p=sd>0?pH:pO,S=[sd*m.hx,0,1.34],[el,wr,n]=ik(S,[sd*t[0],t[1],t[2]],.35,.31,[sd*p[0],p[1],p[2]]);const mir=sd<0?sc(-1,1,1):I,ff=[-n[0],-n[1],-n[2]],a=M(chest,bone(S,el,ff),mir),b=M(chest,bone(el,wr,ff),mir,tr(0,0,.35));put(N+'.arm',a,b);if(sd>0){const u=nm(sub(wr,el));hand=ap(chest,[wr[0]+u[0]*.12,wr[1]+u[1]*.12,wr[2]+u[2]*.12])}}
 /* πόδια: το ένα πατάει, το άλλο περνάει μπροστά */
 const lx=Math.cos(s.rot)*s.mx+Math.sin(s.rot)*s.my,ly=-Math.sin(s.rot)*s.mx+Math.cos(s.rot)*s.my,ln=Math.hypot(lx,ly)||1;
 for(const sd of[1,-1]){const f=(s.ph+(sd>0?0:.5))%1,st=f<.5?1-4*f:-Math.cos((f-.5)*TAU),lf=f<.5?0:Math.sin((f-.5)*TAU);const h=[sd*m.lx,0,.8];let tx=sd*m.lx*1.1+lx/ln*st*stride*A,ty=-ly/ln*st*stride*A+.02,tz=.105+lf*.17*A-bob;const lie=Math.min(1,k*2);tx+=(sd*.24-tx)*lie;ty+=((sd>0?-.22:-.05)-ty)*lie*Math.sin(Math.min(1,k)*Math.PI*.8+.3);tz+=(.13-tz)*lie;
  const[kn,an]=ik(h,[tx,ty,tz],.36,.34,[sd*.12,-1,0]);const ff=[0,-1,.0001];put(N+'.leg',M(hips,bone(h,kn,ff)),M(hips,bone(kn,an,ff),tr(0,0,.36)));put(N+'.foot',M(hips,tr(...an),rz(sd*.14),rx((f>.5?.5*Math.sin((f-.5)*TAU*1)*A:0)-.5*lie),sd<0?sc(-1,1,1):I))}
 for(const w of e.wear)put('hat.'+w,w==='kaskol'||w==='bow'?hips:head,w==='kaskol'||w==='bow'?chest:head);
 if(e.tray)put('x.tray',M(chest,tr(.24,-.74,1.16),rz(-.15),rx(1.45)));if(o.blind>0&&!o.drunk&&!o.fz&&!k)put('x.octo',M(head,tr(0,0,.12),sc(.84)));if(o.slow>0&&!k)put('x.yog',head);
 const pj=p=>[p[0],-(p[1]*SI+p[2]*CO)];e.g=g;e.head=pj(ap(head,[0,0,0]));e.hand=pj(hand);e.back=hand[1]>ap(chest,[0,0,1.2])[1]+.04;e.it=k?null:it;e.iv=iv;e.k=k;e.gz=z*2.2;e.lie=[Math.sin(s.rot)*fall,Math.cos(s.rot)*fall*SI];e.wind=wind;e.rotz=s.rot}
/* όλοι μαζί, μία φορά ανά καρέ. px: εικονοστοιχεία ανά μονάδα */
function prep(L,px,T,P,fix){if(!ok)return false;tick++;const now=performance.now(),rd=fix||cl((now-last)/1000,0,.05);last=now;let gd=T-lastT;lastT=T;if(gd>.25)gd=.05;const re=gd<0;if(re)gd=0;
 for(const e of L)anim(e,rd,gd,P,T,re);
 /* αν το κινητό ζορίζεται, πέφτει λίγο η ανάλυση των ανθρώπων */
 if(!fix&&rd<.05){slow+=(rd-slow)*.03;if(++qn>90){qn=0;if(slow>.0225&&Q>.7)Q*=.85;else if(slow<.0172&&Q<1)Q=Math.min(1,Q*1.04)}}
if(tick%200===0)for(const k in ST)if(ST[k].seen<tick-200)delete ST[k];
 let tot=0;for(const e of L){const b=F3.m[e.n].z/1.05,lie=e.k>.02;e.X=(lie?1.95:1.3)*b;e.T=(lie?2.3:2.45)*b;e.B=(lie?1.55:.5)*b;e.z=e.z||1;tot+=2*e.X*(e.T+e.B)*e.z*e.z}
 const q=px*Q*Math.min(1,Math.sqrt(3.4e6/(tot*px*px)));let x=0,y=0,h=0,W=0;const mw=2048;for(const e of[...L].sort((a,b)=>(b.T+b.B)*b.z-(a.T+a.B)*a.z)){e.q=q*e.z;const w=Math.ceil(2*e.X*e.q)+2,hh=Math.ceil((e.T+e.B)*e.q)+2;if(x+w>mw){x=0;y+=h;h=0}e.r=[x,y,w,hh];x+=w;h=Math.max(h,hh);W=Math.max(W,x)}
 const HH=y+h;if(W>CW||HH>CH){CW=Math.max(CW,Math.min(mw,Math.ceil(W/256)*256));CH=Math.max(CH,Math.ceil(HH/256)*256);cv.width=CW;cv.height=CH}
 gl.depthMask(true);gl.disable(gl.BLEND);gl.viewport(0,0,CW,CH);gl.scissor(0,0,CW,CH);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
 for(const e of L)paint(e,0,0);
 gl.bindVertexArray(null);return true}
function paint(e,cx,cy){const[a,b,w,h]=e.r;gl.viewport(a,CH-b-h,w,h);gl.scissor(a,CH-b-h,w,h);gl.uniform4f(U.V,2*e.q/w,2*e.q/h,2*((e.X-cx)*e.q+1)/w-1,1-2*((e.T-cy)*e.q+1)/h);gl.uniform1f(U.gz,e.gz);const m=F3.m[e.n];gl.uniform1i(U.pt,m.pt);const c=e.c2||m.c2;if(c)gl.uniform3f(U.c2,parseInt(c.slice(1,3),16)/255,parseInt(c.slice(3,5),16)/255,parseInt(c.slice(5,7),16)/255);
  const dr=([k,A,B])=>{const p=parts[k];if(!p)return;gl.uniform4fv(U.A,A);gl.uniform4fv(U.B,B);gl.bindVertexArray(p.va);gl.drawElements(gl.TRIANGLES,p.m,gl.UNSIGNED_SHORT,0)};let veil=null;for(const q of e.g)if(q[0]==='hat.veil')veil=q;else dr(q);if(veil){gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);dr(veil);gl.disable(gl.BLEND)}}
/* πορτρέτο για τα μενού: μία ακίνητη εικόνα, χωρίς να πειράξει το παιχνίδι */
function shot(e,z,cx,cy,n=208){if(!ok)return'';const a=last,b=lastT;for(let i=0;i<14;i++)anim(e,.08,.08,null,0,false);last=a;lastT=b;ST[e.id].bl=1;anim(e,.01,.01,null,0,false);delete ST[e.id];e.X=n/2/z;e.T=e.B=n/2/z;e.q=z;e.z=1;const w=Math.max(CW,n),h=Math.max(CH,n);if(w>CW||h>CH){CW=w;CH=h;cv.width=w;cv.height=h}e.r=[0,0,n,n];gl.viewport(0,0,CW,CH);gl.scissor(0,0,CW,CH);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);paint(e,cx,cy);gl.bindVertexArray(null);const c=document.createElement('canvas');c.width=c.height=n;c.getContext('2d').drawImage(cv,0,0,n,n,0,0,n,n);return c.toDataURL()}
const blit=(g,e)=>g.drawImage(cv,e.r[0],e.r[1],e.r[2],e.r[3],-e.X-1/e.q,-e.T-1/e.q,e.r[2]/e.q,e.r[3]/e.q);
return{prep,blit,shot,get ok(){return ok},SI,ST,cv,has:n=>!!F3.m[n]}})();
