/* Το μενού. n: όνομα, d: τι κάνει, v: ταχύτητα, w: πόσο συχνά βγαίνει, c: τιμή στο ταμείο (αν είναι κλειδωμένο) */
const FOOD={
 souvlaki:{n:'Σουβλάκι',d:'Το πιο γρήγορο. Περνάει και από τον δεύτερο',v:14.5,w:3},
 tzatziki:{n:'Τζατζίκι',d:'Κολλάει στη μούρη: ζαλίζει και μετά αργούν 5 δευτερόλεπτα',v:10,w:3},
 salata:{n:'Χωριάτικη',d:'Τρεις ντομάτες σε βεντάλια',v:10.5,w:2.6},
 psomi:{n:'Καρβέλι',d:'Κάνει γκελ στους τοίχους ως 3 φορές',v:10,w:2.4},
 keftedes:{n:'Κεφτεδάκια',d:'Κυλάνε στο πάτωμα και τους βάζουν τρικλοποδιά',v:5.5,w:2.4},
 pastitsio:{n:'Παστίτσιο',d:'Βαρύ ταψί: ρίχνει έναν και ζαλίζει τους διπλανούς',v:8,w:2.2},
 baklavas:{n:'Μπακλαβάς',d:'Σιρόπι στο πάτωμα: όποιος πατήσει κολλάει, κι εσύ',v:9,w:2.2},
 pita:{n:'Σπανακόπιτα',d:'Γυρίζει πίσω στο χέρι σου μία φορά',v:11,w:2.2,c:150},
 loukoumades:{n:'Λουκουμάδες',d:'Τρεις βολές. Η πρώτη ζαλίζει, η δεύτερη ρίχνει',v:12,w:2.2,c:200},
 ouzo:{n:'Ούζο',d:'Μεθάει, παραπατάει, χτυπάει όποιον βρει και μετά κοιμάται',v:10,w:2.2,c:250}
};
function drawFood(g,k,I){const E=(x,y,a,b,c,r=0,st=1)=>{g.beginPath();g.ellipse(x,y,a,b,r,0,7);g.fillStyle=c;g.fill();if(st)g.stroke()},B=(x,y,w,h,r,c)=>{g.beginPath();g.roundRect(x,y,w,h,r);g.fillStyle=c;g.fill();g.stroke()},P=(a,c)=>{g.beginPath();a.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.closePath();g.fillStyle=c;g.fill();g.stroke()};
 g.strokeStyle=I;g.lineWidth=.045;g.lineJoin='round';g.lineCap='round';
 if(k==='souvlaki'){g.save();g.rotate(-.5);g.lineWidth=.08;g.beginPath();g.moveTo(-.5,0);g.lineTo(.5,0);g.stroke();g.strokeStyle='#e6c88f';g.lineWidth=.035;g.stroke();g.strokeStyle=I;g.lineWidth=.04;[['#9a4f26',-.3],['#d8432f',-.15],['#a8592c',0],['#4f9a45',.14],['#8f4722',.28]].forEach(([c,x])=>B(x-.075,-.12,.15,.24,.04,c));g.restore()}
 else if(k==='tzatziki'){P([[-.3,-.04],[.3,-.04],[.2,.24],[-.2,.24]],'#2f6fb5');E(0,-.06,.31,.13,'#fdfdf6');g.lineWidth=.03;g.strokeStyle='#7fb069';g.beginPath();for(const[x,y]of[[-.14,-.08],[.06,-.11],[.13,-.03],[-.03,-.02]]){g.moveTo(x-.04,y);g.lineTo(x+.04,y-.02)}g.stroke();g.strokeStyle=I;E(.02,-.1,.05,.035,'#3d3047',0,0)}
 else if(k==='salata'){P([[-.34,-.02],[.34,-.02],[.2,.26],[-.2,.26]],'#f7f7f2');E(-.18,-.06,.11,.1,'#dd3b2c');E(.16,-.07,.12,.1,'#dd3b2c');E(-.02,-.02,.1,.07,'#7cb45c');E(.3,-.02,.05,.045,'#3d3047');E(-.3,-.01,.05,.045,'#3d3047');B(-.14,-.26,.28,.14,.02,'#fffdf2');g.strokeStyle='#6f9f4f';g.lineWidth=.025;g.beginPath();g.moveTo(-.07,-.2);g.lineTo(.04,-.19);g.stroke()}
 else if(k==='tomato'){E(0,0,.15,.14,'#dd3b2c');E(-.04,-.05,.04,.025,'#fff8',0,0);g.fillStyle='#3f8f46';g.beginPath();g.arc(.01,-.12,.045,0,7);g.fill()}
 else if(k==='psomi'){E(0,0,.38,.25,'#c98a45');E(0,-.05,.3,.16,'#dda45c',0,0);g.lineWidth=.045;g.strokeStyle='#8f5a26';g.beginPath();for(const x of[-.15,0,.15]){g.moveTo(x-.05,.03);g.quadraticCurveTo(x+.02,-.08,x+.06,-.16)}g.stroke()}
 else if(k==='keftedes'){E(0,.1,.34,.16,'#fff');for(const[x,y]of[[-.16,.05],[.14,.06],[0,.1],[-.07,-.09],[.09,-.08]])E(x,y,.115,.1,'#8a4a26')}
 else if(k==='kefte'){E(0,0,.14,.13,'#8a4a26');E(-.04,-.05,.03,.02,'#fff6',0,0)}
 else if(k==='pastitsio'){B(-.36,-.06,.72,.3,.05,'#8b929e');B(-.32,-.24,.64,.26,.04,'#e9c06a');g.fillStyle='#b8752e';for(const[x,y]of[[-.2,-.18],[.05,-.2],[.2,-.12],[-.08,-.1]]){g.beginPath();g.arc(x,y,.045,0,7);g.fill()}g.lineWidth=.03;g.beginPath();g.moveTo(-.1,-.24);g.lineTo(-.1,0);g.moveTo(.12,-.24);g.lineTo(.12,0);g.stroke()}
 else if(k==='baklavas'){P([[-.36,.06],[0,-.16],[.36,.06],[0,.28]],'#b86d22');P([[-.36,-.04],[0,-.26],[.36,-.04],[0,.18]],'#e0a13c');E(0,-.04,.09,.05,'#5f8f3c');g.lineWidth=.025;g.strokeStyle='#8d5418';g.beginPath();g.moveTo(-.2,-.12);g.lineTo(.18,.08);g.moveTo(.2,-.12);g.lineTo(-.18,.08);g.stroke()}
 else if(k==='pita'){P([[-.38,.2],[.36,.24],[.02,-.34]],'#d9973c');g.lineWidth=.03;g.strokeStyle='#9c6420';g.beginPath();g.moveTo(-.2,.1);g.lineTo(.2,.14);g.moveTo(-.1,-.04);g.lineTo(.12,0);g.stroke();g.strokeStyle='#3f7a3a';g.lineWidth=.06;g.beginPath();g.moveTo(-.3,.2);g.lineTo(.29,.235);g.stroke()}
 else if(k==='loukoumades'){P([[-.27,.02],[.27,.02],[.17,.28],[-.17,.28]],'#d63a2c');for(const[x,y]of[[-.15,-.03],[.15,-.03],[0,.0],[-.08,-.18],[.09,-.18]])E(x,y,.12,.11,'#dd9a3e');g.strokeStyle='#ffd978';g.lineWidth=.04;g.beginPath();g.moveTo(-.18,-.08);g.quadraticCurveTo(0,-.2,.18,-.06);g.stroke()}
 else if(k==='louk'){E(0,0,.15,.14,'#dd9a3e');E(-.04,-.05,.05,.03,'#ffe6a8',0,0)}
 else if(k==='ouzo'){B(-.13,-.12,.26,.42,.05,'#cfe9f5');B(-.05,-.36,.1,.25,.02,'#cfe9f5');B(-.06,-.41,.12,.08,.02,'#1b62b5');g.fillStyle='#1b62b5';g.fillRect(-.12,.0,.24,.16);g.fillStyle='#fff';g.fillRect(-.07,.05,.14,.05)}
 else return false;return true}
