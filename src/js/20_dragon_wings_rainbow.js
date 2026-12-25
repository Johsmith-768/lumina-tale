/* ===== v0.9.24: Ancient Dragon world boss redesign — obsidian body with lava cracks, tattered wings, horn crown; one outer outline only (silhouette pass), cached as mob sprite frames; rage (<30% HP) bakes gold cracks ===== */
let ANOL=0,ANOG=0;function nAncient(t,ph,s,T){const rage=!!ANCRG,U=ph;const F=(c,a,b,d,e)=>shade(c,a,b,d,e,ANOL?0:1.1),GL=(...a)=>{if(!ANOG&&GFX>0)cGlow(...a)},SB=(c,b)=>{if(!ANOG){g.shadowColor=c;g.shadowBlur=b}};const B='#4a3d46',BD='#2a2028',BL='#5e463e',CR=rage?'#ffd040':'#ff6a1a',CRg=rage?'255,200,60':'255,110,30',HN='#e6dac0',HD='#9a8a70',wf=Math.sin(U),br=.5,run=U;
 const crack=(pts,w)=>{g.save();g.strokeStyle=CR;g.lineWidth=w||1.1;SB(CR,6+br*6);g.globalAlpha=.65+.35*br;g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.stroke();g.restore()};
 const wing=(far)=>{g.save();g.translate(far?2:-3,-31);if(far){g.scale(.82,.82)}g.rotate(-.42+wf*.14+(far?.22:0));g.scale(1.15,1.15);const M=far?'#1c1014':'#2c1418',BN=far?'#2a2026':B;
  const tips=[[-46,-40],[-54,-18],[-46,2]];g.beginPath();g.moveTo(0,0);g.lineTo(-14,-34);g.lineTo(-6,-46);
  g.lineTo(-24,-44);g.lineTo(tips[0][0],tips[0][1]);g.lineTo(-38,-34);g.lineTo(-44,-30);g.lineTo(tips[1][0],tips[1][1]);g.lineTo(-44,-14);g.lineTo(-46,-8);g.lineTo(tips[2][0],tips[2][1]);g.lineTo(-34,-2);g.lineTo(-30,4);g.lineTo(-20,0);g.lineTo(-14,6);g.lineTo(-6,2);g.closePath();
  const gr=g.createLinearGradient(-50,-40,0,0);gr.addColorStop(0,M);gr.addColorStop(1,far?'#160c10':'#3a1a1e');g.fillStyle=gr;g.fill();if(!ANOL){g.strokeStyle=OL;g.lineWidth=1.2;g.stroke()}
  g.save();g.strokeStyle=CR;g.globalAlpha=.55+.3*br;SB(CR,5);g.lineWidth=.8;g.beginPath();g.moveTo(-24,-44);g.lineTo(-46,-40);g.lineTo(-38,-34);g.lineTo(-44,-30);g.lineTo(-54,-18);g.lineTo(-44,-14);g.lineTo(-46,-8);g.lineTo(-46,2);g.lineTo(-34,-2);g.stroke();g.restore();
  g.fillStyle='rgba(0,0,0,.55)';for(const[x,y,r]of[[-30,-24,2.2],[-38,-6,1.6],[-20,-12,1.4]]){g.beginPath();g.arc(x,y,r,0,7);g.fill()}
  g.strokeStyle=BN;g.lineWidth=3;g.lineCap='round';g.beginPath();g.moveTo(0,0);g.lineTo(-14,-34);g.lineTo(-6,-46);g.stroke();g.lineWidth=1.8;for(const[x,y]of tips){g.beginPath();g.moveTo(-14,-34);g.lineTo(x,y);g.stroke()}
  g.beginPath();g.moveTo(-6,-46);g.lineTo(-4,-53);g.lineTo(-9,-47);g.closePath();g.fillStyle=HN;g.fill();g.restore()};
 const leg=(x,k,c,big)=>{const l=Math.sin(run+k)*2.4;g.beginPath();g.moveTo(x-5,-20);g.quadraticCurveTo(x-6+l*.3,-10,x-3+l*.5,-3);g.lineTo(x+4+l*.5,-3);g.quadraticCurveTo(x+5,-12,x+5,-20);g.closePath();F(c,x-6,-20,x+5,-3);
  g.beginPath();g.ellipse(x+1+l*.6,-2,6,2.6,0,0,7);F(BD,x-5,-4.6,x+7,0);for(const q of[-2.5,.8,4]){g.beginPath();g.moveTo(x+l*.6+q,-2.4);g.quadraticCurveTo(x+l*.6+q+2.6,-1.6,x+l*.6+q+3.4,1);g.lineTo(x+l*.6+q+1.2,-.6);g.closePath();g.fillStyle=HN;g.fill();if(!ANOL){g.strokeStyle=OL;g.lineWidth=.6;g.stroke()}}
  if(big)crack([[x-2,-17],[x,-12],[x-1,-8]],.8)};
 /* heat on the ground + embers */
 {GL(4,-2,46,rage?'255,80,30':'255,90,20',.22+.1*br)}
 wing(1);wing(0);leg(-14,0,BD);leg(10,Math.PI,BD);
 /* tail */const tw=Math.sin(U+1)*3;g.beginPath();g.moveTo(-16,-28);g.quadraticCurveTo(-36,-30+tw*.3,-48,-14+tw);g.quadraticCurveTo(-54,-6+tw,-60,-8+tw*1.2);g.quadraticCurveTo(-52,-2+tw,-44,-6+tw);g.quadraticCurveTo(-32,-12,-16,-14);g.closePath();F(B,-60,-30,-16,-2);
 crack([[-22,-22],[-32,-20],[-40,-14+tw*.6]],.8);for(const[x,y,h]of[[-26,-27,5],[-35,-24,4.4],[-43,-18,3.8]]){g.beginPath();g.moveTo(x-2,y+tw*.2*(x<-30?1:0));g.lineTo(x-1,y-h);g.lineTo(x+2,y);g.closePath();F(HN,x-2,y-h,x+2,y)}
 g.beginPath();g.moveTo(-60,-8+tw*1.2);g.lineTo(-70,-16+tw*1.3);g.lineTo(-66,-6+tw*1.2);g.lineTo(-72,-2+tw*1.2);g.lineTo(-58,-3+tw);g.closePath();F(HN,-72,-16+tw,-58,-2+tw);
 /* body */g.save();g.translate(-2,-23);g.rotate(-.1);g.beginPath();g.ellipse(0,0,21,12.5,0,0,7);F(B,-21,-12.5,21,12.5);g.save();g.beginPath();g.ellipse(0,0,21,12.5,0,0,7);g.clip();
  g.fillStyle=BL;g.beginPath();g.ellipse(5,9,15,5.6,0,0,7);g.fill();g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=.7;for(const x of[-4,1,6,11]){g.beginPath();g.moveTo(x,4);g.lineTo(x+1,13);g.stroke()}
  g.fillStyle='rgba(255,255,255,.06)';for(let r=0;r<3;r++)for(let c=-4;c<5;c++){g.beginPath();g.arc(c*4.6+(r%2)*2.3,-8+r*4.4,2.2,Math.PI,0);g.fill()}g.restore();
  g.strokeStyle='rgba(255,200,170,.25)';g.lineWidth=1.4;g.beginPath();g.ellipse(0,0,19.5,11,0,3.5,5.9);g.stroke();crack([[-14,-4],[-8,-1],[-4,-6],[2,-3]],1.1);crack([[-10,6],[-5,3],[0,5]],.9);
  g.restore();
 /* chest core */GL(12,-18,10+br*4,CRg,.55+.25*br);g.save();g.beginPath();g.moveTo(9,-22);g.lineTo(14,-23);g.lineTo(16,-17);g.lineTo(12,-14);g.lineTo(8,-17);g.closePath();g.fillStyle=CR;SB(CR,10);g.fill();g.restore();
 /* spine */for(let i=0;i<7;i++){const x=-18+i*4.4,y=-33.5+Math.abs(i-3.5)*.9,h=4+(i>2&&i<6?4:1.5);g.beginPath();g.moveTo(x-2.4,y+2);g.lineTo(x-.8,y-h);g.lineTo(x+2.4,y+2);g.closePath();F(HN,x-2.4,y-h,x+2.4,y+2)}
 if(ANOL){const ao=(x,y,r,a)=>{const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,'rgba(10,4,8,'+a+')');q.addColorStop(1,'rgba(10,4,8,0)');g.fillStyle=q;g.beginPath();g.arc(x,y,r,0,7);g.fill()};ao(-10,-17,8,.55);ao(13,-17,8,.55);ao(-14,-12,9,.35)}leg(-10,Math.PI,B,1);leg(13,0,B,1);if(ANOL){const q=g.createLinearGradient(0,-22,0,-12);q.addColorStop(0,'rgba(255,180,140,0)');q.addColorStop(1,'rgba(0,0,0,0)');}
 /* neck lowered forward */g.beginPath();g.moveTo(6,-32);g.quadraticCurveTo(16,-38,26,-34);g.lineTo(30,-24);g.quadraticCurveTo(20,-24,14,-16);g.closePath();F(B,6,-38,30,-16);g.fillStyle=BL;g.beginPath();g.moveTo(14,-17);g.quadraticCurveTo(21,-25,29,-25);g.lineTo(29,-23.4);g.quadraticCurveTo(21,-23.6,15.6,-16);g.closePath();g.fill();crack([[12,-30],[18,-33],[22,-30]],.8);
 for(let i=0;i<3;i++){const x=10+i*5,y=-35-i*.8;g.beginPath();g.moveTo(x-1.6,y+1.6);g.lineTo(x-2,y-4.4);g.lineTo(x+2,y+1);g.closePath();F(HN,x-2,y-4.4,x+2,y+1.6)}
 if(ANOL){const q=g.createRadialGradient(24,-24,0,24,-24,9);q.addColorStop(0,'rgba(10,4,8,.5)');q.addColorStop(1,'rgba(10,4,8,0)');g.fillStyle=q;g.beginPath();g.arc(24,-24,9,0,7);g.fill()}
 /* head */const roar=rage?1:.5+.5*Math.max(0,Math.sin(U)),jaw=.18+roar*.28;g.save();g.translate(30,-31+Math.sin(U)*.6);g.rotate(.12);g.scale(1.35,1.35);
  /* horns (back) */for(const[x,y,L,H,c]of[[-7,-5,20,16,HD],[-3,-7,24,22,HN]]){g.beginPath();g.moveTo(x-1,y+2.5);g.quadraticCurveTo(x-8,y-4,x-L*.7,y-H*.55);g.quadraticCurveTo(x-L,y-H*.8,x-L*.92,y-H);g.quadraticCurveTo(x-L*.6,y-H*.5,x+4,y-1.5);g.closePath();F(c,x-L,y-H,x+4,y+2.5)}g.beginPath();g.moveTo(1,-8.6);g.lineTo(-1,-15);g.lineTo(4,-9);g.closePath();F(HN,-1,-15,4,-8.6);
  /* lower jaw */g.save();g.translate(1,3);g.rotate(jaw);g.beginPath();g.moveTo(-4,-1);g.lineTo(16,-1);g.lineTo(14,3.4);g.quadraticCurveTo(4,5,-3,3);g.closePath();F(BD,-4,-1,16,5);g.fillStyle='#f2ead2';for(const x of[3,7,11]){g.beginPath();g.moveTo(x-1,-1);g.lineTo(x,-3.6);g.lineTo(x+1,-1);g.closePath();g.fill()}g.restore();
  /* maw glow */g.save();g.beginPath();g.moveTo(-2,2);g.lineTo(15,1);g.lineTo(14,2+jaw*14);g.lineTo(-2,4+jaw*5);g.closePath();const mg=g.createLinearGradient(0,0,15,0);mg.addColorStop(0,'#ffeaa0');mg.addColorStop(1,CR);g.fillStyle=mg;SB(CR,10);g.fill();g.restore();
  /* skull */g.beginPath();g.moveTo(-8,-4);g.quadraticCurveTo(-4,-10,6,-8.4);g.lineTo(19,-3);g.lineTo(18,1.6);g.lineTo(-2,3);g.quadraticCurveTo(-9,2,-8,-4);g.closePath();F(B,-9,-10,19,3);
  g.fillStyle='#f2ead2';for(const x of[4,8,12,15.6]){g.beginPath();g.moveTo(x-1,1.4);g.lineTo(x,4.4);g.lineTo(x+1,1.2);g.closePath();g.fill()}
  g.beginPath();g.moveTo(-1,-7.6);g.quadraticCurveTo(5,-10.6,11,-6.4);g.lineTo(9,-5);g.quadraticCurveTo(4,-7.4,0,-5.6);g.closePath();F(BD,-1,-10.6,11,-5);
  GL(6,-4.6,7+br*3,rage?'255,60,40':'255,150,40',.85);g.beginPath();g.moveTo(3,-5.2);g.lineTo(9.6,-4.6);g.lineTo(4,-3.4);g.closePath();g.fillStyle=rage?'#ff4a2a':'#ffd040';g.fill();
  for(const[x,y]of[[-6,1],[-3,2.6],[1,3]]){g.beginPath();g.moveTo(x,y);g.lineTo(x-4,y+3);g.lineTo(x+1,y+1);g.closePath();F(HN,x-4,y,x+1,y+3)}
  g.beginPath();g.moveTo(17,-3.4);g.lineTo(19,-6.6);g.lineTo(18.6,-2.6);g.closePath();F(HN,17,-6.6,19,-2.6);g.fillStyle='#120808';g.beginPath();g.ellipse(16.4,-2.2,.9,.6,0,0,7);g.fill();
  crack([[-5,-3],[0,-1.6],[3,0]],.7);
    g.restore();
}
let ANCRG=0;
function ancRage(m){return!!m&&!m.dying&&m.hp<mxh(m)*.3}
NMOB.ancient=(t,ph,s,T)=>{const M=g.getTransform(),cv=g.canvas,ks=Math.hypot(M.a,M.b)||1;
 if(cv&&cv.width>0&&cv.width<=2400&&cv.height<=2400){const A=document.createElement('canvas');A.width=cv.width;A.height=cv.height;const og=g;let ok=0;try{g=A.getContext('2d');g.setTransform(M);g.lineJoin='round';ANOL=1;ANOG=1;nAncient(t,ph,s,T);ok=1}catch(e){}finally{g=og}
  if(ok){const ac=A.getContext('2d');ac.setTransform(1,0,0,1,0,0);ac.globalCompositeOperation='source-in';ac.fillStyle=OL;ac.fillRect(0,0,A.width,A.height);g.save();g.setTransform(1,0,0,1,0,0);const w=Math.max(1,1.15*ks);for(let k=0;k<12;k++){const a=k/12*6.283;g.drawImage(A,Math.cos(a)*w,Math.sin(a)*w)}g.restore()}}
 ANOL=1;ANOG=0;try{nAncient(t,ph,s,T)}finally{ANOL=0;ANOG=0}};
