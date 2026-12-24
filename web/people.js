/* Οι πελάτες. s: φύλο, sk: δέρμα, h: μαλλιά, hs: χτένισμα, t: ρούχο, c/c2: χρώματα, gl: γυαλιά, mo: μουστάκι, be: γένια, hat: καπέλο, w/z: φάρδος/ύψος, q: η ατάκα του */
const PEOPLE=[
 {n:'Μήτσος',s:'m',sk:'#eeb58a',h:'#2b1f1c',hs:'short',t:'shirt',c:'#2f7d4f',mo:1,q:'Κερνάω εγώ, είπα!'},
 {n:'Κούλα',s:'f',sk:'#f3c39c',h:'#b5482e',hs:'perm',t:'floral',c:'#7a3f8f',c2:'#ffd15c',ear:1,w:1.12,q:'Μάζεψε το πορτοφόλι σου!'},
 {n:'Σταύρος',s:'m',sk:'#e3a679',h:'#8d8a88',hs:'bald',t:'vest',c:'#5a4632',c2:'#efe7d8',mo:1,w:1.15,q:'Στο χωριό πληρώνουν οι μεγάλοι!'},
 {n:'Βούλα',s:'f',sk:'#f2bf94',h:'#241c1c',hs:'bob',t:'dress',c:'#d63a2c',gl:1,q:'Εγώ έκανα την κράτηση!'},
 {n:'Λάκης',s:'m',sk:'#d99a6c',h:'#1f1a1a',hs:'quiff',t:'leather',c:'#33303c',c2:'#f2f2f2',q:'Κάρτα έχω, ανέπαφη!'},
 {n:'Δέσποινα',s:'f',sk:'#f0bb90',h:'#4a2c1c',hs:'long',t:'shirt',c:'#1f8f8a',ear:1,q:'Την άλλη φορά εσύ!'},
 {n:'Μπαρμπα-Γιάννης',s:'m',sk:'#d9996a',h:'#e6e2dc',hs:'sides',t:'sweater',c:'#27466e',be:1,hat:'fisher',q:'Από το ’62 κερνάω εγώ εδώ!'},
 {n:'Κυρία Φωφώ',s:'f',sk:'#f5cba8',h:'#cfc8d6',hs:'bun',t:'cardigan',c:'#b06a8f',c2:'#fff2e2',gl:1,z:.93,q:'Έχω και ψιλά, αγόρι μου!'},
 {n:'Θανάσης',s:'m',sk:'#e8ad80',h:'#3a2618',hs:'curls',t:'polo',c:'#e08a1e',w:1.2,q:'Μη με προσβάλλεις!'},
 {n:'Μαριλένα',s:'f',sk:'#e6ac80',h:'#e2b657',hs:'pony',t:'sport',c:'#d9418a',c2:'#ffffff',z:1.05,q:'Το έστειλα ήδη με το κινητό!'},
 {n:'Νώντας',s:'m',sk:'#cf8d5e',h:'#2a1d18',hs:'short',t:'stripe',c:'#ffffff',c2:'#c0392b',be:1,q:'Βάλ’ τα στην τσέπη σου!'},
 {n:'Σοφία',s:'f',sk:'#c98a5f',h:'#1d1618',hs:'curls',t:'dress',c:'#f0a81c',ear:1,q:'Εμένα είναι η γιορτή μου!'},
 {n:'Αρίστος',s:'m',sk:'#f0bd95',h:'#6b6460',hs:'sides',t:'suit',c:'#4b5a74',c2:'#b03a48',gl:1,z:1.05,q:'Θα το περάσω στην εταιρεία!'},
 {n:'Ρούλα',s:'f',sk:'#eeb48a',h:'#7a2a4e',hs:'long',t:'leopard',c:'#d9a04e',c2:'#5b3516',ear:1,w:1.08,q:'Ούτε να το συζητάς!'},
 {n:'Παναγής',s:'m',sk:'#dfa074',h:'#9a9490',hs:'bald',t:'shirt',c:'#d9e4ee',mo:1,hat:'cap',w:1.1,q:'Εσύ πλήρωσες πέρσι!'},
 {n:'Ελπίδα',s:'f',sk:'#f4c7a2',h:'#8a4a22',hs:'bob',t:'cardigan',c:'#3f7f56',c2:'#f6ecd4',q:'Σιγά μην πληρώσεις εσύ!'},
 {n:'Τάσος',s:'m',sk:'#e5a97c',h:'#c9762c',hs:'quiff',t:'polo',c:'#2c7fb8',be:1,z:1.06,q:'Το έχω πει στον σερβιτόρο!'},
 {n:'Αγγελική',s:'f',sk:'#b97a50',h:'#2a1c1a',hs:'bun',t:'floral',c:'#1f6f8f',c2:'#ff9a76',ear:1,z:1.03,q:'Στη βάφτιση κερνάς εσύ!'},
 {n:'Κώστας ο ψαράς',s:'m',sk:'#c98455',h:'#d8d2c8',hs:'short',t:'stripe',c:'#f4f1ea',c2:'#24507a',be:1,hat:'cap',w:1.1,q:'Τα ψάρια δικά μου, ο λογαριασμός δικός μου!'},
 {n:'Θεία Τασία',s:'f',sk:'#eebc96',h:'#e9e4ea',hs:'perm',t:'dress',c:'#3b3350',gl:1,w:1.15,z:.94,q:'Σε είδα μωρό, δεν πληρώνεις!'},
 {n:'Βασίλης',s:'m',sk:'#a96c43',h:'#17120f',hs:'short',t:'sweater',c:'#b23b3b',gl:1,q:'Μοιράζουμε; Ντροπή!'},
 {n:'Χριστίνα',s:'f',sk:'#f3c6a0',h:'#cf5a2a',hs:'pony',t:'leather',c:'#6b2437',c2:'#f5e9d6',q:'Πρόλαβα και πήρα την απόδειξη!'},
 {n:'Γρηγόρης',s:'m',sk:'#ecb58c',h:'#5a5250',hs:'sides',t:'vest',c:'#23423a',c2:'#ffffff',mo:1,hat:'straw',w:1.18,q:'Εγώ παρήγγειλα τα μισά!'},
 {n:'Ναταλία',s:'f',sk:'#edb78f',h:'#e9d9a8',hs:'long',t:'suit',c:'#f0ece4',c2:'#2a6f97',z:1.06,q:'Φίλοι ήμασταν μέχρι τώρα!'}
];
/* μαλλιά πίσω από το σώμα */
function folkBack(g,p,I){const y=-1.24;g.fillStyle=p.h;g.strokeStyle=I;g.lineWidth=.055;
 if(p.hs==='long'){g.beginPath();g.moveTo(-.33,y-.05);g.quadraticCurveTo(-.46,y+.4,-.34,y+.62);g.lineTo(.27,y+.6);g.quadraticCurveTo(.38,y+.3,.33,y-.05);g.fill();g.stroke()}
 if(p.hs==='pony'){g.beginPath();g.moveTo(-.24,y-.2);g.quadraticCurveTo(-.68,y-.2,-.56,y+.42);g.quadraticCurveTo(-.36,y+.24,-.26,y+.02);g.fill();g.stroke()}
 if(p.hs==='bob'){g.beginPath();g.roundRect(-.38,y-.2,.76,.52,.16);g.fill();g.stroke()}
 if(p.hs==='bun'){g.beginPath();g.arc(-.14,y-.38,.17,0,7);g.fill();g.stroke()}
 if(p.hs==='perm')for(const[a,b]of[[-.32,.04],[-.34,-.18],[.32,.02],[.32,-.18]]){g.beginPath();g.arc(a,y+b,.16,0,7);g.fill();g.stroke()}}
