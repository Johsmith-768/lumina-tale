/* ===== v0.8.24: endless tower + daily challenges + coin exchange ===== */
const ETMN={fast:'⚡ มอนเร็ว ×1.5',dark:'🌑 มืดทั้งชั้น',half:'💔 ฮีลได้ครึ่งเดียว',elite:'★ Elite ทั้งชั้น',boom:'💥 มอนระเบิดตอนตาย',time:'⏱️ จำกัดเวลา 60 วิ'},ETMK=Object.keys(ETMN);
let twMode='t',etLast='';
const etHas=k=>!!(MAP&&MAP.endless&&Array.isArray(TW.m)&&TW.m.includes(k));
const etBest=p=>(p&&p.cn&&p.cn.etb)|0;
const etMaxStart=()=>{const b=etBest(me);return b>=10?Math.floor(b/10)*10+1:1};
function etMods(r,f){let z=[...(String(r)+':'+f)].reduce((a,c)=>(a*31+c.charCodeAt(0))%2147483647,11)||11;const rr=()=>(z=z*16807%2147483647)/2147483647,L=ETMK.slice(),o=[];for(let i=0;i<4;i++)rr();
 for(let i=0;i<(f>=20?2:1);i++)o.push(L.splice(Math.floor(rr()*L.length),1)[0]);return o}
function etStart(){const v=[];if(me&&!me.dead&&me.etSel>0)v.push(me.etSel|0);for(const o of others.values()){const p=o.p;if(p&&!p.dead&&+p.es>0)v.push(cl(+p.es|0,1,999))}return v.length?Math.min(...v):1}
function etPool(f){const L=Math.min(118,48+f*2.4),P=[];for(let i=0;i<MT.length;i++){const T=MT[i];if(!T.d||T.boss||T.mini||T.minion||T.wb||T.pvp||T.raid||!UQT[i])continue;P.push([Math.abs(T.lv-L),i])}
 P.sort((a,b)=>a[0]-b[0]);return P.slice(0,4).map(e=>e[1])}
function etSpawn(f){const pl=Math.max(1,livePos().length),C={x:700,y:600},P=etPool(f),boss=f%5===0,n=Math.min(22,Math.ceil(Math.min(16,4+Math.floor(f/2))*(1+.35*(pl-1))*(boss?.5:1))),ech=etHas('elite')?1:Math.min(.5,f*.012);
 const at=(r)=>{const a=R()*6.283,d=r==null?160+R()*300:r;return[cl(C.x+Math.cos(a)*d,140,WS-140),cl(C.y+Math.sin(a)*d*.8,140,WS-140)]};
 for(let i=0;i<n;i++){const[x,y]=at(),m=spawnMob(P[i%P.length],x,y,-2);if(R()<ech){m.ex=1;m.hp=MT[m.t].hp*3}}
 if(f%10===0){const m=spawnMob(P[0],C.x,C.y,-2);uniqMake(m)}
 else if(boss){const L=Object.values(MINI).map(o=>o.t).filter(t=>MT[t]);if(L.length)spawnMob(L[Math.floor(R()*L.length)],C.x,C.y,-2)}}
function etFloor(t){TW.s=2;TW.m=etMods(TW.r,TW.f);TW.t=TW.m.includes('time')?t+60000:t;etSpawn(TW.f)}
function etTick(t){
 if(TW.s===0){TW={r:uid(),f:0,s:1,t:t+12000,m:[]}}
 else if(TW.s===1){if(t>=TW.t){TW.f=etStart();etFloor(t)}}
 else if(TW.s===2){if(!mobs.size){TW.s=3;TW.t=t+6000}else if(etHas('time')&&t>TW.t){TW.s=5;TW.t=t+8000;mobs.clear()}}
 else if(TW.s===3){if(t>=TW.t){TW.f++;etFloor(t)}}
 else if(TW.s===5&&t>=TW.t)TW={r:'',f:0,s:0,t:0,m:[]}}
