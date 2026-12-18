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
function wkToday(){if(me.wk&&typeof me.wk==='object'){if(!me.wkq)me.wkq=me.wk;me.wk=0}if(!me.wkq||me.wkq.k!==weekKey())me.wkq={k:weekKey(),have:0,need:1,cl:0};return me.wkq}
const chTxt=q=>q.ty==='elite'?[`ล่า Elite ใน${MAPS[q.map]?MAPS[q.map].n:'?'}`,`ล่ามอนสายพันธุ์พิเศษ ★`]:q.ty==='tower'?['ไต่หอคอยไร้ที่สิ้นสุด',`ผ่านชั้น ${q.need}`]:q.ty==='pvp'?['ชนะลานประลอง',`ล้มผู้เล่นในลานประลอง`]:q.ty==='mini'?['ล้มมินิบอส','มินิบอสแมพใดก็ได้ ★']:q.ty==='k80'?['ล่ามอน Lv80 ขึ้นไป','แมพไหนก็ได้']:['ร่วมล้มบอส','บอสแมพหรือบอสโลก'];
function chEv(ty,v,T){if(!me||me.lv<90)return;const L=chToday();let ch=false;for(const q of L){if(q.cl||q.have>=q.need||q.ty!==ty)continue;if(ty==='tower'){if(v>q.have){q.have=Math.min(q.need,v);ch=true}}else if(ty==='elite'){if(MAP&&MAP.id===q.map){q.have++;ch=true}}else{q.have++;ch=true}if(ch&&q.have>=q.need)toast(`🔥 ภารกิจท้าทายสำเร็จ: ${chTxt(q)[0]} — ส่งได้ที่กิลด์นักผจญภัย`)}
 if(ty==='unique'){const w=wkToday();if(!w.cl&&w.have<w.need){w.have++;ch=true;toast('🔥 ภารกิจประจำสัปดาห์สำเร็จ! ส่งได้ที่กิลด์นักผจญภัย')}}}
function chKill(T,ex){if(!me||me.lv<90)return;if(ex)chEv('elite');if(T.mini)chEv('mini');if(T.boss&&!T.minion)chEv('boss');if(T.lv>=80&&!T.minion)chEv('k80');if(T.un)chEv('unique')}
function chClaim(i){const q=chToday()[i];if(!q||q.cl||q.have<q.need)return;q.cl=1;addItem('acoin',q.c);addItem(q.it[0],q.it[1]);let g=`🪙 ${q.c} · ${IT[q.it[0]].n} x${q.it[1]}`;
 if(me.chd.list.every(x=>x.cl)&&!me.chd.bonus){me.chd.bonus=1;addItem('acoin',50);g+=' · โบนัสครบ 3 อย่าง 🪙 50'}cnt('ch');sfx('lvl');logAdd(`<span class="j">🔥 ภารกิจท้าทาย: ${esc(g)}</span>`);save(true);questUI(dlgNpc,'ได้รับ '+g)}
function wkClaim(){const w=wkToday();if(w.cl||w.have<w.need)return;w.cl=1;addItem('acoin',150);lfGain(1,'ภารกิจประจำสัปดาห์');const L=Object.keys(IT).filter(k=>k.startsWith('pc_')),pc=L[Math.floor(R()*L.length)];if(pc)addItem(pc,1);sfx('mvp');
 const g=`🪙 150${pc?' · '+IT[pc].n:''}`;logAdd(`<span class="j">🔥 ภารกิจประจำสัปดาห์: ${esc(g)}</span>`);save(true);questUI(dlgNpc,'ได้รับ '+g)}
function qTabs(){if(!me||me.lv<HB_MINLV)return'';const b=(k,t)=>`<button data-qtab="${k}" class="big" style="flex:1;min-height:34px;font-size:13px;${qTab===k?'background:linear-gradient(#ffe48a,#e0a020);color:#4a2a05':'opacity:.65'}">${t}</button>`;return`<div style="display:flex;gap:5px;margin:0 0 8px">${b('d','ประจำวัน')}${me.lv>=90?b('c','🔥 ท้าทาย')+b('w','ประจำสัปดาห์'):''}${b('h','🎯 หมายล่า')}</div>`}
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

/* ===== v0.8.25: owner (GM) tools — announcements, pinned note, global bonus, gifts, sanctions, invisible, player lookup.
   Everything lives in one shared db doc gm/state that only the owner can write (rule: gm read view / write owner). ===== */
