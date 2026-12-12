/* ===== v0.9.2: system mailbox — gifts from the owner + system mails (me.ml), claim into the bag ===== */
const MLCSS=`<style>.mlR{display:flex;gap:10px;align-items:center;padding:10px;border-radius:12px;background:#fff;border:2px solid #e4e9f6;margin:6px 0;cursor:pointer}.mlR.got{opacity:.55}.mlI{position:relative;width:42px;height:42px;flex:none;border-radius:50%;background:#eef3ff;display:grid;place-items:center;font-size:22px}.mlI i{position:absolute;top:0;right:0;width:11px;height:11px;border-radius:50%;background:#ff4a5a;border:2px solid #fff}
.mlT{font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.mlA{display:flex;gap:6px;flex-wrap:wrap;margin-top:4px}.mlA span{display:inline-flex;align-items:center;gap:2px;font-size:12px;background:#f4f1e8;border-radius:8px;padding:1px 6px 1px 2px}.mlA img{width:22px;height:22px}.mlG{font-size:12px;color:#8a93a8;white-space:nowrap}
.mlBig{display:flex;gap:10px;flex-wrap:wrap;margin:8px 0}.mlBig div{width:84px;text-align:center;font-size:12px;background:#fff;border:2px solid #e4e9f6;border-radius:12px;padding:6px 4px}.mlBig img{width:44px;height:44px;display:block;margin:0 auto}
.mlBox{background:#fff;border:2px solid #e4e9f6;border-radius:12px;padding:12px;margin:8px 0;line-height:1.6;white-space:pre-wrap;overflow-wrap:anywhere}#mlI{cursor:pointer;pointer-events:auto;background:rgba(40,70,160,.92);border:1px solid #9fc0ff}</style>`;
const ML_KEEP=30*864e5;let mlSel='',MLN=-1;
function mlTime(t){if(!t)return'';const d=gmNow()-t;if(d<6e4)return'เมื่อสักครู่';if(d<36e5)return Math.floor(d/6e4)+' นาทีที่แล้ว';if(d<864e5)return Math.floor(d/36e5)+' ชั่วโมงที่แล้ว';return Math.floor(d/864e5)+' วันก่อน'}
function mlExp(e){if(!e)return'';const d=e-gmNow();if(d<=0)return'หมดอายุแล้ว';return d<864e5?'หมดอายุใน '+Math.max(1,Math.ceil(d/36e5))+' ชั่วโมง':'หมดอายุใน '+Math.ceil(d/864e5)+' วัน'}
/* add a system mail (used by events, rewards …). id is unique per character */

/* ===== v0.9.17: New Year 2027 — login calendar (20 Dec – 7 Jan, 14 login days), firework wings, title, firecrackers, EXP x2 ticket, EXP-curve mail ===== */
WNG.fwk={au:'255,205,130',n:'ปีกพลุปีใหม่',fl:(t,mv)=>Math.sin(t/(mv?150:330))*(mv?.4:.28),
 draw(t,far){
  wBird(t,(k,x,y,a,len,i)=>{g.save();g.translate(x,y);g.rotate(a+1.5708);const L=len*(1+.04*Math.sin(t/300+i));
   const c0=k==='p'?(far?'#4a3ab8':'#6a56f0'):k==='s'?(far?'#6a3aa8':'#9a50e0'):(far?'#3a3090':'#5040c0'),c1=far?'#221a60':'#2c2280';
   wFeather(L,k==='p'?10:k==='s'?9:7,c0,c1,k==='c'?c0:'#ffd36a','rgba(255,215,120,.55)');
   if(k==='p'&&i%2===0){g.fillStyle='rgba(255,240,200,.95)';g.beginPath();g.arc(0,-L*.55,1.3,0,7);g.fill()}g.restore()});
  for(let i=0;i<7;i++){const a=i*1.7+.4,r=14+((i*37)%26),x=Math.cos(a)*r*.9+14,y=-Math.abs(Math.sin(a))*r-8,tw=.5+.5*Math.sin(t/140+i*2);g.fillStyle=`rgba(255,${200+i*7},${150+i*10},${.35+.6*tw})`;g.beginPath();g.arc(x,y,1+tw*1.3,0,7);g.fill()}
  for(const[bx,by,off,rgb]of[[46,-58,0,'255,210,90'],[30,-80,.5,'255,120,190'],[58,-30,.25,'120,220,255']]){const p=((t/1885)+off)%1;if(p>.8)continue;const q=p/.8,R0=4+q*16,al=(1-q)*.95;g.save();g.translate(bx,by);g.globalCompositeOperation='lighter';
   for(let k2=0;k2<10;k2++){const a=k2/10*6.283;g.strokeStyle=`rgba(${rgb},${al})`;g.lineWidth=1.6;g.beginPath();g.moveTo(Math.cos(a)*R0*.45,Math.sin(a)*R0*.45);g.lineTo(Math.cos(a)*R0,Math.sin(a)*R0);g.stroke();
    g.fillStyle=`rgba(255,255,235,${al})`;g.beginPath();g.arc(Math.cos(a)*R0,Math.sin(a)*R0,1.2,0,7);g.fill()}
   g.fillStyle=`rgba(255,250,220,${al*.9})`;g.beginPath();g.arc(0,0,2.2*(1-q)+.5,0,7);g.fill();g.restore()}}};
