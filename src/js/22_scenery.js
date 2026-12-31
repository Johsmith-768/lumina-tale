/* ---------- scenery v2: static props are drawn once into an outlined, shaded sprite and reused ---------- */
let DCACHE={},DRES=2,dresK=0;
/* a picture made in main memory (rcv) that is drawn every frame: an ordinary canvas takes its place */
function gcv(c){const o=document.createElement('canvas');o.width=c.width;o.height=c.height;o.getContext('2d').drawImage(c,0,0);c.width=c.height=0;return o}
function rcv(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;c.getContext('2d',{willReadFrequently:true});return c}
let SPB=2;let MKN=0;/* v0.99602: a new picture (monster, townsperson, own pose) was made in this frame, the others wait for the next one */
function trimCv(c){const w=c.width,h=c.height,A=new Uint32Array(c.getContext('2d').getImageData(0,0,w,h).data.buffer),T=0x09000000;let y0=0,y1=h-1,x0=w,x1=-1;const row=y=>{const r=y*w;for(let x=0;x<w;x++)if(A[r+x]>=T)return true;return false};
 while(y0<h&&!row(y0))y0++;if(y0>=h)return{c:document.createElement('canvas'),x:0,y:0,w:1,h:1};while(y1>y0&&!row(y1))y1--;
 for(let y=y0;y<=y1;y++){const r=y*w;for(let x=0;x<x0;x++)if(A[r+x]>=T){x0=x;break}for(let x=w-1;x>x1;x--)if(A[r+x]>=T){x1=x;break}}
 x0=Math.max(0,x0-1);y0=Math.max(0,y0-1);x1=Math.min(w-1,x1+1);y1=Math.min(h-1,y1+1);const o=document.createElement('canvas');o.width=x1-x0+1;o.height=y1-y0+1;o.getContext('2d').drawImage(c,-x0,-y0);return{c:o,x:x0,y:y0,w:o.width,h:o.height}}
function pxScale(){const k=Math.round(Math.min(2,Math.max(1,DPS*Z))*10)/10;if(k!==dresK){dresK=k;DRES=k;DCACHE={};MSPR.clear()}return k}
const drawDeco0=d=>{if(SCART[propKind(d.k)])propPut(d)};
/* screen-wide atmosphere per map (gradients pre-rendered once at low resolution) */
const ATV={};let cloudB=null;
function vigImg(rgb,a){const k=rgb+a+'|'+(W/H).toFixed(2);if(ATV[k])return ATV[k];const c=document.createElement('canvas');c.width=128;c.height=Math.max(32,Math.round(128*H/W));const x=c.getContext('2d'),gr=x.createRadialGradient(64,c.height/2,Math.min(128,c.height)*.32,64,c.height/2,Math.hypot(128,c.height)*.62);gr.addColorStop(0,`rgba(${rgb},0)`);gr.addColorStop(1,`rgba(${rgb},${a})`);x.fillStyle=gr;x.fillRect(0,0,128,c.height);return ATV[k]=c}
function linImg(rgb,a0,a1){const k='l'+rgb+a0+a1;if(ATV[k])return ATV[k];const c=document.createElement('canvas');c.width=4;c.height=64;const x=c.getContext('2d'),gr=x.createLinearGradient(0,0,0,64);gr.addColorStop(0,`rgba(${rgb},${a0})`);gr.addColorStop(1,`rgba(${rgb},${a1})`);x.fillStyle=gr;x.fillRect(0,0,4,64);return ATV[k]=c}
function seaAtmo(t){const vw=W/Z/2+60,vh=H/Z/2+80;g.save();
 if(GFX>0){g.globalCompositeOperation='lighter';for(let i=0;i<5;i++){const x=cam.x-vw+(((i*431+t/55)%(vw*2+240))+(vw*2+240))%(vw*2+240)-120,a=.05+.035*Math.sin(t/1900+i*1.7);if(a<=0)continue;g.globalAlpha=a;const gr=g.createLinearGradient(0,cam.y-vh,0,cam.y+vh);gr.addColorStop(0,'rgba(170,235,255,1)');gr.addColorStop(1,'rgba(170,235,255,0)');g.fillStyle=gr;g.beginPath();g.moveTo(x,cam.y-vh);g.lineTo(x+46,cam.y-vh);g.lineTo(x+150,cam.y+vh);g.lineTo(x+70,cam.y+vh);g.closePath();g.fill()}g.globalCompositeOperation='source-over'}
 g.strokeStyle='rgba(220,250,255,.55)';g.lineWidth=1.2;const n=GFX===2?220:GFX?110:50;for(let i=0;i<n;i++){const sp=.02+(i%4)*.012,x=(i*733+311)%WS+Math.sin(t/700+i)*6,y=(((i*1543+97)-t*sp)%WS+WS)%WS;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;const r=1.5+(i%3);g.globalAlpha=.7;g.beginPath();g.arc(x,y,r,0,7);g.stroke()}
 g.restore()}