let GMS={notice:[],pin:null,bonus:null,gifts:[],sanc:{}},gmSeen=new Set(),gmFollow='',gmTab='say';
try{for(const id of JSON.parse(localStorage.getItem('lumina-gmseen')||'[]'))gmSeen.add(String(id))}catch(e){}
const gmNow=()=>Date.now();
function gmClean(v){const o={notice:[],pin:null,bonus:null,gifts:[],sanc:{},ou:''};if(!v||typeof v!=='object')return o;if(typeof v.ou==='string')o.ou=v.ou.slice(0,80);if(v.xm==='on'||v.xm==='off')o.xm=v.xm;
 if(Array.isArray(v.notice))o.notice=v.notice.filter(n=>n&&typeof n.s==='string').slice(-12).map(n=>({id:String(n.id||''),s:clip(n.s,120),at:+n.at||0,ttl:cl(+n.ttl||10000,3000,60000)}));
 if(v.pin&&typeof v.pin.s==='string'&&v.pin.s)o.pin={s:clip(v.pin.s,60),id:String(v.pin.id||'')};
 if(v.bonus&&+v.bonus.to>0)o.bonus={exp:cl(+v.bonus.exp||1,1,5),drop:cl(+v.bonus.drop||1,1,5),from:+v.bonus.from||0,to:+v.bonus.to||0};
 if(Array.isArray(v.gifts))o.gifts=v.gifts.filter(g=>g&&g.id&&Array.isArray(g.it)).slice(-30).map(g=>({id:String(g.id),to:String(g.to||'all'),n:clip(String(g.n||''),20),it:g.it.filter(e=>Array.isArray(e)&&IT[e[0]]).slice(0,5).map(e=>[e[0],cl(+e[1]|0,1,9999)]),z:cl(+g.z|0,0,1e8),msg:clip(String(g.msg||''),60),until:+g.until||0,t:+g.t||0}));
 if(v.sanc&&typeof v.sanc==='object')for(const[k,s]of Object.entries(v.sanc).slice(0,300))if(s&&['mute','kick','ban'].includes(s.k))o.sanc[k]={k:s.k,until:+s.until||0,n:clip(String(s.n||'?'),20)};
 return o}
function gmWatch(){if(gmWatch.on||!cloud.db)return;gmWatch.on=1;try{cloud.db.doc('gm/state').onSnapshot(sn=>{let v=null;try{v=sn&&typeof sn.data==='function'?sn.data():sn}catch(e){}GMS=gmClean(v);gmApply()},()=>{})}catch(e){}}
async function gmPut(patch){if(!cloud.gm||!cloud.db)return false;const v=Object.assign({},GMS,patch,{t:gmNow(),ou:cloud.uid||''});try{await cloud.db.doc('gm/state').set(JSON.parse(JSON.stringify(v)));GMS=gmClean(v);gmApply();return true}catch(e){toast('บันทึกไม่ได้ ('+(e&&e.code||'error')+')');return false}}
const gmSan=(by,k)=>{if(!by)return null;const s=GMS.sanc[by];return s&&(!k||s.k===k)&&s.until>gmNow()?s:null};
const gmBlk=by=>!!(gmSan(by,'ban')||gmSan(by,'kick'));
const gmMuted=by=>!!gmSan(by,'mute');
const gmBon=()=>{const b=GMS.bonus,t=gmNow();return b&&t>=b.from&&t<b.to?b:null};
const gmExpK=()=>{const b=gmBon();return b?b.exp:1},gmDropK=()=>{const b=gmBon();return b?b.drop:1};
function gmApply(){xmApply();if(!me)return;
 // own sanctions
 if(cloud.uid&&!cloud.gm){const s=gmSan(cloud.uid,'ban')||gmSan(cloud.uid,'kick');if(s){KICKED=true;for(const r of[rm,lob,glob])try{if(r)r.leave()}catch(e){}rm=null;lob=null;glob=null;others.clear();const mins=Math.ceil((s.until-gmNow())/60000);
   blockScreen(s.k==='ban'?'บัญชีนี้ถูกระงับชั่วคราว':'คุณถูกเตะออกจากเกม',`เจ้าของเกม${s.k==='ban'?'ระงับบัญชีนี้':'เตะคุณออก'} · กลับเข้าเล่นได้อีกใน ${mins>=1440?Math.ceil(mins/1440)+' วัน':mins>=60?Math.ceil(mins/60)+' ชั่วโมง':mins+' นาที'}`);return}}
 // gifts wait in the mailbox (v0.9.2)
 me.gc=Array.isArray(me.gc)?me.gc:[];try{mailBar()}catch(e){}
 for(const[k,o]of[...others])if(banned(o.by))others.delete(k);
 gmBarUI()}
function gmTick(){if(!me)return;if(gmTick.me!==me){gmTick.me=me;gmApply()}const t=gmNow();for(const n of GMS.notice){if(gmSeen.has(n.id)||t<n.at||t>n.at+Math.max(n.ttl,600000))continue;gmSeen.add(n.id);try{localStorage.setItem('lumina-gmseen',JSON.stringify([...gmSeen].slice(-60)))}catch(e){}gmBanner(n.s,n.ttl)}
 gmBarUI();if(gmFollow&&rm){for(const o of others.values())if(o.by===gmFollow){me.x=me.tx=cl(o.rx+50,60,WS-60);me.y=me.ty=cl(o.ry+10,60,WS-60);cam.x=me.x;cam.y=me.y-26;pushFx('warp',me.x,me.y,0,0,0);gmFollow='';toast('วาร์ปมาหาผู้เล่นแล้ว');break}}}