WEV.wn='fwk';if(!EVS.includes('wn'))EVS.push('wn');
Object.assign(IT,{
 wfw:{n:'ปีกพลุปีใหม่',k:'eq',sl:'eye',ic:'pwing',ev:'wn',c:'#ffd36a',dex:2,agi:1,cs:0,w:20,s:1000,uq:1,nt:1,d:'รางวัลปฏิทินปีใหม่ 2027 · ปีกขนนกยามค่ำคืน ปลายขนสีทอง มีพลุเล็ก ๆ แตกที่ปลายปีก · ผูกกับตัวละคร'},
 nyfw:{n:'ประทัดปีใหม่',k:'use',ic:'xm',xi:'nyfw',c:'#e5484d',w:0,b:0,s:1,d:'จุดพลุเหนือหัว ทุกคนรอบตัวเห็นด้วย 🎆'},
 nyexp:{n:'บัตร EXP x2 (1 ชม.)',k:'use',ic:'xm',xi:'nyxp',c:'#ffd36a',w:0,b:0,s:1,d:'ใช้แล้วได้ EXP และ Job EXP สองเท่า 1 ชั่วโมง (นับเวลาจริง ใช้ซ้ำแล้วเวลาต่อกัน)'}});
const NYR=[['red',20],['z',5000],['nyfw',5],['orange',10],['nyfw',5,'ฉายา'],['blue',10],['z',10000],['nyfw',10],['nyexp',1],['smithc',2],['orange',20],['z',20000],['nyexp',1],['wfw',1]];
const NYIC={red:'🧪',orange:'🧪',blue:'🫧',z:'💰',nyfw:'🧨',nyexp:'⭐',smithc:'🛡️',wfw:'🎆'};
function nyOn(){if(window.__nyForce==null){try{if(localStorage.getItem('lumina-nyprev')==='1'&&me&&me.gm)window.__nyForce=1}catch(e){}}if(window.__nyForce!=null)return!!window.__nyForce;const d=new Date(gmNow()),m=d.getMonth(),day=d.getDate();return(m===11&&day>=20)||(m===0&&day<=7)}
function nySeason(){const d=new Date(gmNow());return d.getMonth()===11?d.getFullYear()+1:d.getFullYear()}
function nyToday(){const d=new Date(gmNow());return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()}
function nySt(){const y=nySeason();if(!me.nyc||me.nyc.y!==y)me.nyc={y,n:0,d:''};return me.nyc}
const nyCan=()=>!!me&&!me.gm&&nyOn()&&nySt().n<14&&nySt().d!==nyToday();
function nyRwTxt(r){return r[0]==='z'?r[1].toLocaleString()+'z':IT[r[0]].n+(r[1]>1?' x'+r[1]:'')}
function nyClaim(){if(!nyCan())return;const S=nySt(),r=NYR[S.n],day=S.n+1;
 if(r[0]==='z')me.z+=r[1];else if(!addItem(r[0],r[1])){toast('กระเป๋าหนักเกินไป ลองเก็บของก่อนแล้วกดรับใหม่');return}
 S.n=day;S.d=nyToday();cnt('nyd');sfx('mvp');pushFx('nyfw',me.x,me.y,0,0,(Math.random()*1e6)|0);
 logAdd(`<span class="j">🎆 ปฏิทินปีใหม่ วันที่ ${day}: ได้ ${esc(nyRwTxt(r))}</span>`);if(day===5)toast('ปลดล็อกฉายา "ผู้ต้อนรับปี 2027"! ตั้งได้ที่ ☰ → ความสำเร็จ');if(day===14)toast('ได้ปีกพลุปีใหม่! ใส่ได้ที่ช่องตา 🎆');
 achCheck();save(true);renderBar();nyUI()}
