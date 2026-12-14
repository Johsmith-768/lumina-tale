/* DRAFT (mockup only): ป่าเห็ดเรืองแสง (Glowcap Wood) Lv34-41, between Dungeon and Cathedral. Original designs. */
function nHopShroom(t,ph,s){const hp=Math.abs(Math.sin(t/230)),up=hp*10,sq=1+(1-hp)*.12,C='#4fa8e8',CD='#2f6fb8',ST='#f1e8d4';
 g.fillStyle='rgba(0,0,0,.18)';el(0,0,12-up*.4,3);g.save();g.translate(0,-up);g.scale(sq,1/sq);
 cP(-8,-20,16,20,7);cF(ST,-8,-20,8,0);
 g.fillStyle='#2a2430';el(-3,-11,1.5,2);el(4,-11,1.5,2);g.fillStyle='#fff';el(-2.5,-11.8,.6,.6);el(4.5,-11.8,.6,.6);
 g.strokeStyle='#2a2430';g.lineWidth=1;g.beginPath();g.arc(.5,-7.5,2,.2,2.9);g.stroke();g.fillStyle='rgba(255,120,150,.45)';el(-5.6,-8,1.8,1);el(6.4,-8,1.8,1);
 g.beginPath();g.moveTo(-17,-19);g.quadraticCurveTo(-15,-38,0,-39);g.quadraticCurveTo(15,-38,17,-19);g.quadraticCurveTo(0,-23,-17,-19);g.closePath();cF(C,-17,-39,17,-19);
 g.fillStyle='rgba(200,245,255,.85)';for(const[x,y,r]of[[-8,-30,3],[3,-34,2.4],[9,-27,2.8],[-2,-26,1.8]]){g.beginPath();g.arc(x,y,r,0,7);g.fill()}
 g.restore()}
function nSporeMoth(t,ph,s){const fl=Math.sin(t/240)*3,fw=Math.sin(t/70),P='#b07ae8',PD='#7a48c0';g.save();g.translate(0,-34+fl);
 for(let i=0;i<5;i++){const a=(t/600+i*1.3)%1;g.globalAlpha=(1-a)*.7;g.fillStyle='#e6c8ff';g.beginPath();g.arc(-6-a*22,8+a*10+Math.sin(i*3+t/200)*3,1.6,0,7);g.fill()}g.globalAlpha=1;
 const wing=(back)=>{g.save();g.scale(1,back?.85:1);g.rotate(back?-.15:0);const k=back?.75:1;g.scale(1,.55+.45*Math.abs(fw)*k);
  g.beginPath();g.moveTo(0,0);g.bezierCurveTo(-6,-24,-28,-26,-24,-6);g.bezierCurveTo(-22,2,-8,2,0,0);g.closePath();cF(back?PD:P,-28,-26,0,2);
  g.beginPath();g.moveTo(0,1);g.bezierCurveTo(-4,14,-20,18,-18,6);g.closePath();cF(back?PD:P,-20,0,0,18);
  g.fillStyle='rgba(255,240,140,.95)';g.beginPath();g.arc(-15,-12,3.4,0,7);g.fill();g.fillStyle='#4a2a7a';g.beginPath();g.arc(-15,-12,1.4,0,7);g.fill();
  g.fillStyle='rgba(255,255,255,.6)';g.beginPath();g.arc(-9,7,1.8,0,7);g.fill();g.restore()};
 wing(1);
 g.beginPath();g.ellipse(2,2,5,9,.4,0,7);cF('#f2e6c8',-4,-8,8,12);g.strokeStyle='rgba(120,90,60,.5)';g.lineWidth=.8;for(const y of[2,5,8]){g.beginPath();g.moveTo(-1,y);g.lineTo(6,y-2);g.stroke()}
 g.beginPath();g.arc(6,-7,5,0,7);cF('#f2e6c8',1,-12,11,-2);
 g.strokeStyle='#5a3a2a';g.lineWidth=1.1;g.beginPath();g.moveTo(7,-11);g.quadraticCurveTo(10,-20,16,-20);g.moveTo(5,-11);g.quadraticCurveTo(5,-21,10,-23);g.stroke();
 nEye(8.6,-7.6,1.6,1.9,'#7a48c0',0,t,400);
 wing(0);g.restore()}