/* live effects over the cached sprite: breath cone, nostril smoke, embers, heat pulse */
function ancFx(m,T,t){if(GFX<=0||m.dying)return;const rage=ancRage(m),U=t/1000*5+(m.ph||0),sc=T.sc||1,CR=rage?'#ffd040':'#ff6a1a';g.save();g.translate(m.rx,m.ry);g.scale(sc*(m.f<0?-1:1),sc);
 const br=.5+.5*Math.sin(t/(rage?140:260));g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.18+.22*br;cGlow(4,-22,30,rage?'255,190,60':'255,110,30',.6);g.restore();
 const roar=rage?1:.5+.5*Math.max(0,Math.sin(U)),jaw=.18+roar*.28;g.save();g.translate(30,-31+Math.sin(U)*.6);g.rotate(.12);g.scale(1.35,1.35);
 const fb=rage?((t/900)%1):((t/1800)%1);if(fb<.5){const q=Math.min(1,fb/.25),L=10+q*40;g.save();g.translate(14,2+jaw*6);g.rotate(jaw*.6);const fg=g.createLinearGradient(0,0,L,0);fg.addColorStop(0,'rgba(255,250,210,.95)');fg.addColorStop(.35,'rgba(255,190,60,.9)');fg.addColorStop(1,'rgba(255,70,20,0)');g.fillStyle=fg;g.beginPath();g.moveTo(0,-1.5);for(let k=0;k<=8;k++){const x=L*k/8;g.lineTo(x,-1.5-x*.22-Math.sin(t/40+k)*1.4)}for(let k=8;k>=0;k--){const x=L*k/8;g.lineTo(x,1.5+x*.22+Math.sin(t/50+k)*1.4)}g.closePath();g.globalCompositeOperation='lighter';g.fill();g.restore()}
 else{for(let i=0;i<2;i++){const p=(t/900+i*.5)%1;g.globalAlpha=(1-p)*.5;g.fillStyle='#6a6060';g.beginPath();g.arc(19+p*6,-4-p*10,1.2+p*2.4,0,7);g.fill()}g.globalAlpha=1}
 if(rage){g.globalCompositeOperation='lighter';cGlow(6,-4.6,8,'255,60,40',.6+.3*br);g.globalCompositeOperation='source-over'}g.restore();
 for(let i=0;i<10;i++){const p=(t/1600+i/10)%1;g.globalAlpha=(1-p)*.9;g.fillStyle=i%3?CR:'#ffe9a0';g.fillRect(Math.sin(i*2.7+t/700)*34-1,-6-p*80,1.6,1.6)}g.globalAlpha=1;g.restore()}

function drawMobRaw(m,t,bodyOnly,extraOnly){const T=MT[m.t],hit=t-m.fl<150;if(!extraOnly){g.save();g.translate(m.rx+(hit?(R()-.5)*4:0),m.ry);{const bo=(T.bk||T.shd)?bOff(m,t):null;if(bo){g.globalAlpha*=bo[0];g.translate(0,bo[1])}}if(T.sc)g.scale(T.sc,T.sc);
 if(!MOB_NOSH){g.fillStyle='rgba(0,0,0,.22)';el(0,0,T.r*1.05,T.r*.35)}const lu=t-m.atkA<220?Math.sin((t-m.atkA)/220*Math.PI)*7:0;g.scale(m.f,1);g.translate(lu,0);const ph=t/1000*5+m.ph,s=Math.sin(ph);
 if(NMOB[T.dv||T.d]){NLIVE=t>0;NMOB[T.dv||T.d](t||ph*200,ph,s,T);NLIVE=1;if(XMA&&!T.boss)xmMobHat(T,t||ph*200)}
 else drawMob2(T,t,ph,s);
 g.restore()}if(bodyOnly)return;if(T.bk||T.core)bDecor(m,T,t);if(T.dv==='ancient')ancFx(m,T,t);
 if(m.st===1){g.fillStyle='rgba(170,225,255,.45)';g.strokeStyle='rgba(235,250,255,.9)';g.lineWidth=1.5;g.beginPath();if(g.roundRect)g.roundRect(m.rx-T.r-6,m.ry-(T.h||36)+4,T.r*2+12,(T.h||36),6);else g.rect(m.rx-T.r-6,m.ry-(T.h||36)+4,T.r*2+12,(T.h||36));g.fill();g.stroke();g.fillStyle='rgba(255,255,255,.6)';g.fillRect(m.rx-T.r,m.ry-(T.h||36)+8,4,(T.h||36)*.5)}
 else if(m.st===3){for(let i=0;i<3;i++){const p2=((t/900)+i/3)%1;g.fillStyle=`rgba(120,230,90,${.8*(1-p2)})`;el(m.rx+(i-1)*T.r*.6,m.ry-(T.h||36)*.5-p2*24,3.2,3.2)}}
 else if(m.st===2){g.strokeStyle='#8a6a3a';g.lineWidth=3;g.beginPath();g.ellipse(m.rx,m.ry,T.r+4,(T.r+4)*.38,0,0,7);g.stroke();g.fillStyle='#c9a640';for(let i=0;i<6;i++){const a=i/6*6.283;g.beginPath();g.moveTo(m.rx+Math.cos(a)*(T.r+4),m.ry+Math.sin(a)*(T.r+4)*.38);g.lineTo(m.rx+Math.cos(a)*(T.r+4),m.ry+Math.sin(a)*(T.r+4)*.38-8);g.lineTo(m.rx+Math.cos(a+.2)*(T.r+4),m.ry+Math.sin(a+.2)*(T.r+4)*.38);g.fill()}}
 const tg=me&&me.at===m.id;if(tg){g.strokeStyle='rgba(255,70,70,.85)';g.lineWidth=2;if(me.lk)g.setLineDash([6,5]);g.beginPath();g.ellipse(m.rx,m.ry,T.r+8,(T.r+8)*.38,0,0,7);g.stroke();g.setLineDash([]);if(me.lk){g.fillStyle='rgba(255,90,90,.9)';g.beginPath();const yy=m.ry-(T.h||36)-18+Math.sin(t/200)*2;g.moveTo(m.rx-6,yy-8);g.lineTo(m.rx+6,yy-8);g.lineTo(m.rx,yy);g.closePath();g.fill()}}
 if(m.brkU>t){g.font='13px sans-serif';g.textAlign='center';g.fillText('💥',m.rx-T.r,m.ry-T.r*2-4)}if(m.provU>t){g.fillStyle='#ff4a4a';g.font='600 14px Mitr';g.textAlign='center';g.fillText('!!',m.rx+T.r,m.ry-T.r*2-4)}
 if(m.sm)smnTag(m,t);
 const top=m.ry-(T.h||36)*(m.ex?1.22:1),MH=mxh(m);
 if(m.hp<MH||tg||T.boss||m.ex||T.un){const w=T.boss||T.un?90:m.ex?52:40;g.fillStyle='rgba(20,20,30,.75)';g.fillRect(m.rx-w/2-1,m.ry+8,w+2,6);g.fillStyle=T.un?`hsl(${(t/6)%360},90%,62%)`:T.boss?'#c34cff':m.ex?`rgb(${ERGB[T.el]||ERGB.n})`:'#f04a4a';g.fillRect(m.rx-w/2,m.ry+9,w*cl(m.hp/MH,0,1),4)}
 if(T.un)label(`🌈 ${T.n} · ${UAFN[uAff(m)]} Lv${T.lv}`,m.rx,top,`hsl(${(t/6)%360},100%,82%)`,12);else if(m.ex&&!T.boss){label(`${eName(m)} Lv${T.lv}`,m.rx,top,`rgb(${ERGB[T.el]||ERGB.n})`,12);if(tg)tgIcons(T,m.t,m.rx,top-19)}else if(tg||T.boss||T.mini||T.rar){label(`${T.mini?'★ ':T.rar?'✦ ':''}${T.n} Lv${T.lv}`,m.rx,top,T.boss?'#ffd54a':T.mini?'#ffb454':T.rar?'#8ae8ff':'#ffb0b0',12);if(tg&&!T.boss&&!T.mini)tgIcons(T,m.t,m.rx,top-19)}}
const GDP=[{hair:'#ffe08a',hair2:'#e8a83a',robe:'#fffaf0',robe2:'#f6e3b8',trim:'#e8b84a',wing:'#fffdf6',wing2:'#f4dca0',halo:'#ffe27a',glow:'rgba(255,220,120,',txt:'#fff2b0',dk:'#7a4300',gb:'rgba(120,70,0,.88)',nm:'✦ เทพธิดาลูมินาอวยพร',q:['"แสงแห่งลูมินา','จงอวยพรเส้นทางของเจ้า"']},
 {hair:'#d9ecff',hair2:'#8fb2f0',robe:'#f4f8ff',robe2:'#c9dbff',trim:'#7fb0ff',wing:'#f3f8ff',wing2:'#b9d2ff',halo:'#bfe3ff',glow:'rgba(150,210,255,',txt:'#c8f0ff',dk:'#1a3c7a',gb:'rgba(30,80,140,.88)',nm:'✦ เทพธิดามิเรลลาอวยพร',q:['"ปัญญาแห่งดวงจันทร์','จงนำทางวิชาของเจ้า"']}],GDC=[];
