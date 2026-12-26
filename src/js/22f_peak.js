/* ===== v0.9.927 ยอดเขาสายลม (peak) — a safe, monster-free meadow on a mountain top above a sea of clouds (owner 20 ธ.ค.; mockups/peak_v2.jpg).
   Map: ws 1800, plateau ellipse c(900,880) rx 720 ry 560 (walkable inside k<.92, pkClamp), outside = sky + distant peaks + cloud sea + south cliff face (baked once, ½ scale).
   Plateau dressing baked once at .8: flower drifts (pink/yellow/purple/white/orange), wind-bent grass, a stream that falls off the south cliff, a sky pond with lilies,
   mossy boulders, one big blossom tree. Live: drifting cloud wisps, waterfall + stream shimmer (ground), butterflies (over). Theme trees/bushes/rocks only, no man-made deco.
   Entry: field south edge portal (1600,3110) · Lumi warp · Lumi rest point on the peak. No bands, no boss → no monsters. ===== */
const PKM={cx:900,cy:880,rx:720,ry:560,O:null,F:null};
/* v0.9.9949 everything needed to draw the peak's pictures, and nothing from outside: the same text also runs in a background thread (PKW), so it must not use other names of the game */
const PKCORE=function(mkR,mkS){const PKM={cx:900,cy:880,rx:720,ry:560},TW=360,TH=280,X0=180,Y0=320,NC=4,NR=4,SC=1.5;
/* v0.9.928 natural ridge: edge radius varies with angle (broad bumps + small jags) instead of a smooth oval */
const pkF=a=>{const j=Math.sin(a*29+.7),k=Math.sin(a*47+2.1);return .93+.045*Math.sin(a*3+1)+.03*Math.sin(a*7+2)+.018*Math.sin(a*13+.5)+.012*(j>.55?j:0)-.01*(k>.7?k:0)+.006*Math.sin(a*61)};
const pkA=(x,y)=>Math.atan2((y-PKM.cy)/PKM.ry,(x-PKM.cx)/PKM.rx);
const pkKm=(x,y)=>Math.hypot((x-PKM.cx)/PKM.rx,(y-PKM.cy)/PKM.ry)/pkF(pkA(x,y));
const pkEdge=(a,k)=>{const f=pkF(a)*(k||1);return[PKM.cx+Math.cos(a)*PKM.rx*f,PKM.cy+Math.sin(a)*PKM.ry*f]};
const pkPath=(c,k,dy)=>{c.beginPath();for(let i=0;i<=360;i++){const a=i/360*6.2832,[x,y]=pkEdge(a,k);i?c.lineTo(x,y+(dy||0)):c.moveTo(x,y+(dy||0))}c.closePath()};
const PKWA=pkA(1110,1445);
function*pkBakeO(){const s=.5,N=1800*s,c=mkR(N,N);const x=c.getContext('2d');x.scale(s,s);let S=7;const r=()=>(S=S*16807%2147483647)/2147483647;
 const sk=x.createLinearGradient(0,0,0,1800);sk.addColorStop(0,'#bfe0ff');sk.addColorStop(.5,'#e6f1ff');sk.addColorStop(1,'#ffe6ee');x.fillStyle=sk;x.fillRect(0,0,1800,1800);
 for(const[px,py,w,h,a]of[[260,300,520,300,.5],[860,240,640,360,.42],[1480,310,480,260,.5],[1180,340,360,200,.62]]){x.globalAlpha=a;x.fillStyle='#8aa8d8';x.beginPath();x.moveTo(px-w/2,py+60);x.lineTo(px,py-h+60);x.lineTo(px+w/2,py+60);x.fill();x.fillStyle='#fff';x.beginPath();x.moveTo(px-w*.12,py-h*.72+60);x.lineTo(px,py-h+60);x.lineTo(px+w*.12,py-h*.72+60);x.lineTo(px+w*.03,py-h*.66+60);x.lineTo(px-w*.03,py-h*.74+60);x.closePath();x.fill()}x.globalAlpha=1;
 const cl2=(cx,cy,rr,a)=>{const gr=x.createRadialGradient(cx,cy,0,cx,cy,rr);gr.addColorStop(0,`rgba(255,255,255,${a})`);gr.addColorStop(.75,`rgba(252,253,255,${a*.95})`);gr.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=gr;x.beginPath();x.arc(cx,cy,rr,0,7);x.fill()};
 for(let i=0;i<220;i++){if(i%4===3)yield c;const a=r()*6.283,k=1+r()*.9,px=PKM.cx+Math.cos(a)*PKM.rx*k,py=PKM.cy+Math.sin(a)*PKM.ry*k;cl2(px,py,70+r()*110,.85)}
 x.save();x.beginPath();x.rect(0,PKM.cy,1800,1800);x.clip();pkPath(x,1,80);const cf=x.createLinearGradient(0,PKM.cy+PKM.ry-60,0,PKM.cy+PKM.ry+120);cf.addColorStop(0,'#9a8a7a');cf.addColorStop(1,'#6a5a4e');x.fillStyle=cf;x.fill();
 yield c;x.strokeStyle='rgba(60,45,35,.35)';x.lineWidth=5;for(let i=0;i<90;i++){const a=.15+r()*2.84,[px,py0]=pkEdge(a,1),py=py0+10+r()*60;x.beginPath();x.moveTo(px,py);x.lineTo(px+r()*40-20,py+40+r()*50);x.stroke()}x.restore();
 for(let i=0;i<90;i++){if(i%4===3)yield c;const a=.3+r()*2.5,px=PKM.cx+Math.cos(a)*PKM.rx*(1.02+r()*.5),py=PKM.cy+Math.sin(a)*PKM.ry+110+r()*300;cl2(px,py,70+r()*100,1)}
 {const[wx,wy]=pkEdge(PKWA,1);x.fillStyle='rgba(210,238,255,.95)';x.fillRect(wx-12,wy-6,26,96)}
 x.globalCompositeOperation='destination-out';pkPath(x,1);x.fill();x.globalCompositeOperation='source-over';
 x.strokeStyle='#5a9a40';x.lineWidth=10;pkPath(x,.997);x.stroke();
 for(let i=0;i<46;i++){const a=r()*6.283,[px,py]=pkEdge(a,1);if(Math.sin(a)<-.2&&r()<.5)continue;const w=14+r()*22;x.fillStyle=r()<.5?'#a8a092':'#bdb5a8';x.beginPath();x.moveTo(px-w,py+4);x.lineTo(px-w*.4,py-w*.55);x.lineTo(px+w*.3,py-w*.4);x.lineTo(px+w,py+6);x.closePath();x.fill();x.strokeStyle='rgba(60,50,40,.35)';x.lineWidth=2;x.stroke()}return c}
 let S=97;const r=()=>(S=S*16807%2147483647)/2147483647;
 const inP=(x,y,k)=>pkKm(x,y)<(k||.97);
 // stream polyline (smooth)
 const SP=[[1080,350],[1030,470],[1060,590],[1130,690],[1100,800],[1040,900],[1080,1010],[1150,1110],[1120,1230],[1080,1330],pkEdge(PKWA,1.02)];
 const STR=[];for(let i=0;i<SP.length-1;i++){const a=SP[Math.max(0,i-1)],b=SP[i],c=SP[i+1],d=SP[Math.min(SP.length-1,i+2)];for(let k=0;k<12;k++){const t=k/12,t2=t*t,t3=t2*t;STR.push([.5*((2*b[0])+(-a[0]+c[0])*t+(2*a[0]-5*b[0]+4*c[0]-d[0])*t2+(-a[0]+3*b[0]-3*c[0]+d[0])*t3),.5*((2*b[1])+(-a[1]+c[1])*t+(2*a[1]-5*b[1]+4*c[1]-d[1])*t2+(-a[1]+3*b[1]-3*c[1]+d[1])*t3)])}}STR.push(SP[SP.length-1]);
 const nearStream=(x,y,w)=>{for(const p of STR)if(Math.abs(p[0]-x)<w&&Math.abs(p[1]-y)<w&&Math.hypot(p[0]-x,p[1]-y)<w)return true;return false};
 // pond blob
 const PD={x:500,y:1060,rx:130,ry:62};const pondK=(x,y)=>Math.hypot((x-PD.x)/PD.rx,(y-PD.y)/PD.ry);
 const pondPath=(c,k)=>{c.beginPath();for(let i=0;i<=40;i++){const a=i/40*6.283,w=1+.07*Math.sin(a*3+1)+.05*Math.sin(a*5);const x=PD.x+Math.cos(a)*PD.rx*k*w,y=PD.y+Math.sin(a)*PD.ry*k*w;i?c.lineTo(x,y):c.moveTo(x,y)}c.closePath()};
 // content lists
 const FL=[],TF=[],PB=[],RD=[];
 const drifts=[[520,800,280,140,['#ff8fb8','#ffb0cc','#ff6a9a','#ffffff']],[1000,690,250,120,['#ffd24a','#fff09a','#ffc040','#ffffff']],[860,1120,320,130,['#b48cff','#c8a0ff','#8fd8ff','#ffffff']],[460,1250,200,90,['#ffffff','#fff6dc','#ffd24a']],[1340,1000,190,150,['#ff7a5a','#ffb88a','#ffd24a']],[1320,640,160,100,['#ff8fb8','#8fd8ff','#ffffff']],[720,480,200,90,['#ffd24a','#ff8fb8','#b48cff']]];
 for(const[cx,cy,rx,ry,cols]of drifts)for(let i=0;i<1500;i++){const a=r()*6.283,q=Math.pow(r(),1.15);const x=cx+Math.cos(a)*rx*q,y=cy+Math.sin(a)*ry*q;if(!inP(x,y,.93)||pondK(x,y)<1.25||nearStream(x,y,26))continue;FL.push([x,y,cols[(i*7)%cols.length],2+r()*2])}
 for(let i=0;i<500;i++){const x=X0+r()*1440,y=Y0+r()*1120;if(!inP(x,y,.93)||pondK(x,y)<1.25||nearStream(x,y,26))continue;FL.push([x,y,['#ff8fb8','#ffd24a','#ffffff','#b48cff','#8fd8ff','#ff7a5a'][i%6],1.6+r()*1.6])}
 FL.sort((a,b)=>a[1]-b[1]);
 for(let i=0;i<5200;i++){const x=X0+r()*1440,y=Y0+r()*1120;if(!inP(x,y,.95)||pondK(x,y)<1.08||nearStream(x,y,20))continue;TF.push([x,y,r()])}
 for(let i=0;i<STR.length;i+=1){const p=STR[i],q=STR[Math.min(i+1,STR.length-1)],dx=q[0]-p[0],dy=q[1]-p[1],L=Math.hypot(dx,dy)||1,nx=-dy/L,ny=dx/L;for(const sd of[-1,1]){if(r()<.75){const o=17+r()*6;PB.push([p[0]+nx*o*sd+r()*4,p[1]+ny*o*sd+r()*4,4+r()*5,r()])}if(r()<.12)RD.push([p[0]+nx*(22+r()*8)*sd,p[1]+ny*(22+r()*8)*sd])}}
 for(let i=0;i<64;i++){const a=i/64*6.283,w=1+.07*Math.sin(a*3+1)+.05*Math.sin(a*5);PB.push([PD.x+Math.cos(a)*PD.rx*1.06*w,PD.y+Math.sin(a)*PD.ry*1.08*w,5+r()*5,r()])}
 for(let i=0;i<14;i++){const a=3.6+r()*1.6;RD.push([PD.x+Math.cos(a)*PD.rx*1.12,PD.y+Math.sin(a)*PD.ry*1.15])}
 const BL=[];for(let i=0;i<120;i++){BL.push([X0+r()*1440,Y0+r()*1120,70+r()*110,r()<.5])}
 const ROCKS=[[1320,820,90,50],[1380,860,56,34],[360,960,76,42],[700,1330,90,46],[1240,1250,70,40],[1100,760,26,16],[1060,1040,22,14]];
 /* v0.9.930 faster: flowers and grass tufts are stamped from small cached sprites (drawn once per colour/size) instead of 7 paths each */
 const STP=new Map();const stamp=(col,s)=>{const q=Math.round(s*4)/4,k=col+q;let st=STP.get(k);if(st)return st;const R=3,w=Math.ceil(q*2.2+3),h=Math.ceil(q*3.5+3),cv=mkS(w*R,h*R);const c=cv.getContext('2d');c.scale(R,R);const x=w/2,y=h-1.5;
  c.strokeStyle='#3a7a3a';c.lineWidth=1;c.beginPath();c.moveTo(x,y);c.lineTo(x,y-q*2.4);c.stroke();c.fillStyle=col;for(let i=0;i<5;i++){const b=i*1.256;c.beginPath();c.arc(x+Math.cos(b)*q*.55,y-q*2.4+Math.sin(b)*q*.55,q*.48,0,7);c.fill()}c.fillStyle='#ffe9a0';c.beginPath();c.arc(x,y-q*2.4,q*.3,0,7);c.fill();
  st={cv,w,h,ax:x,ay:y};STP.set(k,st);return st};
 const TFS=[0,1].map(v=>{const R=3,cv=mkS(8*R,7*R);const c=cv.getContext('2d');c.scale(R,R);c.strokeStyle=v?'rgba(110,180,80,.7)':'rgba(70,140,60,.7)';c.lineWidth=1;c.beginPath();c.moveTo(4,6);c.lineTo(3.3,1.5);c.moveTo(4,6);c.lineTo(6.3,2);c.stroke();return cv});
 function*bakeR(ox,oy,TW,TH,SC){const PD2=6,cv=mkR(Math.ceil((TW+PD2*2)*SC),Math.ceil((TH+PD2*2)*SC));const c=cv.getContext('2d');c.scale(SC,SC);c.translate(-ox+PD2,-oy+PD2);
  const vis=(x,y,m)=>x>ox-m-8&&x<ox+TW+m+8&&y>oy-m-8&&y<oy+TH+m+8;
  c.save();pkPath(c,.995);c.clip();
  c.fillStyle='#7cc064';c.fillRect(ox-8,oy-8,TW+16,TH+16);
  for(const[x,y,R,lt]of BL){if(!vis(x,y,R))continue;const gr=c.createRadialGradient(x,y,0,x,y,R);gr.addColorStop(0,lt?'rgba(160,220,120,.45)':'rgba(90,160,80,.35)');gr.addColorStop(1,lt?'rgba(160,220,120,0)':'rgba(90,160,80,0)');c.fillStyle=gr;c.fillRect(x-R,y-R,R*2,R*2)}
  yield cv;let nn=0;for(const[x,y,k]of TF){if(!vis(x,y,10))continue;if(++nn%90===0)yield cv;c.drawImage(TFS[k<.5?0:1],x-4,y-6,8,7)}
  yield cv;
  if(vis(PD.x,PD.y,200)){pondPath(c,1.12);c.fillStyle='#6aa85a';c.fill();pondPath(c,1);const pg=c.createRadialGradient(PD.x-20,PD.y-10,10,PD.x,PD.y,PD.rx);pg.addColorStop(0,'#2f7fb0');pg.addColorStop(.6,'#4f9fcc');pg.addColorStop(1,'#9fd8ef');c.fillStyle=pg;c.fill();
   c.save();pondPath(c,1);c.clip();c.fillStyle='rgba(255,255,255,.35)';c.beginPath();c.ellipse(PD.x-34,PD.y-22,52,9,-.08,0,7);c.fill();c.fillStyle='rgba(255,255,255,.18)';c.beginPath();c.ellipse(PD.x+40,PD.y+18,34,6,.05,0,7);c.fill();
   for(const[x,y,a,s]of[[PD.x+40,PD.y-8,.4,12],[PD.x+70,PD.y+16,2,10],[PD.x-60,PD.y+18,4,11],[PD.x-6,PD.y+30,5.3,9],[PD.x+12,PD.y-30,1.2,8]]){c.fillStyle='#3e8a4a';c.beginPath();c.arc(x,y,s,a+.35,a+6.0);c.lineTo(x,y);c.fill();c.strokeStyle='rgba(30,80,40,.5)';c.lineWidth=1;c.stroke()}
   for(const[x,y]of[[PD.x+44,PD.y-12],[PD.x-56,PD.y+14]]){c.fillStyle='#f5b8d8';for(let k=0;k<6;k++){const b=k*1.047;c.beginPath();c.ellipse(x+Math.cos(b)*3.2,y-3+Math.sin(b)*1.8,2.6,4.2,b+1.57,0,7);c.fill()}c.fillStyle='#ffe08a';c.beginPath();c.arc(x,y-3,1.8,0,7);c.fill()}c.restore()}
  // stream
  c.lineCap='round';c.lineJoin='round';const sp=()=>{c.beginPath();c.moveTo(STR[0][0],STR[0][1]);for(const p of STR)c.lineTo(p[0],p[1])};
  sp();c.strokeStyle='#5f9f50';c.lineWidth=40;c.stroke();sp();c.strokeStyle='#d8cdb4';c.lineWidth=34;c.stroke();sp();c.strokeStyle='#3f8fc0';c.lineWidth=26;c.stroke();sp();c.strokeStyle='#6ab8e0';c.lineWidth=16;c.stroke();sp();c.strokeStyle='#a8e0f6';c.lineWidth=6;c.stroke();
  for(const[x,y]of[[1072,560],[1118,860],[1093,1170]]){c.fillStyle='#b0a898';c.beginPath();c.ellipse(x,y,7,5,0,0,7);c.fill();c.strokeStyle='rgba(255,255,255,.85)';c.lineWidth=2;c.beginPath();c.arc(x,y-1,9,3.6,5.8);c.stroke()}
  for(const[x,y,s,k]of PB){if(!vis(x,y,12))continue;c.fillStyle=k<.33?'#c9c3b4':k<.66?'#b4ac9e':'#d8d2c4';c.beginPath();c.ellipse(x,y,s,s*.62,k*3,0,7);c.fill();c.strokeStyle='rgba(60,50,40,.3)';c.lineWidth=1;c.stroke();if(k>.8){c.fillStyle='#8cc46a';c.beginPath();c.ellipse(x-s*.2,y-s*.3,s*.45,s*.25,0,0,7);c.fill()}}
  for(const[x,y]of RD){if(!vis(x,y,30))continue;for(let k=-2;k<=2;k++){c.strokeStyle='#4a8a3a';c.lineWidth=1.6;c.beginPath();c.moveTo(x+k*2.5,y);c.quadraticCurveTo(x+k*3.5,y-12,x+k*4.5+2,y-22-Math.abs(k)*-2);c.stroke()}c.fillStyle='#8a5a30';c.beginPath();c.ellipse(x+3,y-20,2.2,5,.2,0,7);c.fill()}
  // rocks
  for(const[x,y,w,h]of ROCKS){if(!vis(x,y,60))continue;c.fillStyle='rgba(0,0,0,.12)';c.beginPath();c.ellipse(x,y+h*.4,w*.6,h*.3,0,0,7);c.fill();const rg=c.createLinearGradient(0,y-h/2,0,y+h/2);rg.addColorStop(0,'#cfc8be');rg.addColorStop(1,'#9a938a');c.fillStyle=rg;c.beginPath();c.ellipse(x,y,w/2,h/2,0,0,7);c.fill();c.strokeStyle='rgba(80,70,60,.35)';c.lineWidth=1.5;c.stroke();c.fillStyle='#8cc46a';c.beginPath();c.ellipse(x-w*.12,y-h*.26,w*.34,h*.2,0,0,7);c.fill()}
  yield cv;for(const[x,y,col,s]of FL){if(!vis(x,y,12))continue;if(++nn%90===0)yield cv;const st=stamp(col,s);c.drawImage(st.cv,x-st.ax,y-st.ay,st.w,st.h)}
  c.restore();return cv}
 const job=k=>k==='PV'?bakeR(X0,Y0,NC*TW,NR*TH,.3):k==='O'?pkBakeO():(([a,b])=>bakeR(X0+a*TW,Y0+b*TH,TW,TH,SC))(k.split(',').map(Number));
 return{pkF,pkA,pkKm,pkEdge,pkPath,PKWA,STR,PD,job,TW,TH,X0,Y0,NC,NR,SC}};
