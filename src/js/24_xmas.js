/* ---------- eye / mouth accessories on the character ---------- */
const EVS=['gl','pt','sg','ig','hg','ms','pg','ws','wd','wl','wa','wp','wr'],MVS=['rs','cd','mk','dm','mu','bg'];
const lookSl=(p,sl,k)=>{const u=p&&p.eq&&p.eq[sl],x=u&&Array.isArray(p.inv)&&p.inv.find(y=>y&&y.u===u);return x&&IT[x.id]&&IT[x.id][k]||''};
const lookEv=p=>lookSl(p,'eye','ev'),lookMv=p=>lookSl(p,'mouth','mv');

function hS(col,x0,y0,x1,y1,lw){cF(col,x0,y0,x1,y1);g.lineWidth=lw||1.1;g.strokeStyle=OL;g.stroke()}
function hGem(x,y,r,col){orb(x,y,r,col)}
function hSpark(x,y,r,t,ph){const a=.5+.5*Math.sin(t/260+ph);g.save();g.globalAlpha=a;g.fillStyle='#fff';g.beginPath();g.moveTo(x,y-r);g.lineTo(x+r*.25,y);g.lineTo(x,y+r);g.lineTo(x-r*.25,y);g.closePath();g.fill();g.beginPath();g.moveTo(x-r,y);g.lineTo(x,y+r*.25);g.lineTo(x+r,y);g.lineTo(x,y-r*.25);g.closePath();g.fill();g.restore()}

/* ===== v0.9.0: Christmas event (auto 11 Dec – 7 Jan, owner can force on/off: GMS.xm) ===== */
let XMA=0,XMANN=0;
function xmDate(){const d=new Date(),m=d.getMonth(),day=d.getDate();return(m===11&&day>=11)||(m===0&&day<=7)}
function xmCalc(){const o=GMS&&GMS.xm;return o==='on'?1:o==='off'?0:xmDate()?1:0}
const XMON=()=>XMA===1,xmSnowOn=()=>XMA===1&&!!MAP&&MAP.id==='field';
const XSANTA={n:'ซานต้าลูมินา',k:'santa',x:1702,y:1664,c:'santa',hair:'#f4f4f4',hv:'xsanta',mo:'sb'};
function xmApply(){let a=0;try{a=xmCalc()}catch(e){return}if(xmApply.done&&a===XMA)return;const was=XMA;xmApply.done=1;XMA=a;MSPR.clear();
 const i=NPC.findIndex(n=>n.k==='santa');if(a&&i<0)NPC.push(XSANTA);else if(!a&&i>=0)NPC.splice(i,1);
 if(MAP&&MAP.id==='field')try{tpGen()}catch(e){}
 if(a&&!was&&me&&!XMANN){XMANN=1;sys('🎄 อีเวนต์คริสต์มาสมาแล้ว! เก็บถุงเท้าจากมอนไปแลกของกับซานต้าที่ด่านพักลูมินา')}}
setInterval(xmApply,5000);setTimeout(xmApply,0);
const XGC={};
function xmGlow(c0){if(XGC[c0])return XGC[c0];const c=document.createElement('canvas');c.width=c.height=64;const q=c.getContext('2d'),gr=q.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,c0);gr.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=gr;q.fillRect(0,0,64,64);return XGC[c0]=c}
function xmHash(a,b){let h=(a*374761393+b*668265263)|0;h=(h^(h>>>13))*1274126177|0;return((h^(h>>>16))>>>0)/4294967295}
function xmStar(x,y,R,r,n){g.beginPath();for(let i=0;i<n*2;i++){const a=-Math.PI/2+i*Math.PI/n,q=i%2?r:R;g.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}g.closePath()}
/* ---------- gift box (ground prop & icon) ---------- */
function xmGift(x,y,w,h,c,rb,lid){const OLx='rgba(38,26,40,.9)';g.save();g.translate(x,y);
 g.fillStyle='rgba(0,0,0,.22)';g.beginPath();g.ellipse(0,1,w*.62,w*.16,0,0,7);g.fill();
 cP(-w/2,-h,w,h,2);cF(c,-w/2,-h,w/2,0);g.lineWidth=1.6;g.strokeStyle=OLx;g.stroke();
 g.fillStyle='rgba(0,0,0,.12)';g.fillRect(w*.18,-h+1,w*.3,h-2);
 cP(-w/2-2,-h-5,w+4,6,2);cF(lid||c,-w/2,-h-5,w/2,-h+1);g.stroke();
 g.fillStyle=rb;g.fillRect(-2.2,-h-5,4.4,h+5);g.fillRect(-w/2,-h*.55,w,3.4);
 for(const s of[-1,1]){g.beginPath();g.moveTo(0,-h-5);g.bezierCurveTo(s*3,-h-15,s*12,-h-13,s*8,-h-5);g.closePath();g.fillStyle=rb;g.fill();g.lineWidth=1.1;g.strokeStyle=OLx;g.stroke()}
 g.fillStyle='rgba(255,255,255,.45)';el(-w*.28,-h+3,w*.14,1.4);g.restore()}

const XTI=[[-26,64,54],[-64,52,48],[-98,40,42],[-128,28,38]];
const XORN=[[-30,-34,'#d6343a'],[22,-40,'#e8c040'],[44,-30,'#3d7bff'],[-48,-30,'#e8c040'],[2,-50,'#c8d0e0'],[-20,-74,'#3d7bff'],[24,-78,'#d6343a'],[-34,-70,'#c8d0e0'],[6,-92,'#e8c040'],[-12,-106,'#d6343a'],[16,-110,'#3d7bff'],[-2,-136,'#e8c040'],[30,-66,'#e8c040'],[-6,-30,'#3d7bff']];
const XLC=['#ff5a5a','#ffd84a','#6ad0ff','#7aff8a','#ff8ad8'];
function xmTreeLights(){const P=[];XTI.forEach(([by,w,h],ti)=>{const y0=by-h*.62,y1=by-4,n=6-ti;for(let i=0;i<=n;i++){const q=i/n,xx=-w*.78+q*w*1.56,yy=y0+(y1-y0)*q+Math.sin(q*Math.PI)*7;P.push([xx*(.6+.4*(1-(y0+(y1-y0)*q-by+h)/h)),yy])}});return P}
const XLP=xmTreeLights();
/* ---------- Santa NPC: sack on the back ---------- */
function xmSack(t){g.save();g.translate(-15,-24);g.rotate(-.25);g.beginPath();g.moveTo(-2,-14);g.bezierCurveTo(-16,-14,-18,10,-6,13);g.bezierCurveTo(4,15,12,8,8,-6);g.bezierCurveTo(6,-12,2,-14,-2,-14);g.closePath();hS('#a8763a',-16,-14,10,14,1.3);
 g.fillStyle='rgba(0,0,0,.16)';el(2,4,4,7);g.fillStyle='#7a4a1a';cP(-5,-16,8,4,1.5);g.fill();xmGift(-4,-14,8,6,'#d6343a','#ffd84a');g.restore()}