function gdSpr(J){if(GDC[J])return GDC[J];const P=GDP[J],S=2,cv=document.createElement('canvas');cv.width=320*S;cv.height=330*S;const c=cv.getContext('2d'),OL='rgba(80,60,90,.55)';c.scale(S,S);c.translate(160,270);c.lineJoin='round';c.lineCap='round';
 const au=c.createRadialGradient(0,-100,10,0,-100,150);au.addColorStop(0,P.glow+'.55)');au.addColorStop(1,P.glow+'0)');c.fillStyle=au;c.fillRect(-160,-260,320,320);
 for(const sg of[-1,1]){c.save();c.translate(sg*14,-92);c.scale(sg,1);for(let L=0;L<3;L++){for(let i=0;i<6;i++){const a=-.35-i*.21-L*.05,len=(78-i*7)*(1-L*.18);c.save();c.rotate(a);c.fillStyle=L===0?P.wing2:L===1?P.wing:'#fff';c.strokeStyle=OL;c.lineWidth=1.2;c.beginPath();c.ellipse(len*.55+8,0,len*.55,9-L*1.5,0,0,7);c.fill();c.stroke();c.restore()}}c.restore()}
 c.fillStyle=P.hair2;c.strokeStyle=OL;c.lineWidth=1.5;c.beginPath();c.moveTo(-26,-128);c.bezierCurveTo(-44,-90,-40,-60,-50,-34);c.bezierCurveTo(-30,-44,-20,-40,-6,-48);c.lineTo(6,-48);c.bezierCurveTo(20,-40,30,-44,50,-34);c.bezierCurveTo(40,-60,44,-90,26,-128);c.closePath();c.fill();c.stroke();
 c.fillStyle=P.hair;c.beginPath();c.moveTo(-24,-130);c.bezierCurveTo(-38,-96,-34,-70,-42,-46);c.bezierCurveTo(-26,-54,-14,-56,0,-60);c.bezierCurveTo(14,-56,26,-54,42,-46);c.bezierCurveTo(34,-70,38,-96,24,-130);c.closePath();c.fill();
 const rg=c.createLinearGradient(0,-80,0,0);rg.addColorStop(0,P.robe);rg.addColorStop(1,P.robe2);c.fillStyle=rg;c.strokeStyle=OL;c.lineWidth=1.6;c.beginPath();c.moveTo(-13,-84);c.bezierCurveTo(-20,-60,-34,-30,-44,-2);for(let i=0;i<=8;i++){const xx=-44+i*11;c.quadraticCurveTo(xx+5.5,4+(i%2?3:-1),xx+11,-2)}c.bezierCurveTo(34,-30,20,-60,13,-84);c.closePath();c.fill();c.stroke();
 c.strokeStyle=P.trim;c.lineWidth=2.4;c.beginPath();c.moveTo(-40,-8);c.quadraticCurveTo(0,0,40,-8);c.stroke();c.beginPath();c.moveTo(0,-82);c.lineTo(0,-4);c.lineWidth=1.4;c.stroke();
 c.fillStyle=P.trim;c.beginPath();c.ellipse(0,-66,13,4,0,0,7);c.fill();
 for(const sg of[-1,1]){c.fillStyle=P.robe;c.strokeStyle=OL;c.lineWidth=1.4;c.beginPath();c.moveTo(sg*12,-82);c.bezierCurveTo(sg*30,-74,sg*26,-56,sg*12,-52);c.lineTo(sg*5,-58);c.closePath();c.fill();c.stroke();c.fillStyle='#ffe9dc';c.beginPath();c.ellipse(sg*7,-56,4.5,4,0,0,7);c.fill();c.stroke()}
 const ob=c.createRadialGradient(0,-60,0,0,-60,16);ob.addColorStop(0,'#fff');ob.addColorStop(.4,P.halo);ob.addColorStop(1,P.glow+'0)');c.fillStyle=ob;c.beginPath();c.arc(0,-60,16,0,7);c.fill();
 c.fillStyle='#ffe9dc';c.strokeStyle=OL;c.lineWidth=1.4;c.fillRect(-4,-92,8,10);c.beginPath();c.arc(0,-112,24,0,7);c.fill();c.stroke();
 c.strokeStyle='#6a4a5a';c.lineWidth=1.8;for(const sg of[-1,1]){c.beginPath();c.arc(sg*9,-110,5,.15*Math.PI,.85*Math.PI);c.stroke();c.beginPath();c.moveTo(sg*13,-108);c.lineTo(sg*15.5,-106.5);c.stroke()}
 c.fillStyle='rgba(255,140,150,.45)';c.beginPath();c.ellipse(-13,-103,4.5,2.6,0,0,7);c.ellipse(13,-103,4.5,2.6,0,0,7);c.fill();c.strokeStyle='#b86a70';c.lineWidth=1.5;c.beginPath();c.arc(0,-101,3.2,.2*Math.PI,.8*Math.PI);c.stroke();
 c.fillStyle=P.hair;c.strokeStyle=OL;c.lineWidth=1.4;c.beginPath();c.moveTo(-25,-112);c.bezierCurveTo(-26,-140,26,-140,25,-112);c.lineTo(19,-120);c.lineTo(12,-112);c.lineTo(6,-122);c.lineTo(-2,-114);c.lineTo(-8,-123);c.lineTo(-15,-113);c.lineTo(-19,-121);c.closePath();c.fill();c.stroke();
 c.fillStyle='rgba(255,255,255,.55)';c.beginPath();c.ellipse(-8,-130,8,2.5,-.3,0,7);c.fill();
 if(J){c.fillStyle='#e8f2ff';c.strokeStyle='#7fa8e8';c.lineWidth=1.2;c.beginPath();c.arc(0,-136,7,.6,5.7);c.arc(3,-136,5.5,5.4,.9,true);c.closePath();c.fill();c.stroke()}
 else{c.fillStyle=P.trim;c.beginPath();c.moveTo(-9,-133);c.lineTo(-4,-141);c.lineTo(0,-134);c.lineTo(4,-141);c.lineTo(9,-133);c.closePath();c.fill();c.fillStyle='#ff6a8a';c.beginPath();c.arc(0,-136,2.2,0,7);c.fill()}
 c.strokeStyle=P.halo;c.lineWidth=4;c.globalAlpha=.95;c.beginPath();c.ellipse(0,-150,22,6,0,0,7);c.stroke();return GDC[J]=cv}
function lvPos(e){const F=e.fo;return F?(F===me?[me.x,me.y]:[F.rx,F.ry]):[e.x,e.y]}
function lvJ(e){return e.B?0:e.Jb?1:e.k==='jlvl'?1:0}
function lvFit(lo,hi,ax){const T=g.getTransform(),c=ax?g.canvas.height:g.canvas.width,k=ax?T.d:T.a,o=ax?T.f:T.e,a=k*lo+o,b=k*hi+o,top=c*.04,bot=ax?c*.86:c*.96;if(b>bot)return(bot-b)/k;if(a<top)return(top-a)/k;return 0}
const LVK=.7;function lvU(){return 1/Math.min(Z,1)}
function lvRing(e,t,front){const J=lvJ(e),P=GDP[J],[x,y]=lvPos(e),m=t-e.t0;if(m<0)return;const fo=cl((e.d-m)/500,0,1),k=cl(m/320,0,1),RW=54*(1-(1-k)*(1-k));if(RW<1||fo<=0)return;
 g.save();g.translate(x,y);g.scale(lvU()*LVK,lvU()*LVK*.38);g.globalAlpha=fo;
 if(!front){const gg=g.createRadialGradient(0,0,0,0,0,RW*1.5);gg.addColorStop(0,P.glow+'.85)');gg.addColorStop(.55,P.glow+'.45)');gg.addColorStop(1,P.glow+'0)');g.fillStyle=gg;g.beginPath();g.arc(0,0,RW*1.5,0,7);g.fill();
  g.lineWidth=4;g.strokeStyle=P.halo;g.beginPath();g.arc(0,0,RW,0,7);g.stroke();g.lineWidth=2;g.strokeStyle=e.B&&e.Jb?GDP[1].halo:'#fff';g.beginPath();g.arc(0,0,RW*.78,0,7);g.stroke();
  g.setLineDash([6,8]);g.lineDashOffset=-m/30;g.strokeStyle=P.halo;g.beginPath();g.arc(0,0,RW*1.22,0,7);g.stroke();g.setLineDash([]);g.lineDashOffset=0}
 else{g.lineWidth=3;g.strokeStyle=P.halo;g.beginPath();g.arc(0,0,RW,0,Math.PI);g.stroke()}
 g.restore()}
function lvHash(i,s){const v=Math.sin(i*12.9898+s*.001)*43758.5453;return v-Math.floor(v)}
function lvTxt(s,x,y,sz,fill,st){g.font=`700 ${sz}px Mitr,sans-serif`;g.textAlign='center';g.lineJoin='round';g.lineWidth=sz/5;g.strokeStyle=st;g.strokeText(s,x,y);const gr=g.createLinearGradient(0,y-sz,0,y);gr.addColorStop(0,'#fff');gr.addColorStop(.55,fill);gr.addColorStop(1,fill);g.fillStyle=gr;g.fillText(s,x,y)}
function lvPill(s,x,y,bg,fg,sz){g.font=`600 ${sz}px Mitr,sans-serif`;const w=g.measureText(s).width+20;g.fillStyle=bg;cP(x-w/2,y-sz-5,w,sz+11,11);g.fill();g.fillStyle=fg;g.textAlign='center';g.fillText(s,x,y)}
function lvBack(e,t){lvRing(e,t,0)}
function lvFx(e,t){const J=lvJ(e),both=!!(e.B&&e.Jb),P=GDP[J],[x,y]=lvPos(e),m=t-e.t0;if(m<0)return;const fo=cl((e.d-m)/500,0,1);if(fo<=0)return;const u=lvU();g.save();g.translate(x,y);g.scale(u*LVK,u*LVK);const RW=54,b=cl((m-180)/420,0,1);
 if(b>0){const top=-330*(1-(1-b)**3);g.save();g.globalCompositeOperation='lighter';const bi=m<700?1:Math.max(.5,1-(m-700)/900);g.globalAlpha=fo*.8*bi;
  const bg=g.createLinearGradient(0,top,0,0);bg.addColorStop(0,P.glow+'0)');bg.addColorStop(.45,P.glow+'.28)');bg.addColorStop(.85,P.glow+'.5)');bg.addColorStop(1,P.glow+'.25)');g.fillStyle=bg;g.beginPath();g.moveTo(-RW,0);g.lineTo(-RW*.72,top);g.lineTo(RW*.72,top);g.lineTo(RW,0);g.closePath();g.fill();
  if(top<-50){const cg=g.createLinearGradient(0,top+40,0,0);cg.addColorStop(0,'rgba(255,255,255,0)');cg.addColorStop(.7,'rgba(255,255,255,.45)');cg.addColorStop(1,'rgba(255,255,255,.1)');g.fillStyle=cg;g.fillRect(-RW*.18,top+40,RW*.36,-top-40)}
  const n=GFX?16:6;for(let i=0;i<n;i++){const ph=(m/1100+lvHash(i,e.t0))%1,sx=(lvHash(i+40,e.t0)-.5)*RW*1.7,sy=-20-ph*260,len=14+lvHash(i+80,e.t0)*26;if(sy-len<top)continue;g.globalAlpha=fo*bi*(1-ph);g.strokeStyle=i%2?'#fff':P.halo;g.lineWidth=2;g.beginPath();g.moveTo(sx,sy);g.lineTo(sx,sy-len);g.stroke()}
  for(let i=0;i<(GFX?14:5);i++){const ph=(m/1400+lvHash(i+120,e.t0))%1,sx=(lvHash(i+160,e.t0)-.5)*RW*2,sy=-10-ph*270,r=2+lvHash(i+200,e.t0)*3.5;if(sy<top)continue;g.globalAlpha=fo*(1-ph);g.fillStyle=i%3?P.halo:'#fff';g.beginPath();g.moveTo(sx,sy-r);g.lineTo(sx+r*.25,sy-r*.25);g.lineTo(sx+r,sy);g.lineTo(sx+r*.25,sy+r*.25);g.lineTo(sx,sy+r);g.lineTo(sx-r*.25,sy+r*.25);g.lineTo(sx-r,sy);g.lineTo(sx-r*.25,sy-r*.25);g.fill()}
  g.restore()}
 const a=cl((m-450)/450,0,1);if(a>0){const gy=-160-(1-a)*20+Math.sin(m/380)*3;g.globalAlpha=a*fo;if(both){const s=.66;for(const[q,dx]of[[1,62],[0,-62]])g.drawImage(gdSpr(q),dx-160*s,gy+4-270*s,320*s,330*s)}else{const s=.8;g.drawImage(gdSpr(J),-160*s,gy-270*s,320*s,330*s)}g.globalAlpha=1}
 g.restore();
 // front half of ring sits over the character's feet
 lvRing(e,t,1);
 if(e.rs)return;g.save();g.translate(x,y);g.scale(u,u);
 const s1=cl((m-250)/220,0,1),BL=e.B,JL=e.Jb,ny=e.mine?lvFit(34,130,1):0;
 if(s1>0){g.save();g.globalAlpha=fo*Math.min(1,s1*2);const sc=1+.4*(1-s1)**2;g.translate(0,e.mine?50+ny:44);g.scale(sc,sc);lvTxt(J?'JOB LEVEL UP!':'LEVEL UP!',0,0,e.mine?(J?19:23):(J?13:15),P.halo,P.dk);g.restore()}
 if(e.mine){const r1=[],r2=[];
  if(BL){const L=BL.l,L0=Math.max(1,Math.min(L-1,BL.l0));let sp=0;for(let l=L0+1;l<=L;l++)sp+=3+(l/5|0);r1.push(`Lv ${L0} → ${L}`);r2.push(`+${sp} แต้มสเตตัส`)}
  if(JL){const L=JL.l,L0=Math.max(1,Math.min(L-1,JL.l0));if(L<=1){r1.push('อาชีพใหม่!');r2.push('ปลดล็อกสกิลอาชีพใหม่')}else{r1.push(`Job ${L0} → ${L}`);r2.push(`+${L-L0} แต้มสกิล`)}}
  if(BL)r2.push('HP/SP เต็ม');
  const rows=[[450,r1.join(' · '),73,'rgba(20,24,50,.82)',P.txt,11.5],[600,r2.join(' · '),95,P.gb,'#fff',10]];
  for(const[d0,s,yy,bg,fg,sz]of rows){const q=cl((m-d0)/200,0,1);if(q<=0||!s)continue;g.globalAlpha=fo*q;lvPill(s,0,yy+ny+(1-q)*6,bg,fg,sz)}
  const q=cl((m-800)/300,0,1);if(q>0){g.globalAlpha=fo*q;g.font='500 10px Mitr,sans-serif';g.textAlign='center';g.lineJoin='round';g.lineWidth=3;g.strokeStyle='rgba(10,14,34,.75)';g.fillStyle=P.txt;for(const[k,c]of[[both?'✦ เทพธิดาลูมินาและมิเรลลาอวยพร':P.nm,113],[P.q[0]+' '+P.q[1],126]]){g.font=c>120?'italic 400 9.5px Mitr,sans-serif':'600 10px Mitr,sans-serif';g.strokeText(k,0,c+ny);g.fillText(k,0,c+ny)}}}
 g.restore()}

