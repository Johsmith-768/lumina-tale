/* ---------- v0.7 accessories (visible on the character) + elite cards ---------- */
Object.assign(IT,{
 rubyring:{n:'แหวนทับทิมเพลิง',k:'eq',sl:'acc',ic:'ring',c:'#e5484d',str:2,aef:5,cs:1,w:10,s:9000,lv:40,d:'ดาเมจธาตุไฟของเรา +5%'},
 sapring:{n:'แหวนไพลินคลื่น',k:'eq',sl:'acc',ic:'ring',c:'#3d8bff',int:2,aew:5,cs:1,w:10,s:9000,lv:40,d:'ดาเมจธาตุน้ำของเรา +5%'},
 fangneck:{n:'สร้อยเขี้ยวหมาป่า',k:'eq',sl:'acc',ic:'ring',c:'#e8e0c8',atk:12,crit:3,cs:1,w:10,s:7000,lv:35},
 featherear:{n:'ต่างหูขนนกลม',k:'eq',sl:'acc',ic:'ring',c:'#5ad8b0',agi:2,mvs:5,cs:1,w:10,s:11000,lv:45,d:'เดินเร็วขึ้น 5%'},
 moonneck:{n:'สร้อยดวงจันทร์',k:'eq',sl:'acc',ic:'ring',c:'#a8d8ff',sp:120,healP:5,int:1,cs:1,w:10,s:14000,lv:55},
 rosebrooch:{n:'เข็มกลัดกุหลาบดำ',k:'eq',sl:'acc',ic:'ring',c:'#8a2a4a',flee:8,res_psn:30,cs:1,w:10,s:16000,lv:60},
 gearbangle:{n:'กำไลช่างกล',k:'eq',sl:'acc',ic:'ring',c:'#c9a24a',dex:3,cst:5,cs:1,w:10,s:16000,lv:60,d:'ร่ายเร็วขึ้น 5%'},
 starpend:{n:'จี้ดาวตก',k:'eq',sl:'acc',ic:'ring',c:'#9a86ff',str:1,agi:1,vit:1,int:1,dex:1,luk:1,expP:3,cs:1,w:10,s:30000,lv:75,d:'ทุกค่าสถานะ +1 · EXP +3%'},
 ec_f:{n:'การ์ด★เพลิงพิโรธ',k:'card',for:'weapon',ic:'card',c:'#ff6a3a',atk:10,acF:5,w:1,s:6000,ec:'f',d:'การ์ดมอนสายพันธุ์พิเศษ · เสียบอาวุธ: ATK +10 · ตีปกติมีโอกาส 5% ร่าย ศรเพลิง Lv3 เอง'},
 ec_w:{n:'การ์ด★วารีเหมันต์',k:'card',for:'weapon',ic:'card',c:'#5ab4ff',matkP:5,acC:5,w:1,s:6000,ec:'w',d:'การ์ดมอนสายพันธุ์พิเศษ · เสียบอาวุธ: MATK +5% · ตีปกติมีโอกาส 5% ร่าย ศรน้ำแข็ง Lv3 เอง'},
 ec_a:{n:'การ์ด★วายุคลั่ง',k:'card',for:'weapon',ic:'card',c:'#5ad8b0',crit:5,acL:5,w:1,s:6000,ec:'a',d:'การ์ดมอนสายพันธุ์พิเศษ · เสียบอาวุธ: CRIT +5 · ตีปกติมีโอกาส 5% ร่าย ศรสายฟ้า Lv3 เอง'},
 ec_e:{n:'การ์ด★ศิลาผนึก',k:'card',for:'armor',ic:'card',c:'#c8a060',vit:3,def:6,hpP:8,w:1,s:6000,ec:'e',d:'การ์ดมอนสายพันธุ์พิเศษ · เสียบเสื้อ: VIT +3 · DEF +6 · MaxHP +8%'},
 ec_h:{n:'การ์ด★รุ่งอรุณ',k:'card',for:'acc',ic:'card',c:'#ffd86a',int:2,healP:12,w:1,s:6000,ec:'h',d:'การ์ดมอนสายพันธุ์พิเศษ · เสียบเครื่องประดับ: INT +2 · ฮีลแรงขึ้น 12%'},
 ec_u:{n:'การ์ด★อเวจีต้องสาป',k:'card',for:'weapon',ic:'card',c:'#a070e0',ls:3,sdr:3,w:1,s:6000,ec:'u',d:'การ์ดมอนสายพันธุ์พิเศษ · เสียบอาวุธ: ตีปกติดูดเลือด 3% และดูด SP 3% ของดาเมจ'},
 ec_n:{n:'การ์ด★ราชาไร้ธาตุ',k:'card',for:'garment',ic:'card',c:'#e8b13a',flee:10,res_stun:30,w:1,s:6000,ec:'n',d:'การ์ดมอนสายพันธุ์พิเศษ · เสียบผ้าคลุม: FLEE +10 · ต้านมึน 30%'},
 ec_x:{n:'การ์ด★มหาภัย',k:'card',for:'shoes',ic:'card',c:'#ff4a6a',hpP:5,sp:80,mvs:6,w:1,s:9000,ec:'x',d:'การ์ดมอนสายพันธุ์พิเศษ Lv70+ · เสียบรองเท้า: MaxHP +5% · MaxSP +80 · เดินเร็วขึ้น 6%'},
 ec_g:{n:'การ์ด★โชคลาภ',k:'card',for:'acc',ic:'card',c:'#ffe06a',luk:3,crit:3,expP:3,w:1,s:9000,ec:'g',d:'การ์ดมอนสายพันธุ์พิเศษ (หายากมาก) · เสียบเครื่องประดับ: LUK +3 · CRIT +3 · EXP +3%'}});