function etWatch(){const key=TW.r+':'+TW.f+':'+TW.s;if(key===etLast)return;etLast=key;
 if(TW.s===1)sys(`♾️ หอคอยไร้ที่สิ้นสุด: เริ่มในอีกไม่กี่วินาที (ชั้นเริ่มต้นเลือกจากคนที่อยู่ในหอคอย)`);
 else if(TW.s===2){me.twr=TW.r;const mm=(TW.m||[]).map(k=>ETMN[k]).filter(Boolean).join(' · ');addFx('txt',me.x,me.y-130,0,0,2400,{s:`♾️ ชั้น ${TW.f}`,c:'#ffd54a'});if(mm)addFx('txt',me.x,me.y-108,0,0,2400,{s:mm,c:'#ffb0b0'});sys(`♾️ ชั้น ${TW.f}${mm?' · '+mm:''}${TW.f%10===0?' · 🌈 มอนยูนีก!':TW.f%5===0?' · ★ บอส!':''}`);sfx('buff')}
 else if(TW.s===3&&me.twr===TW.r&&!me.dead)etClear(TW.f);
 else if(TW.s===5)sys(`⏱️ หมดเวลา! รอบนี้จบที่ชั้น ${TW.f}`)}
function etClear(f){me.cn=me.cn||{};if(f>(me.cn.etb|0)){me.cn.etb=f;if(f>1)toast(`♾️ สถิติใหม่: ชั้น ${f}!`)}chEv('tower',f);sys(`♾️ ผ่านชั้น ${f}!`);
 if(f%5===0){const tc=5+Math.floor(f/5),ps=3+Math.floor(f/10),got=[`เหรียญหอคอย x${tc}`,`เศษปริซึม x${ps}`,'ยาส้ม x5'];addItem('tcoin',tc);addItem('pshard',ps);addItem('orange',5);if(f%10===0){addItem('gbox',1);got.push(IT.gbox.n)}
  logAdd(`<span class="j">♾️ รางวัลชั้น ${f}: ${esc(got.join(' · '))}</span>`);sfx('lvl')}
 achCheck();save(true)}
function etUI(n){n=n||NPC.find(x=>x.k==='tower');const b=etBest(me);let rb=b,rn=me.n;for(const o of others.values()){const p=o.p;if(p&&(+p.eb|0)>rb){rb=+p.eb|0;rn=clip(String(p.n||''),14)}}
 const ms=etMaxStart(),starts=[];for(let f=1;f<=ms;f+=10)starts.push(f);
 openDlg(n.n,twTabs()+`<p>"หอคอยที่ไม่มีวันสิ้นสุด ไต่ได้สูงแค่ไหนก็ลองดู"</p><div class="req"><div><span>Base Level 90 ขึ้นไป</span><span class="${me.lv>=90?'ok':'no'}">${me.lv>=90?'ผ่าน':`ตอนนี้ ${me.lv}`}</span></div><div><span>สถิติของคุณ</span><span class="ok">ชั้น ${b}</span></div><div><span>สถิติสูงสุดในห้อง</span><span class="ok">ชั้น ${rb}${rb?' · '+esc(rn):''}</span></div></div>
 <p class="note">• มอนเก่งขึ้นทุกชั้น · ทุก 5 ชั้นเจอบอส · ทุก 10 ชั้นเจอมอนยูนีกสายรุ้ง<br>• ทุกชั้นสุ่มเงื่อนไขพิเศษ 1 อย่าง (ชั้น 20 ขึ้นไป 2 อย่าง): ${ETMK.map(k=>ETMN[k]).join(' · ')}<br>• ตายแล้วจบรอบของคุณ · เพื่อนในปาร์ตี้ไต่ด้วยกันได้ (เริ่มที่ชั้นต่ำสุดที่ทุกคนเลือก)<br>• รางวัลทุก 5 ชั้น: เหรียญหอคอย เศษปริซึม ยา · ทุก 10 ชั้นได้กล่องของขวัญ · ชั้น 50/100 ได้ฉายาพิเศษ</p>
 <div style="display:flex;flex-wrap:wrap;gap:6px">${starts.reverse().map(f=>`<button class="big" data-etgo="${f}" ${me.lv>=90?'':'disabled'} style="flex:1;min-width:30%;min-height:40px;font-size:14px">เริ่มชั้น ${f} ▶</button>`).join('')}</div>`,n,'tower')}