const ELI={n:'⚪',w:'💧',e:'🪨',f:'🔥',a:'🌪️',h:'✨',u:'💀'},ELC={n:'#9aa4b8',w:'#4aa8ff',e:'#c0954a',f:'#ff6a3a',a:'#5ad8b0',h:'#ffd84a',u:'#a07ad0'},RCI={formless:'🫧',undead:'👻',brute:'🐾',plant:'🌿',insect:'🐞',fish:'🐟',demon:'😈',demihuman:'🧑',angel:'👼',dragon:'🐉'},SZL={s:'S',m:'M',l:'L'},SKEL={fb:'f',cb:'w',lb:'a',fball:'f',ts:'a',sg:'w',ms:'f',lov:'a',jt:'a',crk:'f',hl:'h',magnus:'h',adr:'h',sxp:'n',nb:'n'};
let TGR=null;
const isSpellC=c=>{const b=c==='mg'||c==='ac'?c:baseOf(c);return b==='mg'||b==='ac'};
const wpK=(T,el,wt,b)=>elemK(el,T.el)*(WSZ[wt]||WSZ.none)[T.sz]*(1+(b['sz'+T.sz]||0)/100)*(1+(b['el'+T.el]||0)/100)*(1+(b['r_'+T.rc]||0)/100);
function tgInfo(T){const D=der(me);if(isSpellC(me.c)){let best=null;for(const id in SKEL)if(me.sk&&me.sk[id]){const k=elemK(SKEL[id],T.el)*(1+(D.eb['el'+T.el]||0)/100)*(1+(D.eb['r_'+T.rc]||0)/100);if(!best||k>best.k+.001)best={k,el:SKEL[id]}}if(best)return best}return{k:wpK(T,D.el,D.wt,D.eb),el:null}}
const kTxt=k=>(k>1.04?'▲':k<.96?'▼':'＝')+'×'+(Math.round(k*100)/100),kCol=k=>k>1.04?'#2fbf6a':k<.96?'#ef4a3c':'#7a84a0';
function tgIcons(T,ti,x,y){const I=tgInfo(T),k=I.k,ic=[[ELI[T.el],ELC[T.el]],[RCI[T.rc]||'?','#7a86a8'],[SZL[T.sz],'#7a86a8']];g.save();g.textBaseline='middle';g.textAlign='center';
 const kt=(I.el?ELI[I.el]+' ':'')+kTxt(k);g.font='700 10px Mitr,sans-serif';const kw=g.measureText(kt).width+12,R=9,tot=ic.length*(R*2+2)+kw;let cx=x-tot/2;const x0=cx;
 for(const[a,c]of ic){g.fillStyle='rgba(12,18,36,.85)';g.beginPath();g.arc(cx+R,y,R,0,7);g.fill();g.strokeStyle=c;g.lineWidth=1.2;g.stroke();g.fillStyle='#fff';g.font=(a.length===1?'800 10px':'10px')+' Mitr,sans-serif';g.fillText(a,cx+R,y+.5);cx+=R*2+2}
 g.fillStyle=kCol(k);g.beginPath();if(g.roundRect)g.roundRect(cx,y-R,kw,R*2,R);else g.rect(cx,y-R,kw,R*2);g.fill();g.fillStyle='#fff';g.font='700 10px Mitr,sans-serif';g.fillText(kt,cx+kw/2,y+.5);g.restore();TGR={x0:x0-4,x1:cx+kw+4,y0:y-R-6,y1:y+R+20,ti}}
/* v0.9.974 the panel is one slim line under the left column (never over the middle or the right side). Tap = open / close the details (remembered), "ซ่อน" = away until another target.
   A boss that is only nearby shows it within 430 px and never while the player stands in town. */
let TGX=0,TGHID=0;try{TGX=localStorage.getItem('lumina-tgx')==='1'?1:0}catch(e){}
function tgPlace(f){let y=52;for(const s of['#info','#buffs','#mhint']){const e=document.querySelector(s);if(e&&!e.hidden){const r=e.getBoundingClientRect();if(r.height&&r.left<120&&r.bottom>y&&r.bottom<innerHeight*.6)y=r.bottom}}const v=Math.round(y+6)+'px';if(f.style.top!==v)f.style.top=v}
function tgClick(e){const f=document.getElementById('tgF'),q=mobs.get(+f.dataset.mid)||(me&&me.at?mobs.get(me.at):null),a=e.target.closest('[data-tg]');e.stopPropagation();if(!q)return;
 if(a&&a.dataset.tg==='i'){if(q.pv)playerUI(q.peer);else mobInfo(q.t)}else if(a){TGHID=q.id;f.hidden=true}else{TGX=TGX?0:1;try{localStorage.setItem('lumina-tgx',String(TGX))}catch(x){}tgFrame()}}
function tgFrame(){let f=document.getElementById('tgF');const big=m=>MT[m.t].boss||MT[m.t].mini||m.ex||m.pv||MT[m.t].un;let m=me&&me.at?mobs.get(me.at):null;if((!m||!big(m))&&BHI&&mobs.has(BHI.id)&&!inTown(me.x,me.y)){const b=mobs.get(BHI.id);m=dist(me.x,me.y,b.rx,b.ry)<430?b:null}const T=m&&MT[m.t];
 if(TGHID&&(!T||m.id!==TGHID)&&!mobs.has(TGHID))TGHID=0;if(!T||!big(m)||m.id===TGHID||me.dead||!$('#dlg').hidden){if(f)f.hidden=true;return}
 if(!f){f=document.createElement('div');f.id='tgF';f.onclick=tgClick;document.body.appendChild(f)}f.hidden=false;f.dataset.mid=m.id;tgPlace(f);if(f.className!==(TGX?'ex':''))f.className=TGX?'ex':'';
 const I=tgInfo(T),pc=cl(m.hp/mxh(m),0,1)*100,BI=BHI&&BHI.id===m.id?BHI:null,hc=m.pv?100:Math.round(hitCh(der(me),T));
 setH(f,`<div class="th"><b>${T.mini?'★ ':''}${esc(eName(m))} <small>Lv${m.pv?m.lv:T.lv}</small></b>${hc<60?`<span style="background:#c23b30">🎯${hc}%</span>`:''}<span style="background:${kCol(I.k)}">${I.el?ELI[I.el]+' ':''}${kTxt(I.k)}</span></div><div class="hb${BI&&BI.ph>=3?' en':''}"><i style="width:${pc.toFixed(1)}%"></i>${T.boss&&T.bk?'<b class="pm" style="left:60%"></b><b class="pm" style="left:30%"></b>':''}</div>${BI&&BI.tags.length?`<div class="tgw">${esc(BI.tags.join('  '))}</div>`:''}${TGX?`<div class="tc"><span style="border-color:${ELC[T.el]}">${ELI[T.el]} ${esc(EL[T.el])}</span><span>${RCI[T.rc]||''} ${esc(RCN[T.rc]||'')}</span><span>${SZL[T.sz]} ${esc(SZ[T.sz])}</span></div>${hc<60?`<div class="tgw" style="color:#ffb0a0">🎯 HIT ไม่พอ · ตีปกติโดน ~${hc}% · สกิล ~${Math.round(skCh(der(me),T))}%</div>`:''}<div class="tb"><button data-tg="i">ข้อมูล</button><button data-tg="h">ซ่อน</button></div>`:''}`)}
const MAPMOB={};function mapMobs(k){if(MAPMOB[k])return MAPMOB[k];const S=new Set();for(const b of(MAPS[k].bands||[]))for(const e of b.t||[])S.add(e[0]);return MAPMOB[k]=[...S]}
const VSMAPS=['field','forest','desert','dungeon','mushwood','cathedral','icecastle','canyon','volcano','abyss','starfall','mfactory'];
function whereMobs(f){const out=[];for(const k of VSMAPS){if(!MAPS[k])continue;const L=mapMobs(k);const n=L.filter(t=>MT[t]&&f(MT[t])).length;if(n)out.push([k,n,L.length])}return out.sort((a,b)=>b[1]/b[2]-a[1]/a[2]).slice(0,4).map(([k,n,l])=>`<b>${esc(MAPS[k].n)}</b> ${n}/${l}`).join(' · ')}
function vsInfo(x){const I=IT[x.id];if(!I||(I.k!=='card'&&I.k!=='eq'))return'';const b=bonusOf(x),ch=[],fs=[];
 for(const r in RCN)if(b['r_'+r]){ch.push(`<span class="g">${RCI[r]||''} ${esc(RCN[r])} +${b['r_'+r]}%</span>`);fs.push(T=>T.rc===r)}
 for(const e in EL)if(b['el'+e]){ch.push(`<span class="g">${ELI[e]} ${esc(EL[e])} +${b['el'+e]}%</span>`);fs.push(T=>T.el===e)}
 for(const z of['s','m','l'])if(b['sz'+z]){ch.push(`<span class="g">${SZL[z]} ${esc(SZ[z])} +${b['sz'+z]}%</span>`);fs.push(T=>T.sz===z)}
 for(const r in RCN)if(b['dr_'+r])ch.push(`<span class="b">🛡 ${esc(RCN[r])} −${b['dr_'+r]}%</span>`);
 for(const e in EL)if(b['de_'+e])ch.push(`<span class="b">🛡 ${esc(EL[e])} −${b['de_'+e]}%</span>`);
 let h='';if(ch.length)h+=`<h5>🎯 แรงใส่ / กันได้</h5><div class="vc">${ch.join('')}</div>`+(fs.length?`<p class="vm">เจอได้ที่: ${whereMobs(T=>fs.some(f=>f(T)))||'—'}</p>`:'');
 const wel=I.k==='card'?(I.for==='weapon'&&I.el):(I.sl==='weapon'&&(I.el||(x.c||[]).map(c=>IT[c]&&IT[c].el).find(Boolean)));
 if(I.k==='eq'&&I.sl==='weapon'&&I.wt){const z=WSZ[I.wt]||WSZ.none;h+=`<h5>📏 ดาเมจตามขนาดมอน</h5><div class="vz">${['s','m','l'].map(q=>`<span class="${z[q]>=1?'g':'r'}">${SZL[q]} ${esc(SZ[q])} ${Math.round(z[q]*100)}%</span>`).join('')}</div>`}
 if(wel){const st=Object.keys(EL).filter(d=>elemK(wel,d)>1),wk=Object.keys(EL).filter(d=>elemK(wel,d)<1);h+=`<h5>${ELI[wel]} ${esc(EL[wel])}</h5><div class="vc">${st.map(d=>`<span class="g">▲×${elemK(wel,d)} ${ELI[d]} ${esc(EL[d])}</span>`).join('')}${wk.map(d=>`<span class="r">▼×${elemK(wel,d)} ${ELI[d]} ${esc(EL[d])}</span>`).join('')}</div>`;
  if(st.length)h+=`<p class="vm">✅ เหมาะกับ: ${whereMobs(T=>st.includes(T.el))||'—'}</p>`;if(wk.length)h+=`<p class="vm">⛔ เลี่ยง: ${whereMobs(T=>wk.includes(T.el))||'—'}</p>`}
 return h?`<div class="vsx">${h}</div>`:''}
function mobInfo(ti){const T=MT[ti];if(!T)return;const D=der(me),wl=[];
 const st=Object.keys(ELT).filter(a=>elemK(a,T.el)>1).map(a=>`<span class="g">${ELI[a]} ${esc(EL[a])} ×${elemK(a,T.el)}</span>`).join(''),wts=Object.keys(WTN).filter(w=>WSZ[w]&&WSZ[w][T.sz]>=1).map(w=>WTN[w].split(':')[0]).join(' · ');
 const I0=tgInfo(T);wl.push([`${isSpellC(me.c)&&I0.el?'✨ '+esc(EL[I0.el]):'🗡 '+esc((wep(me)&&inm(wep(me)))||'มือเปล่า')} <small>(ตอนนี้)</small>`,I0.k]);
 for(const x of me.inv){const J=IT[x.id];if(!J)continue;if(J.k==='eq'&&J.sl==='weapon'&&x.u!==me.eq.weapon&&canJob(J,me.c)){const el=J.el||(x.c||[]).map(c=>IT[c]&&IT[c].el).find(Boolean)||'n';wl.push([`🗡 ${esc(inm(x))}`,wpK(T,el,J.wt,bonusOf(x))])}
  else if(J.k==='card'&&J.for==='weapon'){const b=bonusOf(x),w=wep(me),W=w&&IT[w.id];if(!W||!csOf(w)||(w.c||[]).length>=csOf(w))continue;const cur=der(me),el=J.el||cur.el,eb=Object.assign({},cur.eb);for(const k in b)if(/^(r_|el|sz)/.test(k))eb[k]=(eb[k]||0)+b[k];const k=wpK(T,el,cur.wt,eb);if(Math.abs(k-I0.k)>.01)wl.push([`💳 ${esc(J.n)} → ${esc(W.n)}`,k])}}
 const uniq=[],seen=new Set();for(const r of wl){if(seen.has(r[0]))continue;seen.add(r[0]);uniq.push(r)}uniq.splice(1,uniq.length,...uniq.slice(1).sort((a,b)=>b[1]-a[1]));const rows=uniq.slice(0,6).map(([n,k])=>`<tr><td>${n}</td><td style="color:${kCol(k)}">${kTxt(k)}</td></tr>`).join('');
 const dr=(T.dr||[]).filter(([id])=>IT[id]).slice(0,6).map(([id,p])=>`<span>${esc(IT[id].n)} ${p<.01?(p*100).toFixed(1):Math.round(p*100)}%</span>`).join('');
 openDlg('ข้อมูลมอนสเตอร์',`<div class="vsx mi"><div class="mh"><canvas id="miC" width="160" height="160"></canvas><div><b>${T.mini?'★ ':''}${esc(T.n)}</b> <small>Lv ${T.lv}${T.boss?' · บอส':''}</small><p class="vm">HP ${T.hp.toLocaleString()} · EXP ${T.exp.toLocaleString()} / ${(T.jx||0).toLocaleString()}</p><div class="vc"><span style="border-color:${ELC[T.el]}">${ELI[T.el]} ${esc(EL[T.el])}</span><span>${RCI[T.rc]||''} ${esc(RCN[T.rc]||'')}</span><span>${SZL[T.sz]} ${esc(SZ[T.sz])}</span></div></div></div>
  <h5>⚔️ แพ้ทาง</h5><div class="vc">${st}<span class="g">💳 การ์ด vs ${esc(RCN[T.rc]||'')}</span>${wts?`<span class="g">📏 ${esc(SZ[T.sz])} 100%: ${esc(wts)}</span>`:''}</div>
  <h5>🎒 ของคุณตอนนี้</h5><table class="vt">${rows}</table>${dr?`<h5>🎁 ดรอป</h5><div class="vc">${dr}</div>`:''}</div>`);
 setTimeout(()=>{const c=document.getElementById('miC');if(!c)return;try{const S=mobSprite(T,ti,0),q=c.getContext('2d'),k=Math.min(120/S.w,120/S.h,4);q.drawImage(S.c,80-S.w*k/2,145-S.h*k,S.w*k,S.h*k)}catch(e){}},30)}