const ECD={f:'ec_f',w:'ec_w',a:'ec_a',e:'ec_e',h:'ec_h',u:'ec_u',n:'ec_n'};
const ECM={f:'หมาป่าเพลิง',w:'หมาป่าน้ำแข็ง',a:'ผึ้งยักษ์',e:'ภูตต้นไม้',h:'ภูตแสงดาว',u:'ทหารโครงกระดูก',n:'หมีป่า',x:'ซาลาแมนเดอร์',g:'กลูป'};
for(const[id,L]of Object.entries({fangneck:[['หมาป่าน้ำแข็ง',.005],['อัศวินศพ',.003]],rubyring:[['ซาลาแมนเดอร์',.004],['อิมป์เพลิง',.004]],sapring:[['ภูตหิมะ',.004],['มนุษย์เงือกทหาร',.004]],featherear:[['ภูตลมทะเลทราย',.002],['ค้างคาวราตรี',.004]],moonneck:[['แม่ชีวิญญาณ',.004],['ภูตแสงดาว',.004]],rosebrooch:[['ปีศาจเงา',.004],['ไซเรนแห่งซากเมือง',.004]],gearbangle:[['โกเลมลาวา',.004],['โกเลมอุกกาบาต',.004]],starpend:[['ประกายดารา',.003],['อัศวินดารา',.003]]}))for(const[n,ch]of L){const T=MT.find(m=>m.n===n&&!m.boss&&!m.mini);if(T)(T.dr=T.dr||[]).push([id,ch])}
/* which accessories show on the character and where */
const AXV={rubyring:['ring','#e5484d'],sapring:['ring','#3d8bff'],fangneck:['fang','#f3ead4'],featherear:['ear','#5ad8b0'],moonneck:['moon','#a8d8ff'],rosebrooch:['rose','#8a2a4a'],gearbangle:['band','#c9a24a'],starpend:['star','#9a86ff']};
const axOf=p=>{if(!p||!p.eq||!Array.isArray(p.inv))return[];const r=[];for(const sl of['acc1','acc2']){const u=p.eq[sl],x=u&&p.inv.find(y=>y&&y.u===u);if(x&&AXV[x.id]&&!r.includes(x.id))r.push(x.id)}return r},axIn=a=>Array.isArray(a)?a.filter(k=>typeof k==='string'&&AXV[k]).slice(0,2):[];
const axHas=(o,k)=>(o.ax||[]).find(id=>AXV[id][0]===k);
function cAccN(o,t){const L=o.ax;if(!L||!L.length)return;for(const id of L){const[k,col]=AXV[id];
 if(k==='fang'||k==='moon'||k==='star'){g.save();g.lineWidth=1.6;g.strokeStyle=OL;g.beginPath();g.arc(1,-36.5,5.6,.22*Math.PI,.78*Math.PI);g.stroke();g.strokeStyle='#f2cf5a';g.lineWidth=.8;g.stroke();g.translate(1,-30.6);
  if(k==='fang'){g.beginPath();g.moveTo(-1.2,0);g.quadraticCurveTo(-.4,4.4,.8,5.6);g.quadraticCurveTo(1.4,2.6,1.2,0);g.closePath();cF(col,-1.2,0,1.4,5.6);orb(0,0,.9,'#c8343a')}
  else if(k==='moon'){g.beginPath();g.arc(0,1.8,2.6,.35*Math.PI,1.65*Math.PI,true);g.arc(.9,1.3,2.1,1.55*Math.PI,.45*Math.PI);g.closePath();cF('#e8c45a',-2.6,-.8,2.6,4.4);orb(-.4,1.6,1,col)}
  else{g.beginPath();for(let i=0;i<10;i++){const a=i*Math.PI/5-Math.PI/2,r=i%2?1.2:2.8;g.lineTo(Math.cos(a)*r,1.8+Math.sin(a)*r)}g.closePath();cF(col,-2.8,-1,2.8,4.6);if(GFX>0){g.globalAlpha=.5+.5*Math.sin(t/260);spark(2.6,-.4,1.6,'#fff')}}
  g.restore()}
 else if(k==='rose'){g.save();g.translate(-4,-25.5);for(let i=0;i<5;i++){g.save();g.rotate(i*1.2566);g.beginPath();g.ellipse(0,-1.4,1.1,1.6,0,0,7);g.fillStyle=i%2?'#3a2a48':'#2a2236';g.fill();g.restore()}orb(0,0,1,col);g.restore()}}}
function cAccE(o,t){const id=axHas(o,'ear');if(!id)return;const col=AXV[id][1],sw=Math.sin(t/380)*.18;for(const sx of[-10.4,10.4]){g.save();g.translate(sx,-37.5);g.rotate(sw);g.strokeStyle='#f2cf5a';g.lineWidth=.7;g.beginPath();g.arc(0,0,.9,0,7);g.stroke();g.beginPath();g.moveTo(0,.8);g.quadraticCurveTo(2,3.6,0,7.4);g.quadraticCurveTo(-1.4,3.8,0,.8);g.closePath();cF(col,-1.4,.8,2,7.4);g.restore()}}
function cAccH(o,t){const L=o.ax;if(!L||!L.length)return;for(const id of L){const[k,col]=AXV[id];if(k==='ring'){orb(1.4,16.2,1.15,col);if(GFX>0&&Math.sin(t/500+col.length)>.8)spark(2.4,15,1.5,'#fff')}else if(k==='band'){g.save();g.lineWidth=2.4;g.strokeStyle=OL;g.beginPath();g.ellipse(0,11.6,3,1.2,0,0,7);g.stroke();g.lineWidth=1.3;g.strokeStyle=col;g.stroke();g.fillStyle='#ffb43a';el(0,12.7,.8,.8);g.restore()}}}
/* accessory icons (drawn at 0.3 scale from the 1:1 design) */
function iconAccX(id,col){const gS=lw=>{const g2=g.createLinearGradient(0,-40,0,40);g2.addColorStop(0,'#fff2b0');g2.addColorStop(.5,'#e2b63a');g2.addColorStop(1,'#8a5a10');g.strokeStyle=g2;g.lineWidth=lw},gm=(x,y,r,c)=>{const g2=g.createRadialGradient(x-r*.35,y-r*.4,r*.1,x,y,r);g2.addColorStop(0,'#fff');g2.addColorStop(.35,c);g2.addColorStop(1,'#222');g.fillStyle=g2;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.lineWidth=2.5;g.strokeStyle=OL;g.stroke()};
 const k=AXV[id][0];g.scale(.3,.3);
 if(k==='ring'){g.lineWidth=13;g.strokeStyle=OL;g.beginPath();g.ellipse(0,14,30,24,0,0,7);g.stroke();gS(9);g.stroke();g.fillStyle=OL;g.beginPath();g.moveTo(-14,-14);g.lineTo(14,-14);g.lineTo(8,-4);g.lineTo(-8,-4);g.closePath();g.fill();gm(0,-20,14,col)}
 else if(k==='moon'||k==='fang'){g.lineWidth=5;g.strokeStyle=OL;g.beginPath();g.arc(0,-30,40,.15*Math.PI,.85*Math.PI);g.stroke();gS(3);g.stroke();if(k==='moon'){g.fillStyle='#e8c45a';g.beginPath();g.arc(0,22,20,.35*Math.PI,1.65*Math.PI,true);g.arc(7,18,16,1.55*Math.PI,.45*Math.PI);g.closePath();g.fill();g.lineWidth=2.5;g.strokeStyle=OL;g.stroke();gm(-3,20,8,col)}else{g.fillStyle=col;g.beginPath();g.moveTo(-8,8);g.quadraticCurveTo(-2,40,6,52);g.quadraticCurveTo(10,30,8,8);g.closePath();g.fill();g.lineWidth=2.5;g.strokeStyle=OL;g.stroke();gm(0,8,6,'#c8343a')}}
 else if(k==='ear'){for(const s2 of[-1,1]){g.save();g.translate(s2*26,0);gS(3);g.beginPath();g.arc(0,-26,6,0,7);g.stroke();g.fillStyle=col;g.beginPath();g.moveTo(0,-20);g.quadraticCurveTo(14,4,0,34);g.quadraticCurveTo(-10,8,0,-20);g.fill();g.lineWidth=2;g.strokeStyle=OL;g.stroke();g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=1.2;g.beginPath();g.moveTo(0,-16);g.lineTo(1,30);g.stroke();g.restore()}}
 else if(k==='rose'){for(let j=0;j<6;j++){g.save();g.rotate(j*Math.PI/3);g.fillStyle=j%2?'#3a2a48':'#2a2236';g.beginPath();g.ellipse(0,-18,12,18,0,0,7);g.fill();g.lineWidth=2;g.strokeStyle='#120a18';g.stroke();g.restore()}gm(0,0,11,col);gS(3);g.beginPath();g.arc(0,0,30,0,7);g.stroke()}
 else if(k==='band'){g.lineWidth=16;g.strokeStyle=OL;g.beginPath();g.ellipse(0,0,40,22,0,0,7);g.stroke();gS(11);g.stroke();for(let j=0;j<6;j++){const a=j/6*Math.PI*2;g.fillStyle='#8e98a8';g.beginPath();g.arc(Math.cos(a)*40,Math.sin(a)*22,4.5,0,7);g.fill();g.lineWidth=1.5;g.strokeStyle=OL;g.stroke()}gm(0,22,8,'#ffb43a')}
 else if(k==='star'){gS(3);g.beginPath();g.moveTo(0,-50);g.lineTo(0,-30);g.stroke();g.fillStyle=col;g.beginPath();for(let j=0;j<10;j++){const a=j*Math.PI/5-Math.PI/2,r=j%2?13:30;g.lineTo(Math.cos(a)*r,Math.sin(a)*r)}g.closePath();g.fill();g.lineWidth=3;g.strokeStyle=OL;g.stroke();gm(0,0,8,'#fff8c0');g.strokeStyle='rgba(255,255,255,.85)';g.lineWidth=2.4;for(const[a,b]of[[-40,-40],[38,-30],[-34,30]]){g.beginPath();g.moveTo(a-5,b);g.lineTo(a+5,b);g.moveTo(a,b-5);g.lineTo(a,b+5);g.stroke()}}}
