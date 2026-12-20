/* ===== v0.9.927 ยอดเขาสายลม (peak) — a safe, monster-free meadow on a mountain top above a sea of clouds (owner 20 ธ.ค.; mockups/peak_v2.jpg).
   Map: ws 1800, plateau ellipse c(900,880) rx 720 ry 560 (walkable inside k<.92, pkClamp), outside = sky + distant peaks + cloud sea + south cliff face (baked once, ½ scale).
   Plateau dressing baked once at .8: flower drifts (pink/yellow/purple/white/orange), wind-bent grass, a stream that falls off the south cliff, a sky pond with lilies,
   mossy boulders, one big blossom tree. Live: drifting cloud wisps, waterfall + stream shimmer (ground), butterflies (over). Theme trees/bushes/rocks only, no man-made deco.
   Entry: field south edge portal (1600,3110) · Lumi warp · Lumi rest point on the peak. No bands, no boss → no monsters. ===== */
const PKM={cx:900,cy:880,rx:720,ry:560,O:null,F:null};
const pkKm=(x,y)=>Math.hypot((x-PKM.cx)/PKM.rx,(y-PKM.cy)/PKM.ry);
MAPS.peak={id:'peak',n:'ยอดเขาสายลม',ws:1800,theme:'grass',seed:211,decoN:150,bg:'#24461f',mm:'#8ccf6a',arrive:{x:900,y:1300},peak:1,bands:[],kpos:{x:780,y:1330},
 portals:[{x:900,y:1380,to:'field',ax:1600,ay:2980,n:'ทุ่งลูมินา'}]};
MAPS.field.portals.push({x:1600,y:3110,to:'peak',ax:900,ay:1290,n:'⛰️ ยอดเขาสายลม · เขตปลอดภัย'});
KWIDS.push('peak');KWMIN.peak=1;KW.push(['peak',300]);
try{SONGS.peak={bpm:72,lead:'triangle',lv:.07,mel:'G5 - - - E5 - D5 -|C5 - - - - - . .|E5 - - - G5 - A5 -|G5 - - - - - . .|A5 - G5 - E5 - D5 -|C5 - D5 - E5 - - -|D5 - - - G4 - - -|C5 - - - - - . .',ch:'C Am F C F C G C',arp:1}}catch(e){}
try{AMBM.peak={p:1,l:1}}catch(e){}
const genWorldPk0=genWorld;
genWorld=function(M){genWorldPk0(M);if(!M.peak)return;for(let i=deco.length-1;i>=0;i--){const d=deco[i];if(!['tree','bush','rock'].includes(d.k)||pkKm(d.x,d.y)>.82||Math.hypot(d.x-900,d.y-1340)<140||Math.hypot(d.x-1100,d.y-1050)<120)deco.splice(i,1)}for(let i=flw.length-1;i>=0;i--)if(pkKm(flw[i].x,flw[i].y)>.9)flw.splice(i,1)};
const PKSTR=[[1080,360],[1010,520],[1120,660],[1040,800],[1110,930],[1060,1070],[1130,1220],[1090,1350],[1110,1442]];
function pkBakeO(){const s=.5,N=1800*s,c=document.createElement('canvas');c.width=c.height=N;const x=c.getContext('2d');x.scale(s,s);let S=7;const r=()=>(S=S*16807%2147483647)/2147483647;
 const sk=x.createLinearGradient(0,0,0,1800);sk.addColorStop(0,'#bfe0ff');sk.addColorStop(.5,'#e6f1ff');sk.addColorStop(1,'#ffe6ee');x.fillStyle=sk;x.fillRect(0,0,1800,1800);
 for(const[px,py,w,h,a]of[[260,300,520,300,.5],[860,240,640,360,.42],[1480,310,480,260,.5],[1180,340,360,200,.62]]){x.globalAlpha=a;x.fillStyle='#8aa8d8';x.beginPath();x.moveTo(px-w/2,py+60);x.lineTo(px,py-h+60);x.lineTo(px+w/2,py+60);x.fill();x.fillStyle='#fff';x.beginPath();x.moveTo(px-w*.12,py-h*.72+60);x.lineTo(px,py-h+60);x.lineTo(px+w*.12,py-h*.72+60);x.lineTo(px+w*.03,py-h*.66+60);x.lineTo(px-w*.03,py-h*.74+60);x.closePath();x.fill()}x.globalAlpha=1;
 const cl2=(cx,cy,rr,a)=>{const gr=x.createRadialGradient(cx,cy,0,cx,cy,rr);gr.addColorStop(0,`rgba(255,255,255,${a})`);gr.addColorStop(.75,`rgba(252,253,255,${a*.95})`);gr.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=gr;x.beginPath();x.arc(cx,cy,rr,0,7);x.fill()};
 for(let i=0;i<220;i++){const a=r()*6.283,k=1+r()*.9,px=PKM.cx+Math.cos(a)*PKM.rx*k,py=PKM.cy+Math.sin(a)*PKM.ry*k;cl2(px,py,70+r()*110,.85)}
 x.save();x.beginPath();x.rect(0,PKM.cy,1800,1800);x.clip();x.beginPath();x.ellipse(PKM.cx,PKM.cy+80,PKM.rx,PKM.ry,0,0,7);const cf=x.createLinearGradient(0,PKM.cy+PKM.ry-60,0,PKM.cy+PKM.ry+120);cf.addColorStop(0,'#9a8a7a');cf.addColorStop(1,'#6a5a4e');x.fillStyle=cf;x.fill();
 x.strokeStyle='rgba(60,45,35,.35)';x.lineWidth=5;for(let i=0;i<70;i++){const a=.15+r()*2.84,px=PKM.cx+Math.cos(a)*PKM.rx*.98,py=PKM.cy+Math.sin(a)*PKM.ry+20+r()*70;x.beginPath();x.moveTo(px,py);x.lineTo(px+r()*40-20,py+40+r()*50);x.stroke()}x.restore();
 for(let i=0;i<90;i++){const a=.3+r()*2.5,px=PKM.cx+Math.cos(a)*PKM.rx*(1.02+r()*.5),py=PKM.cy+Math.sin(a)*PKM.ry+110+r()*300;cl2(px,py,70+r()*100,1)}
 x.fillStyle='rgba(210,238,255,.95)';x.fillRect(1100,1440,26,130);
 x.globalCompositeOperation='destination-out';x.beginPath();x.ellipse(PKM.cx,PKM.cy,PKM.rx,PKM.ry,0,0,7);x.fill();x.globalCompositeOperation='source-over';
 x.strokeStyle='#5a9a40';x.lineWidth=10;x.beginPath();x.ellipse(PKM.cx,PKM.cy,PKM.rx-3,PKM.ry-3,0,0,7);x.stroke();return c}