setInterval(()=>{try{gmTick()}catch(e){}},1000);
function gmBanner(s,ttl){sys(`📢 [ประกาศ] ${s}`);sfx('mvp');let d=document.getElementById('gmBan');if(d)d.remove();d=document.createElement('div');d.id='gmBan';
 d.style.cssText='position:fixed;left:50%;top:18%;transform:translateX(-50%);z-index:60;max-width:88vw;padding:12px 18px;border-radius:14px;background:linear-gradient(rgba(40,24,6,.92),rgba(20,12,4,.92));border:2px solid #ffd54a;box-shadow:0 6px 24px rgba(0,0,0,.45);color:#fff3c8;font:600 17px Mitr,sans-serif;text-align:center;pointer-events:none;animation:swIn .3s';
 d.innerHTML='<div style="font-size:12px;color:#ffd54a;margin-bottom:2px">📢 ประกาศจากเจ้าของเกม</div>';const p=document.createElement('div');p.textContent=s;d.appendChild(p);document.body.appendChild(d);setTimeout(()=>{if(d.parentNode)d.remove()},ttl||10000)}
function gmBarUI(){let e=document.getElementById('gmI');if(!e){const sd=document.getElementById('side');if(!sd)return;e=document.createElement('div');e.id='gmI';e.className='chip';e.style.cssText='background:rgba(70,40,6,.9);border:1px solid #ffd54a;max-width:170px';sd.insertBefore(e,document.getElementById('pchip'))}
 const L=[];const b=gmBon();if(b){const r=Math.max(0,b.to-gmNow()),h=r/3600000|0,m=(r/60000|0)%60;L.push(`🎉 ${b.exp>1?'EXP ×'+b.exp:''}${b.exp>1&&b.drop>1?' · ':''}${b.drop>1?'ดรอป ×'+b.drop:''} · เหลือ ${h}:${String(m).padStart(2,'0')}`)}
 if(GMS.pin)L.push('📌 '+esc(GMS.pin.s));if(me&&me.gi&&cloud.gm)L.push('👻 ล่องหนอยู่');const h=L.join('<br>');if(e.dataset.h!==h){e.dataset.h=h;e.innerHTML=h}e.hidden=!h}
/* ---------- owner tools UI ---------- */
function gmOnline(){const L=new Map();for(const[k,p]of globPeers){const by=p.__by;if(!by||(cloud.uid&&by===cloud.uid))continue;L.set(by,{by,n:clip(String(p.n||'?'),14),lv:p.lv|0,c:CLS[p.c]?p.c:'nv',mp:typeof p.mp==='string'?p.mp:''})}
 for(const o of others.values())if(o.by&&!L.has(o.by)&&o.by!==cloud.uid)L.set(o.by,{by:o.by,n:clip(String(o.p.n||'?'),14),lv:o.p.lv|0,c:CLS[o.p.c]?o.p.c:'nv',mp:MAP?MAP.id:''});return[...L.values()]}
