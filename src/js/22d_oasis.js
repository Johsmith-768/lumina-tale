/* ===== v0.9.86: Sun Oasis (โอเอซิสสุริยา) in the Desert.
   - Rest zone (same rules as the Butterfly Garden: HP/SP x3, monsters kept out), Lumi (rest point) + flag inside,
     Lumi's town warp lands here.
   - Ruined wall (up-right, outside the oasis) carries the 4 chapter-3 murals; the quest's mural step moved here
     (the temple pillars now point to it). Back of the wall: painting 3½ "the traveller" (after chapter 3).
   - The copper key lost in the reeds -> give it back to Lumi (storage +20).
   - Caravan merchant Zahir: present 2 h every 6 h (real clock, same for everyone), 5 random rare items, 1 each per visit. ===== */
MAPS.desert.oasis={x:1200,y:1290,r:200,e:.78};MAPS.desert.kwa={x:1200,y:1430};MAPS.desert.kpos={x:1250,y:1400};MAPS.desert.owall={x:1300,y:1020,w:214,h:112};
Object.assign(IT,ITJ.oasis||{});
const OAS={cv:null,wcv:null,cvOn:-1,ann:0,btn:null,bk:''};
const oasR=s=>()=>(s=(s*16807)%2147483647)/2147483647;
const oasPond=O=>({x:O.x-10,y:O.y+4,r:O.r*.42});
const oasBasin=O=>({x:O.x+O.r*.55,y:O.y+O.r*.22});
const oasReed=O=>({x:O.x-O.r*.42-6,y:O.y+10});
const OASP=[[.35,-.42,-1,70,-10,.1],[-.3,-.52,-1,62,14,-.1],[.72,-.06,-1,56,-16,.2],[-.6,-.2,-1,50,10,0],[.08,.62,-1,46,8,.1]];
function oasBake(O){const S=2,pad=30,w=Math.ceil((O.r*1.15+pad)*2),h=Math.ceil((O.r*1.15*O.e+pad)*2),cv=document.createElement('canvas');cv.width=w*S;cv.height=h*S;const c=cv.getContext('2d');c.scale(S,S);
 const cx=w/2,cy=h/2,R=O.r,r=oasR(17),P=oasPond(O),px=P.x-O.x+cx,py=P.y-O.y+cy;
 c.save();c.translate(cx,cy);c.scale(1,O.e);const g0=c.createRadialGradient(0,0,0,0,0,R*1.15);g0.addColorStop(0,'#7fb85e');g0.addColorStop(.62,'#8fbf62');g0.addColorStop(.74,'#c8b878');g0.addColorStop(.88,'rgba(200,170,110,.7)');g0.addColorStop(1,'rgba(200,170,110,0)');c.fillStyle=g0;c.beginPath();c.arc(0,0,R*1.15,0,7);c.fill();c.restore();
 for(let i=0;i<160;i++){const a=r()*6.28,d=Math.sqrt(r())*R*.7,x=cx+Math.cos(a)*d,y=cy+Math.sin(a)*d*O.e;c.strokeStyle='rgba(60,120,50,.75)';c.lineWidth=1;c.beginPath();c.moveTo(x,y);c.lineTo(x-2,y-5);c.moveTo(x,y);c.lineTo(x+2,y-5);c.stroke()}
 const edge=()=>{c.beginPath();for(let a=0;a<6.3;a+=.3){const q=P.r*(1+.12*Math.sin(a*3+1)+.06*Math.sin(a*5));c.lineTo(px+Math.cos(a)*q,py+Math.sin(a)*q*.55)}c.closePath()};
 edge();c.fillStyle='#e6d8a8';c.save();c.translate(0,3);c.fill();c.restore();const wg=c.createRadialGradient(px,py,4,px,py,P.r*1.05);wg.addColorStop(0,'#1f8fb0');wg.addColorStop(.7,'#48c0d8');wg.addColorStop(1,'#9ae6ee');c.fillStyle=wg;edge();c.fill();
 c.save();edge();c.clip();c.strokeStyle='rgba(255,255,255,.5)';c.lineWidth=1.2;for(let i=0;i<7;i++){c.beginPath();c.ellipse(px-30+i*11,py-14+i*5,10,2,0,0,7);c.stroke()}c.restore();
 c.strokeStyle='#d8f4f8';c.lineWidth=2;edge();c.stroke();
 for(let i=0;i<16;i++){const a=r()*6.28,q=P.r*1.04,x=px+Math.cos(a)*q,y=py+Math.sin(a)*q*.55;c.strokeStyle='#4a8a3a';c.lineWidth=1.5;for(let k=0;k<3;k++){c.beginPath();c.moveTo(x+k*2,y);c.quadraticCurveTo(x+k*2-2,y-8,x+k*2+1,y-15-k*2);c.stroke()}c.fillStyle='#8a5a2a';c.fillRect(x+1,y-17,2,5)}
 // the thick reed clump on the west bank (where the key is)
 const Rd=oasReed(O),rx=Rd.x-O.x+cx,ry=Rd.y-O.y+cy;for(let k=0;k<9;k++){c.strokeStyle=k%2?'#3e7a30':'#5a9a44';c.lineWidth=1.8;c.beginPath();c.moveTo(rx-8+k*2,ry);c.quadraticCurveTo(rx-10+k*2,ry-12,rx-6+k*2.4,ry-22-(k%3)*4);c.stroke()}c.fillStyle='#8a5a2a';for(let k=0;k<3;k++)c.fillRect(rx-5+k*5,ry-26-(k%2)*3,2.4,7);
 for(const[dx,dy]of[[-24,6],[10,12],[30,-2]]){c.fillStyle='#3e8a4a';c.beginPath();c.arc(px+dx,py+dy,6,.3,6);c.lineTo(px+dx,py+dy);c.fill()}
 c.fillStyle='#ffe0f0';c.beginPath();c.ellipse(px+10,py+9,3,4,0,0,7);c.ellipse(px+7,py+10,2.6,3.6,-.5,0,7);c.ellipse(px+13,py+10,2.6,3.6,.5,0,7);c.fill();
 const B=oasBasin(O),bx=B.x-O.x+cx,by=B.y-O.y+cy;c.fillStyle='#c8b490';c.strokeStyle='#6a5030';c.lineWidth=1.5;c.beginPath();c.ellipse(bx,by,16,7,0,0,7);c.fill();c.stroke();c.fillStyle='#b09870';c.fillRect(bx-16,by,32,12);c.strokeRect(bx-16,by,32,12);c.fillStyle='#48c0d8';c.beginPath();c.ellipse(bx,by,12,4.5,0,0,7);c.fill();
 OAS.ox=O.x-cx;OAS.oy=O.y-cy;OAS.w=w;OAS.h=h;return cv}