/* card tiers: common / rare / boss / world boss / elite */
const CTR={c:['ทั่วไป','#9aa3ad','#eef1f5'],r:['หายาก','#3d8bff','#e3efff'],b:['บอส','#a35bff','#f1e6ff'],w:['บอสโลก','#e9a91a','#fff4d6'],e:['สายพันธุ์พิเศษ','#e5484d','#ffe8e6']};
function cardTier(id){const I=IT[id];if(!I||I.k!=='card')return'';if(I.prism)return'b';if(I.ec)return'e';if(!cardMob)iconCardMob();const ti=cardMob[id],T=ti!==undefined?MT[ti]:null;if(!T)return'c';return T.wb?'w':T.boss||T.mini?'b':T.lv>=60||I.acF||I.acC||I.acL||I.acM||I.acN?'r':'c'}
function iconCardMob(){cardMob={};for(let i=0;i<MT.length;i++)for(const e of MT[i].dr||[])if(IT[e[0]]&&IT[e[0]].k==='card'&&(cardMob[e[0]]===undefined||MT[i].mini))cardMob[e[0]]=i;for(const id in IT){const I=IT[id];if(I.ec&&ECM[I.ec]){const i=MT.findIndex(m=>m.n===ECM[I.ec]);if(i>=0)cardMob[id]=i}}}
const CART={};function cardArt(id){if(CART[id])return CART[id];const I=IT[id],tr=cardTier(id),[tn,bc,bgc]=CTR[tr]||CTR.c,ti=cardMob[id],W=200,H=250,c=document.createElement('canvas');c.width=W*2;c.height=H*2;const x=c.getContext('2d');x.scale(2,2);
 const gr=x.createLinearGradient(0,0,W,H);gr.addColorStop(0,bc);gr.addColorStop(.5,'#fff');gr.addColorStop(1,bc);x.fillStyle=gr;x.beginPath();x.roundRect(0,0,W,H,14);x.fill();x.fillStyle=bgc;x.beginPath();x.roundRect(7,7,W-14,H-14,10);x.fill();
 const ag=x.createRadialGradient(W/2,110,10,W/2,110,100);ag.addColorStop(0,'#fff');ag.addColorStop(1,bgc);x.fillStyle=ag;x.fillRect(16,40,W-32,150);x.strokeStyle=bc;x.lineWidth=2;x.strokeRect(16,40,W-32,150);
 if(ti!==undefined){const T=MT[ti],oc=rcv(520,520);const sg=g;g=oc.getContext('2d');g.translate(260,400);g.scale(2,2);try{drawMob({t:ti,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:1,ph:0,hp:1,st:0},0,true)}catch(e){}finally{g=sg}
  const D=oc.getContext('2d').getImageData(0,0,520,520).data;let x0=520,y0=520,x1=0,y1=0;for(let y=0;y<520;y+=2)for(let xx=0;xx<520;xx+=2)if(D[(y*520+xx)*4+3]>60){if(xx<x0)x0=xx;if(xx>x1)x1=xx;if(y<y0)y0=y;if(y>y1)y1=y}
  if(x1>x0){const bw=x1-x0+2,bh=y1-y0+2,k=Math.min(150/bw,130/bh,1.6);x.save();x.beginPath();x.rect(16,40,W-32,150);x.clip();if(tr==='e'){x.shadowColor=`rgb(${ERGB[I.ec]||'255,90,90'})`;x.shadowBlur=14}x.drawImage(oc,x0,y0,bw,bh,W/2-bw*k/2,182-bh*k,bw*k,bh*k);x.restore()}}
 const F=getComputedStyle(document.body).fontFamily;x.textAlign='center';x.fillStyle='#334';x.font=`700 14px ${F}`;x.fillText(I.n.length>16?I.n.slice(0,16)+'…':I.n,W/2,29);x.fillStyle=bc;x.beginPath();x.roundRect(W/2-46,200,92,22,11);x.fill();x.fillStyle='#fff';x.font=`700 12px ${F}`;x.fillText(tn,W/2,215.5);
 x.fillStyle='#667';x.font=`600 11px ${F}`;x.fillText('เสียบที่: '+(SLN[I.for]||''),W/2,238);return CART[id]=c.toDataURL()}