const PKC=PKCORE(rcv,(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c}),{pkF,pkA,pkKm,pkEdge,pkPath,PKWA}=PKC;
MAPS.peak={id:'peak',n:'ยอดเขาสายลม',ws:1800,theme:'grass',seed:211,decoN:150,bg:'#24461f',mm:'#8ccf6a',arrive:{x:900,y:1300},peak:1,bands:[],kpos:{x:780,y:1330},
 portals:[{x:900,y:1380,to:'field',ax:1600,ay:2980,n:'ทุ่งลูมินา'}]};
MAPS.field.portals.push({x:1600,y:3110,to:'peak',ax:900,ay:1290,n:'⛰️ ยอดเขาสายลม · เขตปลอดภัย'});
KWIDS.push('peak');KWMIN.peak=1;KW.push(['peak',300]);
try{SONGS.peak={bpm:72,lead:'triangle',lv:.07,mel:'G5 - - - E5 - D5 -|C5 - - - - - . .|E5 - - - G5 - A5 -|G5 - - - - - . .|A5 - G5 - E5 - D5 -|C5 - D5 - E5 - - -|D5 - - - G4 - - -|C5 - - - - - . .',ch:'C Am F C F C G C',arp:1}}catch(e){}
try{AMBM.peak={p:1,l:1}}catch(e){}
const genWorldPk0=genWorld;
genWorld=function(M){genWorldPk0(M);if(!M.peak)return;for(let i=deco.length-1;i>=0;i--){const d=deco[i];if(!['tree','bush','rock'].includes(d.k)||pkKm(d.x,d.y)>.82||Math.hypot(d.x-900,d.y-1340)<140||Math.hypot(d.x-1100,d.y-1050)<120)deco.splice(i,1)}for(let i=flw.length-1;i>=0;i--)if(pkKm(flw[i].x,flw[i].y)>.9)flw.splice(i,1)};
/* v0.9.928 meadow like the butterfly garden: garden-style flowers in dense drifts, grass tufts, soft light patches, natural stream (banks, pebbles, reeds, rocks, flowing highlights) and pond (stone rim, depth, lilies, lotus, reeds, ripples), sun shafts, glowing butterflies. Baked in 4×4 tiles at 1.5× only when seen, max one tile per frame. */
let PKG,PKV;
{const P=PKM,{STR,PD,TW,TH,X0,Y0,NC,NR,SC}=PKC,TILES=new Map();
 PKM.T=TILES;
 /* the next picture to make: small overview, clouds and rim, then the tiles on the screen (all of them while waiting in the field) */
 let J=null;const TKEY=(vx0,vx1,vy0,vy1)=>{for(let ty=0;ty<NR;ty++)for(let tx=0;tx<NC;tx++){const ox=X0+tx*TW,oy=Y0+ty*TH;if(ox>vx1||ox+TW<vx0||oy>vy1||oy+TH<vy0||TILES.has(tx+','+ty))continue;return[tx,ty]}return null};
 const next=(x,y)=>{if(!PKM.PV)return'PV';if(!PKM.O)return'O';const k=TKEY(x-W/Z/2-40,x+W/Z/2+40,y-H/Z/2-40,y+H/Z/2+40);return k?k[0]+','+k[1]:null};
 const put=(k,c)=>{if(k==='PV')PKM.PV=c;else if(k==='O')PKM.O=c;else TILES.set(k,c)};
 /* the background thread: one picture at a time, handed over ready. PKW: null = not started, false = this browser has none (then small steps here) */
 let PKW=null,PKB=null,PKQ=0,PKE=0;const wOff=()=>{if(PKW)try{PKW.terminate()}catch(e){}PKW=false;PKB=null};
 const wOn=()=>{if(PKW!==null)return PKW;try{if(typeof OffscreenCanvas==='undefined'||typeof Worker==='undefined'||!OffscreenCanvas.prototype.transferToImageBitmap)throw 0;
  const u=URL.createObjectURL(new Blob(["const mk=r=>(w,h)=>{const c=new OffscreenCanvas(w,h);c.getContext('2d',{willReadFrequently:r});return c};const C=("+PKCORE+")(mk(true),mk(true));onmessage=e=>{const[n,k]=e.data;try{const it=C.job(k);let r;do r=it.next();while(!r.done);const b=r.value.transferToImageBitmap();postMessage([n,k,b],[b])}catch(x){postMessage([n,k,null])}}"],{type:'text/javascript'}));
  PKW=new Worker(u);setTimeout(()=>URL.revokeObjectURL(u),8000);PKW.onerror=()=>wOff();PKW.onmessage=e=>{const[n,k,b]=e.data;if(!PKB||PKB.n!==n){if(b)b.close();return}PKB=null;PKE=performance.now();if(!b){wOff();return}const c=document.createElement('canvas');c.width=b.width;c.height=b.height;c.getContext('2d').drawImage(b,0,0);b.close();put(k,c)}}catch(e){PKW=false}return PKW};
 setInterval(()=>{if(PKW&&!PKB&&performance.now()-PKE>60000){PKW.terminate();PKW=null}},15000);
 let PKR=0;/* without the thread: after a step of c ms a rest of 3c, except under the cover */
 PKM.work=(ms,x,y)=>{if(!J&&!PKB){const k=next(x,y);if(!k)return true;if(wOn()){PKB={n:++PKQ,k,t:performance.now()};PKW.postMessage([PKQ,k]);return false}J={it:PKC.job(k),k}}
  if(PKB){if(performance.now()-PKB.t>9000)wOff();return false}
  const a=performance.now();if(!ENT.on&&a<PKR)return false;do{if(!J){const k=next(x,y);if(!k)return true;J={it:PKC.job(k),k}}const r=J.it.next();r.value.getContext('2d').getImageData(0,0,1,1);if(r.done){put(J.k,gcv(r.value));J=null}}while(performance.now()-a<ms);PKR=performance.now()+(performance.now()-a)*3;return false};
 PKM.stop=()=>{J=null;PKB=null};PKM.wk=v=>{if(v===false)wOff();else if(v)PKW=null;return PKW};
 PKG=function(t){PKM.work(ENT.on?45:4,cam.x,cam.y);if(!PKM.O){g.fillStyle='#dcecff';g.fillRect(0,0,1800,1800)}if(!PKM.PV){g.fillStyle='#7cc064';pkPath(g,1);g.fill();if(PKM.O)g.drawImage(PKM.O,0,0,1800,1800);return}const vx0=cam.x-W/Z/2-40,vx1=cam.x+W/Z/2+40,vy0=cam.y-H/Z/2-40,vy1=cam.y+H/Z/2+40;
  for(let ty=0;ty<NR;ty++)for(let tx=0;tx<NC;tx++){const ox=X0+tx*TW,oy=Y0+ty*TH;if(ox>vx1||ox+TW<vx0||oy>vy1||oy+TH<vy0)continue;const cv=TILES.get(tx+','+ty);if(cv)g.drawImage(cv,6*SC,6*SC,TW*SC,TH*SC,ox,oy,TW+.6,TH+.6);else g.drawImage(PKM.PV,(ox-X0+6)*.3,(oy-Y0+6)*.3,TW*.3,TH*.3,ox,oy,TW+.6,TH+.6)}
  if(GFX>0){g.save();g.lineCap='round';for(let i=0;i<26;i++){const q=((t/5200)+i/26)%1,j=Math.min(STR.length-2,(q*(STR.length-1))|0),a=STR[j],b=STR[j+1],f=q*(STR.length-1)-j,x=a[0]+(b[0]-a[0])*f,y=a[1]+(b[1]-a[1])*f,dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy)||1,o=Math.sin(i*2.1)*7;
    g.strokeStyle=`rgba(255,255,255,${.5+.3*Math.sin(t/300+i)})`;g.lineWidth=1.8;g.beginPath();g.moveTo(x-dy/L*o-dx/L*5,y+dx/L*o-dy/L*5);g.lineTo(x-dy/L*o+dx/L*5,y+dx/L*o+dy/L*5);g.stroke()}
   for(let i=0;i<3;i++){const q=((t/2600)+i/3)%1;g.strokeStyle=`rgba(255,255,255,${.45*(1-q)})`;g.lineWidth=1.4;g.beginPath();g.ellipse(PD.x+[-40,30,-5][i],PD.y+[-6,12,-18][i],4+q*22,1.5+q*7,0,0,7);g.stroke()}
   g.globalCompositeOperation='lighter';for(let i=0;i<5;i++){const x=P.cx-P.rx*.6+i*P.rx*.3+Math.sin(t/5000+i)*20,sw=Math.sin(t/2600+i)*.02+.045;const lg=g.createLinearGradient(x,P.cy-P.ry,x+60,P.cy+P.ry*.6);lg.addColorStop(0,`rgba(255,248,200,${sw})`);lg.addColorStop(1,'rgba(255,248,200,0)');g.fillStyle=lg;g.beginPath();g.moveTo(x,P.cy-P.ry);g.lineTo(x+34,P.cy-P.ry);g.lineTo(x+120,P.cy+P.ry*.6);g.lineTo(x+70,P.cy+P.ry*.6);g.fill()}g.globalCompositeOperation='source-over';g.restore()}
  if(PKM.O)g.drawImage(PKM.O,0,0,1800,1800);
  if(GFX>0){g.save();g.fillStyle='rgba(255,255,255,.85)';{const[wx,wy]=pkEdge(PKWA,1);for(let i=0;i<6;i++){const q=((t/700)+i/6)%1;g.fillRect(wx-6+(i%3)*6,wy+q*86,4,14)}}g.restore()}};
 PKV=function(t){if(GFX<1)return;g.save();for(let i=0;i<22;i++){const a=i*2.39,px=P.cx+Math.cos(a+t/(9000+i*700))*P.rx*(.2+(i%5)*.14),py=P.cy+Math.sin(a*1.3+t/(11000+i*500))*P.ry*(.18+(i%4)*.16)-20,f=Math.abs(Math.sin(t/(90+i*7)+i)),cc=['255,214,110','255,150,190','150,210,255','255,255,255'][i%4];
  g.save();g.translate(px,py+Math.sin(t/400+i)*6);g.globalCompositeOperation='lighter';cGlow(0,0,12,cc,.35);g.globalCompositeOperation='source-over';g.rotate(Math.sin(t/900+i)*.3);g.fillStyle=`rgb(${cc})`;for(const d of[-1,1]){g.beginPath();g.ellipse(d*3.4*f,-1,3.4*f+.6,4.4,d*.4,0,7);g.fill();g.beginPath();g.ellipse(d*2.6*f,3,2.3*f+.5,2.7,d*.3,0,7);g.fill()}g.fillStyle='#4a3a2a';g.fillRect(-.6,-3,1.2,7);g.restore()}g.restore()};
}
function pkGround(t){PKG(t)}
/* near the way up in the field: made ahead, a little at a time */
setInterval(()=>{if(!me||document.hidden||!MAP||MAP.id!=='field'||PKM.wk()===false&&(vPerf>24||fpWarm(performance.now()))||Math.hypot(me.x-1600,me.y-3110)>(PKM.wk()?1500:900))return;picAw.p=now();const A=MAPS.peak.arrive;PKM.work(4,A.x,A.y)},45);
function pkOver(t){PKV(t)}
function pkClamp(){if(!me||me.dead)return;if(pkKm(me.x,me.y)>.92){const[x,y]=pkEdge(pkA(me.x,me.y),.92);me.x=x;me.y=y}if(me.tx!=null&&pkKm(me.tx,me.ty)>.92){const[x,y]=pkEdge(pkA(me.tx,me.ty),.92);me.tx=x;me.ty=y}}
const scnTuftsPk0=scnTufts;scnTufts=function(t){if(MAP&&MAP.peak)return;return scnTuftsPk0(t)};
