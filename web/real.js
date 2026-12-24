/* Ρεαλιστικά γραφικά: έτοιμες εικόνες από τρισδιάστατα μοντέλα. RW: 0 ή το όνομα της ταβέρνας. */
let RW=0;const RIMG={},RP=130;let rLeft=RMAP.s.length;
const rLoad=n=>{if(!RIMG[n]){const i=RIMG[n]=new Image();i.onload=()=>{i.ok=1;if(RMAP.s.includes(n)&&--rLeft===0)setTimeout(()=>['beach','village','wedding','bouzoukia'].forEach(p=>rLoad('room_'+p)),1500)};i.src='real/'+n+'.webp'}return RIMG[n]};
RMAP.s.forEach(rLoad);const rBg=(p,f)=>rLoad(p==='taverna'?f?'room_'+f:'room':'room_'+p);
const rReady=(p='taverna',f='')=>!!rBg(p,f).ok&&rLeft<=0&&FK.ok;
const RED={taverna:['22,13,10',.72,.9],beach:['74,46,20',.3,.28],village:['40,30,20',.5,.45],wedding:['6,16,12',.8,.75],bouzoukia:['8,3,16',.8,.85]};
const spr=(g,k,x=0,y=0)=>{const f=RMAP.f[k];if(!f)return false;g.drawImage(RIMG[RMAP.s[f[0]]],f[1],f[2],f[3],f[4],x-f[5]/RP,y-f[6]/RP,f[3]/RP,f[4]/RP);return true};
const RSH=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const q=c.getContext('2d'),r=q.createRadialGradient(32,32,2,32,32,32);r.addColorStop(0,'rgba(28,12,4,.72)');r.addColorStop(.55,'rgba(28,12,4,.42)');r.addColorStop(1,'rgba(28,12,4,0)');q.fillStyle=r;q.fillRect(0,0,64,64);return c})();
const RPF=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const q=c.getContext('2d'),r=q.createRadialGradient(32,32,0,32,32,32);r.addColorStop(0,'rgba(255,250,240,.9)');r.addColorStop(.5,'rgba(250,244,235,.4)');r.addColorStop(1,'rgba(250,244,235,0)');q.fillStyle=r;q.fillRect(0,0,64,64);return c})();
const rShade=(g,x,y,a,b,o=1)=>{const k=g.globalAlpha;g.globalAlpha=k*o;g.drawImage(RSH,x-a,y-b,a*2,b*2);g.globalAlpha=k};
/* flat: ακουμπισμένο. Αλλιώς γέρνει προς το μέρος μας, όπως στο χέρι ή στον αέρα */
function rItem(g,k,v,flat){const n=k==='plate'?'p'+(v||0):k;return(!flat&&spr(g,n+'_f'))||spr(g,n)}
function rRoom(g,x0,y0,w,h,fest){const[c,k,j]=RED[RW];g.fillStyle=`rgb(${c})`;g.fillRect(x0,y0,w,h);g.drawImage(rBg(RW,fest),-.5,-4.6,10,22.8);
 if(y0+h>14){const q=g.createLinearGradient(0,14,0,16.5);q.addColorStop(0,`rgba(${c},0)`);q.addColorStop(1,`rgba(${c},${k})`);g.fillStyle=q;g.fillRect(x0,14,w,y0+h-14)}
 for(const s of[0,1]){const e=s?9:0,d=s?1:-1;g.fillStyle=`rgb(${c})`;if(s?x0+w>9.5:x0<-.5)g.fillRect(s?9.5:x0,y0,s?x0+w-9.5:-.5-x0,h);const q=g.createLinearGradient(e-d*.45,0,e+d*.5,0);q.addColorStop(0,`rgba(${c},0)`);q.addColorStop(1,`rgba(${c},${j})`);g.fillStyle=q;g.fillRect(s?8.55:-.5,y0,.95,h)}}