function nGlowSlug(t,ph,s){const w=Math.sin(t/260),C='rgba(110,230,210,.85)',CD='#2f9e92';
 g.fillStyle='rgba(0,0,0,.18)';el(0,0,22,3.4);
 g.globalAlpha=.35;g.fillStyle='#7ff0e0';g.beginPath();g.ellipse(-26,-1,10,2,0,0,7);g.fill();g.globalAlpha=1;
 g.beginPath();g.moveTo(-24,0);g.quadraticCurveTo(-22,-14+w,-4,-16);g.quadraticCurveTo(10,-18-w,16,-12);g.quadraticCurveTo(22,-6,22,0);g.closePath();cF(C,-24,-18,22,0);
 g.fillStyle='rgba(255,255,255,.35)';g.beginPath();g.ellipse(-4,-12,10,2.4,-.1,0,7);g.fill();
 for(const[x,y,r,k]of[[-14,-7,2.4,0],[-6,-9,2,1],[3,-10,2.6,2],[-10,-3,1.6,3],[8,-5,1.8,4]]){const a=.55+.45*Math.sin(t/280+k);g.fillStyle=`rgba(255,255,170,${a})`;g.beginPath();g.arc(x,y,r,0,7);g.fill()}
 for(const[dx,k]of[[0,0],[5,1]]){const sw=Math.sin(t/300+k)*2;g.strokeStyle=CD;g.lineWidth=2;g.lineCap='round';g.beginPath();g.moveTo(14+dx,-12);g.quadraticCurveTo(16+dx,-20,18+dx+sw,-25);g.stroke();
  g.fillStyle='#fff';g.beginPath();g.arc(18+dx+sw,-26,2.8,0,7);g.fill();g.strokeStyle=OL;g.lineWidth=.8;g.stroke();g.fillStyle='#173838';g.beginPath();g.arc(18.8+dx+sw,-26,1.3,0,7);g.fill()}
 g.strokeStyle='#173838';g.lineWidth=1;g.beginPath();g.arc(18,-6,2.4,.3,2.4);g.stroke()}
function nShroomBear(t,ph,s){const run=ph*1.2,bob=Math.abs(Math.sin(run))*1.6,B='#7a5238',BD='#5a3a26',BL='#c9a27a';
 const leg=(x,k,c)=>{const l=Math.sin(run+k)*3.4;cP(x-5+l*.3,-16,10,15,4);cF(c,x-5,-16,x+5,0);g.fillStyle='#e8dcc4';for(const q of[-3,0,3]){g.beginPath();g.arc(x+l*.5+q,-.6,1.1,0,7);g.fill()}};
 leg(-14,0,BD);leg(10,Math.PI,BD);g.save();g.translate(0,-bob);
 g.beginPath();g.ellipse(-2,-26,24,16,0,0,7);cF(B,-26,-42,22,-10);
 g.beginPath();g.ellipse(2,-19,13,6,0,0,Math.PI);g.closePath();g.fillStyle=BL;g.fill();
 // mushrooms on the back
 for(const[x,y,r,c,k]of[[-16,-40,7,'#e84a5a',0],[-6,-43,9,'#4fa8e8',1],[6,-40,6,'#e84a5a',2],[-22,-33,5,'#b07ae8',3]]){g.save();g.translate(x,y);cP(-1.6,-1,3.2,6,1.4);cF('#f1e8d4',-2,-1,2,5);
  g.beginPath();g.moveTo(-r,0);g.quadraticCurveTo(-r,-r*1.1,0,-r*1.1);g.quadraticCurveTo(r,-r*1.1,r,0);g.closePath();cF(c,-r,-r*1.1,r,0);
  g.fillStyle='rgba(255,255,255,.8)';g.beginPath();g.arc(-r*.35,-r*.6,r*.2,0,7);g.arc(r*.35,-r*.45,r*.16,0,7);g.fill();g.restore()}
 // head
 g.save();g.translate(22,-30+Math.sin(t/500)*.6);
 g.beginPath();g.arc(-4,-8,4.4,0,7);cF(B,-8,-12,0,-4);g.beginPath();g.arc(-4,-8,2.2,0,7);g.fillStyle=BL;g.fill();
 g.beginPath();g.ellipse(0,0,11,10,0,0,7);cF(B,-11,-10,11,10);
 g.beginPath();g.ellipse(7,3,6,4.4,0,0,7);cF(BL,1,-1,13,7);g.fillStyle='#2a1a12';el(11.4,1.6,1.8,1.4);
 g.strokeStyle='#2a1a12';g.lineWidth=.9;g.beginPath();g.moveTo(11.4,3);g.lineTo(11.4,5);g.moveTo(9,6);g.quadraticCurveTo(11.4,7.4,13,6);g.stroke();
 nEye(3,-3,1.7,2,'#3a2416',0,t,500);
 g.save();g.translate(-3,-10);cP(-1.2,-1,2.4,4,1);cF('#f1e8d4',-1.2,-1,1.2,3);g.beginPath();g.moveTo(-4,0);g.quadraticCurveTo(0,-6,4,0);g.closePath();cF('#e84a5a',-4,-6,4,0);g.restore();
 g.restore();g.restore();leg(-8,Math.PI,B);leg(15,0,B)}
NMOB.hopshr=nHopShroom;NMOB.smoth=nSporeMoth;NMOB.gslug=nGlowSlug;NMOB.sbear=nShroomBear;
const MW0=MT.length;MT.push(
 {n:'เห็ดกระโดด',lv:34,hp:2900,atk:118,exp:1350,jx:1080,sp:90,ag:1,d:'hopshr',r:16,h:40,el:'e',sz:'s',dr:[]},
 {n:'ผีเสื้อสปอร์',lv:37,hp:2700,atk:126,exp:1700,jx:1360,sp:70,ag:1,d:'smoth',r:16,h:60,el:'a',sz:'s',mg:{r:200,c:'#e6c8ff',n:'Spore',m:1},dr:[]},
 {n:'ทากเรืองแสง',lv:39,hp:4600,atk:132,exp:2050,jx:1640,sp:55,ag:1,d:'gslug',r:22,h:28,el:'w',sz:'m',dr:[]},
 {n:'หมีเห็ด',lv:41,hp:5600,atk:160,exp:2500,jx:2000,sp:95,ag:1,d:'sbear',r:24,h:52,el:'e',sz:'m',dr:[]});