function oasWallBake(Wd){const S=2,pad=24,W=Wd.w,H=Wd.h,cv=document.createElement('canvas');cv.width=(W+pad*2)*S;cv.height=(H+pad*2)*S;const c=cv.getContext('2d');c.scale(S,S);c.translate(pad,pad);
 c.fillStyle='rgba(0,0,0,.22)';c.beginPath();c.ellipse(W/2+8,H+4,W*.6,10,0,0,7);c.fill();
 c.save();c.beginPath();c.moveTo(0,H);c.lineTo(0,18);c.lineTo(14,8);c.lineTo(30,12);c.lineTo(46,0);c.lineTo(80,4);c.lineTo(96,-2);c.lineTo(118,10);c.lineTo(150,6);c.lineTo(170,16);c.lineTo(W,26);c.lineTo(W,H);c.closePath();
 const sg=c.createLinearGradient(0,0,W,H);sg.addColorStop(0,'#e8cf9a');sg.addColorStop(1,'#c9a86a');c.fillStyle=sg;c.fill();c.strokeStyle='#7a5a30';c.lineWidth=2;c.stroke();c.clip();
 c.strokeStyle='rgba(122,90,48,.35)';c.lineWidth=1;for(let y=10,j=0;y<H;y+=12,j++){c.beginPath();c.moveTo(0,y);c.lineTo(W,y);c.stroke();for(let x=j%2?0:12;x<W;x+=24){c.beginPath();c.moveTo(x,y);c.lineTo(x,y+12);c.stroke()}}
 const pw=46,ph=30;['m1','m2','m3','m4'].forEach((k,i)=>{const t=document.createElement('canvas');t.width=692;t.height=400;const q=t.getContext('2d');q.scale(2,2);try{MURW[k](q,346,200)}catch(e){}const px=9+i*(pw+4),py=34;c.save();c.globalAlpha=.9;c.drawImage(t,24,24,644,352,px,py,pw,ph);c.restore();c.fillStyle='rgba(230,200,140,.12)';c.fillRect(px,py,pw,ph);c.strokeStyle='#6a4a20';c.lineWidth=1.2;c.strokeRect(px,py,pw,ph)});
 c.strokeStyle='rgba(80,55,25,.7)';c.lineWidth=1;c.beginPath();c.moveTo(60,2);c.lineTo(64,20);c.lineTo(58,36);c.lineTo(66,52);c.moveTo(150,8);c.lineTo(144,30);c.lineTo(152,48);c.stroke();c.restore();
 c.fillStyle='#d9bd84';c.strokeStyle='#7a5a30';c.lineWidth=1.4;[[W+6,H-8,16,10],[W-6,H+2,12,8],[-12,H-4,14,9]].forEach(([x,y,w,h])=>{c.fillRect(x,y,w,h);c.strokeRect(x,y,w,h)});
 c.fillStyle='#e2c78e';c.beginPath();c.moveTo(W*.55,H+6);c.quadraticCurveTo(W*.8,H-26,W+14,H-6);c.lineTo(W+20,H+8);c.closePath();c.fill();
 OAS.wpad=pad;return cv}