function nyUI(){if(!me)return;const on=nyOn(),S=nySt(),can=nyCan(),y=S.y;
 const cells=NYR.map((r,i)=>{const d=i+1,got=d<=S.n,today=can&&d===S.n+1,big=d===5||d===10,last=d===14;
  return`<div style="position:relative;border-radius:10px;padding:5px 2px 4px;text-align:center;background:${last?'linear-gradient(160deg,#5b3bd6,#c04ad0)':big?'linear-gradient(160deg,#9a6a12,#d8a43a)':'#f7f1e4'};color:${last||big?'#fff':'#3a2c14'};border:${today?'2.5px solid #ff9a1a':'1px solid rgba(160,120,40,.3)'};${today?'box-shadow:0 0 0 3px rgba(255,170,40,.25);':''}${last?'grid-column:span 2;':''}${got?'opacity:.5;':''}">
  <div style="font-size:10px;font-weight:600;color:${last||big?'#fff3c8':'#a0742a'}">วัน ${d}</div><div style="font-size:${last?26:19}px;line-height:1.2">${r[2]?'🏷️':NYIC[r[0]]||'🎁'}</div><div style="font-size:9.5px;line-height:1.15">${esc(r[2]?'ฉายา + '+nyRwTxt(r):nyRwTxt(r))}</div>${got?'<div style="position:absolute;right:3px;top:1px;color:#1f9a3e;font-size:13px;font-weight:700">✓</div>':''}</div>`}).join('');
 const st=!on?'อีเวนต์เปิด 20 ธ.ค. – 7 ม.ค.':S.n>=14?'รับครบ 14 วันแล้ว สวัสดีปีใหม่! 🎉':can?`วันนี้: <b>${esc(NYR[S.n][2]?'ฉายา "ผู้ต้อนรับปี 2027"':nyRwTxt(NYR[S.n]))}</b>`:'รับของวันนี้แล้ว พรุ่งนี้มาใหม่นะ';
 openDlg(`🎆 ปฏิทินปีใหม่ ${y}`,`<p class="note" style="margin:0 0 8px">ล็อกอินครบ 14 วันรับ <b>ปีกพลุปีใหม่</b> · วันที่ 5 ได้ฉายา · วันที่ 10 ได้ผลึกช่างตี (กันตีบวกแตก) · นับวันที่เข้าเกม ขาดได้ 5 วันก็ยังได้ครบ</p>
 <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:5px">${cells}</div>
 <div style="margin-top:10px;display:flex;gap:8px;align-items:center"><div style="flex:1;font-size:12px">รับแล้ว <b class="gold">${S.n}/14</b> วัน · ${st}</div><button class="big" data-nyc="1" ${can?'':'disabled'} style="flex:none;width:auto;padding:0 16px">รับรางวัล</button></div>`,null,'ny')}
