/* Ρεαλιστικά γραφικά: έτοιμες εικόνες από τρισδιάστατα μοντέλα. Προς το παρόν μόνο για την ταβέρνα. */
let RW=0;const RIMG={},RP=130;let rLeft=RMAP.s.length+2;
for(const n of[...RMAP.s,'room','room_xmas']){const i=new Image();i.onload=()=>rLeft--;i.src='real/'+n+'.webp';RIMG[n]=i}
const rReady=()=>rLeft<=0;
const spr=(g,k,x=0,y=0)=>{const f=RMAP.f[k];if(!f)return false;g.drawImage(RIMG[RMAP.s[f[0]]],f[1],f[2],f[3],f[4],x-f[5]/RP,y-f[6]/RP,f[3]/RP,f[4]/RP);return true};
const RSH=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const q=c.getContext('2d'),r=q.createRadialGradient(32,32,2,32,32,32);r.addColorStop(0,'rgba(28,12,4,.72)');r.addColorStop(.55,'rgba(28,12,4,.42)');r.addColorStop(1,'rgba(28,12,4,0)');q.fillStyle=r;q.fillRect(0,0,64,64);return c})();
const rShade=(g,x,y,a,b,o=1)=>{const k=g.globalAlpha;g.globalAlpha=k*o;g.drawImage(RSH,x-a,y-b,a*2,b*2);g.globalAlpha=k};
/* flat: ακουμπισμένο. Αλλιώς γέρνει προς το μέρος μας, όπως στο χέρι ή στον αέρα */
function rItem(g,k,v,flat){const n=k==='plate'?'p'+(v||0):k;return(!flat&&spr(g,n+'_f'))||spr(g,n)}
function rRoom(g,x0,y0,w,h,fest){g.fillStyle='#160d0a';g.fillRect(x0,y0,w,h);g.drawImage(RIMG[fest==='xmas'?'room_xmas':'room'],-.5,-4.6,10,22.8);
 if(y0+h>14){const q=g.createLinearGradient(0,14,0,16.5);q.addColorStop(0,'rgba(22,13,10,0)');q.addColorStop(1,'rgba(22,13,10,.72)');g.fillStyle=q;g.fillRect(x0,14,w,y0+h-14)}
 for(const s of[0,1]){const e=s?9:0,d=s?1:-1;g.fillStyle='#160d0a';g.fillRect(s?9.5:x0,y0,s?x0+w-9.5:-.5-x0,h);const q=g.createLinearGradient(e-d*.45,0,e+d*.5,0);q.addColorStop(0,'rgba(22,13,10,0)');q.addColorStop(1,'rgba(22,13,10,.9)');g.fillStyle=q;g.fillRect(s?8.55:-.5,y0,.95,h)}}
function rSnow(g,T){const r=seed(41);g.fillStyle='#fff';for(let i=0;i<46;i++){const x=r()*9+Math.sin(T+i)*.2,y=(r()*17+T*.7)%17-2,z=.02+r()*.04;g.globalAlpha=.35+r()*.5;g.beginPath();g.arc(x,y,z,0,7);g.fill()}g.globalAlpha=1}
const rTree=(g,x,y)=>{rShade(g,x+.08,y+.02,1.05,.42);spr(g,'tree',x,y)};
function rTable(g,o){g.save();g.translate(o.x,o.y);
 if(o.flip){rShade(g,.05,.12,1.25,.42);g.save();g.rotate((o.a||0)*.12);spr(g,'tabf',0,.18);
  g.lineCap='round';for(let i=0;i<3-o.hp;i++){const x=-.36+i*.55;for(const[c,w,d]of[['rgba(255,214,160,.5)',.035,.02],['#24110a',.05,0]]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(x-.12+d,-1.2+d);g.lineTo(x+.05+d,-.93+d);g.lineTo(x-.06+d,-.78+d);g.lineTo(x+.14+d,-.42+d);g.moveTo(x+.05+d,-.93+d);g.lineTo(x+.24+d,-.98+d);g.moveTo(x-.06+d,-.78+d);g.lineTo(x-.24+d,-.66+d);g.stroke()}}
  g.restore()}
 else{rShade(g,.08,.3,1.32,.86);g.scale(.95,.95);spr(g,'tab',0,.26)}g.restore()}
