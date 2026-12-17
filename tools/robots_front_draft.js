const RBF=(()=>{
const{PF,RV,LN,HZ,GL,SPK,SM}=RBH,{SG,JT,FL,PL}=RB3H;
const MX=(s,a)=>a.map((v,i)=>i%2?v:v*s);
const PS=(s,a,c)=>PF(MX(s,a),c),LS=(s,c,w,...p)=>LN(c,w,...MX(s,p)),FS=(s,a,c,w)=>FL(MX(s,a),c,w);
const B=[1,-1];
return{
 knight(t){const b=Math.sin(t/600)*1,fl=Math.sin(t/500),pg=.7+.3*Math.sin(t/260),SV='#c4cad4',SD='#8a929e',GD='#d8b450',W='#eceef2';g.fillStyle='rgba(0,0,0,.24)';el(0,0,22,5);
  for(const s of B){g.save();g.translate(s*6,-74-b);for(let i=0;i<6;i++){const a=-1.57+s*(.35+i*.27+fl*.03*(i+1));g.save();g.rotate(a);FL([0,-2.4,28+i*2,-3.6,37+i*1.6,0,28+i*2,3.2,0,2.4],i%2?'rgba(150,205,235,.55)':'rgba(205,232,250,.62)',.8);LN(`rgba(140,235,255,${.7*pg})`,.7,4,0,32+i,0);g.restore()}g.restore()}GL(0,-74,34,'140,230,255',.28*pg);
  for(const s of B){const x=s*7;SG(x,-48,s*8,-28,11,s>0?SD:SV);JT(s*8,-27,5,GD);PS(s,[3,-24,13,-24,12,-7,4,-7],s>0?SD:SV);LS(s,GD,1,8,-23,8,-9);LS(s,`rgba(120,230,255,${.8*pg})`,1,5.6,-20,5.6,-11);PS(s,[2,-7.6,14,-7.6,15,0,1,0],s>0?SD:SV);LS(s,GD,.9,2,-7.6,14,-7.6);SPK(s*13,-27,s>0?0:3.14,4,1.4,GD)}
  g.save();g.translate(0,-b);
  PF([-7,-50,7,-50,8,-20,0,-15,-8,-20],W);LN(GD,1.1,-7,-50,-8,-20,0,-15,8,-20,7,-50);PF([-2.6,-42,2.6,-42,0,-35],'#6ac8e8');
  for(const s of B){SG(s*15,-72,s*18,-58,7,SV);JT(s*18,-57,3.2,GD);SG(s*18,-57,s*20,-46,8,SV);LS(s,GD,.9,16,-53,21,-50);JT(s*20,-44,3.6,SD)}
  PF([-13,-78,13,-78,15,-62,8,-50,-8,-50,-15,-62],SV);PF([-10,-76,10,-76,7,-62,0,-55,-7,-62],'#dde2ea');LN(GD,1.2,-10,-76,-7,-62,0,-55,7,-62,10,-76);
  LN(`rgba(120,230,255,${pg})`,1,0,-73,0,-57);LN(`rgba(120,230,255,${.8*pg})`,.8,-7,-72,0,-64,7,-72);g.beginPath();g.arc(0,-66,2.8,0,7);g.fillStyle='#bff4ff';g.fill();GL(0,-66,12,'120,230,255',.85*pg);
  for(const y of[-53,-50.5])PL(-7,y,7,y);RV(-11,-64,.7);RV(11,-64,.7);
  for(const s of B){PS(s,[6,-80,19,-79,22,-69,16,-64,6,-67],SV);LS(s,GD,1.2,6,-80,19,-79,22,-69);PS(s,[11,-79,17,-89,16,-79],GD);PS(s,[6,-76,14,-75,16,-70,7,-70],'#dde2ea');RV(s*14,-72,.7)}
  SG(0,-79,0,-84,5,SD);
  PF([-6,-93,6,-93,7.4,-85,5,-80,-5,-80,-7.4,-85],SV);PF([-6,-93,6,-93,6.6,-90,-6.6,-90],GD);PF([-1.6,-93,0,-102,1.6,-93],GD);for(const s of B){SPK(s*6.6,-88,s>0?-.5:-2.64,9,1.6,GD);SPK(s*6.6,-85.6,s>0?-.25:-2.9,7,1.3,'#c8ccd4')}
  g.fillStyle='#10161e';g.fillRect(-5,-88.6,10,2.6);g.fillRect(-1.2,-88.6,2.4,6);g.fillStyle=`rgba(140,240,255,${pg})`;g.fillRect(-4.2,-88,8.4,1.4);g.fillRect(-.5,-87,1,4.4);GL(0,-87,9,'140,240,255',.7*pg);
  g.save();g.translate(-20,-44);g.rotate(2.15+Math.sin(t/700)*.04);GL(20,0,24,'255,230,150',.35*pg);PF([0,-2.2,36,-1.5,42,0,36,1.5,0,2.2],'#f4f0dc');LN(`rgba(255,210,110,${pg})`,.8,2,0,35,0);PF([-1.6,-7,1.6,-7,1.6,7,-1.6,7],GD);LN(OL,2.4,0,0,-7,0);LN('#6a4a22',1.4,0,0,-7,0);JT(-8,0,1.8,GD);g.restore();JT(-20,-44,3.6,SD);
  g.save();g.translate(23,-56);PF([-9,-12,9,-12,10,4,0,18,-10,4],SV);g.strokeStyle=GD;g.lineWidth=1.8;g.beginPath();g.moveTo(-9,-12);g.lineTo(9,-12);g.lineTo(10,4);g.lineTo(0,18);g.lineTo(-10,4);g.closePath();g.stroke();LN(`rgba(120,230,255,${pg})`,1.1,0,-9,0,13);LN(`rgba(120,230,255,${pg})`,1.1,-7,-3,7,-3);GL(0,-3,10,'120,230,255',.5*pg);g.beginPath();g.arc(0,-3,2,0,7);g.fillStyle='#bff4ff';g.fill();g.restore();
  g.restore()},
 strider(t){const st=Math.sin(t/650)*1.2,O='#5e6e40',OD='#45522e',DK='#34362f',CR='#a8aca8';g.fillStyle='rgba(0,0,0,.28)';el(0,0,34,7);
  for(const s of B){const c=s>0?OD:O;JT(s*13,-42,7,DK);SG(s*13,-42,s*16,-25,12,c);LS(s,CR,1.3,9,-40,12,-24);JT(s*16,-24,6,'#6a6c62');SG(s*16,-24,s*15,-7,11,c);PL(s*10,-17,s*20,-17);JT(s*15,-7,4,DK);PS(s,[8,-7,22,-7,24,0,6,0],DK);for(const k of[-1,0,1])PS(s,[15+k*7-2,-2,15+k*7+2,-2,15+k*7+s*0,2.6],'#1c1c18')}
  g.save();g.translate(0,-st);
  PF([-28,-80,28,-80,32,-60,24,-38,-24,-38,-32,-60],O);PF([-28,-80,28,-80,29,-76,-29,-76],OD);PL(-30,-58,30,-58);PL(-12,-78,-12,-40);PL(12,-78,12,-40);for(const[x,y]of[[-25,-74],[25,-74],[-26,-44],[26,-44],[-8,-41],[8,-41]])RV(x,y,.8);
  PF([-10,-76,10,-76,12,-60,8,-54,-8,-54,-12,-60],'#24323e');PF([-8,-74,-2,-74,-7,-60],'rgba(200,230,245,.35)');LN('#2c2e28',1.2,0,-76,0,-54);LN('#2c2e28',1.2,-11,-64,11,-64);GL(0,-65,10,'120,200,255',.25);
  for(const s of B)for(let i=0;i<4;i++)LS(s,'#2c2e28',1,16,-52+i*3,26,-52+i*3);
  PF([-8,-50,8,-50,7,-40,-7,-40],DK);for(let i=0;i<4;i++)LN('#14161a',.8,-5+i*3.4,-49,-5+i*3.4,-41);
  g.fillStyle='rgba(60,40,20,.3)';g.beginPath();g.ellipse(-16,-46,7,2,0,0,7);g.fill();
  LN(OL,1.4,6,-80,8,-100);LN('#2c2e28',.7,6,-80,8,-100);g.fillStyle='#d03a2a';g.beginPath();g.arc(8,-100,1.2,0,7);g.fill();
  PF([-34,-96,-12,-96,-12,-78,-34,-78],O);PF([-34,-96,-12,-96,-13,-93,-33,-93],OD);for(let r=0;r<2;r++)for(let c=0;c<3;c++){const x=-29+c*6.6,y=-89+r*6.6;g.fillStyle='#1c1c18';g.beginPath();g.arc(x,y,2.4,0,7);g.fill();g.fillStyle='#d03a2a';g.beginPath();g.arc(x,y,1.3,0,7);g.fill()}
  JT(22,-84,7,O);SG(22,-86,30,-106,5,DK);PF([27,-104,33,-108,35,-103,30,-100],'#2c2e28');RV(22,-84,1);
  JT(-32,-70,7,OD);SG(-32,-70,-36,-52,8,O);JT(-36,-51,4,DK);SG(-36,-51,-35,-38,9,O);PF([-41,-39,-29,-39,-29,-29,-41,-29],DK);
  JT(32,-70,7,OD);SG(32,-70,36,-56,8,O);PF([27,-58,47,-58,47,-38,27,-38],DK);PF([28,-60,46,-60,46,-56,28,-56],O);
  g.save();g.translate(37,-46);g.beginPath();g.arc(0,0,8,0,7);cF('#3a3c36',-8,-8,8,8);g.rotate(t/60);for(let i=0;i<6;i++){const a=i*Math.PI/3;g.fillStyle='#14140f';g.beginPath();g.arc(Math.cos(a)*5,Math.sin(a)*5,1.6,0,7);g.fill()}g.restore();g.fillStyle='#1c1c18';g.beginPath();g.arc(37,-46,1.6,0,7);g.fill();
  if((t%800)<70){GL(37,-46,16,'255,200,80',.9);g.fillStyle='rgba(255,240,180,.9)';g.beginPath();g.arc(37,-46,6,0,7);g.fill()}
  SM(-22,-98,t,3,2.4);g.restore()},
 rig(t){const st=Math.sin(t/700)*1,Y='#e2b028',YD='#b8881a',DK='#3a3e46',pc=(Math.sin(t/400)+1)/2;g.fillStyle='rgba(0,0,0,.28)';el(0,0,30,7);
  for(const s of B){const c=s>0?YD:Y;SG(s*11,-48,s*12,-31,12,c);JT(s*12,-30,6,DK);LS(s,'#c8ccd4',1.2,18,-42,18,-24);PS(s,[4,-28,20,-28,20,-8,4,-8],c);HZ(s>0?5:-19,-22,14,4);PS(s,[2,-8,22,-8,23,0,1,0],DK);for(let i=0;i<5;i++)LS(s,'#14161a',.7,4+i*4,-2.6,4+i*4,0)}
  g.save();g.translate(0,-st);
  g.strokeStyle=OL;g.lineWidth=3.4;for(const x of[-14,6]){g.beginPath();g.moveTo(x,-92);g.lineTo(x,-99);g.lineTo(x+8,-99);g.lineTo(x+8,-92);g.stroke()}g.strokeStyle='#8a8e96';g.lineWidth=2;for(const x of[-14,6]){g.beginPath();g.moveTo(x,-92);g.lineTo(x,-99);g.lineTo(x+8,-99);g.lineTo(x+8,-92);g.stroke()}
  PF([-24,-92,24,-92,28,-80,26,-54,16,-48,-16,-48,-26,-54,-28,-80],Y);PL(-26,-62,26,-62);for(const[x,y]of[[-22,-88],[22,-88],[-22,-56],[22,-56]])RV(x,y,.8);
  PF([-13,-86,13,-86,14,-66,-14,-66],'#24323e');PF([-11,-84,-3,-84,-9,-70],'rgba(200,230,245,.4)');LN(Y,1.6,0,-86,0,-66);LN(Y,1.6,-14,-76,14,-76);GL(0,-76,12,'120,200,255',.25);
  PF([-10,-58,10,-58,10,-50,-10,-50],DK);for(let i=0;i<5;i++)LN('#14161a',.7,-8+i*4,-57,-8+i*4,-51);
  for(const[x,y]of[[-17,-90],[17,-90],[-20,-62],[20,-62]]){GL(x,y,10,'255,250,220',.9);g.fillStyle='#fffbe8';g.beginPath();g.arc(x,y,2,0,7);g.fill();g.strokeStyle=OL;g.lineWidth=.6;g.stroke()}
  LN('#22262c',1.6,-24,-60,-30,-46,-26,-36);
  for(const s of B){const c=s>0?YD:Y,o=s>0?pc:1-pc;PS(s,[24,-94,40,-94,40,-74,24,-74],c);HZ(s>0?25:-39,-92,14,4.4);RV(s*26,-76,.7);RV(s*38,-76,.7);SG(s*34,-74,s*36,-54,9,c);JT(s*36,-53,4.8,DK);SG(s*36,-53,s*37,-34,10,c);HZ(s>0?32:-42,-46,10,3);JT(s*37,-31,4.2,DK);const op=.3+o*.35;for(const a of[-op,0,op]){g.save();g.translate(s*37,-30);g.rotate(1.57+a);PF([0,-1.6,10,-2,14,2,12,2.6,0,1.6],'#4a4e56');g.restore()}}
  g.restore()},
 valk(t){const b=Math.sin(t/380)*2.4,K='#2c2e36',KD='#1c1e24',R='#c8282a',pf=.6+.4*Math.sin(t/60);g.fillStyle='rgba(0,0,0,.2)';el(0,0,18,4);
  const JET=(x,y,s)=>{GL(x,y+6*s,10*s,'90,180,255',.7*pf);g.fillStyle=`rgba(140,210,255,${.8*pf})`;g.beginPath();g.moveTo(x-2*s,y);g.lineTo(x,y+(10+4*pf)*s);g.lineTo(x+2*s,y);g.fill();g.fillStyle='#fff';g.beginPath();g.moveTo(x-.8*s,y);g.lineTo(x,y+5*s);g.lineTo(x+.8*s,y);g.fill()};
  g.save();g.translate(0,-6-b);
  for(const s of B){g.save();g.translate(s*6,-72);for(const[a,l,w,c]of[[-.55,40,5,K],[-.15,34,4.4,KD],[.35,28,4,KD],[-.95,26,3.6,K]]){g.save();g.scale(s,1);g.rotate(a+Math.sin(t/600)*.03);PF([0,-w,l*.7,-w*.6,l,0,l*.7,w*.5,0,w],c);LN(R,1.1,l*.25,-w*.75,l*.95,-.2);g.restore()}g.restore();JET(s*10,-58,.9)}
  for(const s of B){SG(s*5,-44,s*6,-26,6.6,s>0?KD:K);JT(s*6,-26,3,R);SPK(s*9,-27,s>0?-.3:-2.84,5,1.2,'#8a929e');PS(s,[2,-25,10,-25,9,-8,4,-6],s>0?KD:K);LS(s,R,.9,8.6,-23,8,-10);PS(s,[3,-7,10,-7,9,0,4,0],'#3a3e46');PS(s,[5,-2,8,-2,6.5,1.4],R);JET(s*6.5,0,.7)}
  PF([-6,-48,6,-48,7,-42,-7,-42],KD);PF([-3,-42,3,-42,2,-34,-2,-34],K);PF([-7,-62,7,-62,6,-48,-6,-48],K);PL(-6,-56,6,-56);
  for(const s of B){SG(s*13,-70,s*16,-58,5,KD);JT(s*16,-58,2.4,R);SG(s*16,-58,s*15,-48,5.4,KD)}
  PF([-12,-78,12,-78,15,-68,7,-60,-7,-60,-15,-68],K);PF([-8,-77,8,-77,6,-68,0,-64,-6,-68],'#3a3e46');LN(R,1.2,-12,-70,0,-64,12,-70);g.fillStyle=`rgba(255,60,40,${.6+.4*pf})`;g.beginPath();g.arc(0,-71,1.8,0,7);g.fill();GL(0,-71,7,'255,60,40',.6);
  for(const s of B){PS(s,[8,-80,18,-78,20,-71,15,-67,8,-69],K);LS(s,R,1.1,8,-80,18,-78,20,-71);SPK(s*14,-79,s>0?-1.25:-1.89,9,1.4,R)}
  SG(0,-79,0,-83,3.4,KD);
  PF([-5,-92,5,-92,6.6,-85,4,-81,-4,-81,-6.6,-85],K);for(const s of B){PS(s,[4,-91,16,-98,7,-87],R);PS(s,[5,-88,13,-90,6,-85],K)}PF([-1.4,-92,0,-100,1.4,-92],R);
  g.fillStyle='#08080a';g.fillRect(-5,-88,10,2.4);g.fillStyle=`rgba(255,40,30,${.8+.2*pf})`;g.fillRect(-4.4,-87.5,8.8,1.4);GL(0,-87,9,'255,40,30',.7);PF([-3,-83,3,-83,2,-81,-2,-81],'#3a3e46');
  g.save();g.translate(-14,-46);g.rotate(-.55);PF([-8,-2.4,26,-2.4,26,1.4,-8,2.6],'#3a3e46');PF([0,-4.4,12,-4.4,12,-2.4,0,-2.4],KD);PF([4,1.4,8,1.4,7,6,4,6],KD);LN(OL,2,26,-.6,36,-.6);LN('#5a5e66',1,26,-.6,36,-.6);LN(R,.9,-6,0,22,0);g.fillStyle=`rgba(255,80,60,${pf})`;g.fillRect(35,-1.4,1.6,1.6);g.restore();JT(-15,-47,2.6,'#3a3e46');JT(15,-47,2.6,'#3a3e46');
  g.restore()}}})();
window.__rbF=(cv,k,t,sc,ox,oy)=>{const pg=g;g=cv.getContext('2d');g.save();g.translate(ox,oy);g.scale(sc,sc);g.lineJoin='round';try{RBF[k](t)}finally{g.restore();g=pg}};