const LBC=new Map();let LBCN=0;
function npcTag(n){const bg=n.k==='job'?'rgba(150,80,210,.9)':'rgba(60,110,220,.85)',M=g.getTransform(),ks=Math.min(4,Math.ceil(Math.hypot(M.a,M.b)*2)/2||1);
 if(window.__lblOff||!(ks>0)){g.fillStyle=bg;g.font='500 12px Mitr';const w=g.measureText(n.n).width+12;rr(n.x-w/2,n.y+8,w,17,8);g.fillStyle='#fff';g.textAlign='center';g.fillText(n.n,n.x,n.y+21);return}
 const k=''+n.n+'|'+bg+'|'+ks;let e=LBC.get(k);
 if(!e){if(LBC.size>600){LBC.clear();LBCN=0}const q=document.createElement('canvas').getContext('2d');q.font='500 12px Mitr';const w=Math.ceil(q.measureText(n.n).width+12),h=17;q.canvas.width=Math.ceil((w+2)*ks);q.canvas.height=Math.ceil((h+2)*ks);q.setTransform(ks,0,0,ks,ks,ks);
  const og=g;g=q;try{g.fillStyle=bg;rr(0,0,w,h,8)}finally{g=og}q.fillStyle='#fff';q.font='500 12px Mitr';q.textAlign='center';q.fillText(n.n,w/2,13);e={c:q.canvas,w:w+2,h:h+2};LBC.set(k,e);LBCN++}
 g.drawImage(e.c,n.x-e.w/2,n.y+7,e.w,e.h)}
function label(s,x,y,c,sz){sz=sz||12;const M=g.getTransform(),ks=Math.min(4,Math.ceil(Math.hypot(M.a,M.b)*2)/2||1);if(window.__lblOff||!(ks>0)){g.font=`500 ${sz}px Mitr,sans-serif`;g.textAlign='center';g.lineWidth=3;g.strokeStyle='rgba(10,15,30,.85)';g.strokeText(s,x,y);g.fillStyle=c||'#fff';g.fillText(s,x,y);return}
 const k=s+'|'+(c||'')+'|'+sz+'|'+ks;let e=LBC.get(k);
 if(!e){if(LBC.size>600){LBC.clear();LBCN=0}const q=document.createElement('canvas').getContext('2d');q.font=`500 ${sz}px Mitr,sans-serif`;const w=Math.ceil(q.measureText(s).width)+8,up=Math.ceil(sz*1.3)+3,dn=Math.ceil(sz*.45)+3;
  q.canvas.width=Math.ceil(w*ks);q.canvas.height=Math.ceil((up+dn)*ks);q.setTransform(ks,0,0,ks,0,0);q.font=`500 ${sz}px Mitr,sans-serif`;q.textAlign='center';q.lineWidth=3;q.lineJoin='round';q.strokeStyle='rgba(10,15,30,.85)';q.strokeText(s,w/2,up);q.fillStyle=c||'#fff';q.fillText(s,w/2,up);
  e={c:q.canvas,w,h:up+dn,up};LBC.set(k,e);LBCN++}
 g.drawImage(e.c,x-e.w/2,y-e.up,e.w,e.h)}
function bubble(s,x,y){g.font='13px Mitr,sans-serif';const w=Math.min(190,g.measureText(s).width+16);g.fillStyle='rgba(255,255,255,.95)';rr(x-w/2,y-24,w,22,9);g.beginPath();g.moveTo(x-5,y-2);g.lineTo(x+5,y-2);g.lineTo(x,y+5);g.fill();g.fillStyle='#1d2a44';g.textAlign='center';let t=s;while(g.measureText(t).width>w-14&&t.length>1)t=t.slice(0,-1);g.fillText(t===s?s:t+'…',x,y-8)}
function emote(s,x,y,p){const sc=p<.15?.6+p/.15*.4:1;g.save();g.translate(x,y);g.scale(sc,sc);g.font='600 13px Mitr,sans-serif';const w=Math.max(30,g.measureText(s).width+16);g.fillStyle='#fff6c8';g.strokeStyle='#d7a933';g.lineWidth=2;g.beginPath();g.ellipse(0,0,w/2,15,0,0,7);g.fill();g.stroke();g.beginPath();g.moveTo(-4,13);g.lineTo(-9,22);g.lineTo(3,14);g.fill();g.fillStyle='#8a4b00';g.textAlign='center';g.fillText(s,0,5);g.restore()}
let FLC=null,NOSH=0;
function drawCharFlash(o,t,hu){const m=g.getTransform(),S=cl(Math.hypot(m.a,m.b)||1,.5,4),W=150,H=180;if(!FLC)FLC=document.createElement('canvas');const c=FLC,w=Math.ceil(W*S),h=Math.ceil(H*S);if(c.width!==w||c.height!==h){c.width=w;c.height=h}
 const q=c.getContext('2d');q.setTransform(1,0,0,1,0,0);q.clearRect(0,0,w,h);q.setTransform(S,0,0,S,W/2*S,150*S);const og=g,pn=NOSH;g=q;NOSH=1;try{drawChar(o.c,o,t)}finally{g=og;NOSH=pn}
 q.setTransform(1,0,0,1,0,0);q.globalCompositeOperation='source-atop';q.fillStyle=hu<90?'rgba(255,255,255,.7)':'rgba(255,60,50,.28)';q.fillRect(0,0,w,h);q.globalCompositeOperation='source-over';
 if(!NOSH){g.fillStyle='rgba(0,0,0,.22)';el(0,0,14,5)}g.drawImage(c,-W/2,-150,W,H)}
/* ===== v0.8.18: wings (eye slot) — the wearer floats and glides; aura hugs the wings only ===== */
const WNG={};
const wSR=s=>()=>((s=(s*16807)%2147483647)/2147483647);
function wBlob(x,y,r,stops){const gr=g.createRadialGradient(x,y,0,x,y,r);for(const[a,c]of stops)gr.addColorStop(a,c);g.fillStyle=gr;g.beginPath();g.arc(x,y,r,0,7);g.fill()}
/* each wing fn draws the RIGHT wing in local space: root at (0,0), wing grows to +x / -y. fl = flap angle */
function wFeather(len,W,c0,c1,tip,ol){const gr=g.createLinearGradient(0,0,0,-len);gr.addColorStop(0,c1);gr.addColorStop(.55,c0);gr.addColorStop(1,tip||c0);g.fillStyle=gr;g.beginPath();g.moveTo(-W*.5,0);g.quadraticCurveTo(-W*.8,-len*.55,0,-len);g.quadraticCurveTo(W*.8,-len*.55,W*.5,0);g.closePath();g.fill();if(ol){g.strokeStyle=ol;g.lineWidth=.8;g.stroke()}}
/* bird-wing skeleton: calls f(kind,x,y,angle,len,i,n) for every feather, back to front */
function wBird(t,f){const E=[18,-20],Wr=[36,-30],lerp=(p,q,u)=>[p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u];
 for(let i=0;i<7;i++){const q=i/6,ang=-.95+q*1.55,len=40-q*12;f('p',Wr[0]-q*4,Wr[1]+q*5,ang,len,i,7)}
 for(let i=0;i<7;i++){const q=i/6,P=q<.5?lerp([2,0],E,q*2):lerp(E,Wr,(q-.5)*2),ang=1.25-q*.55,len=22+q*8;f('s',P[0],P[1],ang,len,i,7)}
 for(let i=0;i<6;i++){const q=i/5,P=q<.5?lerp([2,0],E,q*2):lerp(E,Wr,(q-.5)*2),ang=1.0-q*.5,len=12;f('c',P[0],P[1]-2,ang,len,i,6)}}
WNG.seraph={au:'255,225,140',n:'ปีกเซราฟ',fl:(t,mv)=>Math.sin(t/(mv?150:330))*(mv?.42:.3),
 draw(t,far){
  wBird(t,(k,x,y,a,len,i)=>{g.save();g.translate(x,y);g.rotate(a+1.5708);const L=len*(1+.04*Math.sin(t/300+i));
   if(k==='p')wFeather(L,8,'#ffffff','#eadfc0','#fff1c0','rgba(140,105,40,.5)');else if(k==='s')wFeather(L,8,'#fffdf6','#e7d6a8',null,'rgba(140,105,40,.45)');else wFeather(L,7,'#fff8e8','#f0e0b4',null,'rgba(140,105,40,.4)');
   if(k==='p'){g.fillStyle='rgba(235,190,80,.9)';g.beginPath();g.moveTo(-3,-L*.84);g.quadraticCurveTo(0,-L*1.02,3,-L*.84);g.quadraticCurveTo(0,-L*.9,-3,-L*.84);g.fill()}
   g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=.6;g.beginPath();g.moveTo(0,-1);g.lineTo(0,-L*.8);g.stroke();g.restore()});
  g.save();g.lineCap='round';g.strokeStyle='#fffaf0';g.lineWidth=5;g.beginPath();g.moveTo(1,-1);g.lineTo(18,-21);g.lineTo(36,-31);g.stroke();g.strokeStyle='rgba(220,180,90,.8)';g.lineWidth=1;g.beginPath();g.moveTo(2,-4);g.lineTo(18,-24);g.lineTo(36,-34);g.stroke();g.restore()},
 fx(t,x,y){const r1=wSR(7);g.save();for(let i=0;i<6;i++){const ph=(t/2600+r1())%1,sx=x+(r1()-.5)*90,yy=y-60+ph*70,a=ph<.15?ph/.15:1-ph;g.save();g.translate(sx+Math.sin(ph*9+i)*8,yy);g.rotate(Math.sin(ph*7+i)*.8);g.globalAlpha=a*.9;g.fillStyle='#fffaf0';g.beginPath();g.ellipse(0,0,1.6,4.4,0,0,7);g.fill();g.restore()}
  g.globalCompositeOperation='lighter';for(let i=0;i<5;i++){const a=t/700+i*1.26,xx=x+Math.cos(a)*30,yy=y-70+Math.sin(a)*6;wBlob(xx,yy,4,[[0,'rgba(255,240,180,.9)'],[1,'rgba(255,220,120,0)']])}g.restore()}};