function mfProps(t){const vw=W/Z/2+60,vh=H/Z/2+60;g.save();for(let i=0;i<14;i++){const x=(i*733+410)%(WS-300)+150,y=(i*1531+260)%(WS-300)+150;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;g.globalAlpha=1;BIGP.put(BIGP.pv(),x,y);for(let k=0;k<4;k++){const q=((t/1400)+k/4+i*.17)%1;g.globalAlpha=.4*(1-q);g.fillStyle='#c8c4bc';g.beginPath();g.arc(x+Math.sin(q*5+i)*6,y-8-q*60,5+q*12,0,7);g.fill()}}for(let i=0;i<90;i++){const x=(i*947+523)%(WS-200)+100,y=(i*2389+811)%(WS-200)+100;if(Math.abs(x-cam.x)>vw+60||Math.abs(y-cam.y)>vh+60)continue;if(Math.abs(x-200)<160&&Math.abs(y-1300)<160)continue;const k=i%6;g.globalAlpha=1;if(k===5){g.globalAlpha=.8+.2*Math.sin(t/300+i);prSt('glO',x,y-50,1.2,1.2);g.globalAlpha=1}BIGP.put(BIGP.mf(k),x,y)}g.restore()}
function atmo(t){if(!MAP)return;const th=MAP.theme;
  if(th==='sea')seaAtmo(t);
  if(MAP.id==='cathedral'&&GFX>0){const F=cpGlow('rgba(220,228,236,.5)'),vw=W/Z/2+200,vh=H/Z/2+200;g.save();g.globalAlpha=.32;for(let i=0;i<26;i++){const x=((i*977+t/40*(1+i%3))%WS),y=(i*1543+311)%WS;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;g.drawImage(F,x-170,y-90,340,180)}g.restore()}
 if(MAP.id==='mfactory'){const vw=W/Z/2+60,vh=H/Z/2+60;g.save();for(let i=0;i<160;i++){const bx=(i*1237+311)%WS,by0=(i*7919+97)%WS,L=((t/(2600+i%5*500))+i*.13)%1,x=bx+Math.sin(L*6+i)*12,y=by0-L*140;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;g.globalAlpha=Math.sin(L*Math.PI)*.85;g.fillStyle=i%4?'#ffa040':'#ffe08a';g.fillRect(x-1,y-1,2,2)}g.restore()}
 if(MAP.id==='starfall'){const vw=W/Z/2+40,vh=H/Z/2+40;g.save();for(let i=0;i<420;i++){const x=(i*1237+311)%WS,y=(i*7919+97)%WS;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;const a=.35+.45*Math.sin(t/(380+i%7*90)+i);if(a<=0)continue;g.globalAlpha=a;g.fillStyle=i%5?'#e8e0ff':'#ffe08a';const r=i%9?1.2:2.2;g.fillRect(x-r,y-.4,r*2,.8);g.fillRect(x-.4,y-r,.8,r*2)}g.restore()}
 if((th==='grass'||th==='sand')&&GFX===2){if(!cloudB){cloudB=document.createElement('canvas');cloudB.width=cloudB.height=128;const x=cloudB.getContext('2d'),gr=x.createRadialGradient(64,64,20,64,64,64);gr.addColorStop(0,'rgba(10,30,10,1)');gr.addColorStop(1,'rgba(10,30,10,0)');x.fillStyle=gr;x.fillRect(0,0,128,128)}
  g.save();g.globalAlpha=th==='sand'?.05:.1;for(let i=0;i<5;i++){const sp=th==='sand'?.006:.012,cx=((i*977+t*sp)%(WS+900))-450,cy=(i*613+200)%WS;if(Math.abs(cx-cam.x)<W/Z/2+300&&Math.abs(cy-cam.y)<H/Z/2+200)g.drawImage(cloudB,cx-260,cy-143,520,286)}g.restore()}
}
/* ---------- caravan outpost (first map): palisade, towers, wagons, tents, campfire; short dusk every 20 min ---------- */
const TPC={};let TP=[],TPG=null,TPF=null;
function tpGlow(c0){const c=document.createElement('canvas');c.width=c.height=64;const q=c.getContext('2d'),gr=q.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,c0);gr.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=gr;q.fillRect(0,0,64,64);return c}
function tpSprite(p){const key=p.k+'|'+(p.c||'')+'|'+(p.t||'')+'|'+(p.v|0)+'|'+(p.a||0)+'|'+(p.d||0);if(TPC[key])return TPC[key];const SC=1.5,Wd=260,Hu=280,Hd=40,c=rcv(Wd*2*SC,(Hu+Hd)*SC);const q=c.getContext('2d');q.setTransform(SC,0,0,SC,Wd*SC,Hu*SC);const K=tpKit(q);
 try{if(p.k==='seat')K.seat(p.a);else if(p.k==='log')K.log(p.v);else if(p.k==='wagon')K.wagon(p.c);else if(p.k==='tent')K.tent(p.c,p.c2);else if(p.k==='sign')K.sign(p.t,p.d);else if(arenaKit[p.k]){const og=g;g=q;try{arenaKit[p.k](p.v!=null?p.v:p.c)}finally{g=og}}else K[p.k]()}catch(e){}
 const tc=trimCv(c);return TPC[key]={c:tc.c,x:tc.x/SC-Wd,y:tc.y/SC-Hu,w:tc.w/SC,h:tc.h/SC}}