function gmUI2(msg){if(!cloud.gm)return;if(gmTab==='mod'){modUI();return}const H=t=>`<p style="margin:12px 0 4px"><b>${t}</b></p>`,inp='style="width:100%;font:14px Mitr,sans-serif;padding:6px 8px;border-radius:8px;border:2px solid #c9d4ee"',sel='style="font:13px Mitr,sans-serif;padding:4px;border-radius:8px"',tabs=[['say','📢 ประกาศ'],['ev','🎉 อีเวนต์'],['gift','🎁 แจกของ'],['pl','👥 ผู้เล่น'],['mod','🛡️ แบน']];
 let h=`${msg?`<p class="gold">${esc(msg)}</p>`:''}`+gmTabsH();const t=gmNow();
 if(gmTab==='say'){h+=H('ประกาศถึงผู้เล่นทุกคน (ทุกห้อง)')+`<textarea id="gmTx" maxlength="120" rows="2" ${inp} placeholder="เช่น อีก 10 นาทีบอสโลกจะบุกทุ่งลูมินา!"></textarea><div class="ia" style="gap:6px;margin-top:6px"><select id="gmAt" ${sel}><option value="0">ส่งทันที</option><option value="5">อีก 5 นาที</option><option value="10">อีก 10 นาที</option><option value="30">อีก 30 นาที</option><option value="60">อีก 1 ชั่วโมง</option><option value="180">อีก 3 ชั่วโมง</option></select><select id="gmTt" ${sel}><option value="8000">โชว์ 8 วิ</option><option value="15000">โชว์ 15 วิ</option><option value="30000">โชว์ 30 วิ</option></select><button data-gmsay="1">ส่งประกาศ</button></div>`+
  (GMS.notice.length?GMS.notice.slice().reverse().map(n=>`<div class="vrow"><span class="vn">${esc(n.s)}<br><small>${n.at>t?'⏰ จะประกาศ '+new Date(n.at).toLocaleTimeString():'ประกาศแล้ว '+new Date(n.at).toLocaleTimeString()}</small></span><button data-gmdel="${esc(n.id)}">ลบ</button></div>`).join(''):'<p class="note">ยังไม่มีประกาศ</p>')+
  H('📌 ข้อความปักหมุด (ค้างใต้แผนที่ย่อของทุกคน)')+`<input id="gmPn" maxlength="60" ${inp} value="${GMS.pin?esc(GMS.pin.s):''}"><div class="ia" style="gap:6px;margin-top:6px"><button data-gmpin="1">ปักหมุด</button><button data-gmpin="0">เอาออก</button></div>`}
 else if(gmTab==='ev'){const b=gmBon(),o=(v,a)=>a.map(x=>`<option value="${x}" ${x===v?'selected':''}>×${x}</option>`).join('');
  h+=H('โบนัสทั้งเกม')+(b?`<p class="gold">กำลังเปิด: EXP ×${b.exp} · ดรอป ×${b.drop} · ถึง ${new Date(b.to).toLocaleString()}</p>`:(GMS.bonus&&GMS.bonus.from>t?`<p class="gold">ตั้งเวลาไว้: เริ่ม ${new Date(GMS.bonus.from).toLocaleString()}</p>`:'<p class="note">ยังไม่เปิด</p>'))+
  `<div class="ia" style="gap:6px;flex-wrap:wrap">EXP <select id="gmBe" ${sel}>${o(2,[1,1.5,2,3])}</select> ดรอป <select id="gmBd" ${sel}>${o(1,[1,1.5,2,3])}</select><select id="gmBs" ${sel}><option value="0">เริ่มทันที</option><option value="60">เริ่มในอีก 1 ชม.</option><option value="180">เริ่มในอีก 3 ชม.</option><option value="720">เริ่มในอีก 12 ชม.</option></select><select id="gmBh" ${sel}><option value="1">นาน 1 ชม.</option><option value="2">2 ชม.</option><option value="3">3 ชม.</option><option value="6">6 ชม.</option><option value="12">12 ชม.</option><option value="24">24 ชม.</option><option value="72">3 วัน</option></select></div><div class="ia" style="gap:6px;margin-top:6px"><button data-gmbon="1">เปิดโบนัส + ประกาศ</button><button data-gmbon="0" class="warn">ปิดโบนัส</button></div>`+
  H('🎄 อีเวนต์คริสต์มาส')+`<p class="${XMA?'gold':'note'}">ตอนนี้: ${XMA?'เปิดอยู่':'ปิดอยู่'} · ${GMS.xm==='on'?'บังคับเปิด':GMS.xm==='off'?'บังคับปิด':'อัตโนมัติ (11 ธ.ค. – 7 ม.ค.)'}</p><div class="ia" style="gap:6px;flex-wrap:wrap"><button data-gmxm="auto" class="${!GMS.xm?'sel':''}">อัตโนมัติตามวันที่</button><button data-gmxm="on" class="${GMS.xm==='on'?'sel':''}">เปิดเลย</button><button data-gmxm="off" class="${GMS.xm==='off'?'sel':''} warn">ปิด</button></div><p class="note">มีผลกับผู้เล่นทุกคน · มนุษย์หิมะยักษ์เกิดที่ทุ่งลูมินาทุก ~40 นาที</p>`+
  H('เรียกมอนในแมพที่ยืนอยู่')+`<div class="ia" style="gap:6px;flex-wrap:wrap"><button data-gmspawn="u">🌈 เรียกมอนยูนีก</button>${XMA&&MAP&&MAP.id==='field'?'<button data-gmspawn="x">☃️ มนุษย์หิมะยักษ์</button>':''}<button data-gmspawn="b" ${BOSS?'':'disabled'}>👑 บอสแมพเกิดเดี๋ยวนี้</button></div><p class="note">ต้องเป็นโฮสต์ของแมพนั้น (ตอนนี้: ${isHost()?'ใช่':'ไม่ใช่ — คนที่เข้าก่อนเป็นโฮสต์'})</p>`+
  H('👻 ล่องหน')+`<button data-gmgi="1" class="${me.gi?'sel':''}">ล่องหน: ${me.gi?'เปิด':'ปิด'}</button><p class="note">คนอื่นมองไม่เห็นและไม่รู้ว่าคุณออนไลน์ · ระหว่างล่องหนตีมอน/คุย/แลกของกับใครไม่ได้</p>`}
 else if(gmTab==='gift'){const P=gmOnline();h+=H('แจกของ (ส่งเข้ากล่องจดหมายของผู้เล่น · กดรับเองในเกม)')+`<div class="ia" style="gap:6px"><select id="gmGi" style="flex:1;min-width:0;font:13px Mitr,sans-serif">${Object.keys(IT).filter(id=>IT[id].k!=='quest').map(id=>`<option value="${id}">${esc(IT[id].n)}</option>`).join('')}</select><input id="gmGq" type="number" min="1" max="9999" value="1" style="width:60px"></div>
  <div class="ia" style="gap:6px;margin-top:6px;flex-wrap:wrap">เงิน <input id="gmGz" type="number" min="0" max="100000000" value="0" style="width:96px"><select id="gmGto" ${sel}><option value="all">ทุกคน</option>${P.map(p=>`<option value="${esc(p.by)}">${esc(p.n)} Lv${p.lv}</option>`).join('')}</select><select id="gmGd" ${sel}><option value="1">รับได้ 1 วัน</option><option value="3">3 วัน</option><option value="7" selected>7 วัน</option><option value="30">30 วัน</option></select></div>
  <input id="gmGm" maxlength="60" ${inp} placeholder="ข้อความ เช่น สุขสันต์วันคริสต์มาส!" style="margin-top:6px"><button data-gmgift="1" style="margin-top:6px">ส่งของขวัญ</button>`+
  (GMS.gifts.length?GMS.gifts.slice().reverse().map(g=>`<div class="vrow"><span class="vn">${g.to==='all'?'ทุกคน':esc(g.n||'ผู้เล่น')} · ${esc(g.it.map(([id,q])=>IT[id].n+' x'+q).concat(g.z?[g.z.toLocaleString()+' z']:[]).join(', '))}<br><small>${g.until?'ถึง '+new Date(g.until).toLocaleDateString():''} ${esc(g.msg)}</small></span><button data-gmgdel="${esc(g.id)}">ลบ</button></div>`).join(''):'<p class="note">ยังไม่มีของขวัญ</p>')+`<p class="note">ใช้คืนของให้คนที่ของหายจากบั๊กได้: เลือกชื่อผู้เล่นแทน "ทุกคน" · คนหนึ่งรับของขวัญแต่ละชิ้นได้ครั้งเดียว</p>`}
 else if(gmTab==='pl'){const P=gmOnline(),bt=(by,k,l,cls)=>`<button data-gmsan="${esc(by)}" data-k="${k}" ${cls?`class="${cls}"`:''}>${l}</button>`;
  h+=H(`ผู้เล่นออนไลน์ ${P.length} คน`)+(P.length?P.map(p=>{const s=GMS.sanc[p.by],act=s&&s.until>t;return`<div class="vrow" style="flex-wrap:wrap"><span class="vn" style="min-width:60%"><b>${esc(p.n)}</b> · ${esc((CLS[p.c]||CLS.nv).n)} Lv${p.lv}<br><small>${MAPS[p.mp]?esc(MAPS[p.mp].n):'ห้องเลือกตัวละคร'} · ${esc(p.by.slice(0,8))}…${SUS.has(p.by)?' · ⚠️ '+esc(SUS.get(p.by).why.join(', ')):''}${act?` · <b class="no">${s.k==='mute'?'ปิดแชท':s.k==='kick'?'ถูกเตะ':'ถูกแบน'}</b>`:''}</small></span><span style="display:flex;gap:4px;flex-wrap:wrap"><button data-gmgo="${esc(p.by)}" ${MAPS[p.mp]?'':'disabled'}>วาร์ปไปหา</button>${bt(p.by,'mute','ปิดแชท 30น.')}${bt(p.by,'kick','เตะ 10น.','warn')}${bt(p.by,'ban1','แบน 1วัน','warn')}${bt(p.by,'ban7','แบน 7วัน','warn')}${act?bt(p.by,'clear','ยกเลิกโทษ'):''}</span></div>`}).join(''):'<p class="note">ไม่มีใครออนไลน์ตอนนี้</p>')+
  H('โทษที่ยังมีผล')+(Object.entries(GMS.sanc).filter(([,s])=>s.until>t).map(([by,s])=>`<div class="vrow"><span class="vn">${esc(s.n)} · ${s.k==='mute'?'ปิดแชท':s.k==='kick'?'เตะ':'แบน'} ถึง ${new Date(s.until).toLocaleString()}</span>${bt(by,'clear','ยกเลิก')}</div>`).join('')||'<p class="note">ไม่มี</p>')+`<p class="note">แบนถาวรอยู่ในแท็บแบน หรือแตะตัวผู้เล่นในแมพ</p>`}
 openDlg('🛠️ เครื่องมือเจ้าของเกม',h,null,'gmt')}
