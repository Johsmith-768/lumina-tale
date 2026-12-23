/* ===== v0.9.40 Lunar Frames (จักรกลจันทรา): art — side views LFS, front views RBF, summon aura RBA ===== */
const RBH=(()=>{
const P=a=>{g.beginPath();g.moveTo(a[0],a[1]);for(let i=2;i<a.length;i+=2)g.lineTo(a[i],a[i+1]);g.closePath()};
const PF=(a,c)=>{let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(let i=0;i<a.length;i+=2){x0=Math.min(x0,a[i]);x1=Math.max(x1,a[i]);y0=Math.min(y0,a[i+1]);y1=Math.max(y1,a[i+1])}P(a);cF(c,x0,y0,x1,y1)};
const RV=(x,y,r)=>{r=r||.8;g.fillStyle='#14161a';g.beginPath();g.arc(x,y+.25,r,0,7);g.fill();g.fillStyle='#c8ccd4';g.beginPath();g.arc(x-.2,y-.15,r*.55,0,7);g.fill()};
const LN=(c,w,...p)=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.beginPath();g.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)g.lineTo(p[i],p[i+1]);g.stroke()};
const HZ=(x,y,w,h)=>{g.save();g.beginPath();g.rect(x,y,w,h);g.clip();g.fillStyle='#e0a818';g.fillRect(x,y,w,h);g.fillStyle='#16161a';for(let i=-h*2;i<w+h;i+=h*1.6){g.beginPath();g.moveTo(x+i,y+h);g.lineTo(x+i+h*.8,y+h);g.lineTo(x+i+h*1.8,y);g.lineTo(x+i+h,y);g.closePath();g.fill()}g.restore();g.strokeStyle=OL;g.lineWidth=.7;g.strokeRect(x,y,w,h)};
const GL=(x,y,r,rgb,a)=>{if(GFX>0)cGlow(x,y,r,rgb,a)};
const CB=(x0,y0,x1,y1,s,c)=>{g.lineCap='round';g.strokeStyle=OL;g.lineWidth=2.6;g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo((x0+x1)/2,(y0+y1)/2+s,x1,y1);g.stroke();g.strokeStyle=c||'#2a2c30';g.lineWidth=1.4;g.stroke()};
const SM=(x,y,t,n,sz,col)=>{for(let i=0;i<n;i++){const k=((t/900+i/n)%1);g.fillStyle=`rgba(${col||'70,70,76'},${.5*(1-k)})`;g.beginPath();g.arc(x-k*6+Math.sin(k*6+i)*2,y-k*22,sz*(.6+k*1.4),0,7);g.fill()}};
const SPK=(x,y,a,l,w,c)=>{const ca=Math.cos(a),sa=Math.sin(a),px=-sa*w,py=ca*w;PF([x+px,y+py,x+ca*l,y+sa*l,x-px,y-py],c||'#c8ccd4')};
const GR=(x,y,r,n,rot,c)=>{g.save();g.translate(x,y);g.rotate(rot);g.beginPath();for(let i=0;i<n*2;i++){const a=i*Math.PI/n,rr=i%2?r:r*.78;g.lineTo(Math.cos(a)*rr,Math.sin(a)*rr)}g.closePath();cF(c,-r,-r,r,r);g.fillStyle='#14161a';g.beginPath();g.arc(0,0,r*.3,0,7);g.fill();g.restore()};
return{P,PF,RV,LN,HZ,GL,CB,SM,SPK,GR}})();
const RB3H=(()=>{
const SG=(x0,y0,x1,y1,w,c,r)=>{const dx=x1-x0,dy=y1-y0,L=Math.hypot(dx,dy);g.save();g.translate(x0,y0);g.rotate(Math.atan2(dy,dx));cP(-w*.15,-w/2,L+w*.3,w,r==null?w*.35:r);cF(c,0,-w/2,L,w/2);g.restore()};
const JT=(x,y,r,c)=>{g.beginPath();g.arc(x,y,r,0,7);cF(c,x-r,y-r,x+r,y+r)};
const FL=(a,col,w)=>{RBH.P(a);g.fillStyle=col;g.fill();if(w!==0){g.strokeStyle=OL;g.lineWidth=w||1;g.stroke()}};
const PL=(...p)=>RBH.LN('rgba(20,22,26,.45)',.7,...p);
return{SG,JT,FL,PL}})();
const LFS={
 knight(t){const{PF,RV,LN,GL,SPK}=RBH,{SG,JT,FL,PL}=RB3H;const b=Math.sin(t/600)*1,fl=Math.sin(t/500),pg=.7+.3*Math.sin(t/260);
  const SV='#c4cad4',SD='#8a929e',GD='#d8b450',W='#eceef2';g.fillStyle='rgba(0,0,0,.22)';el(2,0,17,4.4);
  g.save();g.translate(-5,-70-b);for(let i=0;i<6;i++){g.save();g.rotate(-2.35+i*.27+fl*.04*(i+1));FL([0,-2.2,26+i*1.6,-3.4,34+i,0,26+i*1.6,3,0,2.2],i%2?'rgba(150,205,235,.55)':'rgba(205,232,250,.62)',.8);LN(`rgba(140,235,255,${.7*pg})`,.7,4,0,30+i,0);g.restore()}GL(0,0,26,'140,230,255',.25*pg);g.restore();
  const LEG=(x,dk)=>{const c=dk?SD:SV,gd=dk?'#9a8240':GD;SG(x,-46,x+1,-27,11,c);JT(x+1,-26,5,gd);SPK(x+5,-26,0,4,1.4,gd);PF([x-5,-24,x+6,-24,x+5.4,-7,x-4,-7],c);LN(gd,1,x+4.6,-23,x+4,-8);LN(`rgba(120,230,255,${dk?.3:.8*pg})`,1,x+.6,-21,x+.6,-11);PF([x-5,-7.6,x+6,-7.6,x+13,-1.4,x+12,0,x-6,0],c);LN(gd,.9,x-4,-7.6,x+5,-7.6)};
  LEG(-5,1);
  g.save();g.translate(0,-b);
  PF([-26,-70,-8,-71,-5,-52,-15,-34,-27,-52],SV);g.strokeStyle=GD;g.lineWidth=1.6;g.beginPath();g.moveTo(-26,-70);g.lineTo(-8,-71);g.lineTo(-5,-52);g.lineTo(-15,-34);g.lineTo(-27,-52);g.closePath();g.stroke();LN(`rgba(120,230,255,${pg})`,1.1,-16,-67,-16,-42);LN(`rgba(120,230,255,${pg})`,1.1,-23,-58,-9,-58);GL(-16,-58,10,'120,230,255',.5*pg);
  PF([-14,-78,-4,-78,-2,-68,-14,-66],SD);
  PF([-7,-48,8,-48,9,-21,1,-16,-7,-21],W);LN(GD,1.1,-7,-48,-7,-21,1,-16,9,-21,9,-48);PF([-1.6,-40,3.6,-40,1,-33],'#6ac8e8');
  PF([-11,-76,11,-77,13,-60,7,-47,-7,-47,-12,-60],SV);PF([-8,-74,9,-74,6,-60,0.5,-53,-6,-60],'#dde2ea');LN(GD,1.2,-8,-74,-6,-60,.5,-53,6,-60,9,-74);
  LN(`rgba(120,230,255,${pg})`,1,.5,-71,.5,-56);LN(`rgba(120,230,255,${.8*pg})`,.8,-6,-70,.5,-62,7,-70);g.beginPath();g.arc(.5,-64,2.4,0,7);g.fillStyle='#bff4ff';g.fill();GL(.5,-64,10,'120,230,255',.8*pg);
  for(const y of[-51,-48.5])PL(-7,y,7,y);for(const[x,y]of[[-9,-62],[10,-62]])RV(x,y,.7);
  SG(0,-77,1,-82,4,SD);
  PF([-5,-90,6,-90,8,-82,6,-77,-4,-77,-6,-82],SV);PF([-5,-90,6,-90,7,-87,-5,-87],GD);PF([1,-90,-2,-98,4,-90],GD);SPK(-5,-86,-2.7,8,1.6,GD);SPK(-5,-83,-2.9,7,1.4,'#c8ccd4');
  g.fillStyle='#10161e';g.fillRect(-1,-85.4,9,2.6);g.fillStyle=`rgba(140,240,255,${pg})`;g.fillRect(0,-84.8,7.4,1.4);GL(4,-84,8,'140,240,255',.7*pg);
  SG(10,-70,14,-58,6,SV);JT(14,-58,3,GD);SG(14,-58,20,-49,7,SV);LN(GD,.9,13,-54,19,-50);
  g.save();g.translate(21,-47);g.rotate(1.05+Math.sin(t/700)*.05);GL(20,0,22,'255,230,150',.35*pg);PF([0,-2,33,-1.4,39,0,33,1.4,0,2],'#f4f0dc');LN(`rgba(255,210,110,${pg})`,.8,2,0,32,0);PF([-1.6,-6,1.6,-6,1.6,6,-1.6,6],GD);LN(OL,2.4,0,0,-7,0);LN('#6a4a22',1.4,0,0,-7,0);JT(-8,0,1.6,GD);g.restore();
  JT(21,-47,3.4,SD);
  PF([4,-78,16,-76,19,-67,14,-62,4,-64],SV);LN(GD,1.2,4,-78,16,-76,19,-67);PF([8,-77,14,-86,13,-76],GD);PF([3,-74,10,-73,12,-68,4,-68],'#dde2ea');RV(12,-70,.7);
  g.restore();LEG(3,0)},
 strider(t){const{PF,RV,LN,GL,SPK,SM}=RBH,{SG,JT,FL,PL}=RB3H;const st=Math.sin(t/650)*1.2,O='#5e6e40',OD='#45522e',DK='#34362f',CR='#a8aca8';g.fillStyle='rgba(0,0,0,.26)';el(2,0,30,6);
  const LEG=(x,dk)=>{const c=dk?OD:O;JT(x,-40,6.5,dk?'#2c2e28':DK);SG(x,-40,x+7,-24,11,c);LN(dk?'#6a6c68':CR,1.3,x-3,-38,x+3,-22);JT(x+7,-24,5.6,dk?'#3a3c36':'#6a6c62');SG(x+7,-24,x+2,-7,10,c);PL(x+1,-18,x+8,-18);JT(x+2,-7,3.6,DK);PF([x-1,-8,x+13,-4,x+14,0,x-1,0],dk?'#2c2e28':DK);PF([x+1,-6,x-9,-2,x-10,0,x+2,0],dk?'#2c2e28':DK);PF([x+11,-4,x+16,-1,x+14,0],'#1c1c18')};
  LEG(-12,1);g.save();g.translate(0,-st);
  SG(-18,-62,-20,-46,8,OD);JT(-20,-46,4,DK);SG(-20,-46,-16,-34,9,OD);PF([-21,-35,-11,-35,-11,-27,-21,-27],DK);
  PF([-24,-88,-4,-88,-4,-72,-24,-72],O);PF([-24,-88,-4,-88,-6,-85,-24,-85],OD);for(let r=0;r<2;r++)for(let c=0;c<3;c++){const x=-20+c*6,y=-82+r*6;g.fillStyle='#1c1c18';g.beginPath();g.arc(x,y,2.2,0,7);g.fill();g.fillStyle='#d03a2a';g.beginPath();g.arc(x,y,1.2,0,7);g.fill()}RV(-23,-74,.7);RV(-5,-74,.7);
  PF([-22,-72,10,-76,26,-66,26,-46,16,-36,-18,-36,-24,-48],O);
  PL(-20,-56,22,-58);PL(-2,-74,-4,-38);PL(14,-70,14,-40);for(const[x,y]of[[-19,-68],[-19,-42],[6,-72],[23,-48],[0,-40],[12,-40]])RV(x,y,.8);
  for(let i=0;i<4;i++)LN('#2c2e28',1,-17,-52+i*3,-8,-52+i*3);
  PF([10,-70,24,-63,24,-52,10,-55],'#24323e');PF([12,-68,22,-62.6,22,-60,12,-65],'rgba(190,220,240,.35)');LN('#2c2e28',1.1,16,-67,16,-54);LN('#2c2e28',1.1,20,-64,20,-53);GL(17,-58,8,'120,200,255',.25);
  g.fillStyle='rgba(60,40,20,.3)';g.beginPath();g.ellipse(-10,-40,6,2,0,0,7);g.fill();g.beginPath();g.ellipse(18,-42,4,1.6,.4,0,7);g.fill();
  LN(OL,1.4,0,-74,2,-94);LN('#2c2e28',.7,0,-74,2,-94);g.fillStyle='#d03a2a';g.beginPath();g.arc(2,-94,1.2,0,7);g.fill();
  JT(10,-78,6.5,O);SG(12,-81,34,-86,4.6,DK);PF([31,-88.4,36,-89.4,37,-83,32,-82],'#2c2e28');RV(10,-78,1);
  PF([12,-66,24,-66,26,-56,14,-54],OD);
  SG(18,-60,20,-50,7,O);JT(20,-50,3.6,DK);
  PF([16,-54,32,-54,32,-40,16,-40],DK);PF([18,-56,30,-56,30,-53,18,-53],O);g.beginPath();g.arc(22,-47,4,0,7);cF(O,18,-51,26,-43);
  const sp=(t/40)%3;for(let i=0;i<3;i++){const y=-49+i*2.6;LN(OL,3,32,y,48,y);LN(i==1?'#5a5c56':'#3a3c36',1.8,32,y,48,y)}for(let k=0;k<3;k++){const x=36+((k*5+sp*1.7)%12);LN('rgba(200,200,190,.35)',.6,x,-50,x,-43)}PF([46,-51,49,-51,49,-42,46,-42],'#24261f');
  if((t%800)<70){GL(53,-46,12,'255,200,80',.9);g.fillStyle='#fff0b0';g.beginPath();g.moveTo(49,-49);g.lineTo(58,-46);g.lineTo(49,-43);g.fill()}
  SM(-12,-90,t,3,2.4);g.restore();LEG(4,0)},
 rig(t){const{PF,RV,LN,HZ,GL}=RBH,{SG,JT,FL,PL}=RB3H;const st=Math.sin(t/700)*1,Y='#e2b028',YD='#b8881a',DK='#3a3e46',pc=(Math.sin(t/400)+1)/2;g.fillStyle='rgba(0,0,0,.26)';el(2,0,26,6);
  const LEG=(x,dk)=>{const c=dk?YD:Y;SG(x,-46,x+2,-30,11,c);JT(x+2,-29,5.4,dk?'#2c2e34':DK);LN(dk?'#6a6e76':'#c8ccd4',1.2,x+7,-40,x+7,-24);PF([x-5,-27,x+9,-27,x+9,-8,x-5,-8],c);if(!dk)HZ(x-4,-22,12,3.6);PF([x-6,-8,x+13,-8,x+14,0,x-7,0],dk?'#22262c':DK);for(let i=0;i<5;i++)LN('#14161a',.7,x-5+i*4,-2.6,x-5+i*4,0)};
  LEG(-12,1);g.save();g.translate(0,-st);
  const AR=(x,dk,o)=>{const c=dk?YD:Y;JT(x,-70,7,c);SG(x,-70,x+3,-50,9,c);JT(x+3,-49,4.6,dk?'#2c2e34':DK);SG(x+3,-49,x+6,-30,10,c);if(!dk)HZ(x-1,-40,10,3);JT(x+6,-27,4,DK);const op=.35+o*.3;for(const a of[-op,0,op]){g.save();g.translate(x+6,-26);g.rotate(1.57+a);PF([0,-1.6,9,-2,13,2,11,2.6,0,1.6],dk?'#2c2e34':'#4a4e56');g.restore()}};
  AR(-16,1,pc);
  g.strokeStyle=OL;g.lineWidth=3.2;for(const x of[-14,0]){g.beginPath();g.moveTo(x-5,-88);g.lineTo(x-5,-94);g.lineTo(x+7,-94);g.lineTo(x+7,-88);g.stroke()}g.strokeStyle='#8a8e96';g.lineWidth=1.8;for(const x of[-14,0]){g.beginPath();g.moveTo(x-5,-88);g.lineTo(x-5,-94);g.lineTo(x+7,-94);g.lineTo(x+7,-88);g.stroke()}
  PF([-22,-88,14,-89,24,-78,24,-56,14,-48,-18,-48,-24,-60],Y);PL(-20,-62,22,-62);PL(-6,-88,-6,-50);for(const[x,y]of[[-20,-84],[-20,-54],[10,-86],[22,-60]])RV(x,y,.8);
  PF([0,-84,18,-80,18,-62,0,-62],'#24323e');PF([2,-82,16,-78.6,16,-75,2,-78.4],'rgba(200,230,245,.4)');LN(Y,1.4,0,-72,18,-71);LN(Y,1.4,9,-82,9,-62);GL(9,-70,10,'120,200,255',.25);
  for(const[x,y]of[[2,-88],[16,-88],[20,-56]]){GL(x,y,9,'255,250,220',.9);g.fillStyle='#fffbe8';g.beginPath();g.arc(x,y,1.8,0,7);g.fill();g.strokeStyle=OL;g.lineWidth=.6;g.stroke()}
  PF([-24,-82,-12,-82,-12,-66,-24,-66],YD);HZ(-23,-80,10,4);
  LN('#22262c',1.6,-22,-60,-28,-50,-24,-40);
  PF([-4,-50,10,-50,10,-44,-4,-44],DK);for(let i=0;i<4;i++)LN('#14161a',.7,-2+i*3.6,-49,-2+i*3.6,-45);
  PF([18,-84,32,-84,32,-68,18,-68],Y);HZ(19,-82,12,4);RV(20,-70,.7);RV(30,-70,.7);
  AR(25,0,1-pc);g.restore();LEG(4,0)},
 valk(t){const{PF,RV,LN,GL,SPK}=RBH,{SG,JT,FL,PL}=RB3H;const b=Math.sin(t/380)*2.4,K='#2c2e36',KD='#1c1e24',R='#c8282a',pf=.6+.4*Math.sin(t/60);g.fillStyle='rgba(0,0,0,.2)';el(2,0,16,4);
  g.save();g.translate(0,-6-b);
  const JET=(x,y,a,s)=>{g.save();g.translate(x,y);g.rotate(a);GL(0,6*s,10*s,'90,180,255',.7*pf);g.fillStyle=`rgba(140,210,255,${.8*pf})`;g.beginPath();g.moveTo(-2*s,0);g.lineTo(0,(10+4*pf)*s);g.lineTo(2*s,0);g.fill();g.fillStyle='#fff';g.beginPath();g.moveTo(-.8*s,0);g.lineTo(0,5*s);g.lineTo(.8*s,0);g.fill();g.restore()};
  g.save();g.translate(-8,-72);for(const[a,l,w,c]of[[-2.5,34,5,K],[-2.85,30,4.4,KD],[2.75,26,4,KD],[-3.1,24,3.6,K]]){g.save();g.rotate(a+Math.sin(t/600)*.03);PF([0,-w,l*.7,-w*.6,l,0,l*.7,w*.5,0,w],c);LN(R,1.1,l*.25,-w*.75,l*.95,-.2);g.restore()}g.restore();
  PF([-16,-74,-6,-76,-4,-62,-14,-60],KD);JET(-12,-60,.25,1);
  const LEG=(x,dk,o)=>{const c=dk?KD:K;SG(x,-44,x+2+o,-26,6.4,c);JT(x+2+o,-26,3,dk?'#3a1418':R);SPK(x+3+o,-27,-.3,5,1.2,dk?'#3a3e46':'#8a929e');PF([x-2+o,-25,x+6+o,-25,x+5+o,-8,x+o,-6],c);LN(R,.9,x+5+o,-23,x+4.4+o,-10);PF([x-1+o,-7,x+6+o,-7,x+11+o,-1,x+o,0],dk?KD:'#3a3e46');PF([x+7+o,-3,x+12+o,-.6,x+10+o,0],R);JET(x+3+o,0,0,.7)};
  LEG(-4,1,-3);
  SG(-9,-68,-11,-56,5,KD);SG(-11,-56,-8,-46,5.4,KD);JT(-8,-45,2.4,'#3a3e46');
  PF([-5,-48,7,-48,8,-42,-6,-42],KD);PF([-1,-42,6,-42,5,-34,1,-34],K);
  PF([-8,-62,6,-62,5,-48,-5,-48],K);PL(-7,-56,5,-56);
  PF([-10,-76,10,-78,13,-68,7,-60,-8,-60,-11,-68],K);PF([-4,-76,9,-77,10,-70,1,-66],'#3a3e46');LN(R,1.2,-8,-66,1,-66,10,-70);g.fillStyle=`rgba(255,60,40,${.6+.4*pf})`;g.fillRect(3,-73,4,1.4);
  SG(0,-77,1,-81,3.4,KD);
  PF([-4,-89,5,-89,8,-83,6,-79,-3,-79,-5,-83],K);PF([-4,-89,-14,-93,-6,-86],R);PF([-3,-86,-12,-86,-5,-83],K);PF([2,-89,-3,-97,5,-89],R);
  g.fillStyle='#08080a';g.fillRect(0,-85.4,8,2.4);g.fillStyle=`rgba(255,40,30,${.8+.2*pf})`;g.fillRect(1,-85,6.6,1.4);GL(5,-84,8,'255,40,30',.7);PF([4,-81,8,-82,7,-79,4,-79],'#3a3e46');
  LEG(3,0,2);
  SG(9,-70,13,-60,5,K);JT(13,-60,2.4,R);SG(13,-60,20,-56,5.4,K);
  g.save();g.translate(19,-56);g.rotate(-.08);PF([-6,-2.4,22,-2.4,22,1.4,-6,2.6],'#3a3e46');PF([0,-4.4,10,-4.4,10,-2.4,0,-2.4],KD);PF([4,1.4,8,1.4,7,6,4,6],KD);LN(OL,2,22,-.6,32,-.6);LN('#5a5e66',1,22,-.6,32,-.6);LN(R,.9,-4,0,18,0);g.fillStyle=`rgba(255,80,60,${pf})`;g.fillRect(31,-1.4,1.6,1.6);g.restore();JT(20,-56,2.6,'#3a3e46');
  PF([5,-79,15,-77,17,-70,13,-66,5,-68],K);LN(R,1.1,5,-79,15,-77,17,-70);SPK(10,-78,-1.9,8,1.4,R);
  g.restore()}};