function oasVisible(O){return Math.abs(cam.x-O.x)<W/Z/2+O.r+260&&Math.abs(cam.y-O.y)<H/Z/2+O.r+260}
function oasProps(t){const O=MAP.oasis;if(!O||!oasVisible(O))return;if(!OAS.cv)OAS.cv=oasBake(O);g.drawImage(OAS.cv,OAS.ox,OAS.oy,OAS.w,OAS.h);
 const P=oasPond(O);g.strokeStyle=`rgba(240,252,255,${.3+.25*Math.sin(t/520)})`;g.lineWidth=1.3;g.beginPath();g.ellipse(P.x+8+Math.sin(t/900)*10,P.y-6,12+Math.sin(t/430)*3,3,0,0,7);g.stroke();
 const B=oasBasin(O),p=.55+.45*Math.sin(t/650);g.save();g.shadowColor='#ffd24a';g.shadowBlur=8*p;g.strokeStyle=`rgba(255,210,74,${.6+.4*p})`;g.lineWidth=1.3;g.beginPath();g.arc(B.x,B.y+6,3,0,7);g.stroke();for(let i=0;i<8;i++){const a=i*.785;g.beginPath();g.moveTo(B.x+Math.cos(a)*4.5,B.y+6+Math.sin(a)*4.5);g.lineTo(B.x+Math.cos(a)*6.5,B.y+6+Math.sin(a)*6.5);g.stroke()}g.restore()}
function oasPalm(x,y,h,lean,sd,t){const sw=Math.sin(t/1400+x)*2;g.fillStyle='rgba(0,0,0,.2)';g.beginPath();g.ellipse(x+h*.25,y+2,h*.5,h*.12,0,0,7);g.fill();
 g.strokeStyle='#7a5a32';g.lineWidth=6;g.lineCap='round';g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+lean*.5,y-h*.5,x+lean+sw,y-h);g.stroke();g.strokeStyle='#5a3e20';g.lineWidth=1;for(let k=1;k<8;k++){const q=k/8,qx=x+lean*q*q+sw*q,qy=y-h*q;g.beginPath();g.moveTo(qx-3,qy);g.lineTo(qx+3,qy-2);g.stroke()}
 const fx=x+lean+sw,fy=y-h;for(let k=0;k<7;k++){const a=-Math.PI/2+(k-3)*.55+(sd||0)+Math.sin(t/1100+k)*.04,L=h*.55;g.strokeStyle=k%2?'#3e8a3a':'#4fa048';g.lineWidth=4;g.beginPath();g.moveTo(fx,fy);g.quadraticCurveTo(fx+Math.cos(a)*L*.6,fy+Math.sin(a)*L*.6-10,fx+Math.cos(a)*L,fy+Math.sin(a)*L*.5+12);g.stroke()}
 g.fillStyle='#8a5a2a';for(let k=0;k<4;k++){g.beginPath();g.arc(fx-4+k*3,fy+3,2.6,0,7);g.fill()}}