/* ---------- character head looks (HY): santa hat / reindeer antlers / elf hat ---------- */
HY.xsanta=t=>{const sw=Math.sin(t/520)*1.5;g.beginPath();g.moveTo(-12.6,-50);g.bezierCurveTo(-11,-62,-2,-67,6,-63);g.bezierCurveTo(12,-60,13,-55,12.6,-50);g.closePath();hS('#d6343a',-12,-67,12,-50);
 g.beginPath();g.moveTo(-6,-63.5);g.bezierCurveTo(-14,-66,-21+sw,-60,-23+sw,-50);g.lineTo(-19+sw,-50);g.bezierCurveTo(-17,-57,-11,-61,-4,-60);g.closePath();hS('#c42c34',-23,-66,-4,-50);
 g.fillStyle='rgba(255,255,255,.22)';el(-3,-61,5,1.6);
 cP(-14,-53,28,6.4,3.2);hS('#f8f8f4',-14,-53,14,-46.6);g.fillStyle='rgba(180,190,210,.55)';for(const x of[-10,-5,0,5,10])el(x,-48.4,1.6,.8);
 g.beginPath();g.arc(-21+sw,-49,3.6,0,7);hS('#ffffff',-25,-53,-17,-45);g.fillStyle='rgba(170,180,200,.5)';el(-20.4+sw,-47.6,1.6,1)};
HY.xantler=t=>{const OLa='#3a2414';g.lineCap='round';g.lineJoin='round';for(const s of[-1,1]){const bx=s*7.5;g.strokeStyle=OLa;g.lineWidth=4.2;g.beginPath();g.moveTo(bx,-55);g.quadraticCurveTo(bx+s*2,-63,bx+s*6,-68);g.moveTo(bx+s*1.4,-61);g.lineTo(bx+s*7,-61.6);g.moveTo(bx+s*4,-65);g.lineTo(bx+s*2.4,-70);g.stroke();g.strokeStyle='#a8743a';g.lineWidth=2.4;g.stroke()}
 g.beginPath();g.arc(0,-46,12.9,Math.PI*1.08,Math.PI*1.92);g.lineWidth=3.2;g.strokeStyle=OLa;g.stroke();g.lineWidth=1.8;g.strokeStyle='#d6343a';g.stroke();
 for(const s of[-1,1]){g.beginPath();g.arc(s*9.6,-53,2.4,0,7);hS('#ffd84a',s*9.6-2.4,-55.4,s*9.6+2.4,-50.6,.8)}
 g.fillStyle='#2f9a58';for(const s of[-1,1]){g.beginPath();g.ellipse(s*3.4,-58.2,2.6,1.3,s*.5,0,7);g.fill()}g.beginPath();g.arc(0,-57.6,1.5,0,7);g.fillStyle='#d6343a';g.fill()};
HY.xelf=t=>{const sw=Math.sin(t/480)*1.2;g.beginPath();g.moveTo(-12.4,-50);g.bezierCurveTo(-10,-60,-2,-64,4,-62);g.bezierCurveTo(10,-66,18,-72+sw,24,-70+sw);g.bezierCurveTo(18,-66,13,-58,12.4,-50);g.closePath();hS('#2f9a58',-12,-72,24,-50);
 g.fillStyle='rgba(255,255,255,.2)';el(0,-59,5,1.6);cP(-13.6,-53,27.2,6,2);hS('#d6343a',-13.6,-53,13.6,-47);g.fillStyle='#ffd84a';for(const x of[-9,-3,3,9]){g.beginPath();g.moveTo(x,-52);g.lineTo(x+2,-50);g.lineTo(x,-48);g.lineTo(x-2,-50);g.closePath();g.fill()}
 g.beginPath();g.arc(24.5,-69+sw,2.8,0,7);hS('#ffd84a',22,-72,27,-66,.8);g.fillStyle='#7a4a08';el(24.5,-68+sw,.9,.9)};
/* mouth looks: white Santa beard / Rudolph nose */
function xmFace(m,t){if(m==='sb'){const OLb='rgba(120,130,150,.9)';g.beginPath();g.moveTo(-8.6,-39);g.bezierCurveTo(-11,-30,-6,-24,1,-23);g.bezierCurveTo(8,-23,13.6,-28,12,-39.6);g.bezierCurveTo(10,-35,6,-35.4,2.4,-36);g.bezierCurveTo(-1,-35.4,-5,-35,-8.6,-39);g.closePath();const gr=g.createLinearGradient(0,-40,0,-23);gr.addColorStop(0,'#ffffff');gr.addColorStop(1,'#d8dee8');g.fillStyle=gr;g.fill();g.lineWidth=.9;g.strokeStyle=OLb;g.stroke();
  g.strokeStyle='rgba(150,160,180,.6)';g.lineWidth=.6;for(const x of[-3,1.5,6]){g.beginPath();g.moveTo(x,-32);g.quadraticCurveTo(x+1,-28,x,-25.5);g.stroke()}
  g.fillStyle='#ffffff';for(const s of[-1,1]){g.beginPath();g.ellipse(2.4+s*3.4,-36,4.2,2.2,s*.25,0,7);g.fill();g.lineWidth=.7;g.strokeStyle=OLb;g.stroke()}}
 else if(m==='rn'){const p=.85+.15*Math.sin((t||0)/240);if(GFX>0){g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.55*p;g.drawImage(xmGlow('rgba(255,70,60,.9)'),-4.5,-45.5,16,16);g.restore()}g.beginPath();g.arc(3.5,-37.5,2.9,0,7);hS('#e8202a',.6,-40.4,6.4,-34.6,.8);g.fillStyle='rgba(255,255,255,.85)';el(2.6,-38.6,.9,.6)}}