const RBF=(()=>{
const{PF,RV,LN,HZ,GL,SPK,SM}=RBH,{SG,JT,FL,PL}=RB3H;
const MX=(s,a)=>a.map((v,i)=>i%2?v:v*s);
const PS=(s,a,c)=>PF(MX(s,a),c),LS=(s,c,w,...p)=>LN(c,w,...MX(s,p)),FS=(s,a,c,w)=>FL(MX(s,a),c,w);
const B=[1,-1];
return{
 knight(t){const b=Math.sin(t/600)*1,fl=Math.sin(t/500),pg=.7+.3*Math.sin(t/260),SV='#c4cad4',SD='#8a929e',GD='#d8b450',W='#eceef2';g.fillStyle='rgba(0,0,0,.24)';el(0,0,22,5);
  for(const s of B){g.save();g.translate(s*6,-74-b);for(let i=0;i<6;i++){const a=-1.57+s*(.35+i*.27+fl*.03*(i+1));g.save();g.rotate(a);FL([0,-2.4,28+i*2,-3.6,37+i*1.6,0,28+i*2,3.2,0,2.4],i%2?'rgba(150,205,235,.55)':'rgba(205,232,250,.62)',.8);LN(`rgba(140,235,255,${.7*pg})`,.7,4,0,32+i,0);g.restore()}g.restore()}GL(0,-74,34,'140,230,255',.28*pg);
  for(const s of B){g.save();g.translate(0,-LFRL(s));const x=s*7;SG(x,-48,s*8,-28,11,s>0?SD:SV);JT(s*8,-27,5,GD);PS(s,[3,-24,13,-24,12,-7,4,-7],s>0?SD:SV);LS(s,GD,1,8,-23,8,-9);LS(s,`rgba(120,230,255,${.8*pg})`,1,5.6,-20,5.6,-11);PS(s,[2,-7.6,14,-7.6,15,0,1,0],s>0?SD:SV);LS(s,GD,.9,2,-7.6,14,-7.6);SPK(s*13,-27,s>0?0:3.14,4,1.4,GD);g.restore()}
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
  for(const s of B){g.save();g.translate(0,-LFRL(s));const c=s>0?OD:O;JT(s*13,-42,7,DK);SG(s*13,-42,s*16,-25,12,c);LS(s,CR,1.3,9,-40,12,-24);JT(s*16,-24,6,'#6a6c62');SG(s*16,-24,s*15,-7,11,c);PL(s*10,-17,s*20,-17);JT(s*15,-7,4,DK);PS(s,[8,-7,22,-7,24,0,6,0],DK);for(const k of[-1,0,1])PS(s,[15+k*7-2,-2,15+k*7+2,-2,15+k*7+s*0,2.6],'#1c1c18');g.restore()}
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
  for(const s of B){g.save();g.translate(0,-LFRL(s));const c=s>0?YD:Y;SG(s*11,-48,s*12,-31,12,c);JT(s*12,-30,6,DK);LS(s,'#c8ccd4',1.2,18,-42,18,-24);PS(s,[4,-28,20,-28,20,-8,4,-8],c);HZ(s>0?5:-19,-22,14,4);PS(s,[2,-8,22,-8,23,0,1,0],DK);for(let i=0;i<5;i++)LS(s,'#14161a',.7,4+i*4,-2.6,4+i*4,0);g.restore()}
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
  for(const s of B){g.save();g.translate(0,-LFRL(s)*.5);SG(s*5,-44,s*6,-26,6.6,s>0?KD:K);JT(s*6,-26,3,R);SPK(s*9,-27,s>0?-.3:-2.84,5,1.2,'#8a929e');PS(s,[2,-25,10,-25,9,-8,4,-6],s>0?KD:K);LS(s,R,.9,8.6,-23,8,-10);PS(s,[3,-7,10,-7,9,0,4,0],'#3a3e46');PS(s,[5,-2,8,-2,6.5,1.4],R);JET(s*6.5,0,.7);g.restore()}
  PF([-6,-48,6,-48,7,-42,-7,-42],KD);PF([-3,-42,3,-42,2,-34,-2,-34],K);PF([-7,-62,7,-62,6,-48,-6,-48],K);PL(-6,-56,6,-56);
  for(const s of B){SG(s*13,-70,s*16,-58,5,KD);JT(s*16,-58,2.4,R);SG(s*16,-58,s*15,-48,5.4,KD)}
  PF([-12,-78,12,-78,15,-68,7,-60,-7,-60,-15,-68],K);PF([-8,-77,8,-77,6,-68,0,-64,-6,-68],'#3a3e46');LN(R,1.2,-12,-70,0,-64,12,-70);g.fillStyle=`rgba(255,60,40,${.6+.4*pf})`;g.beginPath();g.arc(0,-71,1.8,0,7);g.fill();GL(0,-71,7,'255,60,40',.6);
  for(const s of B){PS(s,[8,-80,18,-78,20,-71,15,-67,8,-69],K);LS(s,R,1.1,8,-80,18,-78,20,-71);SPK(s*14,-79,s>0?-1.25:-1.89,9,1.4,R)}
  SG(0,-79,0,-83,3.4,KD);
  PF([-5,-92,5,-92,6.6,-85,4,-81,-4,-81,-6.6,-85],K);for(const s of B){PS(s,[4,-91,16,-98,7,-87],R);PS(s,[5,-88,13,-90,6,-85],K)}PF([-1.4,-92,0,-100,1.4,-92],R);
  g.fillStyle='#08080a';g.fillRect(-5,-88,10,2.4);g.fillStyle=`rgba(255,40,30,${.8+.2*pf})`;g.fillRect(-4.4,-87.5,8.8,1.4);GL(0,-87,9,'255,40,30',.7);PF([-3,-83,3,-83,2,-81,-2,-81],'#3a3e46');
  g.save();g.translate(-14,-46);g.rotate(-.55);PF([-8,-2.4,26,-2.4,26,1.4,-8,2.6],'#3a3e46');PF([0,-4.4,12,-4.4,12,-2.4,0,-2.4],KD);PF([4,1.4,8,1.4,7,6,4,6],KD);LN(OL,2,26,-.6,36,-.6);LN('#5a5e66',1,26,-.6,36,-.6);LN(R,.9,-6,0,22,0);g.fillStyle=`rgba(255,80,60,${pf})`;g.fillRect(35,-1.4,1.6,1.6);g.restore();JT(-15,-47,2.6,'#3a3e46');JT(15,-47,2.6,'#3a3e46');
  g.restore()}}})();