/* στολισμός γιορτής στην πρώτη ταβέρνα: [y, ζωγραφιά] */
function rFest(g,f,T){const L=[],puff=(x,y,n,z)=>{for(let i=0;i<n;i++){const q=(T*.35+i/n)%1;const a=.4+q*.7;g.globalAlpha=.5*(1-q)*Math.min(1,q*6);g.drawImage(RPF,x+Math.sin(q*6+i)*.25-a,y-q*2-a,a*2,a*2)}g.globalAlpha=1};
 if(f==='xmas')for(const x of[.95,8.05])L.push([3.2,()=>rTree(g,x,3.2)]);
 if(f==='tsikno')for(const x of[1.1,7.9])L.push([3.2,()=>{rShade(g,x+.1,3.2,1.15,.4);spr(g,'grill',x,3.2);puff(x,2.4,5)}]);
 if(f==='easter'){L.push([3.2,()=>{rShade(g,1.45,3.2,1.5,.42);spr(g,'spit',1.4,3.2);puff(1.4,2.5,4)}],[3.2,()=>{rShade(g,8.05,3.2,.8,.32);spr(g,'eggs',7.95,3.2)}]);for(const[x,y]of[[.7,6.3],[8.2,9],[3.1,12.9],[6.1,13.2],[4.4,3.2]])L.push([1,()=>{rShade(g,x+.04,y,.22,.12);spr(g,'egg',x,y)}])}
 if(f==='aug15')for(const x of[.95,8.05])L.push([3.1,()=>{rShade(g,x+.08,3.1,.6,.3);g.save();g.translate(x,3.1);g.scale(.72,.72);spr(g,'pil_bouzoukia');g.restore()}]);
 return L}
function rSnow(g,T){const r=seed(41);g.fillStyle='#fff';for(let i=0;i<46;i++){const x=r()*9+Math.sin(T+i)*.2,y=(r()*17+T*.7)%17-2,z=.02+r()*.04;g.globalAlpha=.35+r()*.5;g.beginPath();g.arc(x,y,z,0,7);g.fill()}g.globalAlpha=1}
const rTree=(g,x,y)=>{rShade(g,x+.08,y+.02,1.05,.42);spr(g,'tree',x,y)};
function rTable(g,o){g.save();g.translate(o.x,o.y);
 if(o.flip){rShade(g,.05,.12,1.25,.42);g.save();g.rotate((o.a||0)*.12);spr(g,RW==='taverna'?'tabf':'tabf_'+RW,0,.18);
  g.lineCap='round';for(let i=0;i<3-o.hp;i++){const x=-.36+i*.55;for(const[c,w,d]of[['rgba(255,214,160,.5)',.035,.02],['#24110a',.05,0]]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(x-.12+d,-1.2+d);g.lineTo(x+.05+d,-.93+d);g.lineTo(x-.06+d,-.78+d);g.lineTo(x+.14+d,-.42+d);g.moveTo(x+.05+d,-.93+d);g.lineTo(x+.24+d,-.98+d);g.moveTo(x-.06+d,-.78+d);g.lineTo(x-.24+d,-.66+d);g.stroke()}}
  g.restore()}
 else{rShade(g,.08,.3,1.32,.86);g.scale(.95,.95);spr(g,RW==='taverna'?'tab':'tab_'+RW,0,.26)}g.restore()}