/* ---------- frost wings (eye slot, like the other wings) ---------- */
WNG.frost={au:'170,225,255',n:'ปีกเกล็ดหิมะ',fl:(t,mv)=>Math.sin(t/(mv?150:330))*(mv?.4:.28),
 draw(t,far){const P=[[0,0],[14,-34],[38,-46],[30,-22],[46,-20],[24,-6]];
  for(const[ang,len,wd]of[[-1.05,44,10],[-.6,50,11],[-.15,42,10],[.3,32,9]]){g.save();g.translate(4,-6);g.rotate(ang+1.5708-.25);const L=len*(1+.03*Math.sin(t/300+ang*5));
   g.beginPath();g.moveTo(0,0);g.lineTo(-wd*.55,-L*.35);g.lineTo(0,-L);g.lineTo(wd*.55,-L*.35);g.closePath();const gr=g.createLinearGradient(0,0,0,-L);gr.addColorStop(0,'rgba(150,210,255,.85)');gr.addColorStop(.6,'rgba(220,245,255,.92)');gr.addColorStop(1,'#ffffff');g.fillStyle=gr;g.fill();g.lineWidth=.9;g.strokeStyle='rgba(70,130,200,.8)';g.stroke();
   g.strokeStyle='rgba(255,255,255,.9)';g.lineWidth=.7;g.beginPath();g.moveTo(0,-2);g.lineTo(0,-L*.92);for(const q of[.35,.6]){g.moveTo(0,-L*q);g.lineTo(-wd*.32,-L*q-5);g.moveTo(0,-L*q);g.lineTo(wd*.32,-L*q-5)}g.stroke();g.restore()}
  g.save();g.translate(30,-30);g.rotate(t/3000);g.strokeStyle='rgba(255,255,255,.95)';g.lineWidth=1.4;for(let i=0;i<6;i++){g.rotate(Math.PI/3);g.beginPath();g.moveTo(0,0);g.lineTo(0,-7);g.moveTo(0,-4);g.lineTo(-2,-6);g.moveTo(0,-4);g.lineTo(2,-6);g.stroke()}g.restore()},
 fx(t,x,y){g.save();for(let i=0;i<7;i++){const ph=(t/2400+i/7)%1,xx=x+Math.sin(i*2.3)*44+Math.sin(ph*6+i)*6,yy=y-70+ph*76;g.globalAlpha=(ph<.15?ph/.15:1-ph)*.9;g.fillStyle='#ffffff';g.beginPath();g.arc(xx,yy,1.5,0,7);g.fill()}g.restore()}};
WEV.wf='frost';

/* ---------- santa hats on monsters (anchor: x, y, width, tilt) ---------- */
const XHAT={slime:[1,-29,24,-.12],shroom:[2,-37,20,-.1],bee:[15,-34,13,.1],wolf:[17,-30,15,-.2],ent:[0,-70,24,-.06],moth:[2,-39,12,-.1],bear:[25,-46,16,.1],scorp:[18,-16,12,.15],worm:[14,-80,18,.35],swisp:[0,-41,15,-.05],skel:[0,-50,15,-.1],
 bat:[0,-50,12,0],ghost:[0,-44,14,-.1],iwolf:[17,-30,15,-.2],igolem:[0,-100,24,-.05],snowsp:[0,-40,14,0],fknight:[0,-54,14,-.1],salam:[18,-24,12,-.15],imp:[0,-56,14,-.1],lgolem:[0,-90,24,0],drake:[24,-50,15,-.1],merman:[4,-66,14,-.1],crab:[0,-35,16,0],jelly:[0,-56,16,0],siren:[2,-66,14,-.1]};
function xmHat(x,y,w,a,t){const k=w/24,sw=Math.sin(t/500)*1.4;g.save();g.translate(x,y);g.rotate(a);g.scale(k,k);g.lineJoin='round';
 g.beginPath();g.moveTo(-11,-2);g.bezierCurveTo(-9,-14,-1,-19,6,-15);g.bezierCurveTo(11,-12,12,-6,11,-2);g.closePath();hS('#d6343a',-11,-19,11,-2,1.4/k);
 g.beginPath();g.moveTo(-5,-15.5);g.bezierCurveTo(-12,-18,-19+sw,-12,-21+sw,-3);g.lineTo(-17+sw,-3);g.bezierCurveTo(-15,-9,-10,-13,-3,-12);g.closePath();hS('#c42c34',-21,-18,-3,-3,1.4/k);
 cP(-13,-5,26,7,3.5);hS('#f8f8f4',-13,-5,13,2,1.4/k);g.beginPath();g.arc(-19+sw,-2,3.8,0,7);hS('#ffffff',-23,-6,-15,2,1.4/k);g.restore()}
function xmMobHat(T,t){const A=XHAT[T.dv||T.d];if(A)xmHat(A[0],A[1],A[2],A[3],t)}