function twTabs(){if(!me||me.lv<90)return'';const b=(k,t)=>`<button data-twm="${k}" class="big" style="flex:1;min-height:36px;font-size:14px;${twMode===k?'background:linear-gradient(#ffe48a,#e0a020);color:#4a2a05':'opacity:.65'}">${t}</button>`;return`<div style="display:flex;gap:6px;margin:0 0 8px">${b('t','บททดสอบ 5 ชั้น')}${b('e','♾️ ไร้ที่สิ้นสุด')}</div>`}
/* ---------- daily challenges (Lv 90+) + weekly ---------- */
let qTab='d';
const weekKey=()=>{const d=new Date();d.setHours(0,0,0,0);d.setDate(d.getDate()-((d.getDay()+6)%7));return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()};
const monthKey=()=>{const d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)};
function chGen(){let z=[...(dayKey()+me.n+'ch')].reduce((a,c)=>(a*31+c.charCodeAt(0))%2147483647,13)||13;const r=()=>(z=z*16807%2147483647)/2147483647;
 const maps=Object.values(MAPS).filter(M=>M.bands&&M.bands.length&&!M.tower&&!M.arena&&(me.gm||(Array.isArray(me.vis)&&me.vis.includes(M.id))||M.id==='field'));
 const b=etBest(me),T=['elite','tower','pvp','mini','k80','boss'],pick=[];while(pick.length<3){const t=T[Math.floor(r()*T.length)];if(!pick.includes(t))pick.push(t)}
 const list=pick.map(ty=>{if(ty==='elite'){const M=maps[Math.floor(r()*maps.length)]||MAPS.field;return{ty,map:M.id,need:4+Math.floor(r()*4),have:0,cl:0,c:30,it:['pshard',3]}}
  if(ty==='tower'){const nd=Math.max(10,Math.min(Math.floor((b+5)/5)*5,10+Math.floor(r()*5)*5));return{ty,need:nd,have:0,cl:0,c:40,it:['gbox',1]}}
  if(ty==='pvp')return{ty,need:1+Math.floor(r()*3),have:0,cl:0,c:30,it:['orange',10]};
  if(ty==='mini')return{ty,need:1+Math.floor(r()*2),have:0,cl:0,c:35,it:['pshard',4]};
  if(ty==='k80')return{ty,need:150+Math.floor(r()*4)*50,have:0,cl:0,c:30,it:['blue',5]};
  return{ty,need:1,have:0,cl:0,c:40,it:['gbox',1]}});
 me.chd={day:dayKey(),list,bonus:0}}
function chToday(){if(!me.chd||me.chd.day!==dayKey())chGen();return me.chd.list}
function wkToday(){if(!me.wk||me.wk.k!==weekKey())me.wk={k:weekKey(),have:0,need:1,cl:0};return me.wk}
const chTxt=q=>q.ty==='elite'?[`ล่า Elite ใน${MAPS[q.map]?MAPS[q.map].n:'?'}`,`ล่ามอนสายพันธุ์พิเศษ ★`]:q.ty==='tower'?['ไต่หอคอยไร้ที่สิ้นสุด',`ผ่านชั้น ${q.need}`]:q.ty==='pvp'?['ชนะลานประลอง',`ล้มผู้เล่นในลานประลอง`]:q.ty==='mini'?['ล้มมินิบอส','มินิบอสแมพใดก็ได้ ★']:q.ty==='k80'?['ล่ามอน Lv80 ขึ้นไป','แมพไหนก็ได้']:['ร่วมล้มบอส','บอสแมพหรือบอสโลก'];
function chEv(ty,v,T){if(!me||me.lv<90)return;const L=chToday();let ch=false;for(const q of L){if(q.cl||q.have>=q.need||q.ty!==ty)continue;if(ty==='tower'){if(v>q.have){q.have=Math.min(q.need,v);ch=true}}else if(ty==='elite'){if(MAP&&MAP.id===q.map){q.have++;ch=true}}else{q.have++;ch=true}if(ch&&q.have>=q.need)toast(`🔥 ภารกิจท้าทายสำเร็จ: ${chTxt(q)[0]} — ส่งได้ที่กิลด์นักผจญภัย`)}
 if(ty==='unique'){const w=wkToday();if(!w.cl&&w.have<w.need){w.have++;ch=true;toast('🔥 ภารกิจประจำสัปดาห์สำเร็จ! ส่งได้ที่กิลด์นักผจญภัย')}}}