WNG.dragon={au:'255,60,30',n:'ปีกมังกรตะวันตก',fl:(t,mv)=>Math.sin(t/(mv?200:460))*(mv?.36:.24),
 draw(t,far){const sh=[2,-2],el=[13,-22],wr=[27,-42],tips=[[74,-54],[80,-28],[66,-4],[44,10]],root2=[7,6];
  g.save();
  g.beginPath();g.moveTo(sh[0],sh[1]);g.lineTo(el[0],el[1]);g.lineTo(wr[0],wr[1]);g.lineTo(tips[0][0],tips[0][1]);
  for(let i=1;i<tips.length;i++){const p=tips[i-1],q=tips[i],mx=(p[0]+q[0])/2,my=(p[1]+q[1])/2,ix=mx+(wr[0]-mx)*.42,iy=my+(wr[1]-my)*.42;g.quadraticCurveTo(ix,iy,q[0],q[1])}
  {const p=tips[tips.length-1];g.quadraticCurveTo((p[0]+root2[0])/2+6,(p[1]+root2[1])/2-12,root2[0],root2[1])}g.closePath();
  const gr=g.createLinearGradient(wr[0],wr[1],70,0);gr.addColorStop(0,far?'rgba(110,16,26,.92)':'rgba(150,24,34,.9)');gr.addColorStop(.6,far?'rgba(80,12,20,.8)':'rgba(120,20,30,.78)');gr.addColorStop(1,far?'rgba(160,40,40,.55)':'rgba(220,70,60,.55)');g.fillStyle=gr;g.fill();
  g.save();g.clip();g.globalCompositeOperation='lighter';for(const[tx,ty]of tips){const lg=g.createLinearGradient(wr[0],wr[1],tx,ty);lg.addColorStop(0,'rgba(255,90,40,0)');lg.addColorStop(1,'rgba(255,140,80,.3)');g.strokeStyle=lg;g.lineWidth=7;g.beginPath();g.moveTo(wr[0],wr[1]);g.lineTo(tx,ty);g.stroke()}
  g.globalCompositeOperation='source-over';g.strokeStyle='rgba(40,6,10,.35)';g.lineWidth=.5;for(let i=0;i<tips.length;i++){const[tx,ty]=tips[i],n=tips[i+1]||root2;for(const f of[.4,.7]){const x0=wr[0]+(tx-wr[0])*f,y0=wr[1]+(ty-wr[1])*f,x1=wr[0]+(n[0]-wr[0])*f*.92,y1=wr[1]+(n[1]-wr[1])*f*.92;g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo((x0+x1)/2-2,(y0+y1)/2-2,x1,y1);g.stroke()}}g.restore();
  g.strokeStyle='rgba(30,4,8,.8)';g.lineWidth=.9;g.stroke();
  // tapered bones
  const taper=(a,b,w0,w1)=>{const dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy)||1,nx=-dy/L,ny=dx/L;g.beginPath();g.moveTo(a[0]+nx*w0,a[1]+ny*w0);g.lineTo(b[0]+nx*w1,b[1]+ny*w1);g.lineTo(b[0]-nx*w1,b[1]-ny*w1);g.lineTo(a[0]-nx*w0,a[1]-ny*w0);g.closePath();g.fillStyle='#2a060c';g.fill();g.strokeStyle='rgba(255,150,130,.35)';g.lineWidth=.5;g.beginPath();g.moveTo(a[0]+nx*w0*.4,a[1]+ny*w0*.4);g.lineTo(b[0],b[1]);g.stroke()};
  taper(sh,el,2.4,1.9);taper(el,wr,1.9,1.5);for(const tp of tips)taper(wr,tp,1.2,.25);
  g.fillStyle='#2a060c';g.beginPath();g.arc(wr[0],wr[1],2,0,7);g.fill();
  g.fillStyle='#efe4cc';g.strokeStyle='#2a1a10';g.lineWidth=.6;g.beginPath();g.moveTo(wr[0]-1.4,wr[1]-1);g.quadraticCurveTo(wr[0]-3,wr[1]-9,wr[0]+2.4,wr[1]-12);g.quadraticCurveTo(wr[0]+.6,wr[1]-6,wr[0]+1.6,wr[1]-.6);g.closePath();g.fill();g.stroke();
  g.restore()}};
WNG.luna={au:'190,220,255',n:'ปีกผีเสื้อมอร์โฟ',fl:(t,mv)=>Math.sin(t/(mv?110:260))*.06,
 draw(t,far){const ph=Math.sin(t/(180)),fold=.62+.38*Math.abs(Math.cos(t/360));g.save();g.translate(3,-2);g.scale(fold*1.18,1.18);
  const RB=['#ff5a5a','#ffb43c','#fff05a','#5ae678','#5aaaff','#be6eff'];
  const wing=(path,cx,cy,R,spots)=>{g.save();path();const gr=g.createRadialGradient(cx*.25,cy*.25,2,cx,cy,R);gr.addColorStop(0,far?'#5ad8ff':'#8ef0ff');gr.addColorStop(.45,far?'#1a7ad8':'#2a92f0');gr.addColorStop(.8,far?'#0c3a8a':'#1450b0');gr.addColorStop(1,'#081a40');g.fillStyle=gr;g.fill();
   g.save();g.clip();g.strokeStyle='rgba(6,16,40,.55)';g.lineWidth=.8;for(let i=0;i<6;i++){const a=Math.atan2(cy,cx)-.9+i*.36;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(Math.cos(a)*R*.5+2,Math.sin(a)*R*.5,Math.cos(a)*R*1.3,Math.sin(a)*R*1.3);g.stroke()}
   g.lineWidth=R*.26;g.strokeStyle='rgba(8,14,34,.85)';path();g.stroke();g.fillStyle='rgba(255,255,255,.92)';for(const[sx,sy,sr]of spots){g.beginPath();g.arc(sx,sy,sr,0,7);g.fill()}
   g.globalCompositeOperation='lighter';const sh=g.createLinearGradient(-10,-10,cx*1.2,cy*1.2);sh.addColorStop(0,'rgba(255,255,255,0)');sh.addColorStop(.5+.15*ph,'rgba(200,245,255,.35)');sh.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=sh;g.fillRect(-60,-60,120,120);g.restore();
   path();const rb=(g.createConicGradient?g.createConicGradient(t/700,cx*.8,cy*.8):g.createLinearGradient(0,-40,cx*1.3,40));RB.forEach((c,i)=>rb.addColorStop(i/6,c));rb.addColorStop(1,RB[0]);g.strokeStyle=rb;g.lineWidth=3.4;g.stroke();g.strokeStyle='rgba(255,255,255,.6)';g.lineWidth=.8;g.stroke();g.restore()};
  // forewing (upper) — stays above y=-3
  wing(()=>{g.beginPath();g.moveTo(1,-3);g.bezierCurveTo(4,-22,18,-40,36,-44);g.bezierCurveTo(46,-45,50,-38,47,-30);g.bezierCurveTo(44,-20,36,-10,22,-5);g.quadraticCurveTo(10,-2,1,-3);g.closePath()},30,-28,38,[[42,-38,1.6],[44,-33,1.3],[41,-29,1.1],[37,-40,1.2]]);
  // hindwing (lower) — starts below y=+1, never overlaps forewing
  wing(()=>{g.beginPath();g.moveTo(1,2);g.quadraticCurveTo(14,1,26,4);g.bezierCurveTo(38,8,40,20,32,28);g.bezierCurveTo(28,32,24,32,22,30);g.quadraticCurveTo(21,40,16,44);g.quadraticCurveTo(14,36,13,30);g.bezierCurveTo(6,28,0,18,1,2);g.closePath()},22,16,30,[[31,22,1.3],[27,27,1.1]]);
  g.restore()}};
WNG.astral={au:'140,170,255',n:'ปีกผลึกดารา',fl:(t,mv)=>Math.sin(t/(mv?220:480))*(mv?.2:.14),
 draw(t,far){const N=5;g.save();
  // link lines
  g.globalCompositeOperation='lighter';g.strokeStyle='rgba(170,200,255,.35)';g.lineWidth=.8;g.beginPath();const P=[];for(let i=0;i<N;i++){const a=-1.95+i/(N-1)*1.65,d=20+i*3+(i===1||i===2?10:0),b=Math.sin(t/500+i*1.3)*2.5;P.push([Math.cos(a)*d+14,Math.sin(a)*d+b-2,a])}g.moveTo(2,0);for(const[x,y]of P)g.lineTo(x,y);g.stroke();
  g.globalCompositeOperation='source-over';
  for(let i=0;i<N;i++){const[x,y,a]=P[i],L=[30,36,32,24,16][i]*(far?.85:1),W=L*.2;g.save();g.translate(x,y);g.rotate(a+1.5708+.15);const gr=g.createLinearGradient(-W,0,W,0);gr.addColorStop(0,'#2a2a78');gr.addColorStop(.45,'#8aa8ff');gr.addColorStop(.55,'#ffffff');gr.addColorStop(1,'#4a4ab8');g.fillStyle=gr;g.beginPath();g.moveTo(0,-L*.62);g.lineTo(W,-L*.1);g.lineTo(0,L*.38);g.lineTo(-W,-L*.1);g.closePath();g.fill();g.strokeStyle='rgba(225,235,255,.95)';g.lineWidth=1;g.stroke();
   const tw=.5+.5*Math.sin(t/260+i*2);g.globalCompositeOperation='lighter';g.fillStyle=`rgba(255,255,255,${.6+.4*tw})`;const s=2+2*tw;g.beginPath();g.moveTo(0,-L*.62-s);g.lineTo(s*.3,-L*.62);g.lineTo(0,-L*.62+s);g.lineTo(-s*.3,-L*.62);g.fill();g.fillRect(-s,-L*.62-.4,s*2,.8);g.restore()}
  g.restore()},
 fx(t,x,y){const r1=wSR(5);g.save();g.globalCompositeOperation='lighter';for(let i=0;i<8;i++){const a=t/1600*(i%2?1:-1)+r1()*6.28,rr=34+r1()*20,xx=x+Math.cos(a)*rr,yy=y-34+Math.sin(a)*rr*.35,tw=.5+.5*Math.sin(t/200+i);g.fillStyle=`rgba(220,230,255,${tw})`;const s=1+2*tw;g.fillRect(xx-s,yy-.4,s*2,.8);g.fillRect(xx-.4,yy-s,.8,s*2)}g.restore()}};
WNG.phoenix={au:'255,140,40',n:'ปีกฟีนิกซ์',fl:(t,mv)=>Math.sin(t/(mv?150:330))*(mv?.42:.3),
 draw(t,far){g.save();
  wBird(t,(k,x,y,a,len,i)=>{if(k==='c')return;g.save();g.translate(x,y);g.rotate(a+1.5708);const L=len*(k==='p'?1.15:1)*(1+.1*Math.sin(t/80+i*1.9)),W=k==='p'?8:7,w2=Math.sin(t/70+i)*2.4;
   const gr=g.createLinearGradient(0,0,0,-L);gr.addColorStop(0,'#ffe27a');gr.addColorStop(.35,'#ff9a2a');gr.addColorStop(.75,'#e0340e');gr.addColorStop(1,'rgba(160,20,10,0)');g.fillStyle=gr;
   g.beginPath();g.moveTo(-W*.5,0);g.bezierCurveTo(-W,-L*.4,-W*.2+w2,-L*.8,w2,-L);g.bezierCurveTo(W*.3+w2,-L*.75,W,-L*.4,W*.5,0);g.closePath();g.fill();
   g.globalCompositeOperation='lighter';const g2=g.createLinearGradient(0,0,0,-L*.7);g2.addColorStop(0,'rgba(255,255,220,.9)');g2.addColorStop(1,'rgba(255,200,80,0)');g.fillStyle=g2;g.beginPath();g.moveTo(-W*.18,0);g.quadraticCurveTo(w2*.5,-L*.5,0,-L*.7);g.quadraticCurveTo(W*.2,-L*.4,W*.18,0);g.fill();g.restore()});
  g.globalCompositeOperation='lighter';g.lineCap='round';g.strokeStyle='rgba(255,240,180,.95)';g.lineWidth=3.4;g.beginPath();g.moveTo(1,-1);g.lineTo(18,-21);g.lineTo(36,-31);g.stroke();g.restore()},
 fx(t,x,y){const r1=wSR(9);g.save();g.globalCompositeOperation='lighter';for(let i=0;i<12;i++){const ph=(t/1100+r1())%1,sx=x+(r1()-.5)*110,yy=y-10-ph*90,a=1-ph;wBlob(sx+Math.sin(ph*7+i)*7,yy,2+3*(1-ph),[[0,`rgba(255,240,170,${a})`],[.5,`rgba(255,130,30,${a*.7})`],[1,'rgba(255,40,0,0)']])}g.restore()}};

WNG.prism={au:'255,200,255',n:'ปีกปริซึม',fl:(t,mv)=>Math.sin(t/(mv?150:330))*(mv?.42:.3),
 draw(t,far){const RB=['#ff6a6a','#ffb44a','#fff06a','#6ae68a','#6ab4ff','#c47aff'];
  wBird(t,(k,x,y,a,len,i,n)=>{g.save();g.translate(x,y);g.rotate(a+1.5708);const L=len*(1+.04*Math.sin(t/300+i)),c=RB[(i+(k==='s'?2:k==='c'?4:0))%6];
   wFeather(L,k==='c'?7:8,'#ffffff',c,k==='p'?c:null,'rgba(90,60,120,.5)');g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=.6;g.beginPath();g.moveTo(0,-1);g.lineTo(0,-L*.8);g.stroke();g.restore()});
  g.save();g.lineCap='round';g.strokeStyle='#fffaff';g.lineWidth=5;g.beginPath();g.moveTo(1,-1);g.lineTo(18,-21);g.lineTo(36,-31);g.stroke();g.restore()}};
let WFLY=0;WNG.dragon.st=1;const WEV={ws:'seraph',wd:'dragon',wl:'luna',wa:'astral',wp:'phoenix',wr:'prism'},WST={},WCV=[null,null];
/* v0.9.9 frame cache: key → canvas drawn once at a resolution bucket; ~24 MB cap, oldest out first; at most 2 builds per frame */
const SFC=new Map();let SFCB=2,SFCPX=0;
function sfcKs(){const M=g.getTransform();return Math.max(1,Math.min(2.5,Math.ceil(Math.hypot(M.a,M.b)*2)/2))}
function sfcGet(key,ks,W,H,X0,Y0,draw){const k=key+'@'+ks;let c=SFC.get(k);if(c)return c;if(SFCB<=0)return null;SFCB--;c=document.createElement('canvas');c.width=Math.ceil(W*ks);c.height=Math.ceil(H*ks);const q=c.getContext('2d'),og=g;g=q;q.setTransform(ks,0,0,ks,-X0*ks,-Y0*ks);try{draw()}catch(e){}finally{g=og}
 SFC.set(k,c);SFCPX+=c.width*c.height;while(SFCPX>6e6&&SFC.size>1){const[k0,c0]=SFC.entries().next().value;SFCPX-=c0.width*c0.height;SFC.delete(k0)}return c}