/* ό,τι ψηλό κρύβει κάποιον γίνεται μισοδιάφανο: [μισό πλάτος, ύψος] */
const RTALL={beach:[1.45,2.9],village:[1.95,4.3],wedding:[.6,2.5],bouzoukia:[.65,2.3],taverna:[.45,2.5]},RFD=new Map();
const rPil=(g,x,y)=>{const[w,h]=RTALL[RW],k=RW+x+','+y;let f=RFD.has(k)?RFD.get(k):1,z=1;for(const e of RE.values())if(e.y<y+.05&&e.y>y-h-.2&&Math.abs(e.x-x)<w+.35&&!(e.o.hp<=0&&!e.me)){z=.45;break}f+=(z-f)*.12;RFD.set(k,f);const[a,b,n]={taverna:[.75,.4,'pil'],beach:[1.45,.95,'pil_beach'],village:[1.75,1.2,'pil_village'],wedding:[.8,.45,'pil_wedding'],bouzoukia:[.95,.55,'pil_bouzoukia']}[RW];rShade(g,x+.16,y,a,b,RW==='beach'?.75:1);const Y=y+(RW==='village'?.35:.12);g.save();g.globalAlpha*=f;spr(g,n,x,Y);g.restore()};
const rHen=(g,h,T)=>{rShade(g,h.x+.03,h.y,.4,.17);const v=Math.hypot(h.vx,h.vy);g.save();g.translate(h.x,h.y-(v>3?.12:0));g.scale(h.f,1);spr(g,(h.h==='#fff'?'hen_w':'hen_b')+(v>.2&&T*9%2<1?1:0));g.restore()};
/* το κύμα που ανεβαίνει στην άμμο */
const rWet=(g,x,y,T)=>{g.save();g.translate(x,y-.02);g.fillStyle='rgba(120,206,204,.6)';g.beginPath();g.ellipse(0,0,.46,.2,0,0,7);g.fill();g.strokeStyle='rgba(255,255,255,.85)';g.lineWidth=.05;g.beginPath();g.ellipse(0,0,.44+Math.sin(T*7)*.03,.19,0,0,7);g.stroke();g.strokeStyle='rgba(255,255,255,.4)';g.lineWidth=.035;g.beginPath();g.ellipse(0,.02,.62+Math.sin(T*5)*.05,.28,0,0,7);g.stroke();g.restore()};
function rTide(g,y,T){const f=(x,o)=>y+o+Math.sin(x*2.1+T*3)*.12+Math.sin(x*4.3-T*2)*.05,q=g.createLinearGradient(0,1.6,0,y);q.addColorStop(0,'rgba(58,176,182,.15)');q.addColorStop(.6,'rgba(70,180,184,.42)');q.addColorStop(1,'rgba(170,226,220,.5)');g.fillStyle=q;g.beginPath();g.moveTo(-.5,1.7);for(let x=-.5;x<9.6;x+=.25)g.lineTo(x,f(x,0));g.lineTo(9.5,1.7);g.fill();
 g.lineCap='round';for(const[o,w,a]of[[0,.13,.95],[-.16,.05,.6],[-.38,.07,.45],[-.75,.04,.35]]){g.strokeStyle=`rgba(255,255,255,${a})`;g.lineWidth=w;g.beginPath();for(let x=-.5;x<9.6;x+=.25)g.lineTo(x,f(x,o)+(o?Math.sin(x*7+o*9)*.05:0));g.stroke()}
 const r=seed(7);g.fillStyle='#fff';for(let i=0;i<120;i++){const x=r()*9.4-.2,o=-r()*r()*.9;g.globalAlpha=.75-Math.abs(o)*.6;g.beginPath();g.ellipse(x,f(x,o),.03+r()*.06,.02+r()*.035,0,0,7);g.fill()}g.globalAlpha=1}
/* το ζευγάρι που χορεύει στον γάμο */
const DNC=[{act:0,ax:0,ay:0,hero:'bouzouki',nop:1},{act:0,ax:0,ay:0,hero:'bride',nop:1}],RKU={taverna:'ku',beach:'cap',village:'pres',wedding:'pet',bouzoukia:'star'},RPR={beach:'anchor',village:'stick',wedding:'fan',bouzoukia:'mic'};
const RC2={'#2f2d38':'#24222b','#7a3f8f':'#6a3a86','#d63a2c':'#b3261e','#3f9a5f':'#2f7d4f','#e0a51c':'#c98a10'},ROWN={cook:'chef',bride:'veil',papas:'kalim'};
const RHAT=new Set(['flat','top','laurel','captain','sombrero','crown','santa','wreath','summer']);
/* άνθρωποι: τρισδιάστατοι και ζωντανοί (folk.js) */
const RE=new Map();let RLN=0;
const SPK={fo:'camera',lo:'case',ti:0};
const rEnt=(o,me,x)=>{const n=me?(FK.has(o.hero)?o.hero:'me'):o.k==='ku'?RKU[RW]||'ku':o.k==='br'||o.k==='wa'||SPK[o.k]!==undefined?o.k:'p'+Math.max(0,PEOPLE.indexOf(o.p));
 const wear=me?[...(o.wear||[])]:[];if(me&&ROWN[o.hero]&&!wear.some(q=>RHAT.has(q)))wear.push(ROWN[o.hero]);
 return{id:me?'me':'e'+(o.id||PEOPLE.indexOf(o.p)+'_'+o.side),o,me,n,wear,x:o.x,y:o.y,c2:me&&n==='me'?RC2[o.cl]:0,tray:!!(o.tray||me&&o.disk>0),prop:o.k==='ku'?RPR[RW]:o.k==='lo'&&o.loot?'money':SPK[o.k]||0,...x}};