function chKill(T,ex){if(!me||me.lv<90)return;if(ex)chEv('elite');if(T.mini)chEv('mini');if(T.boss&&!T.minion)chEv('boss');if(T.lv>=80&&!T.minion)chEv('k80');if(T.un)chEv('unique')}
function chClaim(i){const q=chToday()[i];if(!q||q.cl||q.have<q.need)return;q.cl=1;addItem('acoin',q.c);addItem(q.it[0],q.it[1]);let g=`🪙 ${q.c} · ${IT[q.it[0]].n} x${q.it[1]}`;
 if(me.chd.list.every(x=>x.cl)&&!me.chd.bonus){me.chd.bonus=1;addItem('acoin',50);g+=' · โบนัสครบ 3 อย่าง 🪙 50'}cnt('ch');sfx('lvl');logAdd(`<span class="j">🔥 ภารกิจท้าทาย: ${esc(g)}</span>`);save(true);questUI(dlgNpc,'ได้รับ '+g)}
function wkClaim(){const w=wkToday();if(w.cl||w.have<w.need)return;w.cl=1;addItem('acoin',150);const L=Object.keys(IT).filter(k=>k.startsWith('pc_')),pc=L[Math.floor(R()*L.length)];if(pc)addItem(pc,1);sfx('mvp');
 const g=`🪙 150${pc?' · '+IT[pc].n:''}`;logAdd(`<span class="j">🔥 ภารกิจประจำสัปดาห์: ${esc(g)}</span>`);save(true);questUI(dlgNpc,'ได้รับ '+g)}
function qTabs(){if(!me||me.lv<90)return'';const b=(k,t)=>`<button data-qtab="${k}" class="big" style="flex:1;min-height:34px;font-size:13px;${qTab===k?'background:linear-gradient(#ffe48a,#e0a020);color:#4a2a05':'opacity:.65'}">${t}</button>`;return`<div style="display:flex;gap:6px;margin:0 0 8px">${b('d','ประจำวัน')}${b('c','🔥 ท้าทาย')}${b('w','ประจำสัปดาห์')}</div>`}
function chUI(n,msg){n=n||NPC.find(x=>x.k==='quest');const coin=invCount('acoin'),row=(t,s,have,need,r,btn)=>`<div class="qr"><b>${esc(t)}</b> <small>${esc(s)} · ${Math.min(have,need)}/${need}</small><div class="bar ex"><i style="width:${cl(have/need,0,1)*100}%"></i></div><small>รางวัล: ${esc(r)}</small>${btn}</div>`;
 let h=qTabs()+`<p style="margin:0 0 6px">${qTab==='w'?'"ภารกิจใหญ่ประจำสัปดาห์ รีเซ็ตทุกวันจันทร์"':'"ภารกิจสำหรับนักผจญภัยตัวท็อป สุ่มใหม่ทุกเที่ยงคืน"'} · เหรียญนักผจญภัย <b class="gold">🪙 ${coin}</b></p>${msg?`<p class="gold">${esc(msg)}</p>`:''}`;
 if(qTab==='w'){const w=wkToday();h+=row('ล้มมอนยูนีกสายรุ้ง 1 ตัว','มอนยูนีกจากแมพไหนก็ได้ หรือในหอคอยไร้ที่สิ้นสุด',w.have,w.need,'🪙 150 · การ์ดปริซึมสุ่ม 1 ใบ',w.cl?'<small class="ok">ส่งแล้ว</small>':`<button class="big" data-wkdo="1" ${w.have>=w.need?'':'disabled'} style="min-height:40px;font-size:14px;margin-top:6px">${w.have>=w.need?'ส่งภารกิจ':'ยังไม่ครบ'}</button>`)}
 else{h+=chToday().map((q,i)=>{const[t,s]=chTxt(q);return row(t,s,q.have,q.need,`🪙 ${q.c} · ${IT[q.it[0]].n} x${q.it[1]}`,q.cl?'<small class="ok">ส่งแล้ว</small>':`<button class="big" data-chdo="${i}" ${q.have>=q.need?'':'disabled'} style="min-height:40px;font-size:14px;margin-top:6px">${q.have>=q.need?'ส่งภารกิจ':'ยังไม่ครบ'}</button>`)}).join('')+`<p class="note">ทำครบ 3 อย่างในวันเดียว รับโบนัส 🪙 50 · แลกเหรียญได้ที่ช่างประดิษฐ์ (แท็บแลกเหรียญ)</p>`}
 openDlg(n.n,h,n,'quest')}