const WNF=6,WPER=1885;
const WNED={mxjet:1,mxsun:1,w6d:1,w6e:1,w6f:1};/* these have dark plates of their own */
function wingEdge(k){if(!WNED[k])edgeUnder(g.canvas,.65).put()}
function wingFrame(k,W,t,far,ks){const fr=W.st?0:Math.floor((((t%WPER)+WPER)%WPER)/WPER*WNF),tf=fr*WPER/WNF;return sfcGet(`w${k}${far?1:0}${fr}`,ks,150,190,-34,-112,()=>{W.draw(tf,far);wingEdge(k)})}
function drawWings(k,o,t,hi){const W=WNG[k];if(!W)return;if(hi&&DRS<.8)hi=false;emiPush({k:'wing',w:k,o:{mv:o.mv,f:o.f,fl:o.fl,bs:o.bs}});const fl=o.fl!=null?o.fl:W.fl(t,!!o.mv),f=o.f||1,M=g.getTransform(),ks=Math.min(4,Math.hypot(M.a,M.b)||1),pu=.5+.5*Math.sin(t/260),beat=1-.08*Math.max(0,o.bs!=null?o.bs:Math.sin(t/(o.mv?150:330)));
 for(const side of[-1,1]){const far=side!==f,sx=.98*(far?.92:1),sy=.98*(far?.95:1)*beat,rot=-fl-(far?.05:0);
  const sc=wingFrame(k,W,t,far,sfcKs());g.save();g.translate(side*3,-30);g.scale(side*sx,sy);g.rotate(rot);
  /* glow: one blurred low-resolution picture per wing frame (wG…), pulsed with alpha; no blur on the screen (v0.9.964) */
  if(GFX>0&&hi&&!NOGLW&&sc){const fr=W.st?0:Math.floor((((t%WPER)+WPER)%WPER)/WPER*WNF),gl=sfcGet(`wG${k}${far?1:0}${fr}`,1.25,182,222,-50,-128,()=>{g.shadowColor=`rgb(${W.au})`;g.shadowBlur=9.5;g.drawImage(sc,-34,-112,150,190)});if(gl){const ga=g.globalAlpha;g.globalAlpha=ga*(.72+.28*pu);g.drawImage(gl,-50,-128,182,222);g.globalAlpha=ga}}
  if(sc)g.drawImage(sc,-34,-112,150,190);else W.draw(t,far);g.restore()}}
/* v0.8.33 emissive pass: refined gear and wings stay bright in the dark.
   LK = how dark it is (field dusk 0..1, dark maps 1). While characters draw, glowing parts queue themselves
   with their current transform; after the dusk/darkness overlays, emiPass() redraws them additively. */
let LK=0,EMQ=[],EMIN=0,EMH=false;
function lightK(){if(!MAP||GFX<1||window.__EMI===0)return 0;let k=ngMode()==='light'?0:duskK();if(MAP.dark||(typeof etHas==='function'&&etHas('dark')))k=Math.max(k,.55);return k}
let EMLG=null,EMX=0,EMY=0;const EBC=[];let EBI=0;
function emiPush(a){if(LK>0&&!EMIN&&!EMH&&(g===main||g===EMLG)&&EMQ.length<400){a.M=g.getTransform();if(g===EMLG){a.M.e+=EMX;a.M.f+=EMY}a.A=g.globalAlpha;EMQ.push(a)}}
const chLv=o=>Math.max(o.wr|0,o.ar|0,o.hrf|0,+String(o.sd||'').slice(1)||0);
/* draw the body once into a device-pixel layer, blit it now and again in emiPass */
function bodyLayer(e,c,o,t){const M=e.M;let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const[x,y]of[[-75,-140],[75,-140],[-75,40],[75,40]]){const X=M.a*x+M.c*y+M.e,Y=M.b*x+M.d*y+M.f;x0=Math.min(x0,X);y0=Math.min(y0,Y);x1=Math.max(x1,X);y1=Math.max(y1,Y)}
 x0=Math.floor(x0);y0=Math.floor(y0);const w=Math.ceil(x1-x0),h=Math.ceil(y1-y0);if(w<2||h<2||w>1800||h>1800)return null;const cv=EBC[EBI]||(EBC[EBI]=document.createElement('canvas'));EBI++;if(cv.width<w||cv.height<h){cv.width=Math.max(cv.width,w);cv.height=Math.max(cv.height,h)}
 const q=cv.getContext('2d'),og=g,oe=EMLG;q.setTransform(1,0,0,1,0,0);q.globalAlpha=1;q.globalCompositeOperation='source-over';q.clearRect(0,0,w,h);q.setTransform(M.a,M.b,M.c,M.d,M.e-x0,M.f-y0);g=q;EMLG=q;EMX=x0;EMY=y0;try{drawChar0(c,o,t)}finally{g=og;EMLG=oe}return{cv,x0,y0,w,h}}
const EMG={};let EMGn=0;function emiSpr(rgb){const k=rgb.map(v=>Math.min(255,Math.round(v/51)*51)).join(',');if(!EMG[k]&&EMGn>300){for(const q in EMG)delete EMG[q];EMGn=0}if(!EMG[k])EMGn++;let c=EMG[k];if(!c){c=EMG[k]=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),gr=x.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,`rgba(${k},.9)`);gr.addColorStop(.35,`rgba(${k},.38)`);gr.addColorStop(1,`rgba(${k},0)`);x.fillStyle=gr;x.fillRect(0,0,64,64)}return c}
const WGC={seraph:[255,236,170],dragon:[255,110,60],luna:[150,190,255],astral:[180,140,255],phoenix:[255,150,50],prism:null};
/* wing glow is drawn into a small layer, the owner's body silhouette is cut out of it, then the layer is added: wings stay behind the character */
const EWC=[null,null];
function emiWing(e,b,L,t){const M=e.M,c=WGC[e.w]||hsl2((t/9)%360,1,.65);let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const[x,y]of[[-92,-140],[92,-140],[-92,22],[92,22]]){const X=M.a*x+M.c*y+M.e,Y=M.b*x+M.d*y+M.f;x0=Math.min(x0,X);y0=Math.min(y0,Y);x1=Math.max(x1,X);y1=Math.max(y1,Y)}
 x0=Math.floor(x0);y0=Math.floor(y0);const RS=.5,w=Math.ceil((x1-x0)*RS),h=Math.ceil((y1-y0)*RS);if(w<2||h<2||w>1600||h>1600)return;
 for(let i=0;i<2;i++){const cv=EWC[i]||(EWC[i]=document.createElement('canvas'));if(cv.width<w||cv.height<h){cv.width=Math.max(cv.width,w);cv.height=Math.max(cv.height,h)}}
 const A=EWC[0],q=A.getContext('2d'),og=g;q.setTransform(1,0,0,1,0,0);q.clearRect(0,0,w,h);q.globalCompositeOperation='lighter';q.setTransform(M.a*RS,M.b*RS,M.c*RS,M.d*RS,(M.e-x0)*RS,(M.f-y0)*RS);
 g=q;try{q.globalAlpha=.22*L;q.drawImage(emiSpr(c),-72,-122,144,134);q.globalAlpha=.28*L;drawWings(e.w,e.o,t,false)}finally{g=og}
 if(b&&!(b.o&&b.o.dead)){const B=EWC[1],r=B.getContext('2d');r.setTransform(1,0,0,1,0,0);r.clearRect(0,0,w,h);r.globalCompositeOperation='source-over';r.globalAlpha=1;r.setTransform(b.M.a*RS,b.M.b*RS,b.M.c*RS,b.M.d*RS,(b.M.e-x0)*RS,(b.M.f-y0)*RS);
  if(b.hd){const m=b.hd.M;r.setTransform(m.a*RS,m.b*RS,m.c*RS,m.d*RS,(m.e-x0)*RS,(m.f-y0)*RS);r.drawImage(b.hd.cv,HBX,HBY,HBW,HBH)}else{const ns=NOSH,wf=WFLY;g=r;NOSH=1;WFLY=1;try{drawChar(b.c,b.o,t)}catch(err){}finally{g=og;NOSH=ns;WFLY=wf}}
  q.setTransform(1,0,0,1,0,0);q.globalAlpha=1;q.globalCompositeOperation='destination-out';q.drawImage(B,0,0,w,h,0,0,w,h)}
 g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='lighter';g.drawImage(A,0,0,w,h,x0,y0,w/RS,h/RS);g.restore()}
function emiPass(t){if(!EMQ.length)return;const L=LK;g.save();EMIN=1;try{
 for(let ei=0;ei<EMQ.length;ei++){const e=EMQ[ei];if(!(e.A>.98))continue;g.setTransform(e.M);g.globalCompositeOperation='lighter';g.shadowBlur=0;
  if(e.k==='wing'){if(DRS<.75)continue;let b=null;for(let j=ei+1;j<EMQ.length&&j<ei+4;j++)if(EMQ[j].k==='body'){b=EMQ[j];break}else if(EMQ[j].k==='wing')break;
   const bo=b&&b.o,blv=bo?Math.max(bo.wr|0,bo.ar|0,bo.hrf|0,+String(bo.sd||'').slice(1)||0):0;
   if(blv>=7&&!bo.dead&&!(bo.sit&&bo.vd)){const c=WGC[e.w]||hsl2((t/9)%360,1,.65);g.globalAlpha=.22*L;g.drawImage(emiSpr(c),-72,-122,144,134);g.globalAlpha=.28*L;drawWings(e.w,e.o,t,false)}else emiWing(e,b,L,t)}
  else if(e.k==='rf'){const c=rfRGB(e.l,t),R=e.l>=10?18:e.l>=9?15:13;g.globalAlpha=(e.l>=10?.45:.32)*L*(.8+.2*Math.sin(t/380));g.drawImage(emiSpr(c),e.x-R,e.y-R,R*2,R*2)}
  else if(e.k==='halo'){g.globalAlpha=.6*L;hatHalo(e.l,t);hatSparks(e.l,t)}
  else if(e.k==='aura'){g.globalAlpha=.6*L;groundAura(e.l,t)}
  else if(e.k==='body'){const o=e.o;if(o.dead||o.sit&&o.vd)continue;const lv=Math.max(o.wr|0,o.ar|0,o.hrf|0,+String(o.sd||'').slice(1)||0);if(lv<7)continue;const k=lv>=10?1:lv>=9?.8:.6,c=lv>=10?hsl2((t/8)%360,1,.75):rfRGB(lv,t);
   g.globalAlpha=.42*L*k;g.drawImage(emiSpr([255,244,225]),-62,-98,124,124);g.globalAlpha=.28*L*k;g.drawImage(emiSpr(c),-70,-110,140,140);
   g.globalCompositeOperation='source-over';g.globalAlpha=.62*L*k;if(e.hd){g.save();g.setTransform(e.hd.M);g.drawImage(e.hd.cv,HBX,HBY,HBW,HBH);g.restore()}else if(e.ly){const Y=e.ly;g.save();g.setTransform(1,0,0,1,0,0);g.drawImage(Y.cv,0,0,Y.w,Y.h,Y.x0,Y.y0,Y.w,Y.h);g.restore()}else{const ns=NOSH,wf=WFLY;NOSH=1;WFLY=1;try{drawChar(e.c,o,t)}finally{NOSH=ns;WFLY=wf}}
   g.globalCompositeOperation='lighter';for(let i=0;i<(lv>=10?7:4);i++){const u=((t/900)+i/7)%1,x=Math.sin(i*2.3+t/700)*14,y=-14-i*7-u*10,s=(1-Math.abs(u-.5)*2)*2.4*k;g.globalAlpha=L;g.fillStyle=`rgb(${c[0]},${c[1]},${c[2]})`;g.fillRect(x-s,y-.4,s*2,.8);g.fillRect(x-.4,y-s,.8,s*2);g.fillStyle='#fff';g.fillRect(x-.5,y-.5,1,1)}}}
 }finally{EMIN=0;EMQ.length=0;g.restore()}}

function wingPlayer(o,x,y,t,draw,hi){const k=WEV[o.ey],mv=!!o.mv,f=o.f||1,key=o.name||'?',st=WST[key]||(WST[key]={ln:0,am:1,lt:t,k:mv?1:0,ph:0}),dt=Math.min(.1,Math.max(0,(t-st.lt)/1000));st.lt=t;const fe=flyStep(st,k,mv,dt);
 st.ln+=((mv?.1*f:0)-st.ln)*Math.min(1,dt*4);st.am+=((mv?.45:1)-st.am)*Math.min(1,dt*3);
 const sit=!!o.sit,wb=Math.sin(st.ph-.9),fy=sit?4:21+st.am*(2.6*Math.sin(t/820)+.8*Math.sin(t/1370+1.3))+(1-.5*fe)*wb,ln=st.ln*1.4+.015*wb*fe+.02*(1-fe)*Math.sin(t/1100);if(!sit&&!o.dead){o.__flyT=t;o.__flyM=fe;o.__flyB=wb}
 g.save();g.translate(x,y);const ss=1-(fy-21)*.03;g.fillStyle='rgba(0,0,0,.13)';g.beginPath();g.ellipse(0,0,10*ss,3.4*ss,0,0,7);g.fill();if(!o.dead){if(o.ar>=7)groundAura(o.ar,t);if(CLS[o.c]&&CLS[o.c].t3){const J=CJ[o.c]||CJ.nv;g.save();g.globalAlpha=.22+.12*Math.sin(t/300);g.fillStyle=J.tr;el(0,0,22,8);g.restore()}}
 g.translate(0,-fy);g.save();g.translate(0,-24);g.rotate(ln);g.translate(0,24);drawWings(k,{mv,f,fl:st.fl,bs:st.bs},t,hi);g.restore();
 const om=o.mv,ow=o.wk;o.mv=false;o.wk=0;o.__ln=ln;o.__fy=fy;g.translate(-x,-y);const ns=NOSH,wf=WFLY;NOSH=1;WFLY=1;try{draw()}finally{NOSH=ns;WFLY=wf;o.mv=om;o.wk=ow;o.__ln=0;o.__fy=0}g.restore()}

