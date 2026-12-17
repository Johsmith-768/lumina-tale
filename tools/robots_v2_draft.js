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
const IRN='#4a505c',DRK='#2a2e36',MID='#5c6370',BRS='#a8822c',RST='#7a3a22',BLD='#c8ccd4',RED='#9a1e18';
const RB={
 drone(t){const{PF,RV,LN,HZ,GL,SPK}=RBH;const b=Math.sin(t/260)*2.5,tl=Math.sin(t/500)*.08;g.fillStyle='rgba(0,0,0,.22)';el(0,0,15,3.6);
  g.save();g.translate(0,-38+b);g.rotate(tl+.06);
  for(const s of[-1,1]){const far=s<0;LN(OL,4.4,s*4,-6,s*17,-13);LN(far?DRK:IRN,2.6,s*4,-6,s*17,-13);
   g.save();g.translate(s*17,-15);PF([-3,-2,3,-2,2.4,3,-2.4,3],far?DRK:'#3a404a');g.scale(1,.26);g.fillStyle='rgba(170,180,195,.32)';g.beginPath();g.arc(0,0,12,0,7);g.fill();g.rotate(t/28*s);g.strokeStyle='rgba(30,34,40,.75)';g.lineWidth=3;g.beginPath();g.moveTo(-12,0);g.lineTo(12,0);g.stroke();g.restore()}
  PF([-15,-3,-24,-11,-21,-1],RED);PF([-13,2,-21,7,-12,5],RED);
  PF([-15,-3,-9,-11,8,-11,17,-4,14,5,6,8,-11,6],IRN);
  PF([-9,-11,8,-11,6,-7,-7,-7],DRK);for(const x of[-6,-2,2])LN('#1a1c20',.8,x,-10.4,x+1,-7.6);
  PF([-10,6,6,8,4,11,-8,10],DRK);HZ(-9,1.6,12,2.6);
  PF([5,-6,17,-4,15,1,5,0],'#101216');const p=.7+.3*Math.sin(t/110);g.fillStyle=`rgba(255,40,24,${p})`;g.fillRect(7,-4.2,8,1.8);GL(12,-3.3,12,'255,40,24',.75*p);g.fillStyle='#ffd0c0';g.fillRect(12,-4,1.4,1.2);
  for(const dy of[0,2.6]){LN(OL,3,2,8+dy,19,10+dy);LN('#1c1e22',1.6,2,8+dy,19,10+dy);g.fillStyle='#5a606a';g.fillRect(16,8.6+dy,1.6,2.2)}
  if((t%1100)<90){GL(21,10,10,'255,200,80',.9);g.fillStyle='#fff3c0';g.beginPath();g.moveTo(19,9);g.lineTo(26,10.6);g.lineTo(19,12.6);g.fill()}
  SPK(-4,-11,-1.9,7,1,'#8a929e');SPK(2,-11,-1.6,5,.8,'#8a929e');SPK(-6,8,1.9,6,1.4,BLD);SPK(0,9,1.6,5,1.2,BLD);
  for(const[x,y]of[[-12,-1],[-6,3],[10,2],[-3,-5],[4,-5]])RV(x,y,.7);g.restore()},
 soldier(t){const{PF,RV,LN,HZ,GL,CB,SM,SPK,GR}=RBH;const b=Math.sin(t/420)*1;g.fillStyle='rgba(0,0,0,.24)';el(1,0,15,4);
  const L=(x,dk)=>{const c=dk?'#3a3e46':MID;PF([x-4,-31,x+4,-31,x+5,-18,x-2,-17],c);g.beginPath();g.arc(x+1.6,-17.5,2.8,0,7);cF(dk?'#5a4a2a':BRS,x-1,-20,x+4.5,-15);SPK(x+3.5,-17.5,0,4,1.2,dk?'#5a5e66':BLD);PF([x-1.4,-16,x+4.6,-16,x+4,-4,x-1,-4],c);LN(dk?'#6a6e76':BLD,1,x+5.6,-15,x+5.6,-6);PF([x-3,-4.4,x+8,-4.4,x+10,0,x-4,0],DRK);SPK(x+8,-1.2,.1,5,1.2,dk?'#5a5e66':BLD);SPK(x+7,-2.6,-.2,4,1,dk?'#5a5e66':BLD)};
  L(-6,1);g.save();g.translate(0,-b);
  g.save();g.translate(-12,-45);const kr=Math.cos(t/260);g.scale(1,1);LN(OL,3,0,0,-8,0);LN(BRS,1.8,0,0,-8,0);g.save();g.translate(-10,0);g.scale(1,Math.max(.15,Math.abs(kr)));PF([0,-7,3,-3,0,0,3,3,0,7,-3,3,0,0,-3,-3],BRS);SPK(0,-7,-1.57,4,1,BLD);SPK(0,7,1.57,4,1,BLD);g.restore();g.restore();
  SM(-6,-60,t,4,2.6);LN(OL,4,-6,-50,-7,-60);LN(DRK,2.6,-6,-50,-7,-60);
  g.save();g.translate(-8,-48);g.rotate(.5+Math.sin(t/380)*.1);PF([-2.6,0,2.6,0,2,13,-2,13],'#3a3e46');PF([-3,12,3,12,2,18,0,22,-2,18],'#5a5e66');SPK(1,19,1.2,5,1,BLD);g.restore();
  PF([-12,-52,10,-55,14,-42,9,-28,-9,-28,-13,-40],IRN);
  PF([-4,-50,8,-52,10,-42,6,-34,-4,-34,-6,-42],DRK);
  g.save();g.beginPath();g.rect(-3,-49,10,13);g.clip();g.fillStyle='#1a0c06';g.fillRect(-3,-49,10,13);const p=.7+.3*Math.sin(t/180);GL(2,-42,12,'255,110,30',.8*p);GR(2,-42,5.4,8,t/300,BRS);g.restore();for(const x of[-1,2,5])LN('#1a1c20',1.2,x,-49,x,-36);LN(OL,.8,-3,-49,7,-49);
  PF([-10,-30,9,-30,9,-25,-10,-25],DRK);HZ(-9,-29.4,17,2.6);for(const x of[-8,-3,3,8])RV(x,-26.4,.6);
  PF([-9,-25,-2,-25,-3,-15,-8,-17],RST);PF([0,-25,8,-25,7,-16,1,-14],'#8a4428');for(const[x,y]of[[-5.5,-22],[4,-21]])RV(x,y,.6);
  PF([-7,-62,6,-63,8,-55,5,-51,-4,-51,-7,-55],'#3a404a');PF([-8,-60,-14,-66,-6,-63],RED);PF([-7,-62,-4,-70,0,-63],RED);
  const pv=.75+.25*Math.sin(t/150);g.fillStyle=`rgba(255,40,24,${pv})`;g.beginPath();g.moveTo(-3,-59.5);g.lineTo(8,-58.5);g.lineTo(2,-56);g.closePath();g.fill();GL(3,-58,10,'255,40,24',.7*pv);for(const x of[-2,0,2,4])LN('#14161a',.7,x,-54.6,x,-51.6);
  PF([-15,-55,-4,-57,-2,-48,-13,-46],'#3a3e46');
  g.save();g.translate(11,-49);g.rotate(-.5);PF([-2.4,0,2.4,0,2,11,-2,11],MID);g.translate(0,11);g.rotate(-.7);PF([-3,0,3,0,3.6,10,-3.6,10],IRN);SPK(-3,3,3.4,5,1.1,BLD);SPK(-3,7,3.4,4,1,BLD);PF([-3.6,9,3.6,9,3,13,-3,13],DRK);g.restore();
  g.save();g.translate(19,-34);g.rotate(.12);LN(OL,3.2,0,32,0,-42);LN('#3a2a1a',1.8,0,32,0,-42);for(let i=0;i<4;i++)LN(BRS,1.2,-1.2,-6+i*10,1.2,-4+i*10);
  PF([0,-38,5,-46,14,-46,18,-38,14,-30,16,-24,8,-28,3,-28],'#8a929e');LN('#5a606a',.9,4,-37,8,-43,13,-43);LN('rgba(255,80,40,.85)',.9,14,-46,18,-38,14,-30,16,-24);for(const[x,y]of[[18,-38],[15,-31]])SPK(x,y,.3,3,1,BLD);PF([-1.4,-42,1.4,-42,0,-54],BLD);PF([0,-36,-6,-40,-5,-33],'#8a929e');RV(3,-37,.9);g.restore();
  PF([4,-58,16,-56,18,-46,6,-46],'#5c6370');PF([5,-57,16,-55.6,16.6,-53,5,-54],'#3a3e46');SPK(8,-57,-1.6,9,1.6,BLD);SPK(13,-56,-1.3,7,1.4,BLD);SPK(17,-52,-.4,6,1.3,BLD);for(const x of[7,11,15])RV(x,-48.6,.6);
  CB(-6,-30,-12,-38,4,'#2a2c30');g.restore();L(2,0)},
 spider(t){const{PF,RV,LN,HZ,GL,SM,SPK}=RBH;const st=t/170;g.fillStyle='rgba(0,0,0,.25)';el(0,0,30,6);
  const LG=(hx,d,ph,far)=>{const lift=Math.max(0,Math.sin(ph))*3.2,kx=hx+d*15,ky=-36-lift*.6,fx=hx+d*28+Math.cos(ph)*2.4,fy=-lift,c=far?'#2c3038':IRN;
   const w=far?4:5;LN(OL,w+2,hx,-22,kx,ky,fx-d*1.5,fy-6);LN(c,w,hx,-22,kx,ky,fx-d*1.5,fy-6);LN(far?'#4a4e56':'#8a929e',1.1,hx+d*2,-25,kx-d*1.4,ky+4);
   SPK(kx,ky-1,-1.57+d*.25,7,1.6,far?'#3a3e46':RED);g.beginPath();g.arc(kx,ky,2.6,0,7);cF(far?'#3a3e46':BRS,kx-2.6,ky-2.6,kx+2.6,ky+2.6);
   PF([fx-d*1.5-2.2,fy-6,fx-d*1.5+2.2,fy-6,fx+d*.6,fy+.4],far?'#5a5e66':BLD);SPK(fx-d*1.2,fy-4,d>0?.4:2.74,3.6,.8,far?'#5a5e66':BLD)};
  [[-14,-1,0],[-6,-1,2.1],[4,1,1],[10,1,3.1]].forEach(([hx,d,o])=>LG(hx,d,st+o,1));[[-10,-1,1.5],[8,1,2.6]].forEach(([hx,d,o])=>LG(hx,d,st+o,1));
  const HEAD=()=>{  PF([12,-32,24,-30,29,-20,22,-11,12,-13],'#3a3e46');PF([13,-32,24,-30,25,-27,13,-28],RED);
  const pe=.7+.3*Math.sin(t/120);for(const[x,y,r]of[[18,-25,1.6],[22,-24,1.3],[16,-21,1.1],[21,-20,1.2],[24,-21,.9],[19,-17,.9]]){g.fillStyle=`rgba(255,36,20,${pe})`;g.beginPath();g.arc(x,y,r,0,7);g.fill()}GL(20,-22,13,'255,36,20',.75*pe);
  const mo=Math.sin(t/220)*.15;for(const s of[0,1]){g.save();g.translate(23,-13+s*2);g.rotate(.4+(s?mo:-mo)+(s?.25:0));PF([0,-1.6,8,-1,12,3,9,1.6,0,1.6],s?'#8a929e':BLD);g.restore()}
};
  SM(-34,-32,t,5,3);LN(OL,3.6,-28,-26,-34,-32);LN(DRK,2.4,-28,-26,-34,-32);
  PF([-34,-24,-30,-36,-16,-40,-6,-34,-6,-16,-20,-12,-32,-16],'#3a3e46');for(const x of[-28,-21,-14]){PF([x-1,-38+(x+28)*.1,x+5,-39,x+5,-14,x-1,-15],x==-21?IRN:'#4a505a')}HZ(-30,-20,20,2.8);SPK(-24,-38,-1.9,6,1.4,BLD);SPK(-16,-40,-1.7,6,1.4,BLD);for(const[x,y]of[[-30,-27],[-23,-31],[-16,-33],[-10,-27]])RV(x,y,.7);
  PF([-8,-36,10,-36,18,-26,14,-14,-8,-14],IRN);PF([-6,-36,8,-36,10,-31,-6,-31],DRK);for(const x of[-4,2,8])RV(x,-17,.7);
  const rc=(t%1600)<120?-2.6:0;g.save();g.translate(1,-40);PF([-8,4,8,4,6,-4,-6,-4],DRK);g.beginPath();g.arc(0,-3,6,Math.PI,0);cF(MID,-6,-9,6,-3);g.rotate(-.18);for(const dy of[-5.2,-2.2]){LN(OL,3.8,2+rc,dy,22+rc,dy);LN('#22262c',2.4,2+rc,dy,22+rc,dy)}PF([19+rc,-7.4,24+rc,-7.4,24+rc,0,19+rc,0],'#3a3e46');LN(BRS,1,6,-7,6,0);g.fillStyle='#1a1c20';g.fillRect(-4,-6,4,1.2);
  if(rc){GL(28,-3.6,14,'255,170,60',.95);g.fillStyle='#fff0b0';g.beginPath();g.moveTo(24,-6);g.lineTo(32,-3.6);g.lineTo(24,-1);g.fill()}g.restore();
  [[-18,-1,1.5],[14,1,.4]].forEach(([hx,d,o])=>LG(hx,d,st+o,0));HEAD()},
 golem(t){const{PF,RV,LN,GL,SPK}=RBH;const b=Math.sin(t/650)*1.4,S='#6c665c',SD='#4e4a42';g.fillStyle='rgba(0,0,0,.28)';el(0,0,26,6);
  const pc=.65+.35*Math.sin(t/260);
  for(const x of[-12,3]){PF([x-1,-24,x+10,-24,x+11,-3,x-2,-3],x<0?SD:S);PF([x-3,-5,x+12,-5,x+13,0,x-4,0],DRK);PF([x-1,-14,x+11,-14,x+11,-11,x-1,-11],'#3a3e46');RV(x+2,-12.5,.7);RV(x+8,-12.5,.7)}
  g.save();g.translate(0,-b);
  g.save();g.translate(-18,-52);g.rotate(.15);PF([-6,0,6,0,7,20,-7,22],SD);PF([-8,18,8,18,9,34,-9,34],'#3a3e46');for(const y of[22,27])SPK(-9,y,3.3,4,1.2,'#5a5e66');g.restore();
  PF([-24,-56,-8,-70,14,-70,26,-56,22,-30,-20,-26],S);
  g.strokeStyle='rgba(30,28,24,.7)';g.lineWidth=.8;g.beginPath();g.moveTo(-18,-50);g.lineTo(-12,-44);g.lineTo(-15,-36);g.moveTo(18,-60);g.lineTo(14,-52);g.moveTo(-4,-66);g.lineTo(-1,-60);g.stroke();
  for(const[a,c]of[[[-18,-50,-12,-44,-15,-36],1],[[18,-60,14,-52],1]]){g.strokeStyle=`rgba(255,120,30,${.6*pc})`;g.lineWidth=1.2;g.beginPath();g.moveTo(a[0],a[1]);for(let i=2;i<a.length;i+=2)g.lineTo(a[i],a[i+1]);g.stroke()}
  PF([-22,-42,24,-46,24,-40,-22,-36],'#3a3e46');for(const x of[-18,-8,4,16])RV(x,-40.5+(x+22)*-.09,.8);
  g.save();g.beginPath();g.arc(2,-54,8,0,7);g.fillStyle='#1a0a04';g.fill();g.clip();GL(2,-54,13,'255,120,30',.95*pc);g.fillStyle=`rgba(255,200,90,${pc})`;g.beginPath();g.arc(2,-54,4,0,7);g.fill();g.restore();for(const a of[-.7,0,.7]){g.save();g.translate(2,-54);g.rotate(a);LN(OL,2.4,0,-9,0,9);LN('#4a505c',1.3,0,-9,0,9);g.restore()}g.beginPath();g.arc(2,-54,8.4,0,7);g.strokeStyle=OL;g.lineWidth=2.2;g.stroke();g.strokeStyle='#4a505c';g.lineWidth=1.2;g.stroke();
  PF([-6,-74,10,-74,12,-64,8,-60,-4,-60,-8,-64],'#3a3e46');SPK(-4,-73,-2.1,10,1.8,BLD);SPK(8,-73,-1.1,10,1.8,BLD);const pe=.7+.3*Math.sin(t/170);g.fillStyle=`rgba(255,140,30,${pe})`;g.fillRect(-3,-69,3.6,1.8);g.fillRect(4,-69,3.6,1.8);GL(2,-68,10,'255,140,30',.7*pe);for(const x of[-2,1,4,7])LN('#14161a',.7,x,-64.4,x,-61);
  for(const s of[-1,1]){const x=s<0?-16:18;g.beginPath();g.arc(x,-64,11,0,7);cF(s<0?SD:S,x-11,-75,x+11,-53);PF([x-11,-62,x+11,-66,x+11,-62,x-11,-58],'#3a3e46');SPK(x-4,-73,-1.8,8,1.8,BLD);SPK(x+3,-74,-1.3,8,1.8,BLD);SPK(x+9,-70,-.8,7,1.6,BLD)}
  g.save();g.translate(22,-56);g.rotate(-.12+Math.sin(t/650)*.04);PF([-6,0,7,0,8,22,-6,24],S);g.strokeStyle=`rgba(255,120,30,${.55*pc})`;g.lineWidth=1;g.beginPath();g.moveTo(0,4);g.lineTo(3,12);g.lineTo(0,18);g.stroke();PF([-8,20,9,20,11,34,-9,36],'#4a505c');for(const y of[23,29])RV(-5,y,.7);
  for(const y of[22,27,32])SPK(10,y,0,6,1.6,BLD);SPK(4,35,1.4,5,1.4,BLD);
  g.strokeStyle='#2a2c30';g.lineWidth=1.4;for(let i=0;i<4;i++){g.beginPath();g.ellipse(-8+Math.sin(t/500)*.6,26+i*3,1.4,2,0,0,7);g.stroke()}g.restore();
  g.restore()},
 boss(t){const{PF,RV,LN,HZ,GL,CB,SM,SPK,GR}=RBH;const b=Math.sin(t/700)*2,pc=.6+.4*Math.sin(t/240);g.fillStyle='rgba(0,0,0,.3)';el(0,0,46,11);
  g.save();g.translate(0,-112-b);GL(0,0,58,'255,120,40',.35*pc);g.rotate(t/2600);g.beginPath();g.arc(0,0,44,0,7);g.arc(0,0,37,0,7,true);g.fillStyle='#2a2e36';g.fill('evenodd');g.strokeStyle=OL;g.lineWidth=1.4;g.stroke();for(let i=0;i<18;i++){g.rotate(Math.PI/9);PF([-3,-43,3,-43,1.5,-52,-1.5,-52],i%3?'#3a3e46':BRS);if(i%3==0)SPK(0,-51,-1.57,6,1.2,'#ffb43a')}g.strokeStyle=`rgba(255,150,50,${.7*pc})`;g.lineWidth=1.4;g.beginPath();g.arc(0,0,40.5,0,7);g.stroke();g.restore();
  for(const s of[-1,1]){const x=s*20-4;SM(x-1,-150-b,t+s*300,5,4,'60,58,62');PF([x-4,-146-b,x+4,-146-b,x+3,-120-b,x-3,-120-b],DRK);PF([x-5,-148-b,x+5,-148-b,x+4,-144-b,x-4,-144-b],'#3a3e46');GL(x,-148-b,9,'255,130,40',.7*pc)}
  const LEG=(x,dk)=>{const c=dk?'#2a2e36':'#3a3e46';PF([x-9,-58,x+11,-58,x+11,-32,x-8,-30],c);g.beginPath();g.arc(x+2,-30,6,0,7);cF(dk?'#6a5022':BRS,x-4,-36,x+8,-24);SPK(x+7,-31,-.15,9,2.4,dk?'#5a5e66':BLD);PF([x-7,-28,x+10,-28,x+9,-8,x-6,-8],c);PF([x-7,-22,x+10,-22,x+10,-18,x-7,-18],'#22262c');LN(dk?'#5a5e66':BLD,1.4,x+10,-26,x+10,-11);PF([x-8,-9,x+14,-9,x+18,0,x-9,0],DRK);for(const k of[0,5])SPK(x+14+k*.2,-2-k*.6,.05,7,1.8,dk?'#5a5e66':BLD)};
  LEG(-16,1);g.save();g.translate(0,-b);
  g.save();g.translate(-32,-104);g.rotate(.25+Math.sin(t/600)*.05);PF([-7,0,7,0,6,26,-6,26],'#2a2e36');g.translate(0,26);g.rotate(-.55);PF([-9,0,9,0,9,30,-9,30],'#33373f');for(const y of[6,14,22])LN(BRS,1.2,-9,y,9,y);LN(OL,7,0,30,0,46);LN('#22262c',5,0,30,0,46);g.fillStyle='#14100c';g.beginPath();g.arc(0,46,2.6,0,7);g.fill();GL(0,46,12,'255,120,40',.8*pc);PF([-6,28,6,28,5,34,-5,34],'#3a3e46');g.restore();
  PF([-30,-56,30,-56,26,-38,-26,-38],'#22262c');for(const[x,c]of[[-24,'#33373f'],[-10,'#3a3e46'],[4,'#3a3e46'],[18,'#33373f']]){PF([x,-50,x+12,-50,x+11,-28,x+1,-30],c);LN(BRS,1.1,x+1,-31,x+11,-29)}
  PF([-34,-118,32,-120,38,-96,22,-58,-22,-56,-36,-92],'#33373f');
  LN(BRS,2,-34,-118,32,-120);LN(BRS,1.6,-36,-92,-22,-56);LN(BRS,1.6,38,-96,22,-58);
  PF([-20,-110,18,-111,24,-92,12,-66,-12,-64,-22,-90],'#3e434c');g.strokeStyle=`rgba(255,120,40,${.55*pc})`;g.lineWidth=1.1;g.beginPath();g.moveTo(-14,-100);g.lineTo(-6,-92);g.lineTo(-6,-74);g.moveTo(14,-100);g.lineTo(8,-92);g.lineTo(8,-74);g.stroke();
  g.save();g.translate(1,-90);g.beginPath();g.arc(0,0,13,0,7);g.fillStyle='#180804';g.fill();GL(0,0,30,'255,110,30',.9*pc);GR(0,0,13,12,-t/500,'#4a505c');g.beginPath();g.arc(0,0,6.6,0,7);g.fillStyle=`rgb(255,${150+60*pc|0},70)`;g.fill();g.fillStyle='#fff4d0';g.beginPath();g.arc(-1,-1,2.4,0,7);g.fill();for(let i=0;i<4;i++){g.rotate(Math.PI/2);LN(OL,2.6,0,-6,0,-14);LN(BRS,1.4,0,-6,0,-14)}g.restore();
  for(const[x,y]of[[-28,-112],[-14,-114],[0,-115],[14,-115],[26,-114],[-30,-94],[32,-98],[-18,-62],[18,-62]])RV(x,y,1);HZ(-14,-70,26,3.4);
  g.save();g.translate(-32,-118);PF([-16,6,6,-6,14,4,10,16,-12,18],'#2a2e36');LN(BRS,1.6,-16,6,6,-6,14,4);for(const[x,y,a]of[[-12,4,-2.4],[-4,-1,-1.9],[4,-5,-1.5]])SPK(x,y,a,11,2.2,'#5a5e66');g.restore();
  PF([-12,-124,12,-124,16,-112,10,-104,-10,-104,-14,-112],'#2a2e36');
  PF([-14,-142,14,-142,18,-128,14,-120,-14,-120,-18,-128],'#33373f');LN(BRS,1.6,-18,-128,-14,-142,14,-142,18,-128);
  PF([-14,-140,-26,-158,-20,-136],'#22262c');PF([14,-140,26,-158,20,-136],'#22262c');PF([-4,-142,0,-156,4,-142],BRS);
  const pv=.75+.25*Math.sin(t/140);g.fillStyle='#08080a';g.fillRect(-12,-134,26,5);g.fillRect(-1.6,-134,5,11);g.fillStyle=`rgba(255,${60+80*pc|0},30,${pv})`;g.fillRect(-10,-133,8,3);g.fillRect(4,-133,8,3);GL(1,-131,20,'255,80,30',.8*pv);for(const x of[-8,-4,6,10])LN('#14161a',.9,x,-126,x,-121);
  g.save();g.translate(32,-110);g.rotate(-.35+Math.sin(t/520)*.08);PF([-8,0,8,0,7,26,-7,28],'#33373f');for(const y of[8,16])LN(BRS,1.2,-8,y,8,y);g.translate(0,26);g.rotate(-.4);PF([-9,0,9,0,10,24,-9,24],'#3a3e46');CB(-8,2,-6,20,-4,'#2a2c30');g.translate(0,26);g.beginPath();g.arc(0,4,11,0,7);cF('#33373f',-11,-7,11,15);for(const a of[-.5,.1,.7,1.3])SPK(Math.cos(a)*10,4+Math.sin(a)*10,a,8,2,BLD);LN(BRS,1.4,-9,0,9,0);g.restore();
  g.save();g.translate(32,-118);PF([-12,-4,10,-8,18,6,12,18,-8,16],'#33373f');LN(BRS,1.8,-12,-4,10,-8,18,6);for(const[x,y,a]of[[-6,-5,-1.8],[3,-7,-1.4],[12,-4,-.9]])SPK(x,y,a,13,2.4,BLD);RV(2,6,1.1);g.restore();
  for(let i=0;i<6;i++){const k=((t/1400+i/6)%1);g.fillStyle=`rgba(255,${150+80*(1-k)|0},60,${.9*(1-k)})`;g.fillRect(-40+i*15+Math.sin(k*9+i)*4,-60-k*80,1.6,1.6)}
  g.restore();LEG(4,0)}};
window.__rbDraw=(cv,k,t,sc,ox,oy,f)=>{const pg=g;g=cv.getContext('2d');g.save();g.translate(ox,oy);g.scale(sc*(f||1),sc);g.lineJoin='round';try{RB[k](t)}finally{g.restore();g=pg}};
window.__rbChar=(cv,c,t,sc,ox,oy)=>{const pg=g;g=cv.getContext('2d');g.save();g.translate(ox,oy);g.scale(sc,sc);try{drawChar0(c,{c,f:1,wk:0,mv:false,hair:'#6a3a22',hs:1,ax:[],atkA:-1e9,name:'x'},t)}finally{g.restore();g=pg}};