const rPil=(g,x,y)=>{rShade(g,x+.14,y,.75,.4);spr(g,'pil',x,y+.1)};
const RCL={'#d63a2c':'red','#3f9a5f':'green','#e0a51c':'gold'},ROWN={cook:'chef',bride:'veil',papas:'kalim'};
const RHAT=new Set(['captain','sombrero','crown','santa','wreath','summer']);
function rGuy(g,o,me,T){
 const ko=me?o.dead:o.st==='ko',w=o.wk||0;let n='me',up;
 if(me){n=RMAP.a[o.hero]?o.hero:'me'}else n=o.k==='br'||o.k==='wa'||o.k==='ku'?o.k:'p'+Math.max(0,PEOPLE.indexOf(o.p));
 up=me&&n==='me'&&RCL[o.cl]?'me_'+RCL[o.cl]:n;const A=RMAP.a[n],big=n==='ku'?1.3:1,f=o.face||1;
 g.save();g.translate(o.x,o.y);const a0=o.st==='in'&&o.t>.5?.001:1;g.globalAlpha=a0;
 const kt=ko?Math.min(1,o.t/.28):0;rShade(g,.08,.0,(ko?.55+.75*kt:.62)*big,(ko?.34+.12*kt:.28)*big);
 g.scale(f,1);
 const hats=me?[...(o.wear||[])]:[];if(me&&ROWN[o.hero]&&!hats.some(q=>RHAT.has(q)))hats.push(ROWN[o.hero]);const hz=n==='gran'?.95:1;
 const wear=k=>{for(const h of hats){g.save();g.scale(hz,hz);spr(g,'w_'+h+k);g.restore()}};
 if(ko&&kt>=1){g.translate(-.5,.12);spr(g,up+'_ko');wear('_ko');g.restore();return}
 if(ko){g.translate(kt*.6,-Math.sin(kt*Math.PI)*.5);g.rotate(-1.35*kt)}
 let p=0,it=null,iv=0,lean=0,swing=0;const wind=!me&&o.st==='wind';
 if(!ko){
  if(me){const h=o.hold||(o.calm?'basil':o.hero==='bouzouki'&&!o.nop?'bouzouki':null);if(h&&!(o.sw>0)){p=h==='chair'?2:1;it=h;iv=o.pv}else if(o.act>0||o.sw>0)p=3}
  else if(o.st==='dash'){p=3;lean=.24}
  else if(wind){p=2;if(o.k==='br'||o.mv==='dash')lean=-.14;else{it=o.arm||'plate';iv=o.av;swing=Math.sin(T*30)*.1}}
  else if(o.hit>0)p=3;else if(o.arm){p=1;it=o.arm;iv=o.av}else if(o.st==='stun')swing=0}
 else p=3;
 const s=Math.sin(w);g.rotate(lean+(o.st==='stun'?Math.sin(T*6)*.07:0));spr(g,n+(s>.35?'_l1':s<-.35?'_l2':'_l0'));
 g.translate(0,-Math.abs(s)*.045);g.rotate(Math.sin(w)*.025);
 const hand=()=>{if(!it)return;const q=A[p];g.save();g.translate(q[0],q[1]-(p===2?.16:.03));if(it==='chair'){g.translate(-.18,-.35);g.rotate(.4)}else g.rotate(swing);if(it==='bouzouki'&&!o.hold)g.scale(.85,.85);rItem(g,it,iv);g.restore()};
 spr(g,up+'_u'+p);wear('');hand();
 if(o.tray||me&&o.disk>0)spr(g,'trayv',.45*big,-.72*big);
 const hy=-1.27*big;
 if(!ko){
  if(o.slow>0){g.fillStyle='#f6f4ea';g.shadowColor='#0006';g.shadowBlur=4;for(const[x,y,a,b]of[[.07,.02,.2,.15],[-.1,-.13,.09,.07],[.2,.13,.08,.07],[.02,.2,.05,.1]]){g.beginPath();g.ellipse(x,hy+y,a,b,0,0,7);g.fill()}g.shadowBlur=0;g.fillStyle='#fff';g.beginPath();g.ellipse(.02,hy-.04,.09,.045,-.3,0,7);g.fill();g.fillStyle='#6f9a4a';for(const[x,y]of[[-.02,.0],[.13,.07],[.11,-.07],[.03,.1]])g.fillRect(x,hy+y,.06,.02)}
  if(o.drunk){g.fillStyle='rgba(214,60,40,.32)';for(const x of[-.1,.24]){g.beginPath();g.ellipse(x,hy+.08,.09,.07,0,0,7);g.fill()}for(let i=0;i<2;i++){const a=(T*.7+i*.5)%1;g.fillStyle='rgba(214,240,250,.55)';g.strokeStyle='rgba(255,255,255,.9)';g.lineWidth=.018;g.beginPath();g.arc(.3+Math.sin(a*9)*.08,hy-.3-a*.5,.05+a*.03,0,7);g.fill();g.stroke()}}
  if(o.blind>0&&!o.drunk)spr(g,'octo',.05,hy-.06);
  if(wind){g.scale(f,1);g.translate(0,-1.95*big);g.scale(.6,.6);g.font='900 1px sans-serif';g.textAlign='center';g.fillStyle='#d63a2c';g.strokeStyle='#fff';g.lineWidth=.14;g.strokeText('!',0,0);g.fillText('!',0,0)}
  else if(o.st==='stun')for(let i=0;i<4;i++){const a=T*5+i*1.571;g.save();g.translate(Math.cos(a)*.42,-1.78*big+Math.sin(a)*.13);g.rotate(a);g.fillStyle='#ffcf4a';g.shadowColor='#ff9a1f';g.shadowBlur=8;g.beginPath();for(let j=0;j<10;j++){const r=j%2?.045:.105;g.lineTo(Math.cos(j*.628)*r,Math.sin(j*.628)*r)}g.fill();g.restore()}}
 g.restore()}
const rBit=(g,p,z)=>{const s=(x,y)=>{g.save();g.translate(x,y);g.rotate(p.a);g.beginPath();g.moveTo(-p.r,-p.r*.6);g.lineTo(p.r,0);g.lineTo(-p.r*.4,p.r*.8);g.closePath();g.fill();g.restore()};g.fillStyle='rgba(28,12,4,.38)';s(p.x+.03+z*.1,p.y+.035);g.fillStyle='rgba(60,50,45,.55)';s(p.x,p.y-z+.022);g.fillStyle=p.c;s(p.x,p.y-z)};