MAPS.mushwood={id:'mushwood',n:'ป่าเห็ดเรืองแสง',ws:2400,theme:'forest',seed:57,decoN:60,bg:'#233a3c',mm:'#3e6a66',arrive:{x:1200,y:1200},
 bands:[{a:200,b:1700,q:10,t:[[MW0,.5],[MW0+1,1]]},{a:200,b:1700,q:8,t:[[MW0+2,.5],[MW0+3,1]]}],portals:[]};
function mwProps(t){const vw=W/Z/2+260,vh=H/Z/2+260;g.save();
 // dark canopy shade
 g.fillStyle='rgba(10,20,40,.3)';g.fillRect(cam.x-vw,cam.y-vh,vw*2,vh*2);
 // glowing moss patches
 for(let i=0;i<60;i++){const x=(i*571+130)%WS,y=(i*977+60)%WS;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;g.fillStyle='rgba(90,220,190,.07)';el(x,y,40+(i%4)*12,12+(i%3)*4);g.fillStyle='rgba(160,255,220,.5)';for(let k=0;k<4;k++){g.beginPath();g.arc(x-20+k*13,y+((k*7)%9)-4,1.4,0,7);g.fill()}}
 // giant glowing mushrooms
 const C=['#4fa8e8','#b07ae8','#e84a7a','#4fd8b8'];
 for(let i=0;i<30;i++){const x=(i*811+260)%(WS-200)+100,y=(i*1291+180)%(WS-200)+100;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;
  const c=C[i%4],h=70+(i%4)*26,r=34+(i%3)*12,pu=.5+.5*Math.sin(t/700+i);g.save();g.translate(x,y);
  {const G=g.createRadialGradient(0,0,0,0,0,r*1.5);G.addColorStop(0,c+'55');G.addColorStop(1,c+'00');g.fillStyle=G;g.save();g.scale(1,.32);g.beginPath();g.arc(0,0,r*1.5,0,7);g.fill();g.restore()}
  g.fillStyle='rgba(0,0,0,.2)';el(0,2,r*.5,8);
  g.beginPath();g.moveTo(-8,0);g.quadraticCurveTo(-11,-h*.5,-6,-h);g.lineTo(6,-h);g.quadraticCurveTo(11,-h*.5,8,0);g.closePath();cF('#efe4cc',-11,-h,11,0);
  g.beginPath();g.moveTo(-r,-h+4);g.quadraticCurveTo(-r,-h-r*.95,0,-h-r);g.quadraticCurveTo(r,-h-r*.95,r,-h+4);g.quadraticCurveTo(0,-h-4,-r,-h+4);g.closePath();cF(c,-r,-h-r,r,-h+4);
  g.fillStyle='rgba(255,255,255,.75)';for(const[a,b,q]of[[-.45,.55,.16],[.1,.8,.12],[.5,.45,.14],[-.1,.3,.1]]){g.beginPath();g.arc(a*r,-h-b*r,q*r,0,7);g.fill()}
  {const G=g.createRadialGradient(0,-h-r*.4,r*.3,0,-h-r*.4,r*1.7);G.addColorStop(0,c+Math.round(40+40*pu).toString(16));G.addColorStop(1,c+'00');g.fillStyle=G;g.beginPath();g.arc(0,-h-r*.4,r*1.7,0,7);g.fill()}g.restore()}
 // bounce pads
 for(let i=0;i<10;i++){const x=(i*1013+500)%(WS-400)+200,y=(i*1543+700)%(WS-400)+200;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;const sq=1+.06*Math.sin(t/180+i);g.save();g.translate(x,y);g.scale(sq,1/sq);
  g.beginPath();g.ellipse(0,-6,22,9,0,Math.PI,0);g.lineTo(22,-4);g.quadraticCurveTo(0,2,-22,-4);g.closePath();cF('#ff7ab0',-22,-15,22,0);
  g.fillStyle='rgba(255,255,255,.7)';el(-8,-10,3,1.4);el(6,-11,2.4,1.2);g.fillStyle='rgba(255,255,255,.85)';g.font='bold 10px sans-serif';g.textAlign='center';g.fillText('⇧',0,-18-Math.abs(Math.sin(t/300))*4);g.restore()}
 // drifting spores
 for(let i=0;i<70;i++){const x=(i*397+Math.sin(t/2000+i)*60)%WS,y=((i*733-t*.02)%WS+WS)%WS;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;g.globalAlpha=.4+.4*Math.sin(t/400+i);g.fillStyle=['#bff6ff','#e6c8ff','#fff3a8'][i%3];g.beginPath();g.arc(x,y,1.5+(i%3)*.6,0,7);g.fill()}
 g.globalAlpha=1;g.restore()}
window.__mw={MW0};