async function gmClick(d){if(!cloud.gm)return false;const t=gmNow();
 if(d.gmgpu){closeDlg();setTimeout(gpuProbe,300);return true}
 if(d.gmcvop){CVOP=CVOP?0:1;try{localStorage.setItem('lumina-cvop',CVOP?'1':'0')}catch(e){}toast(CVOP?'เปิดผืนผ้าใบทึบ · รีโหลดหน้าเพื่อใช้':'ปิดผืนผ้าใบทึบ · รีโหลดหน้าเพื่อใช้');if(gmTab==='mod')modUI();else gmUI2();return true}
 if(d.gmperf){PERF=!PERF;try{localStorage.setItem('lumina-perf',PERF?'1':'0')}catch(e){}perfTick();if(gmTab==='mod')modUI();else gmUI2();return true}
 if(d.gmtab){gmTab=d.gmtab;gmUI2();return true}
 if(d.gmxm){const v=d.gmxm==='auto'?null:d.gmxm;const p={xm:v};if(v==='on')p.notice=GMS.notice.concat([{id:uid(),s:'🎄 อีเวนต์คริสต์มาสเริ่มแล้ว! เก็บถุงเท้าไปแลกของกับซานต้าที่ด่านพักลูมินา',at:t,ttl:12000}]).slice(-12);if(await gmPut(p)){if(!v)delete GMS.xm;xmApply.done=0;xmApply();gmUI2(v==='on'?'เปิดอีเวนต์คริสต์มาสแล้ว':v==='off'?'ปิดอีเวนต์แล้ว':'ตั้งเป็นอัตโนมัติแล้ว')}return true}
 if(d.gmsay){const s=($('#gmTx').value||'').trim();if(!s){gmUI2('พิมพ์ข้อความก่อน');return true}const at=t+(+$('#gmAt').value|0)*60000,n={id:uid(),s:clip(s,120),at,ttl:+$('#gmTt').value||8000};if(await gmPut({notice:GMS.notice.concat([n]).slice(-12)}))gmUI2(at>t?'ตั้งเวลาประกาศแล้ว':'ส่งประกาศแล้ว');return true}
 if(d.gmdel){await gmPut({notice:GMS.notice.filter(n=>n.id!==d.gmdel)});gmUI2('ลบแล้ว');return true}
 if(d.gmpin!=null){const s=d.gmpin==='1'?($('#gmPn').value||'').trim():'';await gmPut({pin:s?{s:clip(s,60),id:uid()}:null});gmUI2(s?'ปักหมุดแล้ว':'เอาหมุดออกแล้ว');return true}
 if(d.gmbon!=null){if(d.gmbon==='0'){await gmPut({bonus:null});gmUI2('ปิดโบนัสแล้ว');return true}const e=+$('#gmBe').value||1,dr=+$('#gmBd').value||1,from=t+(+$('#gmBs').value|0)*60000,to=from+(+$('#gmBh').value||1)*3600000;if(e<=1&&dr<=1){gmUI2('เลือก EXP หรือดรอปมากกว่า ×1');return true}
  const txt=`🎉 อีเวนต์${e>1?' EXP ×'+e:''}${dr>1?' ดรอป ×'+dr:''} ${from>t?'เริ่ม '+new Date(from).toLocaleTimeString([], {hour:'2-digit',minute:'2-digit'}):'เริ่มแล้ว!'} นาน ${Math.round((to-from)/3600000)} ชั่วโมง`;
  await gmPut({bonus:{exp:e,drop:dr,from,to},notice:GMS.notice.concat([{id:uid(),s:txt,at:t,ttl:12000}]).slice(-12)});gmUI2('เปิดโบนัสแล้ว');return true}
 if(d.gmspawn){if(!isHost()||!MAP||MAP.arena||MAP.tower){gmUI2('ต้องเป็นโฮสต์ของแมพ และใช้ในลานประลอง/หอคอยไม่ได้');return true}
  if(d.gmspawn==='b'){if(BOSS){bossAt=now()-1;gmUI2('บอสจะเกิดในไม่กี่วินาที')}return true}
  if(d.gmspawn==='x'){if(MAP.id==='field'&&XMA){XBA=now()-1;gmUI2('มนุษย์หิมะยักษ์จะเกิดในไม่กี่วินาที (ถ้ายังไม่มีตัวอยู่)')}return true}
  const B=(MAP.bands||[]).flatMap(b=>b.t.map(e=>e[0])).filter(i=>UQT[i]);if(!B.length){gmUI2('แมพนี้ไม่มีมอนทั่วไป');return true}const m=spawnMob(B[Math.floor(R()*B.length)],cl(me.x+140,60,WS-60),cl(me.y-60,60,WS-60),-2);uniqMake(m);closeDlg();return true}
 if(d.gmgi){me.gi=!me.gi;netTick(true);gmUI2(me.gi?'ล่องหนแล้ว — คนอื่นมองไม่เห็นคุณ':'เลิกล่องหนแล้ว');return true}
 if(d.gmgift){const id=$('#gmGi').value,q=cl(+$('#gmGq').value|0,1,9999),z=cl(+$('#gmGz').value|0,0,1e8),to=$('#gmGto').value||'all',days=+$('#gmGd').value||7,P=gmOnline().find(p=>p.by===to);if(!IT[id]){gmUI2('เลือกไอเทม');return true}
  const g={id:uid(),to,n:to==='all'?'':(P?P.n:'ผู้เล่น'),it:[[id,q]],z,msg:clip(($('#gmGm').value||'').trim(),60),until:t+days*86400000,t};await gmPut({gifts:GMS.gifts.concat([g]).slice(-30)});gmUI2(`ส่งของขวัญถึง ${to==='all'?'ทุกคน':g.n} แล้ว`);return true}
 if(d.gmgdel){await gmPut({gifts:GMS.gifts.filter(g=>g.id!==d.gmgdel)});gmUI2('ลบแล้ว');return true}
 if(d.gmsan){const by=d.gmsan,P=gmOnline().find(p=>p.by===by),n=P?P.n:(GMS.sanc[by]?GMS.sanc[by].n:'?'),sanc=Object.assign({},GMS.sanc);for(const[k,s]of Object.entries(sanc))if(s.until<=t)delete sanc[k];
  if(d.k==='clear')delete sanc[by];else{const D={mute:[30,'mute'],kick:[10,'kick'],ban1:[1440,'ban'],ban7:[10080,'ban']}[d.k];if(!D)return true;sanc[by]={k:D[1],until:t+D[0]*60000,n}}
  await gmPut({sanc});if(dlgKind==='pmenu')playerUI(dlgPeer);else gmUI2(d.k==='clear'?'ยกเลิกโทษแล้ว':'ลงโทษแล้ว');return true}
 if(d.gmgo){const P=gmOnline().find(p=>p.by===d.gmgo);if(!P||!MAPS[P.mp]){gmUI2('ผู้เล่นไม่ได้อยู่ในแมพ');return true}closeDlg();gmFollow=P.by;if(!MAP||MAP.id!==P.mp){const M=MAPS[P.mp];warp(P.mp,M.arrive?M.arrive.x:WS/2,M.arrive?M.arrive.y:WS/2)}return true}
 return false}