/* ---------- boss: Giant Snowman (มนุษย์หิมะยักษ์) ---------- */
function xmSnowBall(x,y,r){g.beginPath();g.arc(x,y,r,0,7);const gr=g.createRadialGradient(x-r*.35,y-r*.4,r*.1,x,y,r*1.05);gr.addColorStop(0,'#ffffff');gr.addColorStop(.6,'#e6eef8');gr.addColorStop(1,'#9fb4cf');g.fillStyle=gr;g.fill();g.lineWidth=2.2;g.strokeStyle='rgba(40,50,80,.85)';g.stroke()}
function nSnowman(t,ph,s,T){const OLs='rgba(40,50,80,.9)',br=Math.sin(t/600)*1.5,at=T&&T._atk||0,arm=Math.sin(t/700)*.12;g.lineJoin='round';g.lineCap='round';
 /* back arm (branch) */
 g.save();g.translate(-30,-92+br);g.rotate(-2.4+arm-at*.6);g.strokeStyle='#4a2e1a';g.lineWidth=5;g.beginPath();g.moveTo(0,0);g.lineTo(0,-46);g.moveTo(0,-26);g.lineTo(-10,-38);g.moveTo(0,-38);g.lineTo(8,-50);g.stroke();g.strokeStyle='#7a5230';g.lineWidth=2.6;g.stroke();g.fillStyle='#f4f8ff';el(0,-46,4,2.4);el(-10,-38,3,2);g.restore();
 /* body */
 g.fillStyle='rgba(150,180,220,.35)';el(0,-4,52,9);xmSnowBall(0,-40,46);xmSnowBall(0,-100+br*.5,34);
 for(const yy of[-112,-96,-80])if(yy>-118){g.beginPath();g.arc(4,yy+br*.5,3.4,0,7);g.fillStyle='#22283a';g.fill()}
 /* icicles under the belly ball + frost cracks */
 g.fillStyle='rgba(200,235,255,.95)';g.strokeStyle='rgba(60,120,190,.8)';g.lineWidth=1;for(const[x,l]of[[-30,10],[-18,14],[22,12],[34,8]]){g.beginPath();g.moveTo(x-3,-70+br*.5);g.lineTo(x,-70+l+br*.5);g.lineTo(x+3,-70+br*.5);g.closePath();g.fill();g.stroke()}
 g.strokeStyle='rgba(90,140,200,.55)';g.lineWidth=1.2;g.beginPath();g.moveTo(-28,-30);g.lineTo(-18,-24);g.lineTo(-20,-14);g.moveTo(24,-52);g.lineTo(30,-44);g.stroke();
 /* scarf */
 const sw=Math.sin(t/300)*3;g.beginPath();g.moveTo(-28,-128+br);g.quadraticCurveTo(0,-118+br,28,-128+br);g.lineTo(26,-120+br);g.quadraticCurveTo(0,-110+br,-26,-120+br);g.closePath();hS('#d6343a',-28,-130,28,-110,1.8);
 g.beginPath();g.moveTo(-20,-122+br);g.quadraticCurveTo(-30,-104,-40+sw,-92);g.lineTo(-30+sw,-88);g.quadraticCurveTo(-22,-100,-12,-118+br);g.closePath();hS('#c42c34',-40,-122,-12,-88,1.8);
 g.fillStyle='#ffffff';for(const yy of[-100,-94])g.fillRect(-35+sw*.6+(yy+100)*-.4,yy,9,2.4);
 /* head */
 xmSnowBall(0,-150+br,26);
 /* glowing ice eyes + coal brows */
 for(const ex of[-4,10]){if(GFX>0){g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.7+.2*Math.sin(t/200);g.drawImage(xmGlow('rgba(110,200,255,.95)'),ex-9,-163+br,18,18);g.restore()}g.beginPath();g.ellipse(ex,-154+br,3.4,4.2,0,0,7);g.fillStyle='#1a3a6a';g.fill();g.fillStyle='#bff0ff';el(ex+.6,-155+br,1.7,2.3)}
 g.strokeStyle='#22283a';g.lineWidth=3;g.beginPath();g.moveTo(-9,-163+br);g.lineTo(0,-159+br);g.moveTo(15,-163+br);g.lineTo(6,-159+br);g.stroke();
 /* carrot nose (points forward) */
 g.beginPath();g.moveTo(3,-150+br);g.lineTo(26,-145+br);g.lineTo(3,-144+br);g.closePath();hS('#ff8a1a',3,-150,26,-144,1.4);g.strokeStyle='rgba(120,60,10,.6)';g.lineWidth=.8;g.beginPath();g.moveTo(9,-149+br);g.lineTo(10,-145+br);g.moveTo(15,-148+br);g.lineTo(16,-145+br);g.stroke();
 /* coal grin */
 g.fillStyle='#22283a';for(let i=0;i<6;i++){const a=.5+i*.42;g.beginPath();g.arc(4+Math.cos(a)*12,-148+br+Math.sin(a)*8,1.8,0,7);g.fill()}
 /* tattered top hat with holly */
 g.save();g.translate(2,-172+br);g.rotate(-.12);cP(-24,-2,48,7,3);hS('#2a2a3a',-24,-2,24,5,1.8);cP(-16,-34,32,33,3);hS('#33334a',-16,-34,16,-1,1.8);cP(-16,-12,32,7,1);hS('#d6343a',-16,-12,16,-5,1.2);
 g.fillStyle='#2f9a58';for(const s of[-1,1]){g.beginPath();g.ellipse(8+s*4,-10,5,2.4,s*.6,0,7);g.fill()}g.fillStyle='#e8202a';for(const[x,y]of[[7,-9],[10,-7],[9.6,-11]]){g.beginPath();g.arc(x,y,1.8,0,7);g.fill()}
 g.fillStyle='#f6faff';el(-6,-35,12,3.4);el(8,-36,7,2.6);g.restore();
 /* front arm: giant candy-cane club */
 g.save();g.translate(30,-96+br);g.rotate(-.55+arm*1.4+at*1.6);g.strokeStyle='#4a2e1a';g.lineWidth=5;g.beginPath();g.moveTo(0,0);g.lineTo(22,-14);g.moveTo(12,-8);g.lineTo(16,-20);g.stroke();g.strokeStyle='#7a5230';g.lineWidth=2.6;g.stroke();
 g.translate(24,-15);g.rotate(.8);g.lineWidth=9;g.strokeStyle=OLs;g.beginPath();g.moveTo(0,22);g.lineTo(0,-34);g.arc(-11,-34,11,0,Math.PI,true);g.stroke();g.lineWidth=6.6;g.strokeStyle='#ffffff';g.stroke();g.save();g.lineCap='butt';g.setLineDash([4,5]);g.lineDashOffset=0;g.strokeStyle='#e8202a';g.stroke();g.restore();g.restore();
 /* frost aura sparkles */
 if(GFX>0){g.fillStyle='#ffffff';for(let i=0;i<8;i++){const p=((t/1800)+i/8)%1,a=i*.8;g.globalAlpha=Math.sin(p*Math.PI)*.9;spark(Math.cos(a)*(40+p*20),-60-p*110+Math.sin(a)*14,2.4,'#e8f6ff')}g.globalAlpha=1}}