const RBA=(()=>{
const CF={knight:{c:'140,230,255',c2:'255,225,140',h:100,w:30,core:[0,-66]},strider:{c:'255,170,60',c2:'255,230,160',h:108,w:40,core:[0,-65]},rig:{c:'255,220,120',c2:'200,240,255',h:100,w:40,core:[0,-76]},valk:{c:'255,60,90',c2:'190,120,255',h:104,w:34,core:[0,-79]}};
const rnd=s=>{s=Math.sin(s*127.1)*43758.5;return s-Math.floor(s)};
const STAR=(x,y,r,a)=>{g.beginPath();for(let i=0;i<8;i++){const q=i*Math.PI/4,rr=i%2?r*.28:r;g.lineTo(x+Math.cos(q)*rr,y+Math.sin(q)*rr)}g.closePath();g.fillStyle=a;g.fill()};
const GLY=(x,y,s,i)=>{g.beginPath();switch(i%4){case 0:g.moveTo(x-s,y+s);g.lineTo(x,y-s);g.lineTo(x+s,y+s);break;case 1:g.moveTo(x-s,y-s);g.lineTo(x+s,y+s);g.moveTo(x+s,y-s);g.lineTo(x-s,y+s);break;case 2:g.arc(x,y,s*.8,0,7);g.moveTo(x,y-s);g.lineTo(x,y+s);break;default:g.moveTo(x-s,y);g.lineTo(x+s,y);g.moveTo(x,y-s);g.lineTo(x+s*.6,y+s)}g.stroke()};
function back(k,t){const C=CF[k],p=.65+.35*Math.sin(t/220),R=C.w*1.15;g.save();g.globalCompositeOperation='lighter';
 const lg=g.createLinearGradient(0,0,0,-C.h*1.35);lg.addColorStop(0,`rgba(${C.c},${.4*p})`);lg.addColorStop(.6,`rgba(${C.c},${.12*p})`);lg.addColorStop(1,`rgba(${C.c},0)`);g.fillStyle=lg;g.beginPath();g.moveTo(-C.w*.9,0);g.lineTo(-C.w*.55,-C.h*1.35);g.lineTo(C.w*.55,-C.h*1.35);g.lineTo(C.w*.9,0);g.fill();
 g.save();g.translate(0,-C.h*.93);g.rotate(t/3000);cGlow(0,0,C.w*1.1,C.c,.35*p);g.beginPath();g.arc(0,0,C.w*.72,0,7);g.arc(C.w*.26,-C.w*.16,C.w*.66,0,7,true);g.fillStyle=`rgba(${C.c2},${.45+.2*p})`;g.fill('evenodd');g.strokeStyle=`rgba(${C.c},${.6*p})`;g.lineWidth=1;g.beginPath();g.arc(0,0,C.w*.9,0,7);g.stroke();for(let i=0;i<16;i++){const a=i*Math.PI/8;g.fillStyle=`rgba(${C.c2},${(i%2?.4:.85)*p})`;g.beginPath();g.arc(Math.cos(a)*C.w*.9,Math.sin(a)*C.w*.9,i%2?.7:1.3,0,7);g.fill()}g.restore();
 g.save();g.scale(1,.32);cGlow(0,0,R*1.25,C.c,.55*p);g.save();g.rotate(t/2200);g.strokeStyle=`rgba(${C.c},${.9*p})`;g.lineWidth=2.2;g.beginPath();g.arc(0,0,R,0,7);g.stroke();g.lineWidth=1.2;g.beginPath();g.arc(0,0,R*.8,0,7);g.stroke();g.strokeStyle=`rgba(${C.c2},${.9*p})`;g.lineWidth=1;for(let i=0;i<12;i++){const a=i*Math.PI/6;GLY(Math.cos(a)*R*.9,Math.sin(a)*R*.9,2,i)}g.restore();
 g.save();g.rotate(-t/1500);g.strokeStyle=`rgba(${C.c},${.75*p})`;g.lineWidth=1.2;for(const o of[0,Math.PI]){g.beginPath();for(let i=0;i<3;i++){const a=o+i*2.094;g.lineTo(Math.cos(a)*R*.78,Math.sin(a)*R*.78)}g.closePath();g.stroke()}g.restore();g.restore();
 g.restore();lmMoon(0,R*.3,5,'#fff6d8','#bfe8ff',t,.6)}
function front(k,t){const C=CF[k],p=.65+.35*Math.sin(t/220),[cx,cy]=C.core;g.save();g.globalCompositeOperation='lighter';
 for(let i=0;i<16;i++){const L=((t/1800)+rnd(i))%1,x=(rnd(i+9)-.5)*C.w*2.2+Math.sin(L*6+i)*3,y=-L*C.h*1.25,a=Math.sin(L*Math.PI);STAR(x,y,1.2+rnd(i+3)*2.4,`rgba(${i%3?C.c:C.c2},${.95*a})`)}
 const ph=(t%1600)/1600;cGlow(cx,cy,14+6*p,C.c,.6*p);g.strokeStyle=`rgba(${C.c2},${.8*(1-ph)})`;g.lineWidth=2*(1-ph)+.4;g.beginPath();g.ellipse(cx,cy,6+ph*C.w*1.3,6+ph*C.w*1.3,0,0,7);g.stroke();
 const fs=Math.floor(t/90);if(rnd(fs)<.55){for(let n=0;n<2;n++){const sd=fs*3+n,sx=(rnd(sd)-.5)*C.w*1.6,sy=-C.h*(.3+rnd(sd+1)*.5);let x=sx,y=sy;g.strokeStyle=`rgba(${C.c2},.95)`;g.lineWidth=1.1;g.beginPath();g.moveTo(x,y);for(let j=0;j<5;j++){x+=(rnd(sd+j*7)-.5)*9+(sx<0?-2:2);y+=(rnd(sd+j*5+2)-.5)*9;g.lineTo(x,y)}g.stroke();g.strokeStyle=`rgba(${C.c},.5)`;g.lineWidth=3;g.stroke()}}
 for(let i=0;i<3;i++){const a=t/900+i*2.094,x=Math.cos(a)*C.w*1.05,y=-C.h*.5+Math.sin(a)*6;if(Math.sin(a)<-.2)continue;cGlow(x,y,7,C.c,.6);g.strokeStyle=`rgba(${C.c2},.95)`;g.lineWidth=1;GLY(x,y,2.6,i+1)}
 g.restore()}
return{back,front,CF}})();
/* v0.9.42 draft: rigged Lunar Frames (walk cycle, attack poses, hit shake). A={mv,wk,atk:{i,p},hit} */
const LFA=(()=>{
const{PF,RV,LN,HZ,GL,SPK,SM}=RBH,{SG,JT,FL,PL}=RB3H;
const C01=v=>v<0?0:v>1?1:v,E=(p,a,b)=>{const x=C01((p-a)/(b-a));return x*x*(3-2*x)},MIX=(a,b,k)=>a+(b-a)*k;
const pt=(x,y,a,L)=>[x+Math.sin(a)*L,y+Math.cos(a)*L];
function LEG(hx,hy,a1,a2,L1,L2,w,c,jc){const[kx,ky]=pt(hx,hy,a1,L1),b=a1-a2,[ax,ay]=pt(kx,ky,b,L2);SG(hx,hy,kx,ky,w,c);SG(kx,ky,ax,ay,w*.9,c);JT(kx,ky,w*.48,jc);return{kx,ky,ax,ay,b}}
function ARM(sx,sy,a1,a2,L1,L2,w,c,jc){const[ex,ey]=pt(sx,sy,a1,L1),b=a1+a2,[hx,hy]=pt(ex,ey,b,L2);SG(sx,sy,ex,ey,w,c);JT(ex,ey,w*.45,jc);SG(ex,ey,hx,hy,w*1.05,c);return{ex,ey,hx,hy,b}}
const rotTo=a=>Math.PI/2-a;
function dust(x,y,k,col){if(k<=0)return;g.fillStyle=`rgba(${col||'150,140,120'},${.45*k})`;for(let i=-1;i<=1;i++){g.beginPath();g.arc(x+i*6*(1.6-k),y-2-(1-k)*3,(3+i*i)*(1.8-k),0,7);g.fill()}}
function walkP(A,sp){const ph=A.wk||0;return{ph,mv:!!A.mv,s:Math.sin(ph),c:Math.cos(ph)}}
const legA=(W,off,amp,base,bend,bb)=>{if(!W.mv)return[base,bb];const s=Math.sin(W.ph+off),c=Math.cos(W.ph+off);return[base+amp*s,bb+bend*Math.max(0,c)]};
function hitShake(A){if(!A.hit)return;const k=A.hit;g.translate((Math.sin(k*40)*2.2)*k,0)}
function flash(A,x,y,r){if(A.hit>.6&&GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(x,y,r,'255,255,255',.5*(A.hit-.6)/.4);g.restore()}}
return{
 knight(t,A){A=A||{};const W=walkP(A),pg=.7+.3*Math.sin(t/260),at=A.atk,ai=at?at.i:-1,ap=at?at.p:0;const SV='#c4cad4',SD='#8a929e',GD='#d8b450',WH='#eceef2';
  g.fillStyle='rgba(0,0,0,.22)';el(2,0,17,4.4);g.save();hitShake(A);
  const bob=W.mv?-Math.abs(W.c)*2.4:Math.sin(t/600)*1,lean=W.mv?.07:0;g.translate(0,bob);g.translate(0,-46);g.rotate(lean);g.translate(0,46);
  const fl=W.mv?Math.sin(W.ph*2)*.5:Math.sin(t/500)*.25,heal=ai===2?E(ap,0,.3)*(1-E(ap,.75,1)):0;
  g.save();g.translate(-5,-70);for(let i=0;i<6;i++){g.save();g.rotate(-2.35+i*.27+fl*.06*(i+1)-heal*.3*(i-2.5)/2.5);FL([0,-2.2,26+i*1.6,-3.4,34+i,0,26+i*1.6,3,0,2.2],i%2?'rgba(150,205,235,.55)':'rgba(205,232,250,.62)',.8);LN(`rgba(140,235,255,${.7*pg})`,.7,4,0,30+i,0);g.restore()}GL(0,0,26,'140,230,255',(.25+heal*.5)*pg);g.restore();
  const[fa1,fa2]=legA(W,Math.PI,.5,0,.8,.12),F=LEG(-4,-46,fa1,fa2,20,20,10,SD,'#9a8240');PF([F.ax-5,F.ay-3,F.ax+5,F.ay-3,F.ax+11,F.ay+2,F.ax-5,F.ay+2],SD);
  const sh=ai===1?E(ap,0,.25)*(1-E(ap,.8,1)):0,sa=MIX(.25,1.45,sh);const SA=ARM(-9,-70,sa,MIX(-.3,-.2,sh),11,10,6,SD,'#9a8240');
  g.save();g.translate(SA.hx-3,SA.hy+4);g.rotate(sh*.1);PF([-9,-14,7,-15,9,3,0,18,-10,3],SV);g.strokeStyle=GD;g.lineWidth=1.6;g.beginPath();g.moveTo(-9,-14);g.lineTo(7,-15);g.lineTo(9,3);g.lineTo(0,18);g.lineTo(-10,3);g.closePath();g.stroke();LN(`rgba(120,230,255,${pg})`,1.1,0,-11,0,13);LN(`rgba(120,230,255,${pg})`,1.1,-7,-3,7,-3);if(sh>.3)GL(0,0,30,'140,230,255',.5*sh);g.restore();
  PF([-7,-48,8,-48,9,-21,1,-16,-7,-21],WH);LN(GD,1.1,-7,-48,-7,-21,1,-16,9,-21,9,-48);
  PF([-11,-76,11,-77,13,-60,7,-47,-7,-47,-12,-60],SV);PF([-8,-74,9,-74,6,-60,.5,-53,-6,-60],'#dde2ea');LN(GD,1.2,-8,-74,-6,-60,.5,-53,6,-60,9,-74);
  LN(`rgba(120,230,255,${pg})`,1,.5,-71,.5,-56);g.beginPath();g.arc(.5,-64,2.4,0,7);g.fillStyle='#bff4ff';g.fill();GL(.5,-64,10+heal*10,'120,230,255',.8*pg);
  const hb=W.mv?Math.sin(W.ph*2)*.04:0;g.save();g.translate(1,-80);g.rotate(hb-(ai===0?E(ap,0,.3)*(1-E(ap,.4,.6))*.12:0));g.translate(-1,80);SG(0,-77,1,-82,4,SD);
  PF([-5,-90,6,-90,8,-82,6,-77,-4,-77,-6,-82],SV);PF([-5,-90,6,-90,7,-87,-5,-87],GD);PF([1,-90,-2,-98,4,-90],GD);SPK(-5,-86,-2.7,8,1.6,GD);
  g.fillStyle='#10161e';g.fillRect(-1,-85.4,9,2.6);g.fillStyle=`rgba(140,240,255,${pg})`;g.fillRect(0,-84.8,7.4,1.4);GL(4,-84,8,'140,240,255',.7*pg);g.restore();
  const[na1,na2]=legA(W,0,.5,0,.8,.12),N=LEG(3,-46,na1,na2,20,20,10,SV,GD);PF([N.ax-5,N.ay-3,N.ax+5,N.ay-3,N.ax+11,N.ay+2,N.ax-5,N.ay+2],SV);LN(GD,.9,N.ax-5,N.ay-3,N.ax+5,N.ay-3);
  let u1=.2,u2=.55,ba=1.0;if(W.mv){u1+=Math.sin(W.ph+Math.PI)*.18;ba+=Math.sin(W.ph+Math.PI)*.12}
  if(ai===0){const w=E(ap,0,.32),s=E(ap,.32,.5),r=E(ap,.6,1);u1=MIX(MIX(.2,-2.6,w),1.25,s);u1=MIX(u1,.2,r);u2=MIX(MIX(.55,-.2,w),.35,s);u2=MIX(u2,.55,r);ba=MIX(MIX(1.0,-2.9,w),1.95,s);ba=MIX(ba,1.0,r)}
  if(ai===2){u1=MIX(.2,-2.9,heal);u2=MIX(.55,.1,heal);ba=MIX(1.0,-3.05,heal)}
  const NA=ARM(11,-70,u1,u2,11,10,6,SV,GD);
  if(ai===0&&ap>.3&&ap<.62&&GFX>0){g.save();g.globalCompositeOperation='lighter';g.strokeStyle=`rgba(255,225,140,${.8*(1-E(ap,.5,.62))})`;g.lineWidth=8;g.beginPath();g.arc(NA.hx,NA.hy,38,rotTo(-2.6),rotTo(ba),false);g.stroke();g.strokeStyle='rgba(255,255,230,.9)';g.lineWidth=2;g.stroke();g.restore()}
  g.save();g.translate(NA.hx,NA.hy);g.rotate(rotTo(ba));GL(20,0,22,'255,230,150',(.3+(ai===0?.4:0))*pg);PF([0,-2,33,-1.4,39,0,33,1.4,0,2],'#f4f0dc');LN(`rgba(255,210,110,${pg})`,.8,2,0,32,0);PF([-1.6,-6,1.6,-6,1.6,6,-1.6,6],GD);LN(OL,2.4,0,0,-7,0);LN('#6a4a22',1.4,0,0,-7,0);g.restore();JT(NA.hx,NA.hy,3.4,SD);
  PF([4,-78,16,-76,19,-67,14,-62,4,-64],SV);LN(GD,1.2,4,-78,16,-76,19,-67);PF([8,-77,14,-86,13,-76],GD);
  if(heal>.2&&GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(NA.hx,NA.hy-8,30*heal,'255,240,180',.8*heal);for(let i=0;i<6;i++){const a=t/300+i;g.fillStyle=`rgba(200,250,255,${heal})`;g.beginPath();g.arc(Math.cos(a)*24,-64+Math.sin(a)*30,1.6,0,7);g.fill()}g.restore()}
  flash(A,0,-60,40);g.restore();if(W.mv)for(const[o,x]of[[0,N.ax],[Math.PI,F.ax]]){const k=Math.max(0,-Math.cos(W.ph+o)-.75)*4;dust(x+4,0,k)}},
 strider(t,A){A=A||{};const W=walkP(A),O='#5e6e40',OD='#45522e',DK='#34362f',CR='#a8aca8',at=A.atk,ai=at?at.i:-1,ap=at?at.p:0;g.fillStyle='rgba(0,0,0,.26)';el(2,0,30,6);g.save();hitShake(A);
  let rc=0;if(ai===0)rc=Math.sin(t/25)*.8*(ap<.85?1:0);if(ai===2)rc=-E(ap,.3,.36)*5*(1-E(ap,.4,.9));
  const bob=W.mv?-Math.abs(W.c)*3.2:Math.sin(t/650)*1.2,tilt=W.mv?W.s*.035:0;
  const LG2=(hx,dk,off)=>{const c=dk?OD:O,[a1,a2]=legA(W,off,.38,.35,.55,.8),L=LEG(hx,-40-bob,a1,a2,17,18,11,c,dk?'#3a3c36':'#6a6c62');LN(dk?'#6a6c68':CR,1.3,hx-3,-38-bob,L.kx-2,L.ky+2);PF([L.ax-2,L.ay-2,L.ax+13,L.ay+2,L.ax+14,L.ay+5,L.ax-2,L.ay+5],dk?'#2c2e28':DK);PF([L.ax,L.ay,L.ax-10,L.ay+4,L.ax-10,L.ay+5,L.ax+1,L.ay+5],dk?'#2c2e28':DK);return L};
  const FL2=LG2(-12,1,Math.PI);g.save();g.translate(rc,bob);g.translate(0,-50);g.rotate(tilt);g.translate(0,50);
  SG(-18,-62,-20,-46,8,OD);JT(-20,-46,4,DK);SG(-20,-46,-16,-34,9,OD);PF([-21,-35,-11,-35,-11,-27,-21,-27],DK);
  const lid=ai===1?E(ap,0,.2)*(1-E(ap,.8,1)):0;g.save();g.translate(-24,-85);g.rotate(-lid*.9);PF([0,-3,20,-3,20,0,0,0],OD);g.restore();PF([-24,-85,-4,-85,-4,-72,-24,-72],O);for(let r=0;r<2;r++)for(let c=0;c<3;c++){const x=-20+c*6,y=-81+r*5;g.fillStyle='#1c1c18';g.beginPath();g.arc(x,y,2.2,0,7);g.fill();const gone=ai===1&&ap>.25+(r*3+c)*.07;if(!gone){g.fillStyle='#d03a2a';g.beginPath();g.arc(x,y,1.2,0,7);g.fill()}}
  if(ai===1)for(let n=0;n<6;n++){const q=ap-(.25+n*.07);if(q<0||q>.5)continue;const k=q/.5,x=-20+(n%3)*6+k*30,y=-82-k*90;g.save();g.translate(x,y);g.rotate(-.35);PF([-1.4,0,1.4,0,1.2,-7,0,-9,-1.2,-7],'#d8d8d0');g.restore();if(GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(x+1,y+4,7,'255,160,60',.9);g.restore()}SM(x-2,y+8,t+n*200,2,1.6)}
  PF([-22,-72,10,-76,26,-66,26,-46,16,-36,-18,-36,-24,-48],O);PL(-20,-56,22,-58);PL(-2,-74,-4,-38);PL(14,-70,14,-40);for(const[x,y]of[[-19,-68],[-19,-42],[6,-72],[23,-48],[0,-40],[12,-40]])RV(x,y,.8);for(let i=0;i<4;i++)LN('#2c2e28',1,-17,-52+i*3,-8,-52+i*3);
  PF([10,-70,24,-63,24,-52,10,-55],'#24323e');PF([12,-68,22,-62.6,22,-60,12,-65],'rgba(190,220,240,.35)');GL(17,-58,8,'120,200,255',.25);
  LN(OL,1.4,0,-74,2+(W.mv?W.s*2:0),-94);LN('#2c2e28',.7,0,-74,2+(W.mv?W.s*2:0),-94);g.fillStyle='#d03a2a';g.beginPath();g.arc(2+(W.mv?W.s*2:0),-94,1.2,0,7);g.fill();
  const cr=ai===2?-E(ap,.3,.36)*6*(1-E(ap,.4,.8)):0,ca=ai===2?-E(ap,0,.25)*.25*(1-E(ap,.8,1)):0;JT(10,-78,6.5,O);g.save();g.translate(10,-80);g.rotate(-.22+ca);SG(2+cr,-1,24+cr,-1,4.6,DK);PF([21+cr,-3.4,26+cr,-3.4,26+cr,2.6,21+cr,2.6],'#2c2e28');if(ai===2&&ap>.3&&ap<.42&&GFX>0){g.globalCompositeOperation='lighter';cGlow(32,-.4,22,'255,200,80',.95);g.fillStyle='#fff0b0';g.beginPath();g.moveTo(26,-4);g.lineTo(40,-.4);g.lineTo(26,3);g.fill()}g.restore();RV(10,-78,1);
  PF([12,-66,24,-66,26,-56,14,-54],OD);SG(18,-60,20,-50,7,O);JT(20,-50,3.6,DK);
  const sp=ai===0?(t/14)%3:(t/120)%3;PF([16,-54,32,-54,32,-40,16,-40],DK);PF([18,-56,30,-56,30,-53,18,-53],O);g.beginPath();g.arc(22,-47,4,0,7);cF(O,18,-51,26,-43);
  for(let i=0;i<3;i++){const y=-49+i*2.6;LN(OL,3,32,y,48,y);LN(i==1?'#5a5c56':'#3a3c36',1.8,32,y,48,y)}for(let k=0;k<3;k++){const x=36+((k*5+sp*1.7)%12);LN('rgba(200,200,190,.45)',.6,x,-50,x,-43)}PF([46,-51,49,-51,49,-42,46,-42],'#24261f');
  if(ai===0&&ap<.85&&Math.floor(t/45)%2&&GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(53,-46,14,'255,200,80',.95);g.fillStyle='#fff0b0';g.beginPath();g.moveTo(49,-50);g.lineTo(60,-46+Math.sin(t)*2);g.lineTo(49,-42);g.fill();g.restore()}
  if(ai===0&&ap<.9)for(let n=0;n<4;n++){const q=((t/220)+n/4)%1;g.fillStyle='#e0b040';g.save();g.translate(24-q*8,-52+q*q*50);g.rotate(q*9+n);g.fillRect(-1.4,-.6,2.8,1.2);g.restore()}
  SM(-12,-90,t,3,2.4);flash(A,2,-56,46);g.restore();const NL=LG2(4,0,0);g.restore();
  if(W.mv)for(const[o,x]of[[0,NL.ax],[Math.PI,FL2.ax]]){const k=Math.max(0,-Math.cos(W.ph+o)-.7)*3.3;dust(x+4,0,k)}},
 rig(t,A){A=A||{};const W=walkP(A),Y='#e2b028',YD='#b8881a',DK='#3a3e46',at=A.atk,ai=at?at.i:-1,ap=at?at.p:0;g.fillStyle='rgba(0,0,0,.26)';el(2,0,26,6);g.save();hitShake(A);
  const sl=ai===2?E(ap,.35,.48)*(1-E(ap,.6,1)):0,crouch=ai===2?E(ap,0,.3)*(1-E(ap,.35,.45))*4+sl*6:0;
  const bob=(W.mv?-Math.abs(W.c)*3:Math.sin(t/700)*1)+crouch;
  const LG3=(hx,dk,off)=>{const c=dk?YD:Y,[a1,a2]=legA(W,off,.4,0,.75,.1+crouch*.06),L=LEG(hx,-46+bob,a1,a2,17,19,12,c,dk?'#2c2e34':DK);if(!dk){g.save();g.translate((L.kx+L.ax)/2,(L.ky+L.ay)/2);g.rotate(-L.b);HZ(-5,-2,10,3.6);g.restore()}PF([L.ax-6,L.ay-3,L.ax+13,L.ay-3,L.ax+14,L.ay+3,L.ax-7,L.ay+3],dk?'#22262c':DK);return L};
  const FL3=LG3(-12,1,Math.PI);g.save();g.translate(0,bob);
  const AR3=(x,dk,a1,a2,op)=>{const c=dk?YD:Y;JT(x,-70,7,c);const R=ARM(x,-70,a1,a2,19,19,9,c,dk?'#2c2e34':DK);if(!dk){g.save();const mx=(R.ex+R.hx)/2,my=(R.ey+R.hy)/2;g.translate(mx,my);g.rotate(-R.b);HZ(-5,-1.5,10,3);g.restore()}JT(R.hx,R.hy,4,DK);for(const a of[-op,0,op]){g.save();g.translate(R.hx,R.hy);g.rotate(rotTo(R.b)+a);PF([0,-1.6,9,-2,13,2,11,2.6,0,1.6],dk?'#2c2e34':'#4a4e56');g.restore()}return R};
  let fa1=.15,fa2=.1;if(W.mv)fa1+=Math.sin(W.ph)*.25;if(ai===2){fa1=MIX(MIX(.15,-2.4,E(ap,0,.3)),.5,E(ap,.35,.48));fa1=MIX(fa1,.15,E(ap,.6,1))}AR3(-16,1,fa1,fa2,.35);
  g.strokeStyle=OL;g.lineWidth=3.2;for(const x of[-14,0]){g.beginPath();g.moveTo(x-5,-88);g.lineTo(x-5,-94);g.lineTo(x+7,-94);g.lineTo(x+7,-88);g.stroke()}g.strokeStyle='#8a8e96';g.lineWidth=1.8;for(const x of[-14,0]){g.beginPath();g.moveTo(x-5,-88);g.lineTo(x-5,-94);g.lineTo(x+7,-94);g.lineTo(x+7,-88);g.stroke()}
  PF([-22,-88,14,-89,24,-78,24,-56,14,-48,-18,-48,-24,-60],Y);PL(-20,-62,22,-62);PL(-6,-88,-6,-50);for(const[x,y]of[[-20,-84],[-20,-54],[10,-86],[22,-60]])RV(x,y,.8);
  PF([0,-84,18,-80,18,-62,0,-62],'#24323e');PF([2,-82,16,-78.6,16,-75,2,-78.4],'rgba(200,230,245,.4)');LN(Y,1.4,0,-72,18,-71);LN(Y,1.4,9,-82,9,-62);
  const sw=Math.sin(t/700)*.25;if(GFX>0){g.save();g.globalCompositeOperation='lighter';g.translate(20,-56);g.rotate(sw);const gr=g.createLinearGradient(0,0,60,0);gr.addColorStop(0,'rgba(255,250,220,.4)');gr.addColorStop(1,'rgba(255,250,220,0)');g.fillStyle=gr;g.beginPath();g.moveTo(0,-2);g.lineTo(60,-14);g.lineTo(60,14);g.lineTo(0,2);g.fill();g.restore()}
  for(const[x,y]of[[2,-88],[16,-88],[20,-56]]){GL(x,y,9,'255,250,220',.9);g.fillStyle='#fffbe8';g.beginPath();g.arc(x,y,1.8,0,7);g.fill()}
  PF([-24,-82,-12,-82,-12,-66,-24,-66],YD);HZ(-23,-80,10,4);PF([-4,-50,10,-50,10,-44,-4,-44],DK);
  PF([18,-84,32,-84,32,-68,18,-68],Y);HZ(19,-82,12,4);
  let a1=.15,a2=.15,op=.35;if(W.mv)a1+=Math.sin(W.ph+Math.PI)*.25;
  if(ai===0){const r=E(ap,.1,.35),c=E(ap,.45,.55),b=E(ap,.7,1);a1=MIX(MIX(.15,1.55,r),.15,b);a2=MIX(MIX(.15,0,r),.15,b);op=MIX(MIX(.35,.75,r),.05,c);op=MIX(op,.35,b)}
  if(ai===1){a1=MIX(.15,-2.6,E(ap,0,.3)*(1-E(ap,.75,1)));a2=MIX(.15,.3,E(ap,0,.3))}
  if(ai===2){a1=MIX(MIX(.15,-2.4,E(ap,0,.3)),.5,E(ap,.35,.48));a1=MIX(a1,.15,E(ap,.6,1))}
  const NR=AR3(25,0,a1,a2,op);
  if(ai===1&&GFX>0){const k=E(ap,.2,.4)*(1-E(ap,.8,1));g.save();g.globalCompositeOperation='lighter';cGlow(NR.hx,NR.hy-6,34*k,'120,255,160',.8*k);g.fillStyle=`rgba(180,255,200,${k})`;g.fillRect(NR.hx-2,NR.hy-18,4,12);g.fillRect(NR.hx-6,NR.hy-14,12,4);g.restore()}
  flash(A,0,-66,44);g.restore();const NL=LG3(4,0,0);g.restore();
  if(ai===2&&ap>.45&&ap<.9){const k=(ap-.45)/.45;g.strokeStyle=`rgba(255,220,120,${1-k})`;g.lineWidth=3*(1-k)+.5;g.beginPath();g.ellipse(6,0,20+k*80,(20+k*80)*.32,0,0,7);g.stroke();dust(-10,0,1-k);dust(24,0,1-k)}
  if(W.mv)for(const[o,x]of[[0,NL.ax],[Math.PI,FL3.ax]]){const k=Math.max(0,-Math.cos(W.ph+o)-.7)*3.3;dust(x+4,0,k)}},
 valk(t,A){A=A||{};const W=walkP(A),K='#2c2e36',KD='#1c1e24',R='#c8282a',pf=.6+.4*Math.sin(t/60),at=A.atk,ai=at?at.i:-1,ap=at?at.p:0;
  const dash=ai===1?E(ap,.1,.3)*(1-E(ap,.6,.9)):0,fly=ai===2?E(ap,0,.25)*(1-E(ap,.8,1)):0,mvK=W.mv?1:0,lean=mvK*.28+dash*.5-fly*.15;
  const b=Math.sin(t/380)*2.4;g.fillStyle=`rgba(0,0,0,${.2-fly*.1})`;el(2,0,16-fly*4,4);g.save();hitShake(A);
  if(dash>.1)for(let k=2;k>=1;k--){g.save();g.globalAlpha=.25*dash/k;g.translate(-k*16*dash,0);g.translate(0,-6-b-fly*22);g.rotate(lean);g.fillStyle='rgba(255,60,90,.6)';g.beginPath();g.ellipse(0,-56,10,34,0,0,7);g.fill();g.restore()}
  g.save();g.translate(dash*10,-6-b-fly*22);g.translate(0,-50);g.rotate(lean);g.translate(0,50);
  const JET=(x,y,a,s)=>{g.save();g.translate(x,y);g.rotate(a);GL(0,6*s,10*s,'90,180,255',.7*pf);const L=(10+4*pf)*s*(1+mvK*.8+dash*1.5+fly);g.fillStyle=`rgba(140,210,255,${.8*pf})`;g.beginPath();g.moveTo(-2*s,0);g.lineTo(0,L);g.lineTo(2*s,0);g.fill();g.fillStyle='#fff';g.beginPath();g.moveTo(-.8*s,0);g.lineTo(0,L*.5);g.lineTo(.8*s,0);g.fill();g.restore()};
  const spread=fly*.5+dash*.25;g.save();g.translate(-8,-72);for(const[a,l,w,c]of[[-2.5,34,5,K],[-2.85,30,4.4,KD],[2.75,26,4,KD],[-3.1,24,3.6,K]]){g.save();g.rotate(a+Math.sin(t/600)*.03+(a<0?spread:-spread*.6)+mvK*.1);PF([0,-w,l*.7,-w*.6,l,0,l*.7,w*.5,0,w],c);LN(R,1.1,l*.25,-w*.75,l*.95,-.2);g.restore()}g.restore();
  PF([-16,-74,-6,-76,-4,-62,-14,-60],KD);JET(-12,-60,.25+lean,1);
  const LGV=(x,dk,o)=>{const c=dk?KD:K,sw=mvK*.5+dash*.6,a1=-sw*.8+Math.sin(t/400+o)*.08,a2=.3+sw*.4,L=LEG(x,-44,a1,-a2,17,17,6.4,c,dk?'#3a1418':R);PF([L.ax-2,L.ay-1,L.ax+5,L.ay-1,L.ax+10,L.ay+4,L.ax-1,L.ay+5],dk?KD:'#3a3e46');JET(L.ax+3,L.ay+5,-a1*.5,.7);return L};
  LGV(-4,1,0);SG(-9,-68,-11,-56,5,KD);SG(-11,-56,-8,-46,5.4,KD);
  PF([-5,-48,7,-48,8,-42,-6,-42],KD);PF([-1,-42,6,-42,5,-34,1,-34],K);PF([-8,-62,6,-62,5,-48,-5,-48],K);
  PF([-10,-76,10,-78,13,-68,7,-60,-8,-60,-11,-68],K);PF([-4,-76,9,-77,10,-70,1,-66],'#3a3e46');LN(R,1.2,-8,-66,1,-66,10,-70);g.fillStyle=`rgba(255,60,40,${.6+.4*pf})`;g.fillRect(3,-73,4,1.4);
  SG(0,-77,1,-81,3.4,KD);g.save();g.translate(1,-82);g.rotate(-lean*.6);g.translate(-1,82);PF([-4,-89,5,-89,8,-83,6,-79,-3,-79,-5,-83],K);PF([-4,-89,-14,-93,-6,-86],R);PF([2,-89,-3,-97,5,-89],R);
  g.fillStyle='#08080a';g.fillRect(0,-85.4,8,2.4);g.fillStyle=`rgba(255,40,30,${.8+.2*pf})`;g.fillRect(1,-85,6.6,1.4);GL(5,-84,8,'255,40,30',.7);g.restore();
  LGV(3,0,2);
  let aim=-.08+lean*-1,kick=0;if(ai===0){aim=MIX(-.08,-.15,E(ap,0,.25))-lean;kick=E(ap,.3,.34)*(1-E(ap,.36,.7))*5}if(ai===2)aim=MIX(-.08,.9,fly);
  const u=MIX(.75,1.45,ai===0?E(ap,0,.25)*(1-E(ap,.8,1)):0);SG(9,-70,9+Math.sin(u)*10,-70+Math.cos(u)*10,5,K);const ex=9+Math.sin(u)*10,ey=-70+Math.cos(u)*10;JT(ex,ey,2.4,R);
  g.save();g.translate(ex+6-kick,ey+1);g.rotate(aim);SG(-6,0,0,0,5.4,K);PF([-6,-2.4,22,-2.4,22,1.4,-6,2.6],'#3a3e46');PF([0,-4.4,10,-4.4,10,-2.4,0,-2.4],KD);PF([4,1.4,8,1.4,7,6,4,6],KD);LN(OL,2,22,-.6,32,-.6);LN('#5a5e66',1,22,-.6,32,-.6);LN(R,.9,-4,0,18,0);
  if(((ai===0&&ap>.3&&ap<.4)||(ai===2&&fly>.6&&Math.floor(t/90)%2))&&GFX>0){g.globalCompositeOperation='lighter';cGlow(36,-.6,16,'255,90,80',.95);g.fillStyle='#ffe0d0';g.beginPath();g.moveTo(32,-3.4);g.lineTo(44,-.6);g.lineTo(32,2.2);g.fill()}g.restore();
  PF([5,-79,15,-77,17,-70,13,-66,5,-68],K);LN(R,1.1,5,-79,15,-77,17,-70);SPK(10,-78,-1.9,8,1.4,R);
  flash(A,0,-60,40);g.restore();g.restore()}}})();