function pkBakeF(){const s=.8,X0=180,Y0=320,Wd=1440,Hd=1120,c=document.createElement('canvas');c.width=Wd*s;c.height=Hd*s;const x=c.getContext('2d');x.scale(s,s);x.translate(-X0,-Y0);let S=31;const r=()=>(S=S*16807%2147483647)/2147483647;
 x.save();x.beginPath();x.ellipse(PKM.cx,PKM.cy,PKM.rx-6,PKM.ry-6,0,0,7);x.clip();
 const gg=x.createLinearGradient(0,Y0,0,Y0+Hd);gg.addColorStop(0,'#b2e284');gg.addColorStop(.6,'#96d06a');gg.addColorStop(1,'#82c45c');x.fillStyle=gg;x.fillRect(X0,Y0,Wd,Hd);
 const drift=(cx,cy,rx,ry,cols,n)=>{for(let i=0;i<n;i++){const a=r()*6.283,q=Math.sqrt(r());const px=cx+Math.cos(a)*rx*q,py=cy+Math.sin(a)*ry*q;x.fillStyle=cols[i%cols.length];x.beginPath();x.arc(px,py,3+r()*3,0,7);x.fill();if(r()<.3){x.fillStyle='#fff6c8';x.beginPath();x.arc(px,py,1.3,0,7);x.fill()}}};
 drift(520,820,260,130,['#ff8ab0','#ffb0cc','#ff6a9a'],900);drift(1000,700,240,110,['#ffd86a','#fff09a','#ffc040'],760);drift(860,1100,300,120,['#c8a0ff','#a880ff','#e0c8ff'],900);drift(470,1180,190,90,['#ffffff','#f0f4ff'],520);drift(1330,1000,180,150,['#ff9a6a','#ffb88a'],520);drift(1300,640,150,90,['#ff8ab0','#fff09a'],300);
 x.lineCap='round';for(let i=0;i<2600;i++){const px=X0+r()*Wd,py=Y0+r()*Hd,h=9+r()*12;x.strokeStyle=`rgba(${70+r()*40|0},${140+r()*40|0},60,.55)`;x.lineWidth=2;x.beginPath();x.moveTo(px,py);x.quadraticCurveTo(px+3,py-h*.6,px+h*.6,py-h);x.stroke()}
 x.strokeStyle='#7ac8f0';x.lineWidth=20;x.beginPath();x.moveTo(PKSTR[0][0],PKSTR[0][1]);for(let i=1;i<PKSTR.length;i++){const a=PKSTR[i-1],b=PKSTR[i];x.quadraticCurveTo(a[0],a[1],(a[0]+b[0])/2,(a[1]+b[1])/2)}x.lineTo(PKSTR[PKSTR.length-1][0],PKSTR[PKSTR.length-1][1]+20);x.stroke();x.strokeStyle='rgba(255,255,255,.55)';x.lineWidth=4;x.stroke();
 x.save();x.translate(520,1060);x.fillStyle='#5aa040';x.beginPath();x.ellipse(0,0,120,50,0,0,7);x.fill();const pd=x.createLinearGradient(0,-44,0,44);pd.addColorStop(0,'#bfe6ff');pd.addColorStop(1,'#7ac0e8');x.fillStyle=pd;x.beginPath();x.ellipse(0,0,108,40,0,0,7);x.fill();x.fillStyle='rgba(255,255,255,.7)';x.beginPath();x.ellipse(-30,-8,38,7,0,0,7);x.fill();
 for(const[px,py]of[[36,8],[62,-10],[-62,12],[-10,22]]){x.fillStyle='#5aa850';x.beginPath();x.arc(px,py,11,.3,6);x.lineTo(px,py);x.fill();x.fillStyle='#ffb0cc';x.beginPath();x.arc(px+4,py-3,3.6,0,7);x.fill()}x.restore();
 for(const[px,py,w,h]of[[1320,820,90,50],[1380,860,56,34],[360,960,76,42],[700,1330,90,46],[1240,1250,70,40]]){x.fillStyle='rgba(0,0,0,.12)';x.beginPath();x.ellipse(px,py+h*.4,w*.6,h*.3,0,0,7);x.fill();x.fillStyle='#b4aca2';x.beginPath();x.ellipse(px,py,w/2,h/2,0,0,7);x.fill();x.strokeStyle='rgba(80,70,60,.35)';x.lineWidth=2;x.stroke();x.fillStyle='#8cc46a';x.beginPath();x.ellipse(px-w*.1,py-h*.25,w*.35,h*.22,0,0,7);x.fill()}
 x.restore();
 return{c,X0,Y0,Wd,Hd}}