/* ένα ζωγράφισμα για όλους, πριν μπουν στη σκηνή */
function rPrep(v,px,fix){RLN=v.px&&v.px.line||0;RE.clear();const L=[];const fly=RW==='beach'&&v.fl.some(f=>f.k==='anchor');for(const e of v.en)if(!(e.st==='in'&&e.t>.5)&&e.st!=='out')L.push(rEnt(e,0,fly?{prop:0}:0));L.push(rEnt(v.pl,1));if(RW==='wedding'&&v.px){const[x,y]=v.px.c,a=v.T*1.7;DNC.forEach((o,i)=>{const s=i?-1:1,X=Math.cos(a)*s*.44,Y=Math.sin(a)*s*.36;o.x=x+X;o.y=y+Y;L.push(rEnt(o,1,{id:'d'+i,dance:1,rot:Math.atan2(-X,-Y/.766)}))})}for(const e of L)RE.set(e.o,e);FK.prep(L,px,v.T,v.pl,fix)}
function rGuy(g,o,me,T){const e=RE.get(o);if(!e||!e.r)return;const big=o.k==='ku'?1.3:1,k=e.k;
 g.save();g.translate(o.x,o.y);const[lx,ly]=e.lie;
 rShade(g,.08-lx*.1,-ly*.1,(.6+.62*Math.abs(lx))*big,(.27+.3*Math.min(1,k)+.35*Math.abs(ly))*big);
 const hand=()=>{if(!e.it)return;g.save();g.translate(e.hand[0],e.hand[1]);const it=e.it;if(it==='chair'){g.translate(-.3*big*Math.cos(e.rotz),-.52);g.rotate(.25)}else if(e.wind&&it!=='camera')g.rotate(Math.sin(T*30)*.1);if(it==='bouzouki'&&!o.hold)g.scale(.85,.85);if(it==='bill')g.translate(.05,-.12);const of={anchor:[-.14,.3,0],stick:[-.1,.3,0],mic:[-.2,-.22,-.5],fan:[.1,-.68,.12],case:[0,.24,0,.78],money:[-.04,.12,0],camera:[-.12,-.02,0]}[it];if(of){g.translate(of[0],of[1]);g.rotate(of[2]);if(of[3])g.scale(of[3],of[3])}rItem(g,it,e.iv);g.restore()};
 if(e.back)hand();FK.blit(g,e);if(!e.back)hand();if(RW==='beach'&&RLN>2.3&&o.y<RLN-.1&&k<.3)rWet(g,0,0,T);
 if(k<.05){const[hx,hy]=e.head;
  if(o.drunk){for(let i=0;i<2;i++){const a=(T*.7+i*.5)%1;g.fillStyle='rgba(214,240,250,.55)';g.strokeStyle='rgba(255,255,255,.9)';g.lineWidth=.018;g.beginPath();g.arc(hx+.3+Math.sin(a*9)*.08,hy-.3-a*.5,.05+a*.03,0,7);g.fill();g.stroke()}}
  if(e.wind){g.translate(hx,hy-.62*big);g.scale(.6,.6);g.font='900 1px sans-serif';g.textAlign='center';g.fillStyle='#d63a2c';g.strokeStyle='#fff';g.lineWidth=.14;g.lineJoin='round';g.strokeText('!',0,0);g.fillText('!',0,0)}
  else if(o.st==='stun')for(let i=0;i<4;i++){const a=T*5+i*1.571;g.save();g.translate(hx+Math.cos(a)*.42*big,hy-.42*big+Math.sin(a)*.13);g.rotate(a);g.fillStyle='#ffcf4a';g.beginPath();for(let j=0;j<10;j++){const r=j%2?.045:.105;g.lineTo(Math.cos(j*.628)*r,Math.sin(j*.628)*r)}g.fill();g.restore()}}
 g.restore()}
const rBit=(g,p,z)=>{const s=(x,y)=>{g.save();g.translate(x,y);g.rotate(p.a);g.beginPath();g.moveTo(-p.r,-p.r*.6);g.lineTo(p.r,0);g.lineTo(-p.r*.4,p.r*.8);g.closePath();g.fill();g.restore()};g.fillStyle='rgba(28,12,4,.38)';s(p.x+.03+z*.1,p.y+.035);g.fillStyle='rgba(60,50,45,.55)';s(p.x,p.y-z+.022);g.fillStyle=p.c;s(p.x,p.y-z)};