/* v0.9.42: back views (walking away), front-walk leg lift */
let LFW={mv:0,ph:0};const LFRL=s=>LFW.mv?Math.max(0,Math.sin(LFW.ph+(s>0?0:Math.PI)))*6:0;
const RBB=(()=>{
const{PF,RV,LN,HZ,GL,SPK,SM}=RBH,{SG,JT,FL,PL}=RB3H;
const MX=(s,a)=>a.map((v,i)=>i%2?v:v*s),PS=(s,a,c)=>PF(MX(s,a),c),LS=(s,c,w,...p)=>LN(c,w,...MX(s,p)),B=[1,-1];
const LEGS=(fn)=>{for(const s of B){g.save();g.translate(0,-LFRL(s));fn(s);g.restore()}};
return{
 knight(t){const b=Math.sin(t/600)*1,fl=Math.sin(t/500)+(LFW.mv?Math.sin(LFW.ph*2)*2:0),pg=.7+.3*Math.sin(t/260),SV='#c4cad4',SD='#8a929e',GD='#d8b450';g.fillStyle='rgba(0,0,0,.24)';el(0,0,22,5);
  LEGS(s=>{SG(s*7,-48,s*8,-28,11,SD);JT(s*8,-27,5,'#9a8240');PS(s,[3,-24,13,-24,12,-7,4,-7],SD);LS(s,GD,1,8,-23,8,-9);PS(s,[1,-7.6,14,-7.6,14,0,1,0],'#7a828e')});
  g.save();g.translate(0,-b);
  g.save();g.translate(-23,-56);PF([-9,-12,9,-12,10,4,0,18,-10,4],'#5a4a3a');g.strokeStyle=GD;g.lineWidth=1.8;g.beginPath();g.moveTo(-9,-12);g.lineTo(9,-12);g.lineTo(10,4);g.lineTo(0,18);g.lineTo(-10,4);g.closePath();g.stroke();for(const y of[-5,4])LN('#3a2a1a',2,-7,y,7,y);g.restore();
  g.save();g.translate(20,-44);g.rotate(1.0+Math.sin(t/700)*.04);PF([0,-2.2,36,-1.5,42,0,36,1.5,0,2.2],'#f4f0dc');PF([-1.6,-7,1.6,-7,1.6,7,-1.6,7],GD);g.restore();
  const cw=Math.sin(t/420)*1.5+(LFW.mv?Math.sin(LFW.ph)*2.5:0);PF([-12,-74,12,-74,14+cw*.4,-30,6+cw,-22,0+cw,-26,-6+cw,-22,-14+cw*.4,-30],'#2a3e6a');LN(GD,1.2,-14+cw*.4,-30,-6+cw,-22,0+cw,-26,6+cw,-22,14+cw*.4,-30);LN('rgba(255,255,255,.12)',3,-4,-70,-5+cw*.5,-30);
  for(const s of B){SG(s*15,-72,s*18,-58,7,SV);JT(s*18,-57,3.2,GD);SG(s*18,-57,s*20,-46,8,SV);JT(s*20,-44,3.6,SD)}
  PF([-13,-78,13,-78,14,-66,-14,-66],SV);LN(GD,1.4,0,-78,0,-66);LN(GD,1,-12,-72,12,-72);RV(-10,-69,.7);RV(10,-69,.7);
  for(const s of B){PS(s,[6,-80,19,-79,22,-69,16,-64,6,-67],SV);LS(s,GD,1.2,6,-80,19,-79,22,-69);PS(s,[11,-79,17,-89,16,-79],GD)}
  SG(0,-79,0,-84,5,SD);PF([-6,-93,6,-93,7.4,-85,5,-80,-5,-80,-7.4,-85],SV);PF([-6,-93,6,-93,6.6,-90,-6.6,-90],GD);PF([-1.6,-93,0,-102,1.6,-93],GD);LN(GD,1.2,0,-93,0,-81);for(const s of B)SPK(s*6.6,-88,s>0?-.5:-2.64,9,1.6,GD);
  for(const s of B){g.save();g.translate(s*6,-72);for(let i=0;i<6;i++){const a=-1.57+s*(.35+i*.27+fl*.03*(i+1));g.save();g.rotate(a);FL([0,-2.4,28+i*2,-3.6,37+i*1.6,0,28+i*2,3.2,0,2.4],i%2?'rgba(150,205,235,.62)':'rgba(205,232,250,.7)',.8);LN(`rgba(140,235,255,${.8*pg})`,.8,4,0,32+i,0);g.restore()}g.restore()}
  GL(0,-72,30,'140,230,255',.35*pg);PF([-3,-76,3,-76,2,-66,-2,-66],'#dde2ea');g.beginPath();g.arc(0,-71,2,0,7);g.fillStyle='#bff4ff';g.fill();
  g.restore()},
 strider(t){const st=Math.sin(t/650)*1.2,O='#5e6e40',OD='#45522e',DK='#34362f',CR='#a8aca8';g.fillStyle='rgba(0,0,0,.28)';el(0,0,34,7);
  LEGS(s=>{JT(s*13,-42,7,DK);SG(s*13,-42,s*16,-25,12,OD);JT(s*16,-24,6,'#5a5c52');SG(s*16,-24,s*15,-7,11,OD);LS(s,CR,1.3,12,-38,15,-10);JT(s*15,-7,4,DK);PS(s,[8,-7,22,-7,24,0,6,0],DK);PS(s,[11,-4,15,-4,13,2],'#1c1c18')});
  g.save();g.translate(0,-st);
  JT(-32,-70,7,OD);PF([-47,-58,-27,-58,-27,-38,-47,-38],DK);g.beginPath();g.arc(-37,-48,6,0,7);cF('#3a3c36',-43,-54,-31,-42);
  JT(32,-70,7,OD);SG(32,-70,36,-52,8,O);JT(36,-51,4,DK);SG(36,-51,35,-38,9,O);PF([29,-39,41,-39,41,-29,29,-29],DK);
  PF([-28,-80,28,-80,32,-60,24,-38,-24,-38,-32,-60],OD);PF([-28,-80,28,-80,29,-76,-29,-76],O);PL(-30,-58,30,-58);PL(0,-78,0,-40);for(const[x,y]of[[-25,-74],[25,-74],[-26,-44],[26,-44]])RV(x,y,.8);
  PF([-18,-72,18,-72,18,-60,-18,-60],DK);for(let i=0;i<6;i++)LN('#14161a',1.2,-15+i*6,-71,-15+i*6,-61);const hp=.6+.4*Math.sin(t/300);GL(0,-66,22,'255,140,40',.35*hp);
  for(const s of B){PS(s,[8,-58,16,-58,16,-46,8,-46],'#2c2e28');GL(s*12,-48,8,'255,150,50',.5*hp);SM(s*12,-58,t+s*300,3,2.2)}
  HZ(-22,-44,44,3.4);
  PF([12,-96,34,-96,34,-78,12,-78],O);PF([12,-96,34,-96,33,-93,13,-93],OD);PF([15,-92,31,-92,31,-82,15,-82],DK);HZ(15,-87,16,3);
  JT(-22,-84,7,O);SG(-22,-86,-30,-106,5,DK);PF([-27,-104,-33,-108,-35,-103,-30,-100],'#2c2e28');
  LN(OL,1.4,-6,-80,-8,-100);LN('#2c2e28',.7,-6,-80,-8,-100);g.fillStyle='#d03a2a';g.beginPath();g.arc(-8,-100,1.2,0,7);g.fill();
  g.restore()},
 rig(t){const st=Math.sin(t/700)*1,Y='#e2b028',YD='#b8881a',DK='#3a3e46',pc=(Math.sin(t/400)+1)/2;g.fillStyle='rgba(0,0,0,.28)';el(0,0,30,7);
  LEGS(s=>{SG(s*11,-48,s*12,-31,12,YD);JT(s*12,-30,6,DK);PS(s,[4,-28,20,-28,20,-8,4,-8],YD);HZ(s>0?5:-19,-22,14,4);PS(s,[2,-8,22,-8,23,0,1,0],DK)});
  g.save();g.translate(0,-st);
  for(const s of B){const c=s>0?YD:Y,o=s>0?pc:1-pc;SG(s*34,-74,s*36,-54,9,c);JT(s*36,-53,4.8,DK);SG(s*36,-53,s*37,-34,10,c);JT(s*37,-31,4.2,DK);const op=.3+o*.35;for(const a of[-op,0,op]){g.save();g.translate(s*37,-30);g.rotate(1.57+a);PF([0,-1.6,10,-2,14,2,12,2.6,0,1.6],'#4a4e56');g.restore()}}
  PF([-24,-92,24,-92,28,-80,26,-54,16,-48,-16,-48,-26,-54,-28,-80],YD);PL(-26,-62,26,-62);
  PF([-16,-86,16,-86,16,-60,-16,-60],DK);for(let i=0;i<4;i++){const on=(Math.floor(t/400)+i)%5!==0;PF([-12+i*6.5,-82,-7.5+i*6.5,-82,-7.5+i*6.5,-64,-12+i*6.5,-64],on?'#3a8a4a':'#1e3a24');if(on)GL(-9.5+i*6.5,-73,8,'120,255,140',.35)}HZ(-16,-60,32,3.4);
  for(const s of B){GL(s*22,-56,8,'255,50,40',.6+.3*Math.sin(t/200));g.fillStyle='#ff4a3a';g.fillRect(s*22-2.5,-58,5,4)}
  LN('#22262c',1.8,-14,-60,-20,-44,-12,-30);LN('#22262c',1.8,14,-60,20,-46,12,-32);
  g.strokeStyle=OL;g.lineWidth=3.4;for(const x of[-14,6]){g.beginPath();g.moveTo(x,-92);g.lineTo(x,-99);g.lineTo(x+8,-99);g.lineTo(x+8,-92);g.stroke()}g.strokeStyle='#8a8e96';g.lineWidth=2;for(const x of[-14,6]){g.beginPath();g.moveTo(x,-92);g.lineTo(x,-99);g.lineTo(x+8,-99);g.lineTo(x+8,-92);g.stroke()}
  for(const s of B){PS(s,[24,-94,40,-94,40,-74,24,-74],YD);HZ(s>0?25:-39,-92,14,4.4)}
  g.restore()},
 valk(t){const b=Math.sin(t/380)*2.4,K='#2c2e36',KD='#1c1e24',R='#c8282a',pf=.6+.4*Math.sin(t/60),mv=LFW.mv?1:0;g.fillStyle='rgba(0,0,0,.2)';el(0,0,18,4);
  const JET=(x,y,s,L0)=>{GL(x,y+6*s,12*s,'90,180,255',.8*pf);const L=(L0||12+5*pf)*s*(1+mv*.6);g.fillStyle=`rgba(140,210,255,${.85*pf})`;g.beginPath();g.moveTo(x-2.6*s,y);g.lineTo(x,y+L);g.lineTo(x+2.6*s,y);g.fill();g.fillStyle='#fff';g.beginPath();g.moveTo(x-1*s,y);g.lineTo(x,y+L*.5);g.lineTo(x+1*s,y);g.fill()};
  g.save();g.translate(0,-6-b);
  LEGS(s=>{SG(s*5,-44,s*6,-26,6.6,KD);JT(s*6,-26,3,'#3a1418');PS(s,[2,-25,10,-25,9,-8,4,-6],KD);PS(s,[3,-7,10,-7,9,0,4,0],'#3a3e46');JET(s*6.5,0,.75)});
  PF([-6,-48,6,-48,7,-42,-7,-42],KD);PF([-7,-62,7,-62,6,-48,-6,-48],K);
  for(const s of B){SG(s*13,-70,s*16,-58,5,KD);JT(s*16,-58,2.4,'#3a1418');SG(s*16,-58,s*15,-48,5.4,KD)}
  g.save();g.translate(16,-46);g.rotate(.55);PF([-8,-2.4,26,-2.4,26,1.4,-8,2.6],'#3a3e46');g.restore();
  PF([-12,-78,12,-78,15,-68,7,-60,-7,-60,-15,-68],K);LN(R,1.2,0,-78,0,-60);
  PF([-9,-80,9,-80,10,-58,-10,-58],'#3a3e46');for(const s of B){PS(s,[3,-60,9,-60,8,-54,4,-54],'#1c1e24');JET(s*6,-54,1.1)}LN(R,1,-8,-74,8,-74);
  for(const s of B){g.save();g.translate(s*6,-72);for(const[a,l,w,c]of[[-.55,44,5.4,K],[-.15,38,4.8,KD],[.35,30,4.2,KD],[-.95,28,3.8,K]]){g.save();g.scale(s,1);g.rotate(a+Math.sin(t/600)*.03+mv*.12);PF([0,-w,l*.7,-w*.6,l,0,l*.7,w*.5,0,w],c);LN(R,1.2,l*.2,-w*.75,l*.95,-.2);g.restore()}g.restore()}
  SG(0,-79,0,-83,3.4,KD);PF([-5,-92,5,-92,6.6,-85,4,-81,-4,-81,-6.6,-85],K);for(const s of B)PS(s,[4,-91,16,-98,7,-87],R);PF([-1.4,-92,0,-100,1.4,-92],R);
  g.restore()}}})();