NMOB.snowman=nSnowman;
/* ---------- event item icons (48x48 space, centre 24,24) ---------- */
function xmIcon(k,t){t=t||0;g.save();g.lineJoin='round';g.lineCap='round';
 if(k==='nyfw'){g.translate(24,26);g.rotate(-.5);cP(-7,-15,14,30,3);hS('#e5484d',-7,-15,7,15,1.4);g.fillStyle='#ffd84a';g.fillRect(-7,-9,14,3);g.fillRect(-7,6,14,3);
  g.strokeStyle='#6a4a2a';g.lineWidth=2;g.beginPath();g.moveTo(0,-15);g.quadraticCurveTo(4,-20,2,-24);g.stroke();spark(2,-25,4,'#ffd84a')}
 else if(k==='nyxp'){g.translate(24,24);g.rotate(-.12);cP(-18,-11,36,22,4);hS('#ffd36a',-18,-11,18,11,1.4);g.fillStyle='#7a4a00';g.font='bold 15px sans-serif';g.textAlign='center';g.fillText('x2',0,5);spark(13,-8,3,'#fff6c0')}
 else if(k==='sock'){g.translate(24,24);g.rotate(-.15);g.beginPath();g.moveTo(-7,-17);g.lineTo(7,-17);g.lineTo(7,4);g.quadraticCurveTo(16,6,16,13);g.quadraticCurveTo(15,19,6,19);g.lineTo(-3,19);g.quadraticCurveTo(-9,19,-8,10);g.closePath();hS('#d6343a',-8,-17,16,19,1.4);
  g.fillStyle='#2f9a58';g.fillRect(-7.4,-2,14.4,3);g.fillRect(-7.6,6,14.6,2.4);cP(-9,-22,18,7,3);hS('#f8f8f4',-9,-22,9,-15,1.2);g.fillStyle='#ffd84a';spark(9,13,3,'#ffd84a')}
 else if(k==='cane'){g.translate(24,24);g.rotate(.35);g.lineWidth=7;g.strokeStyle=OL;g.beginPath();g.moveTo(0,18);g.lineTo(0,-8);g.arc(-7,-8,7,0,Math.PI,true);g.stroke();g.lineWidth=5;g.strokeStyle='#fff';g.stroke();g.lineCap='butt';g.setLineDash([3,3.4]);g.strokeStyle='#e8202a';g.stroke();g.setLineDash([]);g.fillStyle='#2f9a58';g.beginPath();g.ellipse(4,-2,5,2.2,.6,0,7);g.ellipse(-2,-1,5,2.2,-.6,0,7);g.fill();g.fillStyle='#e8202a';g.beginPath();g.arc(1,0,2,0,7);g.fill()}
 else if(k==='bell'){g.translate(24,26);g.beginPath();g.moveTo(-13,8);g.quadraticCurveTo(-11,4,-10,-4);g.quadraticCurveTo(-9,-16,0,-16);g.quadraticCurveTo(9,-16,10,-4);g.quadraticCurveTo(11,4,13,8);g.closePath();hS('#ffd84a',-13,-16,13,8,1.4);g.beginPath();g.arc(0,10,3,0,7);hS('#c88a10',-3,7,3,13,1);cP(-14,6,28,4,2);hS('#e8b830',-14,6,14,10,1.2);g.fillStyle='#d6343a';g.beginPath();g.moveTo(0,-16);g.bezierCurveTo(-8,-24,-14,-18,-5,-15);g.moveTo(0,-16);g.bezierCurveTo(8,-24,14,-18,5,-15);g.fill();g.fillStyle='rgba(255,255,255,.6)';el(-5,-6,2,5)}
 else if(k==='globe'){g.translate(24,24);cP(-11,10,22,8,2);hS('#8a5a30',-11,10,11,18,1.2);g.beginPath();g.arc(0,-2,14,0,7);const gr=g.createRadialGradient(-4,-7,1,0,-2,14);gr.addColorStop(0,'#ffffff');gr.addColorStop(.5,'#cfe9ff');gr.addColorStop(1,'#7ab0e0');g.fillStyle=gr;g.fill();g.lineWidth=1.4;g.strokeStyle=OL;g.stroke();
  g.fillStyle='#2f7a45';g.beginPath();g.moveTo(0,-11);g.lineTo(6,4);g.lineTo(-6,4);g.closePath();g.fill();g.fillStyle='#ffd84a';spark(0,-12,2.6,'#ffd84a');g.fillStyle='#fff';for(let i=0;i<7;i++)el(Math.sin(i*2.1+t/500)*9,-8+((i*5+t/80)%16),1,1);g.fillStyle='rgba(255,255,255,.7)';el(-6,-9,3,1.6)}
 else if(k==='beard'||k==='nose'){g.translate(24,24);g.scale(1.2,1.2);g.translate(-2,40);g.beginPath();g.arc(0,-45,12.5,0,7);hS('#ffdcc0',-12,-57,12,-33,1.1);g.fillStyle='#6a4a3a';g.beginPath();g.arc(0,-46,12.6,Math.PI*1.05,Math.PI*1.95);g.fill();g.fillStyle='#2a1d1a';el(-.8,-41,1.2,1.6);el(5.2,-41,1.2,1.6);xmFace(k==='beard'?'sb':'rn',t)}
 else if(k==='gift_r')xmGift(24,40,26,20,'#d6343a','#ffd84a');else if(k==='gift_b')xmGift(24,40,28,22,'#3d7bff','#f2f2f2');else if(k==='gift_g'){g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.6;g.drawImage(xmGlow('rgba(255,210,90,.9)'),0,0,48,48);g.restore();xmGift(24,41,30,23,'#e8b830','#d6343a','#ffd84a')}
 g.restore()}