function tpDraw(p){const S=tpSprite(p),k=1/1.3;g.drawImage(S.c,p.x+S.x*k,p.y+S.y*k,S.w*k,S.h*k)}
function tpGen(){TP=[];if(MAP&&MAP.arena){arenaTP();return}if(!MAP||MAP.id!=='field'||!TOWN)return;const cx=TOWN.x,cy=TOWN.y,R=418;let i=0;
 for(let a=0;a<360;a+=3.4){const d=Math.min(...[270,0,90,180].map(gp=>Math.abs(((a-gp+540)%360)-180)));if(d<14)continue;if([45,125,315].some(q=>Math.abs(a-q)<4)||Math.abs(a-207)<4)continue;const r=a*Math.PI/180;TP.push({k:'log',v:i++%3,x:cx+Math.cos(r)*R,y:cy+Math.sin(r)*R*.95})}
 for(const a of[45,125,207,315]){const r=a*Math.PI/180;TP.push({k:'tower',x:cx+Math.cos(r)*R,y:cy+Math.sin(r)*R*.95+4,fl:1})}
 for(const a of[270,0,180])for(const sg of[-1,1]){const r=(a+sg*15)*Math.PI/180;TP.push({k:'gpost',x:cx+Math.cos(r)*R,y:cy+Math.sin(r)*R*.95+2,tc:1})}
 TP.push({k:'pole',x:1460,y:1312,fg:1},{k:'dummy',x:1480,y:1820},{k:'dummy',x:1396,y:1812},{k:'crates',x:1944,y:1770},{k:'wagon',c:'#e9c46a',x:1466,y:2086},{k:'wagon',c:'#e9e2cc',x:1736,y:2084},{k:'barrel',x:1792,y:2090},{k:'barrel',x:1810,y:2082},{k:'lamp',x:1502,y:1484,lt:1},{k:'lamp',x:1698,y:1484,lt:1},{k:'lamp',x:1504,y:1716,lt:1},{k:'lamp',x:1696,y:1716,lt:1},{k:'lamp',x:1556,y:1975,lt:1},{k:'lamp',x:1644,y:1975,lt:1},{k:'lamp',x:330,y:1540,lt:1},{k:'lamp',x:330,y:1700,lt:1},{k:'lamp',x:700,y:1540,lt:1},{k:'lamp',x:1050,y:1540,lt:1},{k:'sign',t:'ป่านิลวัน ↑',d:-1,x:1556,y:1128},{k:'sign',t:'⚔ ลานประลอง ←',d:-1,x:1130,y:1700},{k:'sign',t:'ทะเลทราย →',d:1,x:1985,y:1556});
 for(const p of TP)tpSprite(p)}
function tpLights(){const L=[[SQS.x,SQS.y-116,170]];for(const p of TP){if(p.k==='tower')L.push([p.x,p.y-80,90]);if(p.k==='gpost')L.push([p.x,p.y-92,80]);if(p.lt)L.push([p.x,p.y-56,90]);if(p.k==='wagon')L.push([p.x,p.y-40,60])}tsLights(L);return L}
/* v0.9.7 night effect: NGT = user choice ('auto' default), NLOW = auto-detected slow device during dusk (kept for the session) */
let NGT='auto',NLOW=0,NFS=0,NFN=0,NF0=0,NFL=0;try{const v=localStorage.getItem('lumina-night');if(['auto','full','light','off'].includes(v))NGT=v}catch(e){}
const ngMode=()=>NGT==='auto'?(NLOW?'light':'full'):NGT;
function nightAuto(t,dk){if(NFL&&dk>.3&&!document.hidden){const d=t-NFL;if(d<300){NFS+=d;NFN++}if(!NF0)NF0=t;if(t-NF0>2500){if(NGT==='auto'&&!NLOW&&typeof window.__duskT!=='number'&&NFN>15&&NFS/NFN>38){NLOW=1;toast('เครื่องเริ่มหน่วงตอนกลางคืน เปลี่ยนเป็นเอฟเฟกต์กลางคืนแบบเบาให้แล้ว · ปรับเองได้ที่ ☰ → ตั้งค่า')}NFS=0;NFN=0;NF0=t}}else{NFS=0;NFN=0;NF0=0}NFL=t}
function setNight(v){NGT=v;try{localStorage.setItem('lumina-night',v)}catch(e){}if(v!=='auto')NLOW=0}
function duskK(){if(!MAP||MAP.id!=='field')return 0;if(typeof window.__duskT==='number')return window.__duskT;if(NGT==='off')return 0;const m=(Date.now()/60000)%20;return m<15?0:m<15.5?(m-15)/.5:m<19.5?1:(20-m)/.5}
function tpFlame(fx,fy,s,t,ph){const f=1+.12*Math.sin(t/90+ph)+.08*Math.sin(t/37+ph*2);g.save();g.translate(fx,fy);g.scale(s,s*f);g.fillStyle='#ff9a2a';g.beginPath();g.moveTo(-9,0);g.quadraticCurveTo(-11,-18,0,-34);g.quadraticCurveTo(11,-18,9,0);g.closePath();g.fill();g.fillStyle='#ffe07a';g.beginPath();g.moveTo(-4.5,0);g.quadraticCurveTo(-4.5,-12,0,-20);g.quadraticCurveTo(4.5,-12,4.5,0);g.closePath();g.fill();g.restore()}
let CP=[];const CPG={};
function cpGen(){CP=[];if(!MAP||MAP.id!=='cathedral')return;let sd=MAP.seed*7919;const r=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},C=WS/2;
 const ok=(x,y,k)=>{if(Math.abs(x-C)<80&&y>C-40)return false;for(const f of MAP.fonts)if(dist(x,y,f.x,f.y)<120)return false;for(const p of MAP.portals)if(dist(x,y,p.x,p.y)<150)return false;if(dist(x,y,MAP.arrive.x,MAP.arrive.y)<180)return false;for(const q of CP)if(dist(x,y,q.x,q.y)<(k==='candle'||q.k==='candle'?46:78))return false;return true};
 const ring=(a,b,n,ks)=>{let i=0,tr=0;while(i<n&&tr<n*40){tr++;const an=r()*6.2832,d=a+r()*(b-a),x=C+Math.cos(an)*d,y=C+Math.sin(an)*d,k=ks[i%ks.length];if(x<70||y<70||x>WS-70||y>WS-70||!ok(x,y,k))continue;CP.push({k,x,y,v:r()*3|0});i++}};
 ring(790,1240,48,['grave','grave','pillar']);ring(450,760,36,['pillar','coffin','candle','candle']);ring(180,420,16,['angel','cflame']);CP.push({k:'altar',x:C,y:C-96,v:0})}