/* ===== v0.8.18: unique rainbow monsters ===== */
const UNPAL=['255,90,90','255,180,60','255,240,90','90,230,120','90,170,255','190,110,255'],RBC=UNPAL.map(c=>`rgb(${c})`);
const UAF=['warp','split','reflect','regen','burst'],UAFN={warp:'วาร์ป',split:'แยกร่าง',reflect:'สะท้อน',regen:'ฟื้นพลัง',burst:'ระเบิด'};
const uAff=m=>UAF[Math.abs(m.id|0)%5],UQS={};let UQP=1/1200;
const uqS=()=>UQS[MAP.id]||(UQS[MAP.id]={k:0,cd:0});
function uShield(m){const T=MT[m.t];if(!T||!T.un)return false;for(const o of mobs.values()){const O=MT[o.t];if(O&&O.umn&&O.ub===T.ub&&dist(o.rx==null?o.x:o.rx,o.ry==null?o.y:o.ry,m.rx==null?m.x:m.rx,m.ry==null?m.y:m.ry)<700)return true}return false}
function uniqRoll(m){if(!m||m.ex||!MAP||MAP.tower||MAP.arena||!UQT[m.t]||m.sm)return m;const S=uqS();if(now()<S.cd)return m;for(const o of mobs.values())if(MT[o.t].un)return m;if(R()>=Math.min(.03,UQP*(1+S.k/250)))return m;return uniqMake(m)}
function uniqMake(m){const[u,mn]=UQT[m.t];m.t=u;m.hp=MT[u].hp;m.b=-2;m.tg='';uqS().k=0;
 for(let i=0;i<4;i++){const a=i*1.571+.785,mm=spawnMob(mn,cl(m.x+Math.cos(a)*95,60,WS-60),cl(m.y+Math.sin(a)*55,60,WS-60),-2);mm.ld=m.id}
 uAnnounce(m);return m}
function uAnnounce(m){if(!me||!MAP)return;const T=MT[m.t];sys(`🌈 มีบางสิ่งส่องประกายใน${MAP.n}… ${T.n} (${UAFN[uAff(m)]}) ปรากฏตัว!`);sfx('mvp');toast(`🌈 ${T.n} ปรากฏตัวในแมพนี้!`)}
function uTick(m,T,t,dt,pl){const af=uAff(m);
 if(af==='regen'&&m.hp>0&&uShield(m))m.hp=Math.min(mxh(m),m.hp+mxh(m)*.01*dt);
 if(af==='split'&&!m.usp&&m.hp<mxh(m)*.5){m.usp=1;const mn=UQT[T.ub][1];for(let i=0;i<2;i++){const mm=spawnMob(mn,cl(m.x+(i?80:-80),60,WS-60),cl(m.y+24,60,WS-60),-2);mm.ld=m.id;mm.tg=m.tg}pushFx('warp',m.x,m.y,0,0,0)}
 if(af==='warp'&&m.tg){if(!m.uw)m.uw=t+6000;else if(t>m.uw){m.uw=t+7000;const a=pl.find(q=>q.p===m.tg);if(a){pushFx('warp',m.x,m.y,0,0,0);m.x=cl(a.x+(R()-.5)*170,60,WS-60);m.y=cl(a.y+(R()-.5)*90,60,WS-60);snap(m,m.x,m.y);pushFx('warp',m.x,m.y,0,0,0)}}}}
function uLoot(T,x,y){const n=5+Math.floor(R()*8)+(me.pet&&me.pet.rb?2:0),got=[`เศษปริซึม x${n}`];addItem('pshard',n);
 if(T.pc&&IT[T.pc]&&R()<.03){addItem(T.pc,1);got.push(IT[T.pc].n);sfx('mvp')}
 if(R()<.01){const L=['uprism','ucloak','uglass','uegg'],id=L[Math.floor(R()*L.length)];addItem(id,1);got.push(IT[id].n);sfx('mvp');toast(`🌈 ได้ไอเทมยูนีก: ${IT[id].n}!`)}
 me.uk=Array.isArray(me.uk)?me.uk:[];if(!me.uk.includes(T.ub))me.uk.push(T.ub);me.lud=MT[T.ub]?MT[T.ub].d:'';cnt('uk');
 logAdd(`<span class="j">🌈 ${esc(got.join(' · '))}</span>`);for(let i=0;i<14;i++)addFx('pt',x,y-30,(R()-.5)*260,-R()*240,900,{c:RBC[i%6]});save(true)}
function unGlows(S){if(S.ug)return S.ug;const keep=[S.eg,S.egc],a=[];for(const c of UNPAL){S.eg=null;S.egc=null;a.push(eGlow(S,c))}S.eg=keep[0];S.egc=keep[1];return S.ug=a}
function unUnder(m,T,t,sh){g.save();g.translate(m.rx,m.ry);g.scale(1,.38);const R1=T.r*(T.sc||1)*1.15;
 const cg=g.createConicGradient?g.createConicGradient(t/900,0,0):null;if(cg){UNPAL.forEach((c,i)=>cg.addColorStop(i/6,`rgba(${c},.85)`));cg.addColorStop(1,`rgba(${UNPAL[0]},.85)`)}
 g.fillStyle=cg||'rgba(255,220,255,.5)';g.globalAlpha=.22;g.beginPath();g.arc(0,0,R1*.8,0,7);g.fill();g.globalAlpha=1;g.strokeStyle=cg||'#fff';g.lineWidth=6;g.beginPath();g.arc(0,0,R1*.8,0,7);g.stroke();g.lineWidth=2;g.setLineDash([10,8]);g.rotate(-t/1300);g.beginPath();g.arc(0,0,R1*.62,0,7);g.stroke();g.setLineDash([]);
 g.rotate(t/600);for(let i=0;i<6;i++){const a=i*1.047;g.fillStyle=`rgba(${UNPAL[i]},.95)`;g.beginPath();g.arc(Math.cos(a)*R1*.8,Math.sin(a)*R1*.8,4,0,7);g.fill()}g.restore()}
function unGlow(S,t,i0){const G=unGlows(S),P=S.egp;g.save();if(i0!=null){g.globalAlpha*=.8+.2*Math.sin(t/260);g.drawImage(G[i0%6],S.x-P,S.y-P,S.w+2*P,S.h+2*P);g.restore();return}
 for(let i=0;i<6;i++){const a=t/320+i*1.0472;g.globalAlpha=.8;g.drawImage(G[i],S.x-P+Math.cos(a)*2.2,S.y-P+Math.sin(a)*2.2,S.w+2*P,S.h+2*P)}
 g.globalCompositeOperation='lighter';g.globalAlpha=.3+.15*Math.sin(t/200);g.drawImage(G[Math.floor(t/380)%6],S.x-P,S.y-P,S.w+2*P,S.h+2*P);g.restore()}
function unSpark(m,T,t,sh){const H=T.h||60;g.save();g.globalCompositeOperation='lighter';for(let i=0;i<9;i++){const p=((t/1500)+i/9)%1,c=UNPAL[i%6],x=m.rx+Math.sin(i*2.3+t/800)*T.r*1.2,y=m.ry-6-p*H*1.1,a=1-p,s=1.5+2.5*(1-p);g.fillStyle=`rgba(${c},${a})`;g.fillRect(x-s,y-.6,s*2,1.2);g.fillRect(x-.6,y-s,1.2,s*2)}
 const cy=m.ry-H-14+Math.sin(t/400)*2;for(let i=0;i<6;i++){const a=t/700+i*1.047,x=m.rx+Math.cos(a)*14,y=cy+Math.sin(a)*4;g.fillStyle=`rgba(${UNPAL[i]},.95)`;g.beginPath();g.arc(x,y,2.6,0,7);g.fill()}
 if(sh){g.globalAlpha=.16+.06*Math.sin(t/240);g.strokeStyle=`hsl(${(t/6)%360},90%,75%)`;g.lineWidth=2.5;g.beginPath();g.ellipse(m.rx,m.ry-H*.45,T.r*1.5,H*.62,0,0,7);g.stroke();g.globalAlpha*=.5;g.fillStyle='rgba(230,210,255,.6)';g.fill()}g.restore()}
/* item icons for prism things (drawn in a 80x80 box) */
const UIC={
 pshard(x){const R=RBC,cr=(cx,cy,s,r)=>{x.save();x.translate(cx,cy);x.rotate(r);x.beginPath();x.moveTo(0,-18*s);x.lineTo(8*s,-4*s);x.lineTo(5*s,16*s);x.lineTo(-6*s,14*s);x.lineTo(-8*s,-2*s);x.closePath();const gr=x.createLinearGradient(-8*s,-18*s,8*s,16*s);R.forEach((c,i)=>gr.addColorStop(i/5,c));x.fillStyle=gr;x.fill();x.strokeStyle=OL;x.lineWidth=2;x.stroke();x.fillStyle='rgba(255,255,255,.7)';x.beginPath();x.moveTo(0,-16*s);x.lineTo(3*s,-4*s);x.lineTo(-2*s,8*s);x.lineTo(-5*s,-2*s);x.closePath();x.fill();x.restore()};cr(28,48,.85,-.4);cr(54,50,.75,.5);cr(41,40,1.1,0)},
 uprism(x){x.save();x.translate(40,44);x.strokeStyle='#c8a050';x.lineWidth=2.6;x.beginPath();x.arc(0,-14,10,Math.PI*1.1,Math.PI*1.9);x.stroke();x.beginPath();x.moveTo(0,-16);x.lineTo(16,13);x.lineTo(-16,13);x.closePath();const gr=x.createLinearGradient(-14,-14,14,12);gr.addColorStop(0,'#e8f4ff');gr.addColorStop(.5,'#a8c8ff');gr.addColorStop(1,'#d8c0ff');x.fillStyle=gr;x.fill();x.strokeStyle=OL;x.lineWidth=2;x.stroke();
  x.strokeStyle='rgba(255,255,255,.95)';x.lineWidth=2.2;x.beginPath();x.moveTo(-32,-4);x.lineTo(-6,2);x.stroke();RBC.forEach((c,i)=>{x.strokeStyle=c;x.lineWidth=2.4;x.beginPath();x.moveTo(6,2);x.lineTo(34,-9+i*4.4);x.stroke()});x.restore()},
 ucloak(x){x.save();x.translate(40,40);x.beginPath();x.moveTo(-10,-26);x.quadraticCurveTo(0,-30,10,-26);x.quadraticCurveTo(20,0,26,28);x.quadraticCurveTo(12,22,6,30);x.quadraticCurveTo(0,24,-6,30);x.quadraticCurveTo(-12,22,-26,28);x.quadraticCurveTo(-20,0,-10,-26);x.closePath();const gr=x.createLinearGradient(-26,-26,26,30);RBC.forEach((c,i)=>gr.addColorStop(i/5,c));x.globalAlpha=.9;x.fillStyle=gr;x.fill();x.globalAlpha=1;x.strokeStyle=OL;x.lineWidth=2;x.stroke();x.fillStyle='#ffd65a';x.beginPath();x.arc(0,-24,4,0,7);x.fill();x.stroke();x.restore()},
 uglass(x){x.save();x.translate(40,42);x.strokeStyle=OL;x.lineWidth=2.4;x.beginPath();x.moveTo(-4,-2);x.quadraticCurveTo(0,-6,4,-2);x.stroke();for(const s of[-1,1]){x.save();x.translate(s*15,0);x.beginPath();x.moveTo(0,-11);x.lineTo(11,0);x.lineTo(0,11);x.lineTo(-11,0);x.closePath();const gr=x.createLinearGradient(-11,-11,11,11);RBC.forEach((c,i)=>gr.addColorStop(i/5,c));x.fillStyle=gr;x.fill();x.strokeStyle='#c8a050';x.lineWidth=2.4;x.stroke();x.fillStyle='rgba(255,255,255,.8)';x.beginPath();x.moveTo(-3,-6);x.lineTo(1,-6);x.lineTo(-5,2);x.closePath();x.fill();x.restore()}x.restore()},
 uegg(x){x.save();x.translate(40,44);x.beginPath();x.ellipse(0,0,17,22,0,0,7);x.fillStyle='#f6f0ff';x.fill();x.save();x.clip();RBC.forEach((c,i)=>{x.strokeStyle=c;x.lineWidth=3.4;x.beginPath();for(let k=-20;k<=20;k+=4)x.lineTo(k,-12+i*5+(k/4%2?-2:2));x.stroke()});x.restore();x.strokeStyle=OL;x.lineWidth=2;x.beginPath();x.ellipse(0,0,17,22,0,0,7);x.stroke();x.fillStyle='rgba(255,255,255,.85)';x.beginPath();x.ellipse(-7,-10,3,6,-.4,0,7);x.fill();x.restore()}};