function pkGround(t){if(!PKM.O)PKM.O=pkBakeO();if(!PKM.F)PKM.F=pkBakeF();const F=PKM.F;g.drawImage(F.c,F.X0,F.Y0,F.Wd,F.Hd);
 if(GFX>0){g.save();g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=3;g.lineCap='round';for(let i=0;i<10;i++){const q=((t/4000)+i/10)%1,seg=q*(PKSTR.length-1),k=seg|0,f=seg-k,a=PKSTR[k],b=PKSTR[Math.min(k+1,PKSTR.length-1)],px=a[0]+(b[0]-a[0])*f,py=a[1]+(b[1]-a[1])*f;g.beginPath();g.moveTo(px-5,py-2);g.lineTo(px+5,py+2);g.stroke()}g.restore()}
 g.drawImage(PKM.O,0,0,1800,1800);
 if(GFX>0){g.save();g.fillStyle='rgba(255,255,255,.85)';for(let i=0;i<6;i++){const q=((t/700)+i/6)%1;g.fillRect(1104+(i%3)*6,1450+q*120,4,16)}
  for(let i=0;i<5;i++){const L=2600,px=-400+((t/1000*(10+i*3)+i*530)%L),py=[180,1560,260,1650,1500][i];const gr=g.createRadialGradient(px,py,0,px,py,160);gr.addColorStop(0,'rgba(255,255,255,.55)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.beginPath();g.ellipse(px,py,220,90,0,0,7);g.fill()}g.restore()}}
function pkOver(t){if(GFX<1)return;g.save();for(let i=0;i<12;i++){const a=i*2.39,px=PKM.cx+Math.cos(a+t/(9000+i*700))*PKM.rx*(.25+(i%5)*.13),py=PKM.cy+Math.sin(a*1.3+t/(11000+i*500))*PKM.ry*(.2+(i%4)*.15)-20,f=Math.abs(Math.sin(t/(90+i*7)+i)),cc=['#ffd86a','#ff9ac0','#a8d8ff','#ffffff'][i%4];
  g.save();g.translate(px,py+Math.sin(t/400+i)*6);g.rotate(Math.sin(t/900+i)*.3);g.fillStyle=cc;for(const d of[-1,1]){g.beginPath();g.ellipse(d*3.2*f,-1,3.2*f+.6,4.2,d*.4,0,7);g.fill();g.beginPath();g.ellipse(d*2.6*f,3,2.2*f+.5,2.6,d*.3,0,7);g.fill()}g.fillStyle='#4a3a2a';g.fillRect(-.6,-3,1.2,7);g.restore()}g.restore()}
function pkClamp(){if(!me||me.dead)return;const k=pkKm(me.x,me.y);if(k>.92){const a=Math.atan2((me.y-PKM.cy)/PKM.ry,(me.x-PKM.cx)/PKM.rx);me.x=PKM.cx+Math.cos(a)*PKM.rx*.92;me.y=PKM.cy+Math.sin(a)*PKM.ry*.92}if(me.tx!=null&&pkKm(me.tx,me.ty)>.92){const a=Math.atan2((me.ty-PKM.cy)/PKM.ry,(me.tx-PKM.cx)/PKM.rx);me.tx=PKM.cx+Math.cos(a)*PKM.rx*.92;me.ty=PKM.cy+Math.sin(a)*PKM.ry*.92}}
const scnTuftsPk0=scnTufts;scnTufts=function(t){if(MAP&&MAP.peak)return;return scnTuftsPk0(t)};