const GMCK=['gmxm','gmperf','gmgpu','gmcvop','gmtab','gmsay','gmdel','gmpin','gmbon','gmspawn','gmgi','gmgift','gmgdel','gmsan','gmgo'];
function gmTabsH(){const tabs=[['say','📢 ประกาศ'],['ev','🎉 อีเวนต์'],['gift','🎁 แจกของ'],['pl','👥 ผู้เล่น'],['mod','🛡️ แบน']];return`<div class="crTabs">${tabs.map(([k,t])=>`<button data-gmtab="${k}" class="${gmTab===k?'on':''}">${t}</button>`).join('')}</div><button data-gmperf="1" style="width:100%;margin:2px 0 8px">📊 แถบวัดผล (เห็นเฉพาะคุณ): <b>${PERF?'เปิด':'ปิด'}</b></button>${PERF?`<button data-gmgpu="1" style="width:100%;margin:0 0 6px">🧪 ทดสอบการ์ดจอ (~35 วินาที, อยู่นิ่งๆ)</button><button data-gmcvop="1" style="width:100%;margin:0 0 8px">ผืนผ้าใบทึบ (alpha:false): <b>${CVOP?'เปิด':'ปิด'}</b> · รีโหลดเอง</button>`:''}`}
function gmPB(by){const s=GMS.sanc[by],act=s&&s.until>gmNow(),b=(k,l,c)=>`<button data-gmsan="${esc(by)}" data-k="${k}" ${c?`class="${c}"`:''} style="flex:1;min-width:30%">${l}</button>`;
 return`<p class="note" style="margin:8px 0 4px">🛠️ เจ้าของเกม · บัญชี ${esc(by.slice(0,8))}…${act?` · <b class="no">${s.k==='mute'?'ปิดแชทอยู่':s.k==='kick'?'ถูกเตะ':'ถูกแบน'}</b>`:''}</p><div style="display:flex;gap:4px;flex-wrap:wrap">${b('mute','ปิดแชท 30น.')}${b('kick','เตะ 10น.','warn')}${b('ban1','แบน 1วัน','warn')}${b('ban7','แบน 7วัน','warn')}${act?b('clear','ยกเลิกโทษ'):''}</div>`}