function cpGlow(col){if(CPG[col])return CPG[col];const c=document.createElement('canvas');c.width=c.height=64;const q=c.getContext('2d'),gr=q.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,col);gr.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=gr;q.fillRect(0,0,64,64);return CPG[col]=c}
function cpPush(Ls,t,vis){if(!MAP||MAP.id!=='cathedral')return;const C=WS/2;
 if(Math.abs(cam.x-C)<W/Z/2+40)Ls.push([-1e9,carpet]);
 for(const f of MAP.fonts)if(vis(f.x,f.y)){Ls.push([-1e9+1,()=>{g.save();g.translate(f.x,f.y);g.scale(1,.42);g.strokeStyle='rgba(120,210,255,.6)';g.lineWidth=3;g.setLineDash([12,9]);g.lineDashOffset=-t/60;g.beginPath();g.arc(0,0,85,0,7);g.stroke();g.setLineDash([]);g.restore()}]);
  Ls.push([f.y,()=>{const x=f.x,y=f.y;BIGP.put(BIGP.cp('font',0),x,y);
   g.globalAlpha=.75+.2*Math.sin(t/300);g.drawImage(cpGlow('rgba(140,220,255,.85)'),x-44,y-60,88,88);g.globalAlpha=1;g.fillStyle='rgba(225,245,255,.9)';for(let i=0;i<5;i++){const p=((t/1400+i/5)%1),a=i*1.7;g.globalAlpha=1-p;g.fillRect(x+Math.cos(a)*14-1,y-20-p*44,2.2,2.2)}g.globalAlpha=1;
   if(me&&dist(me.x,me.y,x,y)<220)label('อ่างน้ำมนต์ · SP ฟื้นเร็ว',x,y+24,'#bfe9ff',11)}])}
 for(const p of CP){if(!vis(p.x,p.y))continue;
  if(p.k==='candle')Ls.push([p.y,()=>{const n=3+p.v,P0=propSprite('candle',p.v,0);g.globalAlpha=.8+.15*Math.sin(t/170+p.x);prSt('glO',p.x,p.y-20,1.1,1);g.globalAlpha=1;g.drawImage(P0.c,p.x+P0.x,p.y+P0.y,P0.w,P0.h);for(let i=0;i<n;i++){const fl=1+.15*Math.sin(t/90+i*2+p.x);prSt('flameO',p.x+(i-(n-1)/2)*7,p.y-10-((i*37+p.v*11)%14)+3.9*fl,.26,.26*fl)}}]);
  else if(p.k==='cflame')Ls.push([p.y,()=>{const fl=1+.1*Math.sin(t/110+p.x);prSt('glP',p.x,p.y-26,1.1,1.1);prSt('cflame',p.x,p.y,1.1,1.1);prSt('flameP',p.x,p.y-11+15*fl,1,fl)}]);
  else Ls.push([p.y,()=>{if(p.k==='grave')propDraw('cgrave',p.x,p.y,1.05,0);else BIGP.put(BIGP.cp(p.k,p.v),p.x,p.y)}])}}
function tpPush(Ls,t,vis){if(!TP.length)return;const vx0=cam.x-W/Z/2-14,vx1=cam.x+W/Z/2+14,vy0=cam.y-H/Z/2-14,vy1=cam.y+H/Z/2+14;for(const p of TP)if(vis(p.x,p.y)){if(!p.fl&&!p.fg&&p.k!=='gpost'){const S=p._s||(p._s=tpSprite(p)),k=1/1.3,X=p.x+S.x*k,Y=p.y+S.y*k;if(X>vx1||X+S.w*k<vx0||Y>vy1||Y+S.h*k<vy0)continue;Ls.push(p._e||(p._e=[p.y,()=>{const S=p._s,k=1/1.3;g.drawImage(S.c,p.x+S.x*k,p.y+S.y*k,S.w*k,S.h*k)},1]));continue}Ls.push([p.y,()=>{tpDraw(p);if(p.fl){const k=1/1.3,tx=p.x,ty=p.y-(110+39)*k-40*k;g.fillStyle='#c8463a';g.beginPath();g.moveTo(tx+1,ty);for(let i=0;i<=6;i++)g.lineTo(tx+1+i*4.5,ty+3+Math.sin(t/200+i*.9+p.x)*2+i*.6);g.lineTo(tx+1,ty+16);g.closePath();g.fill();tpFlame(tx-16,p.y-60,.45,t,p.x)}
  if(p.k==='gpost')tpFlame(p.x,p.y-80,.5,t,p.y);if(p.fg){const k=1/1.3,tx=p.x+2,ty=p.y-148*k;g.fillStyle='#c8463a';g.beginPath();g.moveTo(tx,ty);for(let i=0;i<=8;i++)g.lineTo(tx+i*5.5,ty+Math.sin(t/180+i*.8)*3);for(let i=8;i>=0;i--)g.lineTo(tx+i*5.5,ty+28+Math.sin(t/180+i*.8)*3);g.closePath();g.fill();g.strokeStyle='rgba(38,26,40,.8)';g.lineWidth=1.4;g.stroke()}},1])}
 if(TOWN&&XMA&&vis(XTP.x,XTP.y))Ls.push([XTP.y-20,()=>xmTree(XTP.x,XTP.y,t,duskK())])}
