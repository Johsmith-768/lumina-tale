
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
function xmGround(t){if(!xmSnowOn())return;const x0=cam.x-W/Z/2-80,y0=cam.y-H/Z/2-80,x1=cam.x+W/Z/2+80,y1=cam.y+H/Z/2+80;
 g.fillStyle='rgba(236,244,255,.34)';g.fillRect(x0,y0,x1-x0,y1-y0);const C=110,P=[];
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
function xmHost(){if(!XMA||!MAP||MAP.id!=='field'||!filled)return;const t=now();for(const m of mobs.values())if(MT[m.t]&&MT[m.t].xm){XBA=0;return}
 if(!XBA){XBA=t+XBFIRST;return}if(t<XBA)return;const P=XBP[R()*XBP.length|0];const m=spawnMob(XBT,P[0],P[1],-1);m.wt=0;XBA=0;sys('☃️ มนุษย์หิมะยักษ์ปรากฏตัวที่ทุ่งลูมินา!')}
function xmKill(T,x,y){if(!XMA||!T||T.pv)return;if(T.xm){xmBossLoot();return}if(T.minion&&!T.mini)return;
 const n=T.boss?5:T.mini?3:R()<.3?1:0;for(let i=0;i<n;i++)dropItem('xsock',x+(R()-.5)*30,y+(R()-.5)*20);if(R()<.02)dropItem('xcane',x,y);if(R()<(T.boss||T.mini?.3:.004))dropItem('xgift_r',x,y)}
function xmBossLoot(){const b=1+(R()*3|0),s=15+(R()*16|0),got=[`${IT.xbell.n} x${b}`,`${IT.xsock.n} x${s}`];addItem('xbell',b);addItem('xsock',s);if(R()<.3){addItem('xgift_b',1);got.push(IT.xgift_b.n)}if(R()<.05){addItem('xgift_g',1);got.push(IT.xgift_g.n)}
 toast('☃️ ได้ '+got.join(' · '));logAdd(`<span class="j">มนุษย์หิมะยักษ์: ${esc(got.join(' · '))}</span>`);save(true)}