const uid=()=>Math.random().toString(36).slice(2,10);
const NPC=[{n:'ป้าพยาบาล',k:'heal',x:1430,y:1716,c:'ac',hair:'#6a3b2a'},{n:'ร้านยา',k:'shop',x:1452,y:1530,c:'ar',hair:'#d9822b'},{n:'ช่างตีบวก',k:'refine',x:1690,y:1752,c:'sw',hair:'#3a3a3a'},{n:'ครูฝึกอาชีพ',k:'job',x:1500,y:1744,c:'mg',hair:'#d9d9e8'},{n:'พ่อค้าอุปกรณ์',k:'eqshop',x:1752,y:1546,c:'sw',hair:'#8a5a2b'},{n:'กิลด์นักผจญภัย',k:'quest',x:1584,y:1514,c:'kn',hair:'#c86b2a'},{n:'ลูมิ (คลังของ)',k:'stor',x:1775,y:1724,c:'ac',hair:'#7a2e3a'},{n:'นายทะเบียนกิลด์',k:'guild',x:1462,y:1446,c:'kn',hair:'#2c3a6e'},{n:'ช่างทำผม',k:'hair',x:1556,y:1836,c:'nv',hair:'#e88ab0',hs:4},{n:'ผู้เฝ้าหอคอย',k:'tower',x:1646,y:1836,c:'wz',hair:'#d9d9e8'},{n:'ช่างประดิษฐ์',k:'craft',x:1442,y:1622,c:'mc',hair:'#b06a3a'}];
/* ---------- summon items: กิ่งไม้มรณะ (random monster) / กิ่งไม้โลหิต (random boss) ---------- */
Object.assign(IT,{dbranch:{n:'กิ่งไม้มรณะ',k:'use',ic:'branch',c:'#5a4436',w:5,b:5000,s:500,d:'เรียกมอนสเตอร์สุ่ม 1 ตัวข้างตัว (ไม่เกิน Lv ผู้ใช้ +20) · ใช้ในเมือง ลานประลอง หอคอยไม่ได้'},
 bbranch:{n:'กิ่งไม้โลหิต',k:'use',ic:'branch',c:'#8a1a22',w:5,s:5000,d:'เรียกบอสสุ่ม 1 ตัว ประกาศทั้งแมพ · บอสหายไปเองใน 10 นาที · ใช้ในเมือง ลานประลอง หอคอยไม่ได้'}});
SHOPS.shop.push('dbranch');
for(const T of MT){if(T.pvp||T.raid)continue;if(T.boss&&!T.minion&&!T.wb)(T.dr=T.dr||[]).push(['bbranch',.02]);else if(!T.boss&&!T.mini&&!T.minion&&T.lv>=20)(T.dr=T.dr||[]).push(['dbranch',.005])}
let sms=0,smq=[];const SMN={n:0,b:1};
const smnPool=(boss,cap)=>{const L=[];for(let i=0;i<MT.length;i++){const T=MT[i];if(!T.d||T.pvp||T.raid||T.wb)continue;if(boss?((T.boss&&!T.minion)||T.mini):(!T.boss&&!T.mini&&!T.minion&&T.lv<=cap))L.push(i)}return L};
function smnWhy(boss){if(!MAP||MAP.arena)return'ใช้ในลานประลองไม่ได้';if(MAP.tower)return'ใช้ในหอคอยไม่ได้';if(inTown(me.x,me.y))return'ใช้ในเมืองไม่ได้ ออกไปข้างนอกก่อน';
 const t=now(),cd=boss?me.smB:me.smN;if(cd&&t<cd)return`รออีก ${Math.ceil((cd-t)/1000)} วินาที`;let n=0,bs=false;for(const m of mobs.values()){if(m.sm===my6())n++;const T=MT[m.t];if((m.sm&&(T.boss||T.mini))||(boss&&T.boss&&!T.minion))bs=true}
 if(n>=5)return'เรียกมอนไว้เต็มแล้ว (สูงสุด 5 ตัว)';if(boss&&bs)return'มีบอสอยู่ในแมพนี้แล้ว';return''}
function smnDo(boss,x,y,cap,p6){const P=smnPool(boss,cap);if(!P.length)return;const t=P[(R()*P.length)|0],sx=cl(x+(R()-.5)*120,140,WS-140),sy=cl(y+(R()-.5)*80,140,WS-140),m=spawnMob(t,sx,sy,-2);m.sm=p6;m.smt=now();m.lh=m.smt;m.sx=sx;m.sy=sy;m.dx=sx;m.dy=sy;if(boss)m.sme=now()+600000;else eliteRoll(m)}
function smnUse(id){const boss=id==='bbranch',why=smnWhy(boss);if(why){toast(why);return false}const t=now();if(boss)me.smB=t+300000;else me.smN=t+10000;
 const cap=me.lv+20;if(isHost())smnDo(boss,me.x,me.y,cap,my6());else Q(smq,[++sms,boss?1:0,me.x|0,me.y|0,cap],6);pushFx('smn',me.x,me.y,0,0,boss?1:0);return true}
function smnReq(peer,o,h){if(!isHost()||!MAP||MAP.arena||MAP.tower)return;const boss=h[1]===1,x=+h[2]||0,y=+h[3]||0,p6=peer.slice(0,6);if(dist(x,y,o.rx,o.ry)>300||inTown(x,y))return;
 let n=0,bs=false;for(const m of mobs.values()){if(m.sm===p6)n++;const T=MT[m.t];if(T.boss&&!T.minion||m.sm&&T.mini)bs=true}if(n>=5||(boss&&bs))return;const lv=(+o.p.lv|0)+20;smnDo(boss,x,y,cl(+h[4]|0,1,lv),p6)}