function tpOver(t,vis){if(!TP.length||!MAP||MAP.id!=='field')return;const k=1/1.3,W1=TP.find(p=>p.k==='wagon'),W2=TP.filter(p=>p.k==='wagon')[1];
 if(GFX>0&&W1&&W2){const P=[[W1.x+41,W1.y-70*k],[W2.x-41,W2.y-70*k]];const dk=duskK();for(let i=0;i<1;i++){const[a,b]=P[i],[c,d]=P[i+1];g.strokeStyle='rgba(60,40,30,.65)';g.lineWidth=1.2;g.beginPath();g.moveTo(a,b);g.quadraticCurveTo((a+c)/2,(b+d)/2+24,c,d);g.stroke();for(let j=1;j<10;j++){const s=j/10,px=(1-s)*(1-s)*a+2*(1-s)*s*(a+c)/2+s*s*c,py=(1-s)*(1-s)*b+2*(1-s)*s*((b+d)/2+24)+s*s*d;g.fillStyle=['#ffd56a','#ff9ab8','#9ad8ff'][j%3];g.globalAlpha=.75+.25*dk;el(px,py+3,2.6,3.2);g.globalAlpha=1}}}
 const dk=duskK();nightAuto(t,dk);const lite=ngMode()==='light';if(dk>0&&(GFX===0||lite)){g.fillStyle=`rgba(40,30,90,${.32*dk})`;g.fillRect(cam.x-W/Z/2-20,cam.y-H/Z/2-20,W/Z+40,H/Z+40);if(lite&&GFX>0){g.save();g.globalCompositeOperation='lighter';if(!TPG){TPG=tpGlow('rgba(255,170,80,1)');TPF=tpGlow('rgba(220,255,140,1)')}g.globalAlpha=.35*dk;for(const[a,b,r]of tpLights()){if(!vis(a,b))continue;g.drawImage(TPG,a-r,b-r,r*2,r*2)}xmTreeNight(t,dk*.7);g.restore()}}else if(dk>0){const x0=cam.x-W/Z/2-20,y0=cam.y-H/Z/2-20,w=W/Z+40,h=H/Z+40;g.save();g.globalCompositeOperation='multiply';g.fillStyle=`rgba(${Math.round(255-135*dk)},${Math.round(255-145*dk)},${Math.round(255-75*dk)},1)`;g.fillRect(x0,y0,w,h);g.globalCompositeOperation='lighter';if(!TPG){TPG=tpGlow('rgba(255,170,80,1)');TPF=tpGlow('rgba(220,255,140,1)')}g.globalAlpha=.5*dk;for(const[a,b,r]of tpLights()){if(!vis(a,b))continue;const fr=r*(1+.06*Math.sin(t/120+a));g.drawImage(TPG,a-fr,b-fr,fr*2,fr*2)}xmTreeNight(t,dk);
  if(GFX>0)for(let i=0;i<14;i++){const a=TOWN.x+Math.sin(t/1700+i*2.1)*260,b=TOWN.y+Math.cos(t/2300+i*1.3)*220;g.globalAlpha=.8*dk*(.5+.5*Math.sin(t/300+i));g.drawImage(TPF,a-9,b-9,18,18)}g.restore()}}
function drawTown(t){const{x,y,r}=TOWN;if(MAP&&MAP.id==='field'){drawOutpost(t);return}g.fillStyle='#dccfb3';g.beginPath();g.arc(x,y,r,0,7);g.fill();
 g.strokeStyle='rgba(130,108,72,.3)';g.lineWidth=2;for(let q=50;q<r;q+=38){g.beginPath();g.arc(x,y,q,0,7);g.stroke()}
 for(let i=0;i<24;i++){const a=i/24*6.283;g.beginPath();g.moveTo(x+Math.cos(a)*90,y+Math.sin(a)*90);g.lineTo(x+Math.cos(a)*r,y+Math.sin(a)*r);g.stroke()}
 g.strokeStyle='#a28c66';g.lineWidth=10;g.beginPath();g.arc(x,y,r,0,7);g.stroke();
 g.fillStyle='#8f9cb0';el(x,y,FOUNT,FOUNT*.62);g.fillStyle='#4aa7e0';el(x,y-3,FOUNT-9,(FOUNT-9)*.58);
 g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=1.5;for(let i=0;i<3;i++){const p=((t/1600)+i/3)%1;g.globalAlpha=1-p;g.beginPath();g.ellipse(x,y-3,10+p*40,(10+p*40)*.55,0,0,7);g.stroke()}g.globalAlpha=1;
 g.fillStyle='#b9c3d3';rr(x-7,y-38,14,36,4);g.fillStyle='#d5dde9';el(x,y-38,16,6);
 g.fillStyle='rgba(190,230,255,.85)';for(let i=0;i<10;i++){const p=((t/900)+i/10)%1,a=i/10*6.283;g.beginPath();g.arc(x+Math.cos(a)*p*30,y-44+(-30*p+38*p*p)*1.6,2.2*(1-p)+.6,0,7);g.fill()}
 label('เมืองลูมินา · เขตปลอดภัย',x,y-r+28,'#fff8dc',14)}