function nyBar(){if(!me)return;const sd=document.getElementById('side');if(!sd)return;let e=document.getElementById('nyI');const on=nyOn()&&!me.gm;
 if(!on){if(e)e.remove()}else{if(!e){e=document.createElement('div');e.id='nyI';e.className='chip';e.onclick=ev=>{ev.stopPropagation();nyUI()};sd.insertBefore(e,document.getElementById('mlI')||sd.firstChild)}
  const can=nyCan(),h=`🎆 ปีใหม่ ${nySt().n}/14${can?' <b style="background:#ff4a5a;color:#fff;border-radius:9px;padding:0 6px;font-size:11px">รับได้</b>':''}`;if(e.innerHTML!==h)e.innerHTML=h;
  if(can&&!nyBar.told){nyBar.told=1;sys('🎆 ปฏิทินปีใหม่: วันนี้รับรางวัลได้แล้ว กดปุ่ม 🎆 ด้านข้าง')}}
 let x=document.getElementById('xpI');const left=(+me.xpbU||0)-Date.now();
 if(left>0){if(!x){x=document.createElement('div');x.id='xpI';x.className='chip';sd.insertBefore(x,document.getElementById('mlI')||sd.firstChild)}const h=`⭐ EXP x2 · ${Math.ceil(left/60000)} นาที`;if(x.textContent!==h)x.textContent=h}else if(x)x.remove();
 if(me.lv>20&&!me.gm&&!(me.cn&&me.cn.m915)){me.cn=me.cn||{};me.cn.m915=1;mailAdd({id:'exp0915',ic:'📈',t:'ปรับสูตร EXP ใหม่ (v0.9.15)',s:'ตั้งแต่ Lv 20 ขึ้นไป หลอด EXP ยาวขึ้นตามลำดับ เพื่อให้การเก็บเลเวลช่วงปลายมีความหมายมากขึ้น เลเวลและ EXP ที่มีอยู่ไม่หายไปไหน แค่เปอร์เซ็นต์จะดูลดลง · ตีมอนที่เลเวลใกล้ตัวได้ EXP เต็ม ต่ำกว่าตัวเองเกิน 10 เลเวลจะได้น้อยลง · ขอบคุณที่เล่นด้วยกันนะ รับของชดเชยเล็ก ๆ ด้านล่างได้เลย',it:[['nyexp',2],['smithc',1]],exp:Date.now()+30*86400000})}}
function nyUse(x,id){if(id==='nyfw'){delItem(x,1);pushFx('nyfw',me.x,me.y,0,0,(Math.random()*1e6)|0);cnt('nyf')}
 else{delItem(x,1);me.xpbU=Math.max(Date.now(),+me.xpbU||0)+3600000;sfx('buff');toast(`EXP x2 ถึงอีก ${Math.ceil((me.xpbU-Date.now())/60000)} นาที`)}
 save(true);renderBar();nyBar()}
function nyBurst(x,y,seed){const rnd=wSR((seed|0)%2147483646+1),P=['255,210,90','255,120,190','120,220,255','190,140,255','255,160,80','150,255,170'];
 for(let i=0;i<3;i++){const dx=(rnd()-.5)*260,dy=-230-rnd()*170,rgb=P[(rnd()*P.length)|0],at=now()+i*280;
  bfq.push({at,fn:()=>{const X=x+dx,Y=y+dy;VFX('shards',X,Y,0,0,1500,{r:90,n:28,rgb,sz:4,grav:.4,lift:0});VFX('motes',X,Y,0,0,1500,{r:75,n:16,shape:'spark',rgb,up:20});VFX('flash',X,Y,0,0,200,{rgb,a:.04});if(me&&dist(me.x,me.y,x,y)<900)sfxAt('buff',X,Y,.6)}})}}

function mailAdd(m){if(!me)return false;me.ml=Array.isArray(me.ml)?me.ml:[];if(me.ml.some(x=>x.id===m.id))return false;me.ml.push({id:String(m.id),ic:m.ic||'✉️',t:clip(String(m.t||''),40),s:clip(String(m.s||''),300),it:(m.it||[]).filter(e=>IT[e[0]]).slice(0,5),z:m.z|0,at:m.at||gmNow(),exp:m.exp||0,got:0});me.ml=me.ml.slice(-50);save(true);mailBar(true);return true}
function mailList(){if(!me)return[];const t=gmNow(),L=[];me.gc=Array.isArray(me.gc)?me.gc:[];
 if(typeof GMS!=='undefined'&&cloud.uid)for(const g of GMS.gifts){if(g.to!=='all'&&g.to!==cloud.uid)continue;const got=me.gc.includes(g.id);if(g.until&&t>g.until&&!got)continue;if(got&&t-(g.t||0)>ML_KEEP)continue;
  L.push({id:'g:'+g.id,gid:g.id,ic:'🎁',from:'เจ้าของเกม',t:g.msg||'ของขวัญจากเจ้าของเกม',s:g.msg||'ของขวัญจากเจ้าของเกม ขอให้สนุกกับการผจญภัยนะ!',it:g.it,z:g.z|0,at:g.t||0,exp:g.until||0,got:got?1:0})}
 for(const m of Array.isArray(me.ml)?me.ml:[]){if(m.exp&&t>m.exp&&!m.got)continue;if(m.got&&t-(m.at||0)>ML_KEEP)continue;L.push(Object.assign({from:'ระบบ'},m,{id:'m:'+m.id,mid:m.id}))}
 return L.sort((a,b)=>(b.at||0)-(a.at||0))}