function smnTick(t){for(const[id,m]of[...mobs])if(m.sm&&((m.sme&&t>m.sme)||(!m.sme&&t-(m.lh||m.smt||t)>300000))){mobs.delete(id);deadPos.delete(id)}}
function smnBanner(who,boss){const n=who===me?me.n:clip(who&&who.p?who.p.n:'ผู้เล่น',14),s=boss?`🩸 ${n} ใช้กิ่งไม้โลหิต! บอสกำลังมา!`:`🌿 ${n} ใช้กิ่งไม้มรณะ!`;sys(s);let b=document.getElementById('smnB');if(!b){b=document.createElement('div');b.id='smnB';document.body.appendChild(b)}b.textContent=s;b.className='on';clearTimeout(b._t);b._t=setTimeout(()=>{b.className=''},3200);sfx(boss?'mvp':'cast')}
function smnDraw(m,t){const T=MT[m.t],sc=T.sc||1,R0=T.r*sc*(T.boss?2.1:1.6),age=t-(m._smt||(m._smt=t)),p=.5+.5*Math.sin(t/300),A=age<2500?1:.45;g.save();g.translate(m.rx,m.ry);g.scale(1,.38);g.rotate(t/900);g.globalAlpha=A;g.strokeStyle=`rgba(255,60,60,${.7+.3*p})`;g.lineWidth=T.boss?4:2.6;
 g.beginPath();g.arc(0,0,R0,0,7);g.stroke();g.beginPath();g.arc(0,0,R0*.74,0,7);g.stroke();g.beginPath();for(let i=0;i<6;i++){const a=i/6*6.283;g.moveTo(Math.cos(a)*R0*.74,Math.sin(a)*R0*.74);g.lineTo(Math.cos(a+2.094)*R0*.74,Math.sin(a+2.094)*R0*.74)}g.stroke();g.fillStyle=`rgba(255,40,40,${(.1+.08*p)*A})`;g.beginPath();g.arc(0,0,R0,0,7);g.fill();g.restore();
 if(age<2500&&GFX>0)for(let i=0;i<6;i++){const q=((t/900)+i/6)%1;g.fillStyle=`rgba(255,90,90,${.8*(1-q)})`;el(m.rx+Math.cos(i)*R0*.6,m.ry-q*90,2.4*(1-q)+.6,2.4*(1-q)+.6)}}
function smnTag(m,t){const n='เรียกโดย '+nameOf(m.sm);g.font='500 11px Mitr,sans-serif';g.textAlign='center';const w=g.measureText(n).width+12;g.fillStyle='rgba(120,20,30,.85)';rr(m.rx-w/2,m.ry+17,w,16,8);g.fillStyle='#fff';g.fillText(n,m.rx,m.ry+29);
 if(m.sme){const s=Math.max(0,Math.ceil((m.sme-now())/1000)),tx=`⏱ ${s/60|0}:${String(s%60).padStart(2,'0')}`;g.font='600 12px Mitr,sans-serif';g.lineWidth=3;g.strokeStyle='rgba(0,0,0,.7)';g.strokeText(tx,m.rx,m.ry+50);g.fillStyle='#ffd0d0';g.fillText(tx,m.rx,m.ry+50)}}