/* v0.9.42: Lunar Frame direction + animation state */
const LFC01=v=>v<0?0:v>1?1:v;
function lfAtkA(M,t){if(M.k==='valk'&&M.fly>t)return{i:2,p:.3+.5*((t%700)/700)};if(M.act){const d=M.act.auto?420:700,p=(t-M.act.t0)/d;if(p>=0&&p<1)return{i:M.act.i,p}}if(M.aat){const p=(t-M.aat)/420;if(p>=0&&p<1)return{i:0,p}}return null}
function lfDirUpd(M,o,t){const x=o.x,y=o.__y;if(x==null||y==null)return;if(M._lx==null){M._lx=x;M._ly=y;M.dir=M.dir||'front';M.wk=0;M.vx=0;M.vy=0;return}
 const dx=x-M._lx,dy=y-M._ly;M._lx=x;M._ly=y;const d=Math.hypot(dx,dy);if(d>60)return;M.vx=M.vx*.7+dx*.3;M.vy=M.vy*.7+dy*.3;const sp=Math.hypot(M.vx,M.vy);M.mvg=sp>.3;if(M.mvg)M.wk=(M.wk||0)+d*.11;
 let nd=M.dir||'front';if(lfAtkA(M,t))nd='side';else if(M.mvg)nd=Math.abs(M.vy)>Math.abs(M.vx)*1.15?(M.vy>0?'front':'back'):'side';if(nd!==M.dir){M.dir=nd;M.dt0=t}}