/* ρούχα */
function folkBody(g,p,I){const F=c=>{g.fillStyle=c},r=(x,y,w,h)=>g.fillRect(x,y,w,h),dress=p.t==='dress'||p.t==='floral'||p.t==='leopard';g.strokeStyle=I;g.lineWidth=.06;
 const path=()=>{g.beginPath();if(dress){g.moveTo(-.24,-.98);g.quadraticCurveTo(-.36,-.9,-.29,-.62);g.lineTo(-.43,-.2);g.quadraticCurveTo(0,-.1,.43,-.2);g.lineTo(.29,-.62);g.quadraticCurveTo(.36,-.9,.24,-.98);g.closePath()}else g.roundRect(-.34,-.98,.68,.74,.2)};
 path();F(p.t==='vest'?p.c2:p.c);g.fill();g.save();g.clip();
 if(p.t==='shirt'){F('#0002');r(-.02,-1,.04,.8);F('#fff');for(let i=0;i<4;i++)r(-.02,-.86+i*.16,.04,.04)}
 if(p.t==='stripe'){F(p.c2);for(let i=0;i<5;i++)r(-.4,-.88+i*.15,.8,.07)}
 if(p.t==='vest'){F(p.c);r(-.4,-1,.24,.9);r(.16,-1,.24,.9);F('#0003');r(-.02,-1,.03,.8)}
 if(p.t==='leather'){F(p.c2);r(-.1,-1,.2,.9);F('#fff3');r(-.18,-1,.05,.9);r(.13,-1,.05,.9)}
 if(p.t==='suit'){F('#fff');g.beginPath();g.moveTo(-.16,-1);g.lineTo(0,-.6);g.lineTo(.16,-1);g.fill();F(p.c2);r(-.035,-.96,.07,.34);F('#0002');r(-.015,-.6,.03,.4)}
 if(p.t==='cardigan'){F(p.c2);g.beginPath();g.moveTo(-.15,-1);g.lineTo(-.09,-.2);g.lineTo(.09,-.2);g.lineTo(.15,-1);g.fill();F(p.c2);for(let i=0;i<3;i++)r(.16,-.7+i*.17,.05,.05)}
 if(p.t==='sweater'){F('#fff3');for(let i=0;i<9;i++)r(-.4+i*.1,-.66,.05,.12);F('#0002');r(-.4,-.32,.8,.1)}
 if(p.t==='polo'){F('#fff');r(-.13,-1,.26,.09);F('#0002');r(-.02,-.92,.04,.18)}
 if(p.t==='sport'){F(p.c2);r(-.34,-1,.09,.9);r(.25,-1,.09,.9);r(-.4,-.6,.8,.06)}
 if(p.t==='dress'){F('#0002');r(-.5,-.64,1,.06);F('#fff');for(let i=0;i<5;i++){g.beginPath();g.arc(-.12+i*.06,-.95+Math.abs(i-2)*-.02,.03,0,7);g.fill()}}
 if(p.t==='floral')for(const[x,y]of[[-.2,-.82],[.1,-.74],[-.08,-.52],[.24,-.45],[-.28,-.34],[.05,-.3],[.2,-.9]]){F(p.c2);for(let a=0;a<5;a++){g.beginPath();g.arc(x+Math.cos(a*1.257)*.05,y+Math.sin(a*1.257)*.05,.035,0,7);g.fill()}F('#fff');g.beginPath();g.arc(x,y,.028,0,7);g.fill()}
 if(p.t==='leopard'){g.strokeStyle=p.c2;g.lineWidth=.04;for(const[x,y]of[[-.2,-.85],[.05,-.8],[.22,-.68],[-.12,-.62],[.08,-.5],[-.28,-.42],[.28,-.38],[-.05,-.32],[.12,-.24]]){g.beginPath();g.arc(x,y,.045,x*9,x*9+4.4);g.stroke()}}
 g.restore();g.strokeStyle=I;g.lineWidth=.06;path();g.stroke()}