/* tree: static body cached per resolution, lights + star drawn live */
let XTC=null;const XTK=.85;
function xmTreeBody(){const OLt='rgba(14,34,22,.95)';g.lineJoin='round';g.lineCap='round';
 g.fillStyle='rgba(0,0,0,.25)';g.beginPath();g.ellipse(0,5,76,17,0,0,7);g.fill();
 g.fillStyle='#f2f7ff';g.beginPath();g.ellipse(0,1,68,14,0,0,7);g.fill();g.fillStyle='rgba(160,190,225,.55)';g.beginPath();g.ellipse(3,4,64,9,0,0,Math.PI);g.fill();
 cP(-9,-34,18,36,3);hS('#6b4423',-9,-34,9,0,1.6);
 XTI.forEach(([by,w,h],ti)=>{const n=5-(ti>>1);g.beginPath();g.moveTo(0,by-h);g.quadraticCurveTo(w*.38,by-h*.5,w,by);
  for(let i=0;i<n;i++){const x1=w-(i+1)*2*w/n,xm=w-(i+.5)*2*w/n;g.quadraticCurveTo(xm,by+8,x1,by)}
  g.quadraticCurveTo(-w*.38,by-h*.5,0,by-h);g.closePath();const gr=g.createLinearGradient(-w,by-h,w*.6,by);gr.addColorStop(0,'#4fae68');gr.addColorStop(.45,'#2a7a45');gr.addColorStop(1,'#16492b');g.fillStyle=gr;g.fill();g.lineWidth=2;g.strokeStyle=OLt;g.stroke();
  g.save();g.clip();g.strokeStyle='rgba(10,40,20,.35)';g.lineWidth=1.3;for(let i=0;i<7;i++){const q=(i+.5)/7,xx=-w+q*2*w;g.beginPath();g.moveTo(xx*.3,by-h*.75);g.lineTo(xx*.9,by-3);g.stroke()}
  g.fillStyle='rgba(200,255,210,.16)';g.beginPath();g.moveTo(0,by-h);g.quadraticCurveTo(-w*.38,by-h*.5,-w,by);g.lineTo(-w*.55,by);g.quadraticCurveTo(-w*.15,by-h*.5,0,by-h);g.fill();g.restore();
  g.fillStyle='#f6faff';for(let i=0;i<n;i++){const xm=w-(i+.5)*2*w/n;if(xmHash(ti,i)<.75){g.beginPath();g.ellipse(xm,by+2.5,w/n*.72,3.4,0,Math.PI,0);g.fill()}}
  g.beginPath();g.ellipse(-w*.18,by-h*.62,w*.24,3,-.5,0,7);g.fill();
  g.strokeStyle='#e8c040';g.lineWidth=2;g.setLineDash([.5,3.2]);g.beginPath();g.moveTo(-w*.72,by-h*.42);g.quadraticCurveTo(0,by-h*.12,w*.82,by-h*.3);g.stroke();g.setLineDash([])});
 for(const[ox,oy,c]of XORN){g.strokeStyle='rgba(60,50,40,.7)';g.lineWidth=.8;g.beginPath();g.moveTo(ox,oy-6.5);g.lineTo(ox,oy-4);g.stroke();g.beginPath();g.arc(ox,oy,4.3,0,7);const gr=g.createRadialGradient(ox-1.6,oy-1.6,.5,ox,oy,4.6);gr.addColorStop(0,'#ffffff');gr.addColorStop(.35,c);gr.addColorStop(1,shd(c,-.45));g.fillStyle=gr;g.fill();g.lineWidth=1;g.strokeStyle=OLt;g.stroke();g.fillStyle='#c8a050';g.fillRect(ox-1.4,oy-6,2.8,2)}
 for(const[gx,gy,w,h,c,rb,l]of[[-52,10,24,18,'#d6343a','#ffd84a'],[-26,18,20,15,'#3d7bff','#ffffff'],[34,16,26,20,'#2f9a58','#d6343a'],[58,6,18,14,'#f2f2f2','#d6343a'],[6,24,22,13,'#8a5ad8','#ffd84a'],[-60,-8,16,12,'#ffd84a','#3d7bff']])xmGift(gx,gy,w,h,c,rb,l)}
function xmTree(x,y,t,dk){const S=Math.min(3,Math.max(1,DPR*Z*XTK));if(!XTC||XTC.S!==S){const W=170,H=240,c=document.createElement('canvas');c.width=Math.ceil(W*S);c.height=Math.ceil(H*S);const q=c.getContext('2d'),og=g;g=q;q.setTransform(S,0,0,S,85*S,205*S);try{xmTreeBody()}catch(e){}g=og;XTC={c,S}}
 g.drawImage(XTC.c,x-85*XTK,y-205*XTK,170*XTK,240*XTK);
 g.save();g.translate(x,y);g.scale(XTK,XTK);
 XLP.forEach(([lx,ly],i)=>{const tw=.55+.45*Math.sin(t/260+i*1.9),c=XLC[i%5];if(GFX>0){g.save();g.globalCompositeOperation='lighter';g.globalAlpha=(.25+.55*dk)*tw;g.drawImage(xmGlow(c),lx-10-dk*6,ly-10-dk*6,20+dk*12,20+dk*12);g.restore()}g.fillStyle=c;g.globalAlpha=.55+.45*tw;el(lx,ly,2,2.4);g.globalAlpha=1;g.fillStyle='rgba(255,255,255,.85)';el(lx-.5,ly-.7,.7,.7)});
 const sy=-172;if(GFX>0){g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.55+.35*dk+.1*Math.sin(t/300);g.drawImage(xmGlow('rgba(255,220,110,.9)'),-34,sy-34,68,68);g.translate(0,sy);g.rotate(t/2400);g.fillStyle='rgba(255,236,160,.35)';for(let i=0;i<8;i++){g.rotate(Math.PI/4);g.beginPath();g.moveTo(-2,0);g.lineTo(0,-30-(i%2)*8);g.lineTo(2,0);g.fill()}g.restore()}
 xmStar(0,sy,13,5.6,5);const sg=g.createLinearGradient(-10,sy-12,10,sy+10);sg.addColorStop(0,'#fff8c8');sg.addColorStop(.5,'#ffd44a');sg.addColorStop(1,'#d08a10');g.fillStyle=sg;g.fill();g.lineWidth=1.6;g.strokeStyle='#7a4a08';g.stroke();g.fillStyle='rgba(255,255,255,.8)';el(-3,sy-4,2.4,1.4);g.restore()}
/* dusk: bulbs + star shine through the night tint (inside tpOver's 'lighter' pass) */
function xmTreeNight(t,dk){if(!TOWN||!XMA)return;const k=XTK,X=TOWN.x,Y=TOWN.y;XLP.forEach(([lx,ly],i)=>{const tw=.55+.45*Math.sin(t/260+i*1.9),r=(10+8*tw)*k;g.globalAlpha=.75*dk*tw;g.drawImage(xmGlow(XLC[i%5]),X+lx*k-r,Y+ly*k-r,r*2,r*2)});
 g.globalAlpha=.8*dk;g.drawImage(xmGlow('rgba(255,215,110,1)'),X-46,Y-172*k-46,92,92);g.globalAlpha=.35*dk;g.drawImage(xmGlow('rgba(255,190,120,1)'),X-110,Y-80*k-110,220,220);g.globalAlpha=1}