function uHitMod(m,dmg){const T=MT[m.t];if(!T||!(dmg>0)||!me)return dmg;const D=der(me);
 if(D.eb.prz){me.przN=(me.przN|0)+1;if(me.przN%6===0){const k=lastEK&&now()-lastEK.t<600?lastEK.k:1,d2=Math.round(dmg*(k<1?1/k:1)*1.25);if(d2>dmg)num(m.rx,m.ry-(T.h||40)-18,'🌈+'+(d2-dmg),'#ff9ad8',1.1);dmg=d2}}
 if(T.un){if(uShield(m)&&!(m._shT>now())){m._shT=now()+1600;addFx('txt',m.rx,m.ry-(T.h||40)-34,0,0,1100,{s:'โล่รุ้ง! ตีบริวารก่อน',c:'#e0b8ff'})}
  if(uAff(m)==='reflect'&&!me.dead){const r=Math.max(1,Math.round(dmg*.05));setTimeout(()=>{if(me&&!me.dead)hurtMe(r,T,m)},120)}}
 return dmg}
function uEgg(x){const ks=Object.keys(PETS),d=PETS[me.lud]?me.lud:ks[Math.floor(R()*ks.length)],ti=petMT(d);me.pet={d,n:clip(ti>=0?MT[ti].n:'สัตว์เลี้ยง',12),cl:250,hu:70,rb:1};me._eb=null;delItem(x,1);sfx('jlvl');toast('ไข่ฟักแล้ว! ได้สัตว์เลี้ยงสายรุ้ง');logAdd(`<span class="j">🌈 ฟักไข่สายรุ้ง: ${esc(me.pet.n)}</span>`);for(let i=0;i<12;i++)addFx('pt',me.x,me.y-30,(R()-.5)*200,-R()*200,800,{c:RBC[i%6]});renderBar();save(true)}