/* κεφάλι χωρίς μάτια */
function folkHead(g,p,I){const y=-1.24;g.strokeStyle=I;g.lineWidth=.055;const ell=(x,yy,a,b,c)=>{g.beginPath();g.ellipse(x,yy,a,b,0,0,7);g.fillStyle=c;g.fill();g.stroke()};
 ell(0,y,p.s==='f'?.29:.31,.33,p.sk);g.fillStyle=p.h;
 const top=(l,rr)=>{g.beginPath();g.arc(0,y-.06,.32,Math.PI*1.02,Math.PI*1.99);g.quadraticCurveTo(rr,y-.2,0,y-.18);g.quadraticCurveTo(l,y-.1,-.32,y-.04);g.closePath();g.fill();g.stroke()};
 if(p.be){g.beginPath();g.moveTo(-.305,y-.03);g.quadraticCurveTo(-.33,y+.4,.03,y+.44);g.quadraticCurveTo(.33,y+.4,.305,y);g.quadraticCurveTo(.27,y+.12,.2,y+.12);g.quadraticCurveTo(.09,y+.1,-.03,y+.13);g.quadraticCurveTo(-.2,y+.17,-.23,y-.02);g.closePath();g.fill();g.stroke()}
 if(p.hs==='short')top(-.1,.2);
 if(p.hs==='quiff'){g.beginPath();g.moveTo(-.33,y-.02);g.quadraticCurveTo(-.36,y-.42,.02,y-.42);g.quadraticCurveTo(.42,y-.56,.36,y-.18);g.quadraticCurveTo(.1,y-.24,-.2,y-.14);g.closePath();g.fill();g.stroke()}
 if(p.hs==='sides'||p.hs==='bald'){for(const q of[-1,1]){g.beginPath();g.ellipse(q*.28,y-.02,.085,.15,0,0,7);g.fill();g.stroke()}if(p.hs==='sides'){g.lineWidth=.03;g.strokeStyle=p.h;g.beginPath();for(const x of[-.1,0,.1]){g.moveTo(x-.1,y-.3);g.quadraticCurveTo(x,y-.38,x+.12,y-.29)}g.stroke();g.strokeStyle=I}}
 if(p.hs==='curls'||p.hs==='perm'){const n=p.hs==='perm'?7:6;for(let i=0;i<n;i++){const a=Math.PI*(1.0+i/(n-1));g.beginPath();g.arc(Math.cos(a)*.27,y-.08+Math.sin(a)*.27,p.hs==='perm'?.145:.12,0,7);g.fill();g.lineWidth=.045;g.stroke()}g.beginPath();g.ellipse(0,y-.22,.24,.1,0,0,7);g.fill()}
 if(p.hs==='long'||p.hs==='bun'||p.hs==='pony'){g.beginPath();g.arc(0,y-.05,.32,Math.PI*.98,Math.PI*2.02);g.quadraticCurveTo(.2,y-.14,.02,y-.24);g.quadraticCurveTo(-.16,y-.12,-.32,y-.02);g.closePath();g.fill();g.stroke()}
 if(p.hs==='bob'){g.beginPath();g.arc(0,y-.05,.33,Math.PI,Math.PI*2);g.lineTo(.3,y-.08);g.quadraticCurveTo(0,y-.17,-.24,y-.1);g.lineTo(-.24,y+.16);g.lineTo(-.35,y+.16);g.closePath();g.fill();g.stroke()}
 if(p.hat==='fisher'){g.fillStyle='#1d2c47';g.beginPath();g.arc(0,y-.16,.34,Math.PI,0);g.closePath();g.fill();g.stroke();g.fillStyle='#111a2c';g.beginPath();g.roundRect(-.02,y-.2,.48,.1,.05);g.fill();g.stroke()}
 if(p.hat==='cap'){g.fillStyle='#6b5a45';g.beginPath();g.ellipse(-.02,y-.26,.38,.17,-.08,0,7);g.fill();g.stroke();g.fillStyle='#54452f';g.beginPath();g.roundRect(.04,y-.22,.38,.08,.04);g.fill();g.stroke()}
 if(p.hat==='straw'){g.fillStyle='#e6c878';g.beginPath();g.ellipse(0,y-.2,.52,.11,0,0,7);g.fill();g.stroke();g.beginPath();g.moveTo(-.27,y-.22);g.quadraticCurveTo(-.24,y-.52,0,y-.52);g.quadraticCurveTo(.24,y-.52,.27,y-.22);g.closePath();g.fill();g.stroke();g.fillStyle='#d63a2c';g.fillRect(-.26,y-.31,.52,.07)}
 if(p.ear){g.fillStyle='#ffd15c';for(const x of p.hs==='long'?[-.27]:[-.29,.28]){g.beginPath();g.arc(x,y+.15,.055,0,7);g.fill();g.lineWidth=.03;g.stroke()}}}