/* snow on the ground of Lumina Field: one frost tint + patches batched into two paths */
let PATX=null;function xmPatX(){if(PATX)return PATX;const c=document.createElement('canvas');c.width=c.height=256;const q=c.getContext('2d');q.fillStyle=PAT.field;q.fillRect(0,0,256,256);q.fillStyle='rgba(236,244,255,.34)';q.fillRect(0,0,256,256);return PATX=q.createPattern(c,'repeat')}
function xmGround(t){if(!xmSnowOn())return;const x0=cam.x-W/Z/2-80,y0=cam.y-H/Z/2-80,x1=cam.x+W/Z/2+80,y1=cam.y+H/Z/2+80;
 const C=110,P=[];
 for(let cx=Math.floor(x0/C);cx<=x1/C;cx++)for(let cy=Math.floor(y0/C);cy<=y1/C;cy++){const h=xmHash(cx,cy);if(h>.72)continue;P.push([cx*C+xmHash(cy,cx)*C,cy*C+xmHash(cx+7,cy)*C,.6+h*1.3])}
 g.fillStyle='rgba(250,252,255,.92)';g.beginPath();for(const[px,py,s]of P){g.moveTo(px+28*s,py);g.ellipse(px,py,28*s,9*s,0,0,7);g.moveTo(px+34*s,py+4*s);g.ellipse(px+16*s,py+4*s,18*s,6*s,0,0,7);g.moveTo(px,py+3*s);g.ellipse(px-14*s,py+3*s,14*s,5*s,0,0,7)}g.fill();
 g.fillStyle='rgba(165,195,230,.4)';g.beginPath();for(const[px,py,s]of P){g.moveTo(px+3+26*s,py+5*s);g.ellipse(px+3,py+5*s,26*s,4*s,0,0,Math.PI)}g.fill()}
function xmDecoSnow(k){if(!xmSnowOn())return;g.fillStyle='#f6faff';if(k==='tree'){el(-9,-80,13,5);el(4,-81,8,4);el(12,-76,9,4);el(-22,-69,6,3.2);el(24,-66,5,2.8);g.fillStyle='rgba(170,200,230,.55)';el(-8,-77.5,10,1.4);el(12,-74,7,1.2)}else if(k==='bush'){g.beginPath();g.ellipse(0,-20,9,3.4,0,Math.PI,0);g.ellipse(-9,-15,6,2.6,-.3,Math.PI,0);g.fill()}}

/* ---------- Santa NPC ---------- */
CJ.santa={b:'#c8343a',b2:'#8a1a22',tr:'#f4f4f4',lg:'#8a1a22',bt:'#2a1a12',sl:'#c8343a'};
NPCL.santa=['โฮ่ โฮ่ โฮ่! สุขสันต์วันคริสต์มาส!','เอาถุงเท้ามาแลกของขวัญสิ','เด็กดีได้ของขวัญนะ','มนุษย์หิมะยักษ์ซ่อนกระดิ่งทองไว้นะ'];
HVS.push('xsanta','xantler','xelf');MVS.push('sb','rn');EVS.push('wf');

/* ---------- items ---------- */
Object.assign(IT,{
 xsock:{n:'ถุงเท้าคริสต์มาส',k:'etc',ic:'xm',xi:'sock',c:'#d6343a',w:0,s:1,d:'ของอีเวนต์คริสต์มาส · ดรอปจากมอนทุกตัวช่วงอีเวนต์ เอาไปแลกของกับซานต้าลูมินาที่ด่านพัก'},
 xbell:{n:'กระดิ่งทองคำ',k:'etc',ic:'xm',xi:'bell',c:'#ffd84a',w:0,s:1,d:'ของอีเวนต์คริสต์มาส · ได้จากมนุษย์หิมะยักษ์ ใช้แลกของหายากกับซานต้า'},
 xcane:{n:'ลูกกวาดไม้เท้า',k:'use',ic:'xm',xi:'cane',c:'#e8202a',w:2,s:1,d:'ฟื้น HP และ SP 15% ของค่าสูงสุด'},
 xglobe:{n:'ลูกแก้วหิมะ',k:'etc',ic:'xm',xi:'globe',c:'#cfe9ff',w:1,s:5000,d:'ของที่ระลึกคริสต์มาส 2026 · ขายร้านได้ 5,000 z'},
 xgift_r:{n:'กล่องของขวัญแดง',k:'use',ic:'xm',xi:'gift_r',c:'#d6343a',w:3,s:1,d:'เปิดสุ่มรับ ยา ลูกกวาด ถุงเท้า หรือเงิน'},
 xgift_b:{n:'กล่องของขวัญฟ้า',k:'use',ic:'xm',xi:'gift_b',c:'#3d7bff',w:3,s:1,d:'เปิดสุ่มรับ ผลึกช่างตี การ์ด ยา หรือถุงเท้า'},
 xgift_g:{n:'กล่องของขวัญทอง',k:'use',ic:'xm',xi:'gift_g',c:'#e8b830',w:3,s:1,d:'เปิดสุ่มรับชุดคริสต์มาสที่ยังไม่มี · ลุ้นปีกเกล็ดหิมะ 4%'},
 xc_santa:{n:'หมวกซานต้า',k:'eq',sl:'head',ic:'cap',hv:'xsanta',c:'#d6343a',def:2,mdef:2,luk:1,cs:0,w:8,s:1,d:'ชุดคริสต์มาส 2026'},
 xc_antler:{n:'ที่คาดเขากวาง',k:'eq',sl:'head',ic:'cap',hv:'xantler',c:'#a8743a',def:2,agi:1,cs:0,w:6,s:1,d:'ชุดคริสต์มาส 2026 · มีกระดิ่งเล็ก ๆ ห้อยสองข้าง'},
 xc_elf:{n:'หมวกเอลฟ์',k:'eq',sl:'head',ic:'cap',hv:'xelf',c:'#2f9a58',def:2,dex:1,cs:0,w:6,s:1,d:'ชุดคริสต์มาส 2026 · ผู้ช่วยซานต้าตัวจริง'},
 xc_beard:{n:'เคราซานต้า',k:'eq',sl:'mouth',ic:'xm',xi:'beard',mv:'sb',c:'#f4f4f4',vit:1,hp:50,cs:0,w:2,s:1,d:'ชุดคริสต์มาส 2026 · ใส่คู่หมวกซานต้าแล้วเหมือนตัวจริง'},
 xc_nose:{n:'จมูกรูดอล์ฟ',k:'eq',sl:'mouth',ic:'xm',xi:'nose',mv:'rn',c:'#e8202a',luk:2,cs:0,w:1,s:1,d:'ชุดคริสต์มาส 2026 · เรืองแสงสีแดงในที่มืด'},
 xc_frost:{n:'ปีกเกล็ดหิมะ',k:'eq',sl:'eye',ic:'pwing',ev:'wf',c:'#bfe8ff',str:1,agi:1,vit:1,int:1,dex:1,luk:1,mdef:5,flee:3,cs:0,w:20,s:1,d:'ปีกผลึกน้ำแข็งจากอีเวนต์คริสต์มาส 2026 · ใส่แล้วตัวลอย'}});