function oasPush(Ls,t,vis){const O=MAP.oasis;if(!O||!oasVisible(O))return;
 for(const[dx,dy,_,h,ln,sd]of OASP){const x=O.x+dx*O.r,y=O.y+dy*O.r;if(vis(x,y-h))Ls.push([y,()=>oasPalm(x,y,h,ln,sd,t)])}
 const Wd=MAP.owall;if(Wd&&vis(Wd.x+Wd.w/2,Wd.y+Wd.h/2)){Ls.push([Wd.y+Wd.h,()=>{if(!OAS.wcv)OAS.wcv=oasWallBake(Wd);const p=OAS.wpad;g.drawImage(OAS.wcv,Wd.x-p,Wd.y-p,Wd.w+p*2,Wd.h+p*2);
  const q=.55+.45*Math.sin(t/700),sx=Wd.x+107,sy=Wd.y+18;g.save();g.shadowColor='#ffd24a';g.shadowBlur=10*q;g.strokeStyle=`rgba(255,210,74,${.6+.4*q})`;g.lineWidth=1.5;g.beginPath();g.arc(sx,sy,5,0,7);g.stroke();for(let i=0;i<8;i++){const a=i*.785;g.beginPath();g.moveTo(sx+Math.cos(a)*7,sy+Math.sin(a)*7);g.lineTo(sx+Math.cos(a)*10,sy+Math.sin(a)*10);g.stroke()}g.restore()}])}
 if(oasCvOn()){const n=CVN;if(vis(n.x+40,n.y))Ls.push([n.y+2,()=>oasCamel(n.x+46,n.y+4,t)])}}
function oasCamel(kx,ky,t){const b=Math.sin(t/900)*1.2;g.fillStyle='rgba(0,0,0,.18)';g.beginPath();g.ellipse(kx,ky+1,22,5,0,0,7);g.fill();g.fillStyle='#c8955a';g.strokeStyle='#6a4520';g.lineWidth=1.3;
 for(const lx of[-12,-6,8,14])g.fillRect(kx+lx,ky-16,3,16);g.beginPath();g.ellipse(kx,ky-20+b*.3,18,9,0,0,7);g.fill();g.stroke();g.beginPath();g.ellipse(kx-4,ky-28+b*.3,7,6,0,0,7);g.fill();g.beginPath();g.ellipse(kx+6,ky-27+b*.3,6,5,0,0,7);g.fill();
 g.beginPath();g.moveTo(kx-16,ky-22);g.quadraticCurveTo(kx-26,ky-30+b,kx-24,ky-38+b);g.lineTo(kx-19,ky-38+b);g.quadraticCurveTo(kx-20,ky-30,kx-12,ky-24);g.fill();g.stroke();g.beginPath();g.ellipse(kx-26,ky-39+b,6,4,0,0,7);g.fill();g.stroke();g.fillStyle='#2a1a0a';g.fillRect(kx-29,ky-41+b,1.6,1.6);
 g.fillStyle='#2d4f8c';g.fillRect(kx-8,ky-33,16,7);g.fillStyle='#f2d27a';g.fillRect(kx-8,ky-28,16,1.5);g.fillStyle='#a86a3a';g.fillRect(kx-12,ky-36,7,5);g.fillRect(kx+5,ky-36,7,5)}