const mlHas=m=>(m.it&&m.it.length)||m.z>0;
const mlNew=()=>mailList().filter(m=>!m.got).length;
function mailClaim(id,quiet){const m=mailList().find(x=>x.id===id);if(!m||m.got)return false;
 if(m.gid&&me.gm){if(!quiet)toast('ตัวละคร GM รับของขวัญไม่ได้ (ใช้ตัวละครปกติ)');return false}
 const add=(m.it||[]).reduce((a,[id2,q])=>a+(IT[id2]?IT[id2].w*q:0),0);if(add>0&&weight(me)+add>der(me).maxw){if(!quiet)toast('กระเป๋าหนักเกินไป ขายหรือฝากของก่อนแล้วค่อยรับ');return false}
 if(m.gid){me.gc.push(m.gid);me.gc=me.gc.slice(-200)}else{const x=me.ml.find(y=>y.id===m.mid);if(!x||x.got)return false;x.got=1}
 for(const[id2,q]of m.it||[])addItem(id2,q);if(m.z)me.z+=m.z;const L=(m.it||[]).map(([id2,q])=>`${IT[id2].n} x${q}`).concat(m.z?[`${m.z.toLocaleString()} z`]:[]);
 if(L.length)logAdd(`<span class="j">📬 รับของจากจดหมาย "${esc(m.t)}" — ${esc(L.join(' · '))}</span>`);if(!quiet){sfx('jlvl');toast(L.length?'ได้รับ '+L.join(' · '):'อ่านแล้ว')}renderBar();save(true);return true}
function mailRow(m){return`<div class="mlR${m.got?' got':''}" data-mlo="${esc(m.id)}"><div class="mlI">${m.ic}${m.got?'':'<i></i>'}</div><div style="min-width:0;flex:1"><div class="mlT">${esc(m.t)}</div><small>${esc(m.from)} · ${mlTime(m.at)}${!m.got&&m.exp?' · <span class="no">'+mlExp(m.exp)+'</span>':''}</small>${mlHas(m)?`<div class="mlA">${(m.it||[]).map(([id,q])=>`<span><img src="${iconURL(id)}" alt="">${q>1?'x'+q:''}</span>`).join('')}${m.z?`<span>💰 ${m.z.toLocaleString()}</span>`:''}</div>`:''}</div>${m.got?`<span class="mlG">${mlHas(m)?'รับแล้ว':'อ่านแล้ว'}</span>`:`<button class="crB" data-mlc="${esc(m.id)}">${mlHas(m)?'รับ':'อ่าน'}</button>`}</div>`}
function mailUI(msg){if(!me)return;const L=mailList(),n=L.filter(m=>!m.got).length;let h=MLCSS+(msg?`<p class="gold">${esc(msg)}</p>`:'');
 if(mlSel){const m=L.find(x=>x.id===mlSel);if(m){h+=`<p style="margin:0"><b style="font-size:18px">${m.ic} ${esc(m.t)}</b><br><small>จาก <b>${esc(m.from)}</b> · ${mlTime(m.at)}${!m.got&&m.exp?' · <span class="no">'+mlExp(m.exp)+'</span>':''}</small></p><div class="mlBox">${esc(m.s)}</div>`+
   (mlHas(m)?`<p style="margin:10px 0 0"><b>ของที่แนบมา</b></p><div class="mlBig">${(m.it||[]).map(([id,q])=>`<div><img src="${iconURL(id)}" alt="">${esc(IT[id].n)}<br><b>x${q}</b></div>`).join('')}${m.z?`<div><span style="font-size:30px;line-height:44px">💰</span>เงิน<br><b>${m.z.toLocaleString()} z</b></div>`:''}</div>`:'')+
   `<div class="ia" style="gap:6px">${m.got?'':`<button class="pri" style="flex:2" data-mlc="${esc(m.id)}">${mlHas(m)?'📥 รับของเข้ากระเป๋า':'✔ อ่านแล้ว'}</button>`}<button style="flex:1" data-mlb="1">← กลับ</button></div>`+
   (mlHas(m)&&!m.got?`<p class="note">น้ำหนักกระเป๋าตอนนี้ ${weight(me).toLocaleString()}/${der(me).maxw.toLocaleString()}${m.gid&&me.gm?' · ตัวละคร GM รับของขวัญไม่ได้':''}</p>`:'');openDlg('📬 อ่านจดหมาย',h,null,'mail');return}mlSel=''}
 const nc=L.filter(m=>!m.got&&mlHas(m)).length;
 h+=(nc>1?`<div class="ia" style="margin:4px 0"><button class="pri" style="flex:1" data-mlall="1">📥 รับของทั้งหมด (${nc})</button></div>`:'')+(L.length?L.map(mailRow).join(''):'<p class="note" style="text-align:center;margin:24px 0">ยังไม่มีจดหมาย</p>')+
  `<p class="note">ของขวัญจากเจ้าของเกมและรางวัลต่าง ๆ จะส่งมาที่นี่ · ต้องกดรับก่อนหมดอายุ · จดหมายที่รับแล้วจะหายไปเองหลัง 30 วัน</p>`;
 openDlg(`📬 กล่องจดหมาย${n?' · ใหม่ '+n:''}`,h,null,'mail')}