function drawOutpost(){campDraw()}
const NPCC={};
/* NPCs: 6 idle frames (breathing / class stance, eyes open) + 1 blink frame, trimmed; drawn facing the player */
const NPB={n:0,c:document.createElement('canvas'),x:0,y:0,w:1,h:1};NPB.c.width=NPB.c.height=1;const NPCF=6,NPCT=[200,870,1540,2210,2880,3550];
function npcSprite(n){const S=DPS*Z,key=n.c+'|'+n.hair+'|'+(n.hs|0)+'|'+(n.skn||'')+'|'+(GFX>0)+'|'+S.toFixed(3)+(n.skn==='lumi'&&ssRoot()?'r':'');let e=NPCC[n.k];if(e&&e.key===key)return e;
 return NPCC[n.k]={key,S,fr:[]}}
function npcFrame(n,i){const E=npcSprite(n);let F=E.fr[i];if(F)return F;if(E.fr[0]&&pjNpc(n,i,E))return E.fr[0];if(!E.fr[0]&&ENT.on&&SPB<9&&performance.now()-PF.f0>60){/* v0.99649 behind the cover: the rest of them in the next frames, not fifteen in one */NPB.n=1;return NPB}if(E.fr[0]&&(SPB<=0||MKN&&!ENT.on))return E.fr[0];SPB--;MKN=1;const mt0=performance.now();if(!E.fr[0])i=0;const S=E.S,c=rcv(Math.ceil(112*S),Math.ceil(148*S)),q=c.getContext('2d'),og=g;g=q;q.setTransform(S,0,0,S,56*S,124*S);
 try{drawChar(n.c,{f:1,wk:0,mv:false,hair:n.hair,hs:n.hs|0,skn:n.skn,wt:n.wt,atkA:-1e9,x:0,hv:n.hv,mo:n.mo},i<NPCF?NPCT[i]:4220)}catch(err){}finally{g=og}if(n.skn==='lumi'&&ssRoot())ssRootFr(n,i<NPCF?NPCT[i]:4220,S,q);const tc=trimCv(c);sprRest(performance.now()-mt0);return E.fr[i]={c:tc.c,x:tc.x/S-56,y:tc.y/S-124,w:tc.w/S,h:tc.h/S}}
const NPCL={heal:['มาให้ป้ารักษาไหมจ๊ะ','อย่าฝืนตัวเองนะลูก','เลือดน้อยแวะมาหาป้าได้เลย'],shop:['ยาแดงสดใหม่จ้า!','ซื้อยาติดตัวก่อนออกล่านะ','ของครบ ราคาเป็นมิตร'],refine:['ตีบวกไหม? ใจถึงก็มา!','+10 ไม่ได้มาง่าย ๆ นะ','ค้อนนี้ไม่เคยพลาด… มั้ง'],job:['พร้อมเปลี่ยนอาชีพหรือยัง?','ฝึกฝนทุกวันนะ','เก็บเลเวลอาชีพให้ถึงก่อน'],eqshop:['อาวุธใหม่มาแล้ว!','เกราะดีช่วยชีวิตได้นะ','แวะดูของในร้านก่อนสิ'],quest:['มีเควสต์ใหม่ทุกวัน!','ทำเควสต์ได้รางวัลดีนะ','วันนี้ล่าอะไรดี?'],stor:['ฝากของไว้กับลูมิได้นะคะ','กระเป๋าหนักแล้วหรือคะ?','วันนี้จะวาร์ปไปไหนดีคะ'],kout:['เหนื่อยไหมคะ พักก่อนนะ','จะกลับเมืองไหมคะ?'],guild:['ตั้งกิลด์กับเพื่อนสิ!','อยู่กับกิลด์ได้ EXP เพิ่มนะ'],hair:['เปลี่ยนทรงผมไหม?','วันนี้ผมสวยนะ','อยากเปลี่ยนชื่อก็ได้นะ'],tower:['หอคอยรอผู้กล้าอยู่','ขึ้นไปได้กี่ชั้นแล้ว?'],craft:['เอาวัตถุดิบมาประดิษฐ์ของสิ','ของสะสมเอามาทำของได้นะ'],arena:['ลานประลองอยู่ทางตะวันตก!','มาลองฝีมือกับผู้เล่นอื่นสิ','แพ้ในลานไม่เสีย EXP นะ']};
let NPCB=0;function npcSay(n,t){const L=(n.k==='kout'&&MAP&&MAP.garden&&typeof bfgSeen4==='function'&&bfgSeen4())?BFGL:NPCL[n.k];if(!L||t-NPCB<3800||t-mapT0<2500)return;NPCB=t;let i=(R()*L.length)|0;if(L.length>1&&i===n._li)i=(i+1)%L.length;n._li=i;n._b=ssSay(n)||L[i];n._bt=t}
function npcLife(n,t){const d=me?dist(me.x,me.y,n.x,n.y):1e9,near=d<120;
 if(near&&!n._near&&t-(n._bt||-1e9)>9000){npcSay(n,t);n._hop=t}n._near=near;
 if(d<320)n._f=me.x<n.x-8?-1:me.x>n.x+8?1:(n._f||1);else if(t>(n._lk||0)){n._lk=t+5000+R()*7000;n._f=R()<.5?-1:1}
 if(!n._nx)n._nx=t+4000+R()*16000;else if(t>n._nx){n._nx=t+14000+R()*22000;if(d<700&&R()<.65)npcSay(n,t);else n._hop=t}}
