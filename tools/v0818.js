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
const WEV={ws:'seraph',wd:'dragon',wl:'luna',wa:'astral',wp:'phoenix',wr:'prism'},WST={},WCV=[null,null];
function drawWings(k,o,t,hi){const W=WNG[k];if(!W)return;const fl=W.fl(t,!!o.mv),f=o.f||1,M=g.getTransform(),ks=Math.min(4,Math.hypot(M.a,M.b)||1),pu=.5+.5*Math.sin(t/260),beat=1-.08*Math.max(0,Math.sin(t/(o.mv?150:330)));
 for(const side of[-1,1]){const far=side!==f,sx=.98*(far?.92:1),sy=.98*(far?.95:1)*beat,rot=-fl-(far?.05:0);
  if(GFX>0&&hi){const ci=side>0?1:0,c=WCV[ci]||(WCV[ci]=document.createElement('canvas')),X0=-24,Y0=-96,WW=124,HH=150,pw=Math.ceil(WW*ks),ph=Math.ceil(HH*ks);if(c.width<pw||c.height<ph){c.width=Math.max(c.width,pw);c.height=Math.max(c.height,ph)}
   const q=c.getContext('2d');q.setTransform(1,0,0,1,0,0);q.clearRect(0,0,pw,ph);q.setTransform(ks,0,0,ks,-X0*ks,-Y0*ks);q.rotate(rot);const G=g;g=q;try{W.draw(t,far)}finally{g=G}
   g.save();g.translate(side*3,-30);g.scale(side*sx,sy);g.shadowColor=`rgba(${W.au},${.75+.25*pu})`;g.shadowBlur=(5+4*pu)*ks;g.drawImage(c,0,0,pw,ph,X0,Y0,pw/ks,ph/ks);g.restore()}
  else{g.save();g.translate(side*3,-30);g.scale(side*sx,sy);g.rotate(rot);W.draw(t,far);g.restore()}}}
function wingPlayer(o,x,y,t,draw,hi){const k=WEV[o.ey],mv=!!o.mv,f=o.f||1,key=o.name||'?',st=WST[key]||(WST[key]={ln:0,am:1,lt:t}),dt=Math.min(.1,Math.max(0,(t-st.lt)/1000));st.lt=t;
 st.ln+=((mv?.1*f:0)-st.ln)*Math.min(1,dt*6);st.am+=((mv?.45:1)-st.am)*Math.min(1,dt*4);
 const sit=!!o.sit,fy=sit?3:13+st.am*(2.6*Math.sin(t/820)+.8*Math.sin(t/1370+1.3)),ln=st.ln+(mv?0:.02*Math.sin(t/1100));
 g.save();g.translate(x,y);const ss=1-(fy-13)*.03;g.fillStyle='rgba(0,0,0,.15)';g.beginPath();g.ellipse(0,0,11*ss,3.8*ss,0,0,7);g.fill();
 g.translate(0,-fy);g.translate(0,-24);g.rotate(ln);g.translate(0,24);drawWings(k,{mv,f},t,hi);
 const om=o.mv,ow=o.wk;o.mv=false;o.wk=0;g.translate(-x,-y);const ns=NOSH;NOSH=1;try{draw()}finally{NOSH=ns;o.mv=om;o.wk=ow}g.restore()}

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
function uHitMod(m,dmg){const T=MT[m.t];if(!T||!(dmg>0)||!me)return dmg;const D=der(me);
 if(D.eb.prz){me.przN=(me.przN|0)+1;if(me.przN%6===0){const k=lastEK&&now()-lastEK.t<600?lastEK.k:1,d2=Math.round(dmg*(k<1?1/k:1)*1.25);if(d2>dmg)num(m.rx,m.ry-(T.h||40)-18,'🌈+'+(d2-dmg),'#ff9ad8',1.1);dmg=d2}}
 if(T.un){if(uShield(m)&&!(m._shT>now())){m._shT=now()+1600;addFx('txt',m.rx,m.ry-(T.h||40)-34,0,0,1100,{s:'โล่รุ้ง! ตีบริวารก่อน',c:'#e0b8ff'})}
  if(uAff(m)==='reflect'&&!me.dead){const r=Math.max(1,Math.round(dmg*.05));setTimeout(()=>{if(me&&!me.dead)hurtMe(r,T,m)},120)}}
 return dmg}
function uEgg(x){const ks=Object.keys(PETS),d=PETS[me.lud]?me.lud:ks[Math.floor(R()*ks.length)],ti=petMT(d);me.pet={d,n:clip(ti>=0?MT[ti].n:'สัตว์เลี้ยง',12),cl:250,hu:70,rb:1};me._eb=null;delItem(x,1);sfx('jlvl');toast('ไข่ฟักแล้ว! ได้สัตว์เลี้ยงสายรุ้ง');logAdd(`<span class="j">🌈 ฟักไข่สายรุ้ง: ${esc(me.pet.n)}</span>`);for(let i=0;i<12;i++)addFx('pt',me.x,me.y-30,(R()-.5)*200,-R()*200,800,{c:RBC[i%6]});renderBar();save(true)}