function lfDust(x,k){if(k<=0)return;g.fillStyle=`rgba(150,140,120,${.45*k})`;for(let i=-1;i<=1;i++){g.beginPath();g.arc(x+i*6*(1.6-k),-2-(1-k)*3,(3+i*i)*(1.8-k),0,7);g.fill()}}
function lfBody(k,o,t,M,f){const A={mv:!!M.mvg,wk:M.wk||0,atk:lfAtkA(M,t),hit:M.hitT?LFC01(1-(t-M.hitT)/260):0},tr=M.dt0?t-M.dt0:999;
 g.save();if(tr<170){const q=1-tr/170;g.scale(1+.05*q,1-.08*q)}
 if(M.dir==='front'||M.dir==='back'){LFW.mv=A.mv?1:0;LFW.ph=A.wk;g.save();if(A.mv)g.translate(Math.sin(A.wk)*1.4,-Math.abs(Math.cos(A.wk))*2.2);if(A.hit)g.translate(Math.sin(A.hit*40)*2*A.hit,0);(M.dir==='front'?RBF:RBB)[k](t);g.restore();LFW.mv=0;
  if(A.mv&&k!=='valk')for(const s of[1,-1]){const v=-Math.cos(A.wk+(s>0?0:Math.PI));if(v>.75)lfDust(s*12,(v-.75)*4)}}
 else{g.save();g.scale(f,1);LFA[k](t,A);g.restore()}
 g.restore();
 if(!A.mv&&!A.atk&&GFX>0&&k!=='valk'){const q=((t+(k.length*700))%2800)/2800;if(q<.35){const z=q/.35;for(const s of[-1,1]){g.fillStyle=`rgba(225,225,220,${.5*(1-z)})`;g.beginPath();g.arc(s*(13+z*9),-30-z*16,3+z*7,0,7);g.fill()}}}}