const XCOS=['xc_santa','xc_antler','xc_elf','xc_beard','xc_nose'];
const XMR=[['xcane',5,[['xsock',10]],0],['xgift_r',1,[['xsock',30]],0],['xgift_b',1,[['xsock',80]],0],['xc_santa',1,[['xsock',150]],0],['xc_antler',1,[['xsock',150]],0],['xc_elf',1,[['xsock',150]],0],['xc_beard',1,[['xsock',120]],0],['xc_nose',1,[['xsock',120]],0],['xgift_g',1,[['xsock',200],['xbell',2]],0],['xc_frost',1,[['xsock',600],['xbell',5]],0],['xglobe',1,[['xbell',1]],0]];
for(const r of XMR){r[4]='xmas';r[5]='field'}
function santaUI(n,msg){const sk=crHave('xsock'),bl=crHave('xbell');
 openDlg(n?n.n:'ซานต้าลูมินา',`<p style="margin:0 0 6px">"โฮ่ โฮ่ โฮ่! เก็บถุงเท้าจากมอนมาแลกของขวัญกับซานต้าสิ ส่วนกระดิ่งทองคำต้องไปเอาจากมนุษย์หิมะยักษ์นะ"</p>${msg?`<p class="gold">${esc(msg)}</p>`:''}
<div class="kbank"><div><small>ถุงเท้าคริสต์มาส</small><b>🧦 ${sk}</b></div><div><small>กระดิ่งทองคำ</small><b>🔔 ${bl}</b></div></div>`+
 (XMA?XMR.map((r,i)=>{const[id,q,mats]=r,ok=crCan(r);return`<div class="crR"><img src="${iconURL(id)}" alt=""><div style="min-width:0"><div class="nm">${esc(IT[id].n)}${q>1?' x'+q:''}</div><div>${mats.map(([m,k])=>{const h=crHave(m);return`<span class="crM${h>=k?'':' no'}"><img src="${iconURL(m)}" alt="">${esc(IT[m].n)} <b>${Math.min(h,k)}/${k}</b></span>`}).join('')}</div><small>${esc(IT[id].d||'')}</small></div><button class="crB" data-xmr="${i}" ${ok?'':'disabled'}>${ok?'แลก':'ขาดของ'}</button></div>`}).join(''):'<p class="note">อีเวนต์จบแล้ว ไว้เจอกันปีหน้านะ!</p>')+
 `<p class="note" style="margin:4px 0 0">ถุงเท้าดรอปจากมอนทุกตัวช่วง 11 ธ.ค. – 7 ม.ค. · มนุษย์หิมะยักษ์โผล่ที่ทุ่งลูมินาเป็นระยะ ทุกคนที่ช่วยตีได้รางวัล</p>`,n,'craft')}
function santaDo(i){if(!dlgNpc||dlgNpc.k!=='santa'||!XMA)return;const r=XMR[i];if(!r||!crCan(r))return;const[id,q,mats]=r;
 for(const[m,n]of mats){let left=n;for(const x of[...me.inv])if(x.id===m&&left>0){const t=Math.min(left,x.q);delItem(x,t);left-=t}}
 addItem(id,q);sfx('buff');logAdd(`<span class="j">แลก ${esc(IT[id].n)}${q>1?' x'+q:''} กับซานต้าแล้ว</span>`);renderBar();save(true);santaUI(dlgNpc,`ได้ ${IT[id].n}${q>1?' x'+q:''} แล้ว!`)}
function xmOpen(id){const r=R();let got='';const add=(k,q)=>{addItem(k,q);got=IT[k].n+(q>1?' x'+q:'')};
 if(id==='xgift_r'){if(r<.35)add('orange',5);else if(r<.55)add('blue',3);else if(r<.8)add('xsock',5+(R()*11|0));else if(r<.95)add('xcane',3);else{const z=3000+(R()*5001|0);me.z+=z;got=z.toLocaleString()+' z'}}
 else if(id==='xgift_b'){if(r<.15)add('smithc',1);else if(r<.4){const cs=Object.keys(IT).filter(k=>IT[k].k==='card'&&(IT[k].s||0)<=800);add(cs[R()*cs.length|0],1)}else if(r<.65)add('orange',15);else if(r<.85)add('xsock',20+(R()*21|0));else add('xgift_r',2)}
 else{const C=XCOS.filter(k=>!me.inv.some(x=>x.id===k)&&!Object.values(me.eq||{}).some(x=>x&&(x.id===k||x===k)));if(r<.04)add('xc_frost',1);else if(r<.64&&C.length)add(C[R()*C.length|0],1);else add('xsock',80+(R()*71|0))}
 toast('เปิดกล่องได้ '+got);logAdd(`<span class="j">${esc(IT[id].n)}: ${esc(got)}</span>`);sfx('buff')}

/* ---------- drops + the Giant Snowman boss ---------- */
const XBT=MT.length;MT.push({n:'มนุษย์หิมะยักษ์',lv:45,hp:120000,atk:130,exp:6000,jx:4500,sp:55,ag:0,d:'snowman',r:46,h:262,sc:1.3,boss:1,xm:1,el:'w',sz:'l',rc:'formless',cr:10,dr:[],mvp:[['xbell',1],['xgift_g',.15]]});
const XBP=[[2350,1250],[900,1150],[1250,2350],[2300,2250]],XBFIRST=180000,XBRE=2400000;let XBA=0;

