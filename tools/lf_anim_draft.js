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