function drawNpcBody(n,t){const fl=n._f||1,ph=(t/670+n.x*.013)%NPCF,bl=((t+n.x*37)%3900)<140,F=npcFrame(n,bl?NPCF:(ph|0)),hp=n._hop&&t-n._hop<420?Math.sin((t-n._hop)/420*Math.PI):0;
 if(fl>0&&!hp){g.drawImage(F.c,F.x,F.y,F.w,F.h);return}
 g.save();g.translate(0,-hp*5);g.scale(fl*(1+hp*.04),1-hp*.04);g.drawImage(F.c,F.x,F.y,F.w,F.h);g.restore()}
function drawNpcBub(n,t){if(!n._b)return;const e=t-n._bt;if(e>3600){n._b='';return}g.save();g.globalAlpha=e<180?e/180:e>3200?(3600-e)/400:1;bubble(n._b,n.x,n.y-96);g.restore()}
function drawStall(n){tpDraw({k:'stall',c:n.k==='eqshop'?'b':'r',x:n.x,y:n.y-6})}
const CCOL={crk:'#ff6a2a',hsp:'#ffd54a',aim:'#c8ffb0',sxp:'#c08cff',adr:'#fff3b0',fb:'#ff8a3d',fball:'#ff8a3d',cb:'#8fd3ff',lb:'#ffe14a',ts:'#ffe14a',nb:'#c08cff'};
function magicCircle(x,y,c,t,p){g.save();g.translate(x,y);g.scale(1,.42);g.rotate(t/700);g.strokeStyle=c;g.globalAlpha=.85;g.lineWidth=2.5;g.beginPath();g.arc(0,0,36,0,7);g.stroke();g.beginPath();g.arc(0,0,27,0,7);g.stroke();
 for(let i=0;i<6;i++){const a=i/6*6.283;g.beginPath();g.moveTo(Math.cos(a)*27,Math.sin(a)*27);g.lineTo(Math.cos(a+2.094)*27,Math.sin(a+2.094)*27);g.stroke();g.fillStyle=c;g.fillRect(Math.cos(a)*31-2,Math.sin(a)*31-2,4,4)}
 g.globalAlpha=.12+.2*(p||0);g.fillStyle=c;g.beginPath();g.arc(0,0,36,0,7);g.fill();g.restore()}
const DUSTC={sea:'#bfe8e8',grass:'#d8c8a0',forest:'#9a8a60',sand:'#e8d0a0',stone:'#9aa0aa',ice:'#ffffff'};
function stepDust(o,t){if(GFX===0||!o.mv||t<(o.dustT||0))return;o.dustT=t+170;addFx('dust',(o===me?me.x:o.rx)+(R()-.5)*8,(o===me?me.y:o.ry)+1,0,0,450,{c:DUSTC[MAP.theme]})}
let ambLast=0;
function newAmb(th,x0,x1,y0,y1,init){const a={th,x:x0+R()*(x1-x0),y:y0+R()*(y1-y0),ph:R()*6.28,life:4+R()*6};
 if(th==='grass'){if(R()<.15){a.k='fly';a.vx=(R()-.5)*40;a.vy=(R()-.5)*30;a.c=['#ffd84a','#ff8fb0','#bfe0ff'][R()*3|0]}else{a.k='petal';a.vx=20+R()*25;a.vy=12+R()*16;a.c=R()<.5?'#ffd6e4':'#ffffff'}}
 else if(th==='forest'){if(R()<.35){a.k='ffly';a.vx=(R()-.5)*16;a.vy=(R()-.5)*16;a.c='#e8ff9a'}else{a.k='leaf';a.vx=(R()-.5)*16;a.vy=22+R()*22;a.c=['#6aa84f','#c9a040','#4f8a3c'][R()*3|0]}}
 else if(th==='ice'){a.k='snow';a.vx=(R()-.5)*20;a.vy=20+R()*30;a.c='#ffffff';if(!init)a.y=y0-10}
 else if(th==='sand'){a.k='sand';a.vx=180+R()*160;a.vy=(R()-.5)*20;a.c='#fffaf0';a.life=2+R()*2;if(!init)a.x=x0-R()*60}
 else if(th==='lava'){a.k='ember';a.vx=(R()-.5)*14;a.vy=-20-R()*30;a.c=R()<.5?'#ff9a3d':'#ffd25a';if(!init)a.y=y1+10}
 else{if(R()<.25){a.k='ember';a.vx=(R()-.5)*10;a.vy=-15-R()*15;a.c='#ff9a3d'}else{a.k='mote';a.vx=(R()-.5)*8;a.vy=(R()-.5)*8;a.c='#c8ccd8'}}
 if(!init&&th!=='sand'&&(a.k==='petal'||a.k==='leaf'))a.y=y0-20;return a}