const npRing=ar=>ar>=10?15:ar>=9?12:ar>=8?11:ar>=7?10:0;
function drawPlayer(o,x,y,t,mine){if(o.skn&&SKN[o.skn]&&SKN[o.skn].wg&&WEV[o.ey])o.ey='';if(WEV[o.ey]&&!o.__w&&!o.dead&&!o.lfk){wingPlayer(o,x,y,t,()=>{o.__w=1;try{drawPlayer(o,x,y,t,mine)}finally{o.__w=0}},GFX>0&&(mine||(GFX>1&&!CROWD)));return}g.save();g.translate(x,y);h3Pose(o,t);if(o.__ln){g.translate(0,-24);g.rotate(o.__ln);g.translate(0,24)}if(o.x==null)o.x=x;o.__y=y;const nr=NORIM;NORIM=CROWD&&!mine?1:0;try{const hu=o.huT?t-o.huT:1e9;if(hu>=0&&hu<200&&!o.dead&&GFX>0&&!o.lfk){emiPush({k:'body',c:o.c,o});drawCharFlash(o,t,hu)}else drawChar(o.c,o,t)}finally{NORIM=nr}g.restore();deadWisp(o,x,y,t);if(o.pk&&!o.dead&&!o.lfk)pkDraw(o,x,y,t,mine);if(mine&&me.buffs.kyrie&&me.buffs.kyrie.until>t){g.strokeStyle=`rgba(190,235,255,${.55+.2*Math.sin(t/200)})`;g.lineWidth=2;g.fillStyle='rgba(190,235,255,.12)';g.beginPath();g.ellipse(x,y-28,26,36,0,0,7);g.fill();g.stroke()}
 const NPY=(o.__fy||0)+(o.dead?0:npRing(o.ar));label(o.name,x,y+18+NPY,o.gm?'#ff7a6a':mine?'#ffe38a':'#fff',12);if(mine)h3Pips(x,y+6+NPY,t);
 if(o.ss===1){for(let i=0;i<3;i++){const a=t/260+i*2.09;g.fillStyle='#ffe14a';g.font='14px sans-serif';g.textAlign='center';g.fillText('★',x+Math.cos(a)*14,y-62+Math.sin(a)*4)}}else if(o.ss===2){g.fillStyle='rgba(170,225,255,.45)';g.strokeStyle='rgba(235,250,255,.9)';g.lineWidth=1.5;g.beginPath();g.rect(x-17,y-60,34,60);g.fill();g.stroke()}else if(o.ss===3){for(let i=0;i<3;i++){const p2=((t/900)+i/3)%1;g.fillStyle=`rgba(120,230,90,${.8*(1-p2)})`;el(x+(i-1)*10,y-40-p2*24,3,3)}}
 if(o.ttl)label('«'+o.ttl+'»',x,y+39+NPY,'#ffd54a',10.5);if(o.gd){const yy=y+NPY+(o.ttl?13:0);label(o.gd.n,x+6,yy+41,'#bfffd0',11);const w=g.measureText(o.gd.n).width,ex=x+6-w/2-13;g.fillStyle=GEM[o.gd.e]||GEM[0];g.strokeStyle='rgba(10,15,30,.85)';g.lineWidth=2;g.beginPath();g.moveTo(ex,yy+31);g.lineTo(ex+9,yy+31);g.lineTo(ex+9,yy+37);g.lineTo(ex+4.5,yy+41);g.lineTo(ex,yy+37);g.closePath();g.stroke();g.fill()}
 const hp=cl(o.hp/o.mhp,0,1);g.fillStyle='rgba(20,20,30,.75)';g.fillRect(x-19,y+22+NPY,38,5);g.fillStyle=hp<.3?'#ff5a4a':'#5fe36a';g.fillRect(x-18,y+23+NPY,36*hp,3);
 if(o.castP!=null){g.fillStyle='rgba(20,20,30,.8)';g.fillRect(x-22,y-82,44,6);g.fillStyle='#ff9a3d';g.fillRect(x-21,y-81,42*o.castP,4)}
 if(o.shout&&t-o.shout.t<1000)label(o.shout.s,x,y-(baseOf(o.c)==='mg'?96:78)-(t-o.shout.t)/45,'#ffe14a',14);
 if(o.emo&&t-o.et<2800)emote(o.emo,x+22,y-(o.c==='mg'||o.c==='wz'?90:74),(t-o.et)/2800);
 else if(o.bub&&t-o.bt<5500)bubble(o.bub,x,y-(o.c==='mg'||o.c==='wz'?88:70))}