/* ===== v0.9.40 Lunar Frames (จักรกลจันทรา): emergency mech, limited summons ===== */
const LFK=['knight','strider','rig','valk'],LF_DUR=40000,LF_CD=600000,LF_MAXC=3;
const LFD={
 knight:{n:'อัศวินอีเธอร์',ic:'🛡️',rl:'ถึก · ฮีล',c:'140,230,255',hx:'#8ce6ff',u:'จบเนื้อเรื่องบทที่ 2',cost:null,
  sk:[{n:'ดาบแสง',ic:'⚔️',cd:3000,d:'ฟันกวาดข้างหน้า 450%'},{n:'โล่อีเธอร์',ic:'🛡️',cd:12000,d:'ลดดาเมจที่จักรกลรับ 50% นาน 6 วิ'},{n:'แสงฟื้นฟู',ic:'✨',cd:15000,d:'ซ่อมจักรกล 25% · ฮีลทุกคนรอบตัว'}]},
 strider:{n:'สไตรเดอร์หนัก',ic:'🪖',rl:'ดาเมจแรงสุด',c:'255,170,60',hx:'#ffb850',cost:[40,500000],
  sk:[{n:'ปืนกลหมุน',ic:'🔫',cd:2500,d:'ยิงรัว 6 นัด นัดละ 110%'},{n:'จรวด 6 ลูก',ic:'🚀',cd:9000,d:'ระเบิดวงกว้าง 600%'},{n:'ปืนใหญ่',ic:'💥',cd:14000,d:'900% · มอนมึน 2 วิ'}]},
 rig:{n:'ไททันกู้ภัย',ic:'🦺',rl:'ช่วยเหลือ',c:'255,220,120',hx:'#ffd870',cost:[40,500000],
  sk:[{n:'ก้ามเหวี่ยง',ic:'🦾',cd:4000,d:'500% · มอนมึน 1.5 วิ'},{n:'ฮีลกู้ภัย',ic:'💚',cd:14000,d:'ฮีลทุกคนรอบตัว · ล้างสถานะผิดปกติ'},{n:'คลื่นกระแทก',ic:'🌀',cd:10000,d:'กระแทกรอบตัว 350% · มึน 1 วิ'}]},
 valk:{n:'วาลคิรีเวหา',ic:'✈️',rl:'เร็ว · หลบ',c:'255,60,90',hx:'#ff5a78',cost:[60,1000000],
  sk:[{n:'ไรเฟิลเจาะเกราะ',ic:'🎯',cd:2500,d:'ยิงเดี่ยว 650%'},{n:'พุ่งเจ็ต',ic:'💨',cd:7000,d:'พุ่งไปข้างหน้า · อมตะ 1 วิ · 300% รอบจุดลง'},{n:'บินหลบ',ic:'🪽',cd:15000,d:'อมตะ 3 วิ · ยิงกระหน่ำรอบตัว 4 ชุด'}]}};