const OADC=['#4ae0e8','#7affb0','#ffd24a','#b8a0ff'];
function oasOver(t){const O=MAP.oasis;if(!O)return;oasCvSync();if(oasVisible(O)){const P=oasPond(O);
 for(let i=0;i<10;i++){const a=t/(3000+i*410)+i*2.1,x=P.x+Math.cos(a)*P.r*(.5+.4*Math.sin(i)),y=P.y-16+Math.sin(a*1.4)*P.r*.4,hv=Math.abs(Math.sin(t/60+i));g.save();g.translate(x,y);g.rotate(Math.cos(a)*.6);const col=OADC[i%4];g.shadowColor=col;g.shadowBlur=5;g.fillStyle=col;g.fillRect(-.8,-6,1.6,12);g.globalAlpha=.55+.3*hv;g.fillStyle='#e8f8ff';for(const s of[-1,1]){g.beginPath();g.ellipse(s*5,-3,5,1.6+hv*.4,s*.2,0,7);g.ellipse(s*4.5,0,4.5,1.4,-s*.2,0,7);g.fill()}g.restore()}}
 oasBtn(t);bfgHud(t)}
/* --- buttons: read the wall / search the reeds --- */
function oasWallFront(){const Wd=MAP.owall;return{x:Wd.x+Wd.w/2,y:Wd.y+Wd.h+30}}
function oasBtn(t){let k='';if(me&&!me.dead&&MAP.owall){const F=oasWallFront();if(Math.hypot(me.x-F.x,me.y-F.y)<110)k='wall';else{const Rd=oasReed(MAP.oasis);if(me.cn&&me.cn.o35&&!me.cn.ckey&&Math.hypot(me.x-Rd.x,me.y-Rd.y)<70)k='reed'}}
 if(k===OAS.bk)return;OAS.bk=k;if(!OAS.btn){const b=document.createElement('button');b.id='oasB';b.style.cssText='position:fixed;left:50%;bottom:calc(env(safe-area-inset-bottom,0px) + 132px);transform:translateX(-50%);z-index:30;background:rgba(40,36,24,.9);border:1px solid #e8c860;color:#fff3c8;font:600 14px Mitr,sans-serif;padding:9px 16px;border-radius:14px;box-shadow:0 0 14px rgba(255,216,106,.45);display:none';b.onclick=e=>{e.stopPropagation();if(OAS.bk==='wall')oasWallUI();else if(OAS.bk==='reed')oasReedUI()};document.body.appendChild(b);OAS.btn=b}
 OAS.btn.textContent=k==='wall'?'📜 อ่านภาพบนกำแพง':'🔍 ค้นกอกก';OAS.btn.style.display=k?'block':'none'}
function oasMuralStep(){for(let c=1;c<SQC.length;c++){const S=SQC[c]&&SQC[c].steps;if(!S)continue;const s=S.find(s=>s.pics&&s.pics.length===4);if(s)return s}return null}
function oasWallUI(){const S=oasMuralStep();if(!S)return;if(sqSt()===S){sqNext();sqMural(S)}else sqMural(S);
 if(bfgSeen4())requestAnimationFrame(()=>{const d=$('#dB');if(!d||$('#oasBack'))return;const b=document.createElement('button');b.id='oasBack';b.className='btn';b.style.cssText='width:100%;margin-top:8px;padding:11px';b.textContent='🔄 ดูด้านหลังกำแพง';b.onclick=e=>{e.stopPropagation();oasBackUI()};d.appendChild(b)})}
function oasBackUI(){me.cn=me.cn||{};const first=!me.cn.o35;me.cn.o35=1;if(first)try{save(true)}catch(e){}
 openDlg('🧱 ด้านหลังกำแพง',`<div style="background:linear-gradient(#e8d6a8,#cdb27a);border-radius:12px;padding:10px;border:2px solid #9a7a3a"><div style="background:rgba(255,248,225,.75);border-radius:9px;padding:8px 10px;color:#4a3410;font-size:14px;line-height:1.5"><canvas data-mur="m35" style="display:block;width:100%;border-radius:6px;margin:0 0 6px;opacity:0;transition:opacity .9s"></canvas>ภาพที่ 3½ · ผู้เดินทาง</div></div><p style="line-height:1.7;margin-top:8px">หญิงชุดขาวคุกเข่าวักน้ำจากบ่อ มืออีกข้างกำพวงกุญแจไว้แน่น…</p>${me.cn.ckey?'':'<p class="note">ในภาพ กุญแจดอกหนึ่งกำลังหลุดร่วงลงไปในกอกกริมน้ำ</p>'}`,null,'oasw');requestAnimationFrame(()=>murPaint($('#dB')))}