/* monthly limits for coin-shop rewards */
function crLimHit(r){if(!r[6])return false;const k=monthKey();if(!me.cm||me.cm.m!==k)me.cm={m:k,c:{}};return(me.cm.c[r[0]]|0)>=1}
function crLimUse(r){if(!r[6])return;crLimHit(r);me.cm.c[r[0]]=(me.cm.c[r[0]]|0)+1}
Object.assign(UIC,{
 acoin(x){x.save();x.translate(40,40);x.beginPath();x.arc(0,0,22,0,7);const gr=x.createRadialGradient(-7,-7,2,0,0,24);gr.addColorStop(0,'#fff3b0');gr.addColorStop(.5,'#f2c33a');gr.addColorStop(1,'#b8860b');x.fillStyle=gr;x.fill();x.strokeStyle=OL;x.lineWidth=2.4;x.stroke();x.strokeStyle='rgba(120,80,0,.6)';x.lineWidth=1.6;x.beginPath();x.arc(0,0,16,0,7);x.stroke();
  x.fillStyle='#fff8d0';x.beginPath();for(let i=0;i<10;i++){const r=i%2?4.2:10,a=i*.628-1.571;x.lineTo(Math.cos(a)*r,Math.sin(a)*r)}x.closePath();x.fill();x.strokeStyle='#a07000';x.lineWidth=1.2;x.stroke();x.restore()},
 tcoin(x){x.save();x.translate(40,40);x.beginPath();x.arc(0,0,22,0,7);const gr=x.createRadialGradient(-7,-7,2,0,0,24);gr.addColorStop(0,'#e8d8ff');gr.addColorStop(.5,'#9a6ae8');gr.addColorStop(1,'#4a2a8a');x.fillStyle=gr;x.fill();x.strokeStyle=OL;x.lineWidth=2.4;x.stroke();x.strokeStyle='rgba(60,20,120,.6)';x.lineWidth=1.6;x.beginPath();x.arc(0,0,16,0,7);x.stroke();
  x.fillStyle='#f4ecff';x.beginPath();x.moveTo(-6,10);x.lineTo(-5,-6);x.lineTo(-8,-6);x.lineTo(-8,-10);x.lineTo(8,-10);x.lineTo(8,-6);x.lineTo(5,-6);x.lineTo(6,10);x.closePath();x.fill();x.strokeStyle='#4a2a8a';x.lineWidth=1.2;x.stroke();x.fillStyle='#4a2a8a';x.fillRect(-1.5,-2,3,5);x.restore()}});