function mailClick(d){if(d.mlo){mlSel=d.mlo;mailUI();return true}if(d.mlc){const ok=mailClaim(d.mlc);if(ok&&mlSel)mlSel='';mailUI();mailBar();return true}if(d.mlb){mlSel='';mailUI();return true}
 if(d.mlall){let k=0,f=0;for(const m of mailList())if(!m.got&&mlHas(m)){if(mailClaim(m.id,true))k++;else f++}sfx('jlvl');mailUI(`รับของแล้ว ${k} ฉบับ`+(f?` · รับไม่ได้ ${f} ฉบับ (กระเป๋าหนักหรือเป็นตัวละคร GM)`:''));mailBar();return true}return false}
/* HUD chip under the minimap: only while there is unread mail */
function mailBar(force){if(!me)return;try{nyBar()}catch(e){}if(mailBar.me!==me){mailBar.me=me;MLN=-1}try{xmMail()}catch(e){}let n=0;try{n=mlNew()}catch(e){}const sd=document.getElementById('side');if(!sd)return;let e=document.getElementById('mlI');
 if(!e){e=document.createElement('div');e.id='mlI';e.className='chip';e.onclick=ev=>{ev.stopPropagation();mlSel='';mailUI()};sd.insertBefore(e,document.getElementById('pchip'))}
 e.hidden=!n;if(n)setH(e,`📬 จดหมายใหม่ ${n}`);for(const c of document.querySelectorAll('[data-act=mail] .mlc')){c.hidden=!n;c.textContent=n}if(MLN>=0&&n>MLN)toast(`📬 มีจดหมายใหม่ ${n} ฉบับ`);else if(MLN<0&&n&&!force)toast(`📬 มีจดหมายใหม่ ${n} ฉบับ · กดที่ป้ายใต้แผนที่เพื่อเปิด`);MLN=n}
setInterval(()=>{try{if(me&&!me.dead)mailBar()}catch(e){}},2000);
/* Christmas: one welcome mail per event season */
function xmMail(){if(!XMA||!me)return;const d=new Date(),y=d.getMonth()===0?d.getFullYear()-1:d.getFullYear();
 mailAdd({id:'xm'+y,ic:'🎄',t:'อีเวนต์คริสต์มาสมาแล้ว!',s:'โฮ่ โฮ่ โฮ่! ช่วงนี้มอนทุกตัวดรอปถุงเท้าคริสต์มาส เก็บไปแลกหมวกซานต้า ชุดเรนเดียร์ และปีกเกล็ดหิมะกับซานต้าลูมินาที่ด่านพักได้เลย มนุษย์หิมะยักษ์ก็โผล่ที่ทุ่งลูมินาเป็นระยะ ช่วยกันตีจะได้กระดิ่งทองคำ · ของขวัญต้อนรับเล็ก ๆ จากซานต้า 🎁',it:[['xsock',20],['xcane',3]],exp:new Date(y+1,0,8).getTime()})}

const WFP={fwk:[150,330,.4,.28],seraph:[150,330,.42,.3],dragon:[200,460,.36,.24],luna:[110,260,.06,.06],astral:[220,480,.2,.14],phoenix:[150,330,.42,.3],prism:[150,330,.42,.3],frost:[150,330,.4,.28]};