/* πιάτα με φαΐ, για ποικιλία: δεν αλλάζουν τους κανόνες */
function drawDish(g,i,I){g.strokeStyle=I;g.lineWidth=.025;const E=(x,y,a,b,c,r=0)=>{g.beginPath();g.ellipse(x,y,a,b,r,0,7);g.fillStyle=c;g.fill();g.stroke()};
 if(i===1)for(let a=0;a<7;a++){g.save();g.rotate(a*.9);g.fillStyle='#f0c552';g.fillRect(-.13,-.02+a*.008,.24,.045);g.strokeRect(-.13,-.02+a*.008,.24,.045);g.restore()}
 if(i===2){E(-.02,0,.15,.075,'#9fb3c4',-.4);g.fillStyle='#9fb3c4';g.beginPath();g.moveTo(.1,-.05);g.lineTo(.2,-.13);g.lineTo(.17,.0);g.closePath();g.fill();g.stroke();g.fillStyle=I;g.beginPath();g.arc(-.11,.03,.018,0,7);g.fill()}
 if(i===3){E(-.06,-.03,.09,.07,'#8f4722');E(.07,.03,.09,.07,'#a35a2c');E(.02,-.1,.05,.04,'#5b9a4a')}
 if(i===4){E(-.07,-.04,.07,.06,'#6f9a4c');E(.05,-.05,.07,.06,'#7fa858');E(0,.07,.07,.06,'#6f9a4c')}
 if(i===5){g.lineWidth=.045;g.strokeStyle='#d9973c';for(const[x,y]of[[-.07,-.04],[.07,-.03],[0,.07]]){g.beginPath();g.arc(x,y,.05,0,7);g.stroke()}}}
