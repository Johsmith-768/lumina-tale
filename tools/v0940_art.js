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