function oasReedUI(){me.cn=me.cn||{};if(!me.cn.o35||me.cn.ckey)return;me.cn.ckey=1;addItem('ckey',1);try{save(true)}catch(e){}try{sfx('equip',.7)}catch(e){}
 openDlg('🌾 กอกกริมน้ำ',`<p style="line-height:1.7">แหวกกอกกดู… มีอะไรแวววาวจมอยู่ในโคลน</p><p style="line-height:1.7">ได้ <b>กุญแจทองแดงเก่า</b> สลักลายใบไม้ ดูเหมือนจะเข้าชุดกับพวงกุญแจของใครบางคน</p><p class="note">ลองเอาไปให้ลูมิดูไหม?</p>`,null,'oasw')}
/* --- Lumi: give the key back --- */
function oasKeyTalk(n){if(!me||!me.cn||me.cn.ckey!==1)return false;const x=me.inv.find(y=>y.id==='ckey');if(!x){me.cn.ckey=2;return false}
 openDlg(n.n,`<p style="line-height:1.7">ลูมิมองกุญแจทองแดงในมือเธอนิ่งไปนาน…</p><p style="line-height:1.7">"…นี่มัน"</p><button id="oasK" class="btn" style="width:100%;margin-top:8px;padding:11px">🗝️ คืนกุญแจทองแดงให้ลูมิ</button>`,null,'oask');
 requestAnimationFrame(()=>{const b=$('#oasK');if(b)b.onclick=e=>{e.stopPropagation();oasKeyGive(n)}});return true}
function oasKeyGive(n){const x=me.inv.find(y=>y.id==='ckey');if(!x||me.cn.ckey!==1)return;delItem(x,1);me.cn.ckey=2;STOR.cap=(STOR.cap||STMAX)+20;try{storSave()}catch(e){}try{save(true)}catch(e){}try{sfx('lvl',.6)}catch(e){}
 openDlg(n.n,`<p style="line-height:1.7">ลูมิรับกุญแจไปกำไว้แน่น แล้วร้อยกลับเข้าพวงกุญแจที่เอว</p><p style="line-height:1.7">"…นึกว่าหายไปตลอดกาลแล้วค่ะ ขอบคุณนะคะ"</p><p class="note">🎁 คลังของลูมิ +20 ช่อง (ใช้ร่วมกันทุกตัวละคร)</p>`,null,'oask')}
/* --- caravan merchant Zahir --- */
const CVN={n:'ซาฮีร์ (พ่อค้าคาราวาน)',k:'cvan',x:1040,y:1336,c:'ar',hair:'#2a2a3a'};
NPCL.cvan=['ของหายากจากแดนไกล… ราคาไม่ต่อนะสหาย','คาราวานพักไม่นานหรอก รีบเลือกเถอะ','ลมทรายพัดไปทางไหน ข้าก็ไปทางนั้น'];
const oasCvOn=()=>typeof window.__cvOn==='boolean'?window.__cvOn:((Date.now()/36e5)%6)<2;
function oasCvLeft(){return Math.max(0,Math.round((2-((Date.now()/36e5)%6))*60))}
function oasCvSync(){const on=MAP&&MAP.id==='desert'&&oasCvOn(),i=NPCS.indexOf(CVN);if(on&&i<0){NPCS.push(CVN);if(now()-OAS.ann>60000){OAS.ann=now();sys('🐫 คาราวานของซาฮีร์มาพักที่โอเอซิส (อีกราว '+oasCvLeft()+' นาทีจะออกเดินทาง)')}}else if(!on&&i>=0){NPCS.splice(i,1);if(dlgNpc===CVN)closeDlg()}}
function cvStock(){const v=Math.floor(Date.now()/216e5);let s=(v*7919+13)%2147483647||1;const r=()=>(s=(s*16807)%2147483647)/2147483647;
 const cards=Object.keys(IT).filter(k=>IT[k].k==='card'&&!IT[k].nt).sort(),skins=['sk_sol','sk_bmoon','sk_neon','sk_void','sk_dragon','sk_seraph'].filter(k=>IT[k]);
 const pick=a=>a.splice(Math.floor(r()*a.length),1)[0],cp=id=>Math.round(((IT[id].s|0)>=5000?380000:60000)*(1+r()*.6)/100)*100,L=[],cs=cards.slice();
 for(let i=0;i<3;i++){const id=pick(cs);if(id)L.push({id,q:1,p:cp(id)})}
 L.push(r()<.5?{id:'smithc',q:1,p:Math.round(60000*(1+r()*.4)/100)*100}:{id:'pshard',q:10,p:Math.round(45000*(1+r()*.4)/100)*100});
 if(r()<.3&&skins.length)L.push({id:skins[Math.floor(r()*skins.length)],q:1,p:Math.round(900000*(1+r()*.3)/1000)*1000});else{const id=pick(cs);if(id)L.push({id,q:1,p:cp(id)})}
 return{v,L:L.filter(x=>IT[x.id])}}