let lfMapAt='',lfHudT=0,lfWarnT=0;const lfBossUsed=new Set();
const lfDay=()=>{const d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()};
function lfS(){if(!me)return null;let S=me.lfm;if(!S||typeof S!=='object'||Array.isArray(S))S=me.lfm={c:0,d:'',own:{},cd:0};if(typeof S.own!=='object'||!S.own)S.own={};S.c=cl(+S.c||0,0,LF_MAXC);S.cd=+S.cd||0;const k=lfDay();if(S.d!==k){S.d=k;S.c=Math.min(LF_MAXC,S.c+2)}if(!S.own.knight&&(sqS().c|0)>=3)S.own.knight=1;return S}
const lfOn=()=>!!(me&&me.lfk&&!me.lfk.out);
function lfBossNear(){if(!me)return null;let b=null,bd=760;for(const m of mobs.values()){const T=MT[m.t];if(!T||!T.boss||T.minion||m.pv)continue;const d=dist(m.rx,m.ry,me.x,me.y);if(d<bd){bd=d;b=m}}return b}
function lfCrowd(){let n=0;for(const m of mobs.values())if(!m.pv&&dist(m.rx,m.ry,me.x,me.y)<260)n++;return n}
const lfHasPot=()=>me.inv.some(x=>x&&(x.id==='red'||x.id==='orange'));
function lfWhy(){const S=lfS();if(!S)return'?';if(me.dead)return'หมดสติอยู่';if(!MAP||MAP.arena)return'ใช้ในลานประลองไม่ได้';if(inTown(me.x,me.y))return'ใช้ในเมืองไม่ได้';if(me.lfk)return'กำลังขับจักรกลอยู่';
 if(S.c<1)return'แกนจันทราหมด (ได้ฟรีวันละ 2)';{const w=S.cd-Date.now();if(w>0)return`พักเครื่องอีก ${Math.ceil(w/60000)} นาที`}if(lfMapAt&&lfMapAt===MAP.id)return'แมพนี้เรียกไปแล้ว ออกจากแมพก่อน';
 const b=lfBossNear();if(b&&lfBossUsed.has(b.id))return'บอสตัวนี้เรียกไปแล้ว';const D=der(me);if(me.hp<D.mhp*.35||(b&&!lfHasPot())||lfCrowd()>=5)return'';return'ใช้ได้ตอน HP ต่ำกว่า 35% · ยาหมดตอนสู้บอส · หรือโดนรุม 5 ตัวขึ้นไป'}
function lfWhyK(k){let n=0;for(const o of others.values()){const a=o.p&&o.p.lfk;if(Array.isArray(a)&&LFK[a[0]]){n++;if(LFK[a[0]]===k)return'มีคนเรียก'+LFD[k].n+'อยู่ในแมพแล้ว'}}return n>=2?'จักรกลในแมพนี้ครบ 2 ตัวแล้ว':''}
function lfJam(){const M=me.lfk,t=now();if(!M||M.jam||M.out)return;M.jam=1;M.end=t+Math.max(1500,(M.end-t)/2);addFx('txt',me.x,me.y-140,0,0,2400,{s:'📡 บอสป่วนสัญญาณ! เวลาลดครึ่ง',c:'#ff7a6a'});sfx('equip',.8)}
function lfCall(k){if(!me||!LFD[k])return;const S=lfS();if(!S.own[k]){toast('ยังไม่ได้ปลดล็อก'+LFD[k].n);return}const w=lfWhy()||lfWhyK(k);if(w){toast(w);return}
 const t=now(),D=der(me),b=lfBossNear();S.c=Math.max(0,S.c-1);S.cd=Date.now()+LF_CD;lfMapAt=MAP.id;if(b)lfBossUsed.add(b.id);
 me.lfk={k,t0:t,end:t+LF_DUR,hp:D.mhp*3,mhp:D.mhp*3,cd:[t+1200,t+1200,t+1200],sh:0,inv:t+1400,fly:0,jam:0,aa:t+1400,php:me.hp};me.lfE=null;me.cast=null;me.pend='';me.sit=false;me.melee=0;
 if(dlgKind==='lf')closeDlg();sfx('lvl');shake=7;VFX('flash',me.x,me.y-60,0,0,500,{rgb:LFD[k].c,a:.35});VFX('ray',me.x,me.y,0,0,1200,{pal:k==='valk'?'fire':k==='strider'?'gold':k==='rig'?'gold':'ice',h:420,w:40});
 toast(`🌙 เรียก${LFD[k].n}!`);logAdd(`<span class="j">🌙 เรียกจักรกลจันทรา: ${esc(LFD[k].n)}</span>`);if(b&&bPh(b)>=3)setTimeout(lfJam,1500);lfHud(1);save()}
function lfEnd(kind){const M=me&&me.lfk;if(!M)return;const t=now(),D=der(me),S=lfS();me.lfk=null;me.lfE={kind,k:M.k,t0:t};
 me.hp=Math.min(D.mhp,Math.max(me.hp,1)+Math.round(D.mhp*.3));me.lfInv=t+(kind==='boom'?3300:1300);
 if(kind==='out'){S.c=Math.min(LF_MAXC,S.c+.5);toast('ลงจากจักรกล · ได้แกนจันทราคืน ½')}else if(kind==='boom'){shake=12;sfx('mvp');VFX('boom',me.x,me.y-50,0,0,700,{pal:'fire',r:110,n:30});SHK(me.x,me.y,8,0);toast('💥 จักรกลพัง! ดีดตัวฉุกเฉิน · อมตะ 2 วิ');
  for(const m of mobs.values())if(!m.pv&&!MT[m.t].boss&&dist(m.rx,m.ry,me.x,me.y)<150){m.st=now()+1200}}else{sfx('lvl',.6);toast('⏳ จักรกลกลับคืนสู่จันทรา')}
 lfHud(1);save()}
function lfDmg(m,pct){let d=pd(m,pct);if(MT[m.t].wb)d=Math.max(1,Math.round(d*.5));return d}
function lfHit(m,pct,stn){if(!m||m.pv||!mobs.has(m.id))return 0;const d=lfDmg(m,pct);pushFx('n',0,0,m.rx,m.ry-MT[m.t].r,d,0);dealt(m,d,0,stn?now()+stn:0,0);return d}
function lfArea(x,y,r,pct,stn){aoe(x,y,r,m=>m.pv?0:lfDmg(m,pct),0,stn?(()=>[now()+stn,0]):null)}
function lfTgt(){let m=me.at?mobs.get(me.at):null;if(m&&(m.pv||dist(m.rx,m.ry,me.x,me.y)>460))m=null;if(!m)m=nearestMob(460);if(m&&m.pv)m=null;if(m){me.at=m.id;me.f=m.rx<me.x?-1:1}return m}
function lfSk(i){const M=me&&me.lfk;if(!M||me.dead)return;const t=now();if(t<M.cd[i])return;const k=M.k,SK=LFD[k].sk[i],need=(k==='strider')||(k==='rig'&&i===0)||(k==='valk'&&i===0);const m=lfTgt();if(need&&!m){toast('ไม่มีมอนสเตอร์ใกล้ ๆ');return}
 M.cd[i]=t+SK.cd;M.act={i,t0:t};const x=me.x,y=me.y,f=me.f||1,mx=m?m.rx:x+f*80,my=m?m.ry-MT[m.t].r:y-40;
 switch(k+i){
  case'knight0':VFX('slash',x+f*22,y-54,0,0,420,{pal:'ice',r:72,a0:-1.3,a1:1.2,rot:f<0?Math.PI:0,w:18});lfArea(x+f*55,y-10,100,450);sfx('crit',.6);break;
  case'knight1':M.sh=t+6000;VFX('circle',x,y,0,0,900,{r:64,rgb:'140,230,255'});addFx('txt',x,y-130,0,0,1500,{s:'🛡️ โล่อีเธอร์',c:'#bff4ff'});break;
  case'knight2':M.hp=Math.min(M.mhp,M.hp+M.mhp*.25);party('heal',Math.min(9999,Math.round(der(me).mhp*.2)),0);VFX('ray',x,y,0,0,900,{pal:'ice',h:320,w:34});break;
  case'strider0':for(let n=0;n<6;n++){VFX('trail',x+f*52,y-52,mx+(R()-.5)*10,my+(R()-.5)*10,160,{t0:t+n*90,pal:'gold',r:3,tl:.5});setTimeout(()=>{if(me&&me.lfk)lfHit(m,110)},n*90+140)}sfx('crit',.4);break;
  case'strider1':for(let n=0;n<6;n++){const ax=mx+(R()-.5)*90,ay=my+20+(R()-.5)*50;VFX('trail',x-f*14,y-100,ax,ay,520,{t0:t+n*70,pal:'fire',r:6,arc:90});VFX('boom',ax,ay,0,0,420,{t0:t+n*70+520,pal:'fire',r:40,n:10,nosmoke:1})}setTimeout(()=>{if(me&&me.lfk)lfArea(mx,my+20,120,600)},640);SHK(mx,my,5,600);break;
  case'strider2':VFX('trail',x+f*46,y-97,mx,my,260,{pal:'fire',r:10});VFX('boom',mx,my,0,0,560,{t0:t+260,pal:'fire',r:70,n:18});SHK(mx,my,7,260);setTimeout(()=>{if(me&&me.lfk)lfHit(m,900,2000)},280);break;
  case'rig0':VFX('boom',mx,my,0,0,380,{pal:'gold',r:34,n:10,nosmoke:1});SHK(mx,my,5,0);lfHit(m,500,1500);break;
  case'rig1':party('heal',Math.min(9999,Math.round(der(me).mhp*.3)),0);M.hp=Math.min(M.mhp,M.hp+M.mhp*.15);if(me.sts)for(const q in me.sts)me.sts[q]=0;VFX('ray',x,y,0,0,900,{pal:'gold',h:300,w:40});addFx('txt',x,y-130,0,0,1500,{s:'💚 ล้างสถานะ',c:'#bfffd0'});break;
  case'rig2':VFX('boom',x,y,0,0,560,{pal:'gold',r:140,n:24});SHK(x,y,8,0);lfArea(x,y,150,350,1000);break;
  case'valk0':VFX('trail',x+f*64,y-62,mx,my,180,{pal:'fire',r:4,tl:.7});VFX('flash',mx,my,0,0,160,{rgb:'255,80,90',a:.12});lfHit(m,650);break;
  case'valk1':{const tx=cl(m?m.rx-f*44:x+f*170,40,WS-40),ty=m?m.ry:y;VFX('trail',x,y-40,tx,ty-40,240,{pal:'void',r:12,tl:.9});me.x=tx;me.y=ty;me.tx=tx;me.ty=ty;M.inv=Math.max(M.inv,t+1000);setTimeout(()=>{if(me&&me.lfk){VFX('boom',me.x,me.y-20,0,0,420,{pal:'void',r:60,n:14,nosmoke:1});lfArea(me.x,me.y,110,300)}},240);break}
  case'valk2':M.inv=Math.max(M.inv,t+3000);M.fly=t+3000;for(let n=0;n<4;n++)setTimeout(()=>{if(!me||!me.lfk)return;for(let j=0;j<5;j++){const a=R()*6.28,r=40+R()*150;VFX('trail',me.x,me.y-110,me.x+Math.cos(a)*r,me.y+Math.sin(a)*r*.5,220,{pal:'fire',r:3})}lfArea(me.x,me.y,210,200)},300+n*700);break}
 lfHud(1)}
function lfHurt(d){const M=me.lfk,t=now();if(t<M.inv){num(me.x,me.y-100,'Miss','#cfe0ff',.8);return}if(t<M.sh)d=Math.max(1,Math.round(d*.5));M.hp-=d;M.hitT=t;num(me.x,me.y-100,'-'+d,'#ffb070',.9);if(M.hp<=0)lfEnd('boom')}
function lfAuto(t){const M=me.lfk;if(t<M.aa||!me.at)return;const m=mobs.get(me.at);if(!m||m.pv||dist(m.rx,m.ry,me.x,me.y)>340)return;M.aa=t+800;M.aat=t;const f=me.f=m.rx<me.x?-1:1,my=m.ry-MT[m.t].r,k=M.k;
 if(k==='knight')VFX('slash',m.rx,my,0,0,300,{pal:'ice',r:34,a0:-1,a1:1,rot:f<0?Math.PI:0,w:10});else VFX('trail',me.x+f*(k==='valk'?64:k==='rig'?52:52),me.y-(k==='valk'?62:k==='rig'?68:52),m.rx,my,150,{pal:k==='valk'?'fire':k==='rig'?'ice':'gold',r:3});lfHit(m,160)}
function lfTick(t){if(!me)return;if(lfMapAt&&MAP&&MAP.id!==lfMapAt)lfMapAt='';const M=me.lfk;
 if(M){if(me.dead){me.lfk=null;lfHud(1);return}if(me.hp<M.php){M.hp-=M.php-me.hp;me.hp=M.php}else M.php=me.hp;
  if(M.hp<=0){lfEnd('boom');return}if(t>=M.end){lfEnd('time');return}if(!M.jam){const b=lfBossNear();if(b&&bPh(b)>=3)lfJam()}lfAuto(t)}
 if(t-lfHudT>250)lfHud()}
