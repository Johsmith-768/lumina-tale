
/* ===== v0.9.2: system mailbox — gifts from the owner + system mails (me.ml), claim into the bag ===== */
const MLCSS=`<style>.mlR{display:flex;gap:10px;align-items:center;padding:10px;border-radius:12px;background:#fff;border:2px solid #e4e9f6;margin:6px 0;cursor:pointer}.mlR.got{opacity:.55}.mlI{position:relative;width:42px;height:42px;flex:none;border-radius:50%;background:#eef3ff;display:grid;place-items:center;font-size:22px}.mlI i{position:absolute;top:0;right:0;width:11px;height:11px;border-radius:50%;background:#ff4a5a;border:2px solid #fff}
.mlT{font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.mlA{display:flex;gap:6px;flex-wrap:wrap;margin-top:4px}.mlA span{display:inline-flex;align-items:center;gap:2px;font-size:12px;background:#f4f1e8;border-radius:8px;padding:1px 6px 1px 2px}.mlA img{width:22px;height:22px}.mlG{font-size:12px;color:#8a93a8;white-space:nowrap}
.mlBig{display:flex;gap:10px;flex-wrap:wrap;margin:8px 0}.mlBig div{width:84px;text-align:center;font-size:12px;background:#fff;border:2px solid #e4e9f6;border-radius:12px;padding:6px 4px}.mlBig img{width:44px;height:44px;display:block;margin:0 auto}
.mlBox{background:#fff;border:2px solid #e4e9f6;border-radius:12px;padding:12px;margin:8px 0;line-height:1.6;white-space:pre-wrap;overflow-wrap:anywhere}#mlI{cursor:pointer;pointer-events:auto;background:rgba(40,70,160,.92);border:1px solid #9fc0ff}</style>`;
const ML_KEEP=30*864e5;let mlSel='',MLN=-1;
function mlTime(t){if(!t)return'';const d=gmNow()-t;if(d<6e4)return'เมื่อสักครู่';if(d<36e5)return Math.floor(d/6e4)+' นาทีที่แล้ว';if(d<864e5)return Math.floor(d/36e5)+' ชั่วโมงที่แล้ว';return Math.floor(d/864e5)+' วันก่อน'}
function mlExp(e){if(!e)return'';const d=e-gmNow();if(d<=0)return'หมดอายุแล้ว';return d<864e5?'หมดอายุใน '+Math.max(1,Math.ceil(d/36e5))+' ชั่วโมง':'หมดอายุใน '+Math.ceil(d/864e5)+' วัน'}
/* add a system mail (used by events, rewards …). id is unique per character */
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
function mailBar(force){if(!me)return;if(mailBar.me!==me){mailBar.me=me;MLN=-1}try{xmMail()}catch(e){}let n=0;try{n=mlNew()}catch(e){}const sd=document.getElementById('side');if(!sd)return;let e=document.getElementById('mlI');
 if(!e){e=document.createElement('div');e.id='mlI';e.className='chip';e.onclick=ev=>{ev.stopPropagation();mlSel='';mailUI()};sd.insertBefore(e,document.getElementById('pchip'))}
 e.hidden=!n;if(n)setH(e,`📬 จดหมายใหม่ ${n}`);for(const c of document.querySelectorAll('[data-act=mail] .mlc')){c.hidden=!n;c.textContent=n}if(MLN>=0&&n>MLN)toast(`📬 มีจดหมายใหม่ ${n} ฉบับ`);else if(MLN<0&&n&&!force)toast(`📬 มีจดหมายใหม่ ${n} ฉบับ · กดที่ป้ายใต้แผนที่เพื่อเปิด`);MLN=n}
setInterval(()=>{try{if(me&&!me.dead)mailBar()}catch(e){}},2000);
/* Christmas: one welcome mail per event season */
function xmMail(){if(!XMA||!me)return;const d=new Date(),y=d.getMonth()===0?d.getFullYear()-1:d.getFullYear();
 mailAdd({id:'xm'+y,ic:'🎄',t:'อีเวนต์คริสต์มาสมาแล้ว!',s:'โฮ่ โฮ่ โฮ่! ช่วงนี้มอนทุกตัวดรอปถุงเท้าคริสต์มาส เก็บไปแลกหมวกซานต้า ชุดเรนเดียร์ และปีกเกล็ดหิมะกับซานต้าลูมินาที่ด่านพักได้เลย มนุษย์หิมะยักษ์ก็โผล่ที่ทุ่งลูมินาเป็นระยะ ช่วยกันตีจะได้กระดิ่งทองคำ · ของขวัญต้อนรับเล็ก ๆ จากซานต้า 🎁',it:[['xsock',20],['xcane',3]],exp:new Date(y+1,0,8).getTime()})}