function cvanUI(n,msg){if(!oasCvOn()){openDlg(n.n,'<p>คาราวานออกเดินทางไปแล้ว…</p>',null,'cvan');return}const st=cvStock();me.cn=me.cn||{};if(!me.cn.cv||me.cn.cv.v!==st.v)me.cn.cv={v:st.v,b:[]};const B=me.cn.cv.b;
 const rows=st.L.map((x,i)=>{const I=IT[x.id],got=B.includes(i),ok=me.z>=x.p;return`<div style="display:flex;align-items:center;gap:8px;padding:7px 4px;border-bottom:1px solid rgba(0,0,0,.08)">${ico({id:x.id,q:x.q})}<div style="flex:1;min-width:0"><b>${esc(I.n)}${x.q>1?' ×'+x.q:''}</b><br><small style="opacity:.75">${esc(I.d||'')}</small></div><div style="text-align:right;white-space:nowrap"><b style="color:#b8860b">${x.p.toLocaleString()} z</b><br><button class="btn" data-cvb="${i}" ${got||!ok?'disabled':''} style="padding:5px 12px;margin-top:3px">${got?'ซื้อแล้ว':'ซื้อ'}</button></div></div>`}).join('');
 openDlg(n.n,`<p style="line-height:1.6">"ของหายากจากแดนไกล ราคาไม่ต่อนะสหาย คนละชิ้นต่อรอบ"</p>${msg?`<p class="note">${esc(msg)}</p>`:''}<div>${rows}</div><p class="note" style="margin-top:6px">💰 เงินของเธอ ${me.z.toLocaleString()} z · คาราวานจะออกเดินทางในอีกราว ${oasCvLeft()} นาที</p>`,null,'cvan');
 requestAnimationFrame(()=>{for(const b of document.querySelectorAll('#dB [data-cvb]'))b.onclick=e=>{e.stopPropagation();cvBuy(n,+b.dataset.cvb)}})}
function cvBuy(n,i){if(!oasCvOn())return;const st=cvStock(),x=st.L[i];if(!x)return;me.cn=me.cn||{};if(!me.cn.cv||me.cn.cv.v!==st.v)me.cn.cv={v:st.v,b:[]};if(me.cn.cv.b.includes(i)){cvanUI(n,'ซื้อชิ้นนี้ไปแล้วในรอบนี้');return}if(me.z<x.p){cvanUI(n,'เงินไม่พอ');return}
 const r=addItem(x.id,x.q);if(!r){cvanUI(n,'กระเป๋าเต็ม');return}me.z-=x.p;me.cn.cv.b.push(i);try{save(true)}catch(e){}try{sfx('equip',.7)}catch(e){}cvanUI(n,'ได้ '+IT[x.id].n+(x.q>1?' ×'+x.q:'')+' แล้ว')}