function ambient(t,x0,x1,y0,y1){const th=xmSnowOn()?'ice':MAP.theme,max=th==='lava'?50:th==='ice'?60:th==='forest'?40:th==='sand'?46:th==='stone'?32:26,dt=Math.min(.05,(t-ambLast)/1000||0);ambLast=t;
 const lim=Math.round(max*[0,.5,1][GFX]);if(amb.length>lim)amb.length=lim;while(amb.length<lim)amb.push(newAmb(th,x0,x1,y0,y1,true));
 for(let i=0;i<amb.length;i++){let a=amb[i];a.life-=dt;a.ph+=dt*3;a.x+=(a.vx+(a.k==='leaf'||a.k==='petal'?Math.sin(a.ph)*25:0))*dt;a.y+=a.vy*dt;
  if(a.life<=0||a.th!==th||a.x<x0-80||a.x>x1+80||a.y<y0-80||a.y>y1+80){amb[i]=newAmb(th,x0,x1,y0,y1,false);continue}
  const fade=Math.min(1,a.life);g.globalAlpha=fade*(a.k==='mote'?.35:a.k==='sand'?.7:.85);g.fillStyle=a.c;
  if(a.k==='petal'){g.save();g.translate(a.x,a.y);g.rotate(a.ph);dotPut(0,0,3,1.8);g.restore()}
  else if(a.k==='leaf'){g.save();g.translate(a.x,a.y);g.rotate(a.ph*.8);dotPut(0,0,4,2);g.restore()}
  else if(a.k==='fly'){const f=Math.abs(Math.sin(t/70+a.ph));dotPut(a.x-2,a.y,2.5,3*f+.5);dotPut(a.x+2,a.y,2.5,3*f+.5)}
  else if(a.k==='ffly'||a.k==='ember'){g.globalAlpha*=.5+.5*Math.sin(t/200+a.ph);g.fillStyle=a.c;dotPut(a.x,a.y,2,2);g.globalAlpha*=.35;dotPut(a.x,a.y,6,6)}
  else if(a.k==='snow'){g.globalAlpha=fade*.9;dotPut(a.x+Math.sin(a.ph)*6,a.y,2,2)}else if(a.k==='sand'){g.fillRect(a.x,a.y,26,2);g.globalAlpha*=.4;g.fillRect(a.x-30,a.y+1,30,1.5)}else dotPut(a.x,a.y,1.6,1.6)}
 g.globalAlpha=1}
function lowHp(t){if(!me||me.dead)return;const r=me.hp/der(me).mhp;if(r>=.25)return;const a=.25+(.25-r)/.25*(.3+.15*Math.sin(t/180));g.save();g.setTransform(DPR,0,0,DPR,0,0);const gr=g.createRadialGradient(W/2,H/2,Math.min(W,H)*.35,W/2,H/2,Math.max(W,H)*.75);gr.addColorStop(0,'rgba(200,0,0,0)');gr.addColorStop(1,`rgba(200,0,0,${a})`);g.fillStyle=gr;g.fillRect(0,0,W,H);g.restore()}
const dk=document.createElement('canvas');
let DKH=null;function dkHole(){if(!DKH){DKH=document.createElement('canvas');DKH.width=DKH.height=128;const q=DKH.getContext('2d'),r=q.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'#000');r.addColorStop(.6,'rgba(0,0,0,.6)');r.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=r;q.fillRect(0,0,128,128)}return DKH}
function darkness(){if(!MAP||!(MAP.dark||etHas('dark')||bDarkOn()))return;const DS=.25,dw=Math.ceil(cv.width*DS),dh=Math.ceil(cv.height*DS);if(dk.width!==dw||dk.height!==dh){dk.width=dw;dk.height=dh}const q=dk.getContext('2d');
 q.setTransform(1,0,0,1,0,0);q.globalCompositeOperation='source-over';q.clearRect(0,0,dk.width,dk.height);q.fillStyle='rgba(6,6,18,.84)';q.fillRect(0,0,dk.width,dk.height);q.globalCompositeOperation='destination-out';
 const hole=(wx,wy,r,a)=>{const sx=(W/2+(wx-cam.x)*Z)*DPR*DS,sy=(H/2+(wy-cam.y)*Z)*DPR*DS,R=r*Z*DPR*DS;if(!isFinite(sx)||!isFinite(sy)||!(R>0))return;if(sx<-R||sy<-R||sx>dk.width+R||sy>dk.height+R)return;q.globalAlpha=a;q.drawImage(dkHole(),sx-R,sy-R,R*2,R*2)};
 if(me)hole(me.x,me.y-20,(MAP.dark||etHas('dark'))?330:bDarkR(),1);for(const o of others.values())hole(o.rx,o.ry-20,210,.85);for(const d of deco)if(d.k==='torch')hole(d.x,d.y-34,170,.9);for(const p of MAP.portals)hole(p.x,p.y,150,.85);for(const e of fxs)if(e.k==='zap'||e.k==='fire'||e.k==='ring'||(e.k==='vfx'&&VLIT[e.f]&&now()>=e.t0))hole(e.x,e.y,e.f==='circle'||e.f==='boom'?160:120,.6);
 q.globalAlpha=1;g.save();g.setTransform(1,0,0,1,0,0);g.imageSmoothingEnabled=true;g.drawImage(dk,0,0,cv.width,cv.height);g.restore()}
function zap(x,y,a){g.strokeStyle=`rgba(230,245,255,${a})`;g.lineWidth=3;g.beginPath();let px=x+(R()-.5)*20,py=y-230;g.moveTo(px,py);for(let i=1;i<=7;i++){px=x+(R()-.5)*(i<7?26:0);py=y-230+i*230/7;g.lineTo(px,py)}g.stroke();g.strokeStyle=`rgba(120,180,255,${a*.6})`;g.lineWidth=7;g.stroke();g.fillStyle=`rgba(200,230,255,${a*.5})`;el(x,y,22,8)}