function iconBranch(I,id){const bl=id==='bbranch';g.save();g.globalCompositeOperation='lighter';const gr=g.createRadialGradient(0,0,2,0,0,19);gr.addColorStop(0,bl?'rgba(255,60,60,.5)':'rgba(170,110,255,.45)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(-20,-20,40,40);g.restore();
 g.lineCap='round';g.strokeStyle=OL;g.lineWidth=6;g.beginPath();g.moveTo(-12,14);g.quadraticCurveTo(-4,4,0,-2);g.quadraticCurveTo(4,-8,2,-15);g.moveTo(0,-2);g.quadraticCurveTo(8,-4,12,-10);g.moveTo(-5,6);g.quadraticCurveTo(-12,2,-13,-5);g.stroke();g.strokeStyle=bl?'#8a1a22':'#5a4436';g.lineWidth=3.6;g.stroke();g.strokeStyle=bl?'#e0505a':'#8a6a50';g.lineWidth=1.2;g.beginPath();g.moveTo(-11,12);g.quadraticCurveTo(-4,3,-1,-3);g.stroke();
 if(bl){for(const[x,y]of[[2,-15],[12,-10],[-13,-5]])orb(x,y,2.6,'#ff3a4a');for(const[x,y]of[[4,4],[-7,12]]){g.beginPath();g.moveTo(x,y-3);g.quadraticCurveTo(x+2.4,y+1,x,y+2.6);g.quadraticCurveTo(x-2.4,y+1,x,y-3);g.fillStyle='#d8202e';g.fill();g.lineWidth=.8;g.strokeStyle=OL;g.stroke()}spark(10,4,2.2,'#ffd0d0')}
 else{for(const[x,y,a]of[[2,-15,.3],[12,-10,1.2],[-13,-5,-1]]){g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.ellipse(0,-2.5,2,3.6,0,0,7);shade('#6a5a7a',-2,-6,2,1,1);g.restore()}spark(9,-14,2.4,'#d8b8ff');spark(-9,3,1.6,'#d8b8ff')}}
/* ---------- PvP arena (ลานประลอง): separate map west of Lumina Field ---------- */
const PVLV=30,PVT=MT.push({n:'ผู้เล่น',lv:1,hp:1,atk:0,exp:0,jx:0,sp:0,ag:0,d:'pvp',r:16,h:58,el:'n',sz:'m',rc:'pvp',dr:[],pvp:1})-1;
/* ---------- v0.8.18: prism items, wings, unique rainbow monsters (appended last: stable indices) ---------- */
Object.assign(IT,{
 pshard:{n:'เศษปริซึม',k:'etc',ic:'pshard',c:'#c8a0ff',w:1,s:50,d:'ผลึกที่แตกออกจากออร่ารุ้งของมอนยูนีก · นำไปแลกของที่ช่างประดิษฐ์ (แท็บปริซึม)'},
 uprism:{n:'ปริซึมหักเหแสง',k:'eq',sl:'acc',ic:'uprism',c:'#a8c8ff',dex:3,luk:3,prz:1,cs:0,w:10,s:1,nt:1,uq:1,d:'ไอเทมยูนีก · การโจมตีทุกครั้งที่ 6 เป็นดาเมจรุ้ง ไม่มีธาตุใดต้านทานได้ และแรงขึ้น 25% · ผูกกับตัวละคร'},
 ucloak:{n:'ผ้าคลุมรุ้งพราย',k:'eq',sl:'garment',ic:'ucloak',c:'#ff9ad8',def:4,flee:8,ucl:1,cs:0,w:30,s:1,nt:1,uq:1,d:'ไอเทมยูนีก · HP ต่ำกว่า 25% ตัวจะโปร่งแสง 3 วินาที มอนหลุดเป้า (พัก 90 วินาที) · ผูกกับตัวละคร'},
 uglass:{n:'แว่นตาปริซึม',k:'eq',sl:'eye',ic:'uglass',ev:'pg',c:'#c8a050',luk:5,pgl:1,cs:0,w:5,s:1,nt:1,uq:1,d:'ไอเทมยูนีก · เห็นมอนยูนีกบนแผนที่ย่อเป็นจุดรุ้ง · ผูกกับตัวละคร'},
 uegg:{n:'ไข่สายรุ้ง',k:'use',ic:'uegg',c:'#f0e6ff',w:5,s:1,nt:1,uq:1,d:'ไอเทมยูนีก · ฟักเป็นสัตว์เลี้ยงสีรุ้งหน้าตาเหมือนมอนยูนีกตัวล่าสุดที่ล้ม (แทนตัวเดิม) · เศษปริซึมดรอป +2 · ผูกกับตัวละคร'},
 wseraph:{n:'ปีกเซราฟ',k:'eq',sl:'eye',ic:'pwing',ev:'ws',c:'#fff1c0',int:2,mdef:3,cs:0,w:20,s:5000,uq:1,d:'ปีกขนนกขาวปลายทอง · ใส่แล้วตัวลอย ร่อนไปมา'},
 wdragon:{n:'ปีกมังกรตะวันตก',k:'eq',sl:'eye',ic:'pwing',ev:'wd',c:'#c8343a',str:2,atk:5,cs:0,w:20,s:5000,uq:1,d:'ปีกพังผืดมังกรสีแดงเข้ม · ใส่แล้วตัวลอย ร่อนไปมา'},
 wluna:{n:'ปีกผีเสื้อมอร์โฟ',k:'eq',sl:'eye',ic:'pwing',ev:'wl',c:'#5aaaff',dex:2,agi:1,cs:0,w:20,s:5000,uq:1,d:'ปีกผีเสื้อสีฟ้ามอร์โฟ ขอบรุ้ง · ใส่แล้วตัวลอย ร่อนไปมา'},
 wastral:{n:'ปีกผลึกดารา',k:'eq',sl:'eye',ic:'pwing',ev:'wa',c:'#8aa8ff',int:2,matkP:2,cs:0,w:20,s:5000,uq:1,d:'ผลึกดาราลอยเป็นปีก · ใส่แล้วตัวลอย ร่อนไปมา'},
 wphoenix:{n:'ปีกฟีนิกซ์',k:'eq',sl:'eye',ic:'pwing',ev:'wp',c:'#ff8a2a',str:1,agi:1,vit:1,int:1,dex:1,luk:1,cs:0,w:20,s:8000,uq:1,d:'ปีกเปลวไฟ · ใส่แล้วตัวลอย ร่อนไปมา'},
 wprism:{n:'ปีกปริซึม',k:'eq',sl:'eye',ic:'pwing',ev:'wr',c:'#ff9ad8',str:2,agi:2,vit:2,int:2,dex:2,luk:2,flee:5,cs:0,w:20,s:12000,uq:1,d:'ปีกขนนกหกสีจากเศษปริซึม · ใส่แล้วตัวลอย ร่อนไปมา'}});
Object.assign(IT,{acoin:{n:'เหรียญนักผจญภัย',k:'etc',ic:'acoin',c:'#f2c33a',w:0,s:0,nt:1,d:'ได้จากภารกิจท้าทาย (Lv 90+) · แลกของที่ช่างประดิษฐ์ แท็บแลกเหรียญ · ผูกกับตัวละคร'},tcoin:{n:'เหรียญหอคอย',k:'etc',ic:'tcoin',c:'#9a6ae8',w:0,s:0,nt:1,d:'ได้ทุก 5 ชั้นในหอคอยไร้ที่สิ้นสุด · แลกของที่ช่างประดิษฐ์ แท็บแลกเหรียญ · ผูกกับตัวละคร'}});
const UQT={};let UREF=null;
{for(const T of MT)if(T.mini&&(!UREF||T.lv>UREF.lv))UREF=T;UREF=UREF||MT[0];const R0=UREF,base=[];
 for(let i=0;i<MT.length;i++){const T=MT[i];if(!T.d||T.boss||T.mini||T.minion||T.wb||T.pvp||T.raid)continue;base.push(i)}
 for(const i of base){const b=MT[i],u=MT.length,card=(b.dr||[]).map(e=>e[0]).find(id=>IT[id]&&IT[id].k==='card'&&!IT[id].ec);let pc='';
  if(card){pc='pc_'+card;if(!IT[pc]){const C=IT[card],P={};for(const k in C){const v=C[k];P[k]=typeof v==='number'&&!['w','s','b','lv'].includes(k)?Math.round(v*1.5):v}
   Object.assign(P,{n:C.n+' ✦ปริซึม',atkP:(P.atkP||0)+3,matkP:(P.matkP||0)+3,prism:1,s:1,nt:1,d:(C.d||'')+' · ร่างปริซึม: ผลแรงขึ้น ×1.5 และ ATK/MATK +3% · ผูกกับตัวละคร'});IT[pc]=P}}
  MT.push(Object.assign({},b,{n:b.n+'สายรุ้ง',lv:R0.lv,hp:R0.hp,atk:Math.round(R0.atk*.9),exp:R0.exp,jx:R0.jx,r:Math.round(b.r*1.6),h:Math.round((b.h||40)*1.75),sc:(b.sc||1)*1.75,ag:0,as:0,cs:0,cr:10,minion:1,un:1,ub:i,pc,
   dr:[['pshard',1],...(pc?[[pc,.03]]:[]),['uprism',.0025],['ucloak',.0025],['uglass',.0025],['uegg',.0025]]}));
  MT.push(Object.assign({},b,{n:b.n+'บริวารรุ้ง',lv:Math.max(b.lv,R0.lv-8),hp:Math.round(R0.hp*.1),atk:Math.round(R0.atk*.5),exp:Math.round(R0.exp*.08),jx:Math.round(R0.jx*.08),ag:0,as:0,cs:0,minion:1,umn:1,ub:i,dr:[['pshard',.3]]}));
  UQT[i]=[u,u+1]}}
const ARN=[];{const L=[[{n:'ลูมิ (จุดพัก)',k:'kout',c:'ac',hair:'#7a2e3a'},300,880],[{n:'ร้านยา',k:'shop',c:'ar',hair:'#d9822b'},185,1090],[{n:'ป้าพยาบาล',k:'heal',c:'ac',hair:'#6a3b2a'},330,1150]];for(const s of[0,1])for(const[n,x,y]of L)ARN.push(Object.assign({},n,{x:s?2000-x:x,y}))}
NPC.push({n:'ผู้คุมลานประลอง',k:'arena',x:1345,y:1520,c:'kn',hair:'#3a2a20'});
const PVID=new Map();let pvc=0,phs=0,kfs=0,phq=[],kfq=[],AGC=null;
const inArena=(x,y)=>{const A=MAP&&MAP.arena;if(!A)return false;const dx=(x-A.x)/A.rx,dy=(y-A.y)/A.ry;return dx*dx+dy*dy<=1};
const pvOn=()=>!!(me&&!me.dead&&inArena(me.x,me.y));
function pvStats(){const D=der(me);return[D.def|0,D.mdef|0,D.s.vit|0,D.flee|0]}
function pvSync(){if(!MAP||!MAP.arena||!me)return;const on=pvOn(),keep=new Set();
 if(on!==!!me._inA){me._inA=on;toast(on?'⚔ เข้าเขตต่อสู้ · ระวังตัว!':'🛡️ เขตปลอดภัย')}
 if(on)for(const[k,o]of others){const p=o.p;if(!p||p.dead||p.hid||p.gm||!Array.isArray(p.pv)||!inArena(o.rx,o.ry))continue;
  let id=PVID.get(k);if(!id){id=-(1000+(++pvc));PVID.set(k,id)}keep.add(id);let m=mobs.get(id);
  if(!m){m={id,t:PVT,pv:1,peer:k,p6:k.slice(0,6),x:o.rx,y:o.ry,rx:o.rx,ry:o.ry,hp:1,f:1,ph:0,fl:0,cd:0,atkA:0,st:0,tg:''};mobs.set(id,m)}
  m.x=m.rx=o.rx;m.y=m.ry=o.ry;m.sn=null;m.hp=Math.max(1,+p.hp||1);m.mhp=Math.max(1,+p.mhp||1);m.def=cl(+p.pv[0]||0,0,999);m.mdef=cl(+p.pv[1]||0,0,999);m.vit=cl(+p.pv[2]||0,0,999);m.flee=cl(+p.pv[3]||0,0,999);m.nm=clip(p.n,14);m.lv=p.lv|0}
 for(const[id,m]of[...mobs])if(m.pv&&!keep.has(id)){mobs.delete(id);if(me.at===id)me.at=0}}
/* PvP damage: physical ×0.6 (crit ×1.3 ignores DEF), magic ×0.3, one hit never above 30% of the target's MaxHP */
function pvPd(m,pct,el,cr){const D=der(me);let d=D.atk*(.9+R()*.2)*pct/100*elemK(el||D.el,'n')*(WSZ[D.wt]||WSZ.none).m;d=cr?d*1.3:d*100/(100+m.def)-m.vit/2;return Math.max(1,Math.round(Math.min(d*.6,m.mhp*.3)))}
function pvMd(m,pct,el){const D=der(me);const d=D.matk*.88*(.85+R()*.3)*pct/100*elemK(el||'n','n')*100/(100+m.mdef*1.5)*.3;return Math.max(1,Math.round(Math.min(d,m.mhp*.3)))}
function pvHit(m,d){if(!pvOn())return;d=Math.max(1,Math.round(d));Q(phq,[++phs,m.p6,d],12);m.hp=Math.max(1,m.hp-d)}
function pvHurt(peer,o,d){if(!MAP||!MAP.arena||!me||me.dead||!pvOn())return;const p=o.p;if(!p||p.dead)return;const px=+p.x||0,py=+p.y||0;if(!(inArena(o.rx,o.ry)||inArena(px,py))||Math.min(dist(o.rx,o.ry,me.x,me.y),dist(px,py,me.x,me.y))>900)return;
 const D=der(me);d=cl(Math.round(+d||0),1,Math.ceil(D.mhp*.3));me.hp-=d;me.huT=now();num(me.x,me.y-50,'-'+d,'#ff7070',.85);if(me.hp<=0)pvDie(peer,o)}
function pvDie(peer,o){const D=der(me),k6=peer.slice(0,6);me.pvd=(me.pvd|0)+1;Q(kfq,[++kfs,k6,my6()],6);sys(`⚔ ${clip(o.p.n,14)} ล้มคุณในลานประลอง`);
 const s=R()<.5?0:1,x=s?1750:250,y=1000+R()*80-40;me.hp=D.mhp;me.x=x;me.y=y;me.tx=x;me.ty=y;me.at=0;me.cast=null;me.pend='';me.sts={};me._inA=false;cam.x=x;cam.y=y-26;
 pushFx('heal',x,y,0,0,D.mhp);toast('แพ้แล้ว! กลับมาที่ค่ายพัก · ไม่เสีย EXP');save()}
function pvFeed(h){const k=String(h[1]||'').slice(0,6),v=String(h[2]||'').slice(0,6);if(!k||!v)return;const kn=k===my6()?me.n:nameOf(k),vn=v===my6()?me.n:nameOf(v);
 if(k===my6()){me.pvk=(me.pvk|0)+1;cnt('pvk');chEv('pvp');toast(`⚔ คุณล้ม ${vn} ได้!`);sfx('jlvl');save()}sys(`⚔ ${kn} ล้ม ${vn}`)}
function arenaWorld(M,sr){const A=M.arena,camp=[[250,1000],[1750,1000]];
 const clear=(x,y)=>{const dx=(x-A.x)/(A.rx+90),dy=(y-A.y)/(A.ry+90);if(dx*dx+dy*dy<1)return true;if(camp.some(([cx,cy])=>Math.abs(x-cx)<230&&Math.abs(y-cy)<330))return true;if(M.portals.some(p=>dist(x,y,p.x,p.y)<140))return true;return false};
 for(let i=0;i<1500;i++){const x=30+sr()*(M.ws-60),y=30+sr()*(M.ws-60),e=Math.min(x,y,M.ws-x,M.ws-y),k=sr();if(clear(x,y))continue;
  if(e<330){if(k<.75)deco.push({x,y,k:k<.45?'tree':'ftree',s:.95+sr()*.5});else if(k<.88)deco.push({x,y,k:'bush',s:.9+sr()*.4});else flw.push({x,y,c:['#fff','#ffd84a','#ff8fb0','#b9a7ff'][i%4]})}
  else{if(k<.05)deco.push({x,y,k:k<.025?'tree':'bush',s:.85+sr()*.3});else if(k<.4)flw.push({x,y,c:['#fff','#ffd84a','#ff8fb0','#b9a7ff'][i%4]})}}
 for(const[a,d]of[[30,300],[150,300],[210,300],[330,300]]){const r=a*Math.PI/180;deco.push({x:A.x+Math.cos(r)*d,y:A.y+Math.sin(r)*d*.72,k:'pillar',s:1.1})}
 for(const a of[0,90,180,270])for(const s of[-1,1]){const r=(a+s*13)*Math.PI/180;deco.push({x:A.x+Math.cos(r)*(A.rx+42),y:A.y+Math.sin(r)*(A.ry+34),k:'torch',s:1.15})}}
function arenaTP(){const A=MAP.arena;for(let a=0;a<360;a+=7){if([0,90,180,270].some(q=>Math.abs(((a-q+540)%360)-180)<12))continue;const r=a*Math.PI/180;TP.push({k:'awall',x:A.x+Math.cos(r)*(A.rx+32),y:A.y+Math.sin(r)*(A.ry+32)})}
 for(const s of[0,1]){const m=x=>s?2000-x:x;TP.push({k:'tent',c:s?'#3a6ac8':'#c8463a',c2:'#e8e0d0',x:m(190),y:790},{k:'seat',a:s?-.2:.2,x:m(350),y:1010},{k:'lamp',x:m(380),y:900,lt:1},{k:'barrel',x:m(110),y:1200},{k:'barrel',x:m(130),y:1212},{k:'crates',x:m(380),y:1210},{k:'sign',t:'🛡️ เขตปลอดภัย',d:s?1:-1,x:m(300),y:1310})}
 TP.push({k:'sign',t:'⚔ ลานประลอง',d:1,x:A.x,y:A.y-A.ry-70});for(const p of TP)tpSprite(p)}
function drawArenaGround(){const A=MAP.arena,P=110,W=2*(A.rx+P),H=2*(A.ry+P),S=.75;
 if(!AGC){const c=document.createElement('canvas');c.width=Math.ceil(W*S);c.height=Math.ceil(H*S);const x=c.getContext('2d');x.scale(S,S);x.translate(W/2,H/2);let z=97;const r=()=>(z=z*16807%2147483647)/2147483647;
  const el2=(f)=>{x.beginPath();x.ellipse(0,0,A.rx,A.ry,0,0,7);f()};
  x.save();x.filter='blur(14px)';x.fillStyle='rgba(150,115,70,.55)';x.beginPath();x.ellipse(0,0,A.rx+26,A.ry+22,0,0,7);x.fill();x.restore();
  const gr=x.createRadialGradient(0,0,40,0,0,A.rx);gr.addColorStop(0,'#dcb97e');gr.addColorStop(1,'#b98e55');el2(()=>{x.fillStyle=gr;x.fill()});
  x.save();el2(()=>x.clip());for(let i=0;i<520;i++){x.fillStyle=r()<.5?'rgba(90,60,30,.16)':'rgba(255,240,200,.14)';x.beginPath();x.ellipse((r()-.5)*2*A.rx,(r()-.5)*2*A.ry,4+r()*16,2+r()*6,r()*3,0,7);x.fill()}
   for(let i=0;i<90;i++){x.fillStyle='rgba(110,90,70,.55)';x.beginPath();x.ellipse((r()-.5)*2*A.rx,(r()-.5)*2*A.ry,2+r()*4,1.5+r()*2.5,0,0,7);x.fill()}
   x.strokeStyle='rgba(255,245,210,.45)';x.lineWidth=6;x.beginPath();x.arc(0,0,120,0,7);x.stroke();x.lineWidth=3;x.beginPath();x.arc(0,0,170,0,7);x.stroke();x.restore();
  x.lineWidth=5;x.strokeStyle='rgba(90,60,30,.35)';el2(()=>x.stroke());
  x.save();x.setLineDash([26,16]);x.lineWidth=5;x.strokeStyle='rgba(255,230,120,.95)';x.shadowColor='rgba(255,220,90,.9)';x.shadowBlur=12;el2(()=>x.stroke());x.restore();
  x.font='700 56px sans-serif';x.fillStyle='rgba(120,80,40,.35)';x.textAlign='center';x.fillText('⚔',0,20);AGC=c}
 g.drawImage(AGC,A.x-W/2,A.y-H/2,W,H)}
function arenaUI(n){const ok=me.lv>=PVLV,k=me.pvk|0,d=me.pvd|0;
 openDlg(n.n,`<p>"ลานประลองอยู่ทางตะวันตกของทุ่งลูมินา อยากลองฝีมือกับผู้เล่นคนอื่นไหม?"</p>
<div class="kbank"><div><small>ชนะ</small><b>⚔ ${k}</b></div><div><small>แพ้</small><b>${d}</b></div></div>
<p class="note" style="line-height:1.6">• พื้นดินกลางลาน = เขตต่อสู้ · พื้นหญ้ารอบนอก = เขตปลอดภัย<br>• ต้อง Base Lv ${PVLV} ขึ้นไป<br>• แพ้แล้วไม่เสีย EXP ไม่ดรอปของ กลับไปเกิดที่ค่ายพัก<br>• ดาเมจใส่ผู้เล่นเบากว่าตีมอน และโดนครั้งเดียวไม่เกิน 30% ของ HP<br>• ค่ายพักมีลูมิ ร้านยา และป้าพยาบาลทั้งสองฝั่ง</p>
<div class="ia"><button data-arngo="1" class="pri" ${ok?'':'disabled'}>${ok?'⚔ เข้าลานประลอง':'ต้อง Base Lv '+PVLV}</button></div>`,n);
 const b=document.querySelector('#dB [data-arngo]');if(b)b.onclick=()=>{if(me.lv<PVLV)return;closeDlg();warp('arena',250,1000)}}
const need0=lv=>Math.floor((18*lv**1.75+30)*(lv>=99?1+(lv-98)*.25:1));
const NXP=[[20,3800],[30,11200],[40,27000],[50,75700],[60,162500],[70,255000],[80,630000],[90,1082800],[99,1897700],[105,3094000],[110,6540000],[115,9035700],[120,10350000]];
const need=lv=>{let v=0;if(lv>20){v=NXP[NXP.length-1][1];for(let i=0;i<NXP.length-1;i++){const a=NXP[i],b=NXP[i+1];if(lv<=b[0]){const f=(lv-a[0])/(b[0]-a[0]);v=Math.exp(Math.log(a[1])*(1-f)+Math.log(b[1])*f);break}}}return Math.max(need0(lv),Math.floor(v))};
const NVJ=[0,10,18,28,40,91,151,205,268,340];
const jmax=c=>c==='nv'?10:50,jneed=(c,j)=>c==='nv'?(NVJ[j]||1e9):isThird(c)?Math.floor(55*j**1.75+150):isSecond(c)?Math.floor(40*j**1.7+80):Math.floor(25*j**1.65+45);
const stCost=x=>Math.floor((x-1)/10)+2;
/* total stat points a character should own at a base level, counted from all stats = 1 (48 starting + 3 free + level-ups) */
const ptsFor=lv=>{let n=51;for(let l=2;l<=lv;l++)n+=3+(l/5|0);return n};
const spentSt=st=>{let n=0;for(const k of['str','agi','vit','int','dex','luk'])for(let x=1;x<(st&&st[k]|0);x++)n+=stCost(x);return n};
const fixPts=p=>{if(!p||!p.st)return 0;const miss=ptsFor(p.lv|0)-spentSt(p.st)-(p.free|0);if(miss>0){p.free=(p.free|0)+miss;return miss}return 0};
const L=(p,k)=>((p&&p.sk&&p.sk[k])|0)||(p&&p.cp===k?p.cpl|0:0);
const act=(p,k)=>{const b=p.buffs&&p.buffs[k];return b&&b.until>now()?b.v:0};