/* στόμα: ανοιχτό όταν φωνάζει. Με μουστάκι ή μούσι φαίνεται από κάτω */
function mouth(g,p,I,open){const y=-1.24+(p.mo||p.be?.225:.18);g.strokeStyle=I;g.lineWidth=.03;g.fillStyle='#8c2230';g.beginPath();if(open){g.ellipse(.09,y,.085,.07,0,0,7);g.fill();g.stroke();g.fillStyle='#fff';g.fillRect(.035,y-.055,.11,.03)}else if(p.be){g.ellipse(.09,y,.085,.04,0,0,7);g.fill();g.lineWidth=.025;g.stroke();g.fillStyle='#fff';g.fillRect(.035,y-.024,.11,.022)}else{g.lineWidth=.045;g.lineCap='round';g.moveTo(.0,y+.015);g.quadraticCurveTo(.09,y-.035,.18,y+.015);g.stroke()}}
function folkFace(g,p,I,open){const y=-1.24;if(p.s!=='f')mouth(g,p,I,open);g.strokeStyle=I;
 if(p.s==='f'){g.fillStyle='#c9384a';g.beginPath();g.ellipse(.09,y+.18,.075,.04,0,0,7);g.fill();g.lineWidth=.03;g.beginPath();for(const x of[-.02,.18]){g.moveTo(x-.05,y-.03);g.lineTo(x-.085,y-.07)}g.stroke();g.fillStyle='#e2796a55';for(const x of[-.14,.2]){g.beginPath();g.arc(x,y+.1,.055,0,7);g.fill()}}
 if(p.be&&!p.mo){g.fillStyle=p.h;g.beginPath();g.ellipse(.09,y+.14,.15,.045,0,0,7);g.fill();g.lineWidth=.022;g.stroke()}
 if(p.mo){g.fillStyle=p.h;g.beginPath();g.ellipse(.09,y+.12,.17,.06,0,0,7);g.fill();g.lineWidth=.025;g.stroke()}
 if(p.gl){g.lineWidth=.035;g.fillStyle='#ffffff55';for(const x of[-.03,.19]){g.beginPath();g.arc(x,y,.095,0,7);g.fill();g.stroke()}g.beginPath();g.moveTo(-.12,y);g.lineTo(-.29,y-.03);g.stroke()}}
