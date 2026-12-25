/* ===== v0.9.9919 serial numbers. A valuable piece of gear (+7 and up, with a card, or from a boss) has a number LT + 6 letters in x.sn and one owner at the server: uniq/<number> {u,i,r,n,f,fu,l,m}.
   u = owner account, i = item, n = how many times it changed hands, l = the trade it is locked in, m = the market place it lies on. The rules (tools/mk_rules_v09919.py, tests/market_rules_test.js) let a number move only with a finished trade or sale,
   so a copied save cannot give the same piece away twice. New numbers: 100 a day for each account. SN.on: 1 = in use, 0 = not here (no bridge / older rules). ===== */
const SN={on:null,st:{},pr:new Map(),t:0,busy:0,full:0},SNR=/^LT[A-Z0-9]{6}$/;
const snOn=()=>SN.on===1,snT=s=>'LT-'+s.slice(2),lgV=()=>tlOn()?snOn()?2:1:0;
const snVal=x=>{const I=x&&IT[x.id];return!!I&&I.k==='eq'&&!I.nt&&((x.r|0)>=7||(Array.isArray(x.c)&&x.c.length>0)||rar(x.id)==='boss')};
const snA=x=>snOn()&&x.sn?[x.sn]:[],snX=s=>typeof s==='string'&&SNR.test(s)?{sn:s}:{},snL=j=>{try{return JSON.parse(j).map(a=>a[5]).filter(s=>typeof s==='string'&&SNR.test(s))}catch(e){return[]}};
async function snInit(){if(SN.on!==null||SN.ini||TL.on===null)return;if(!tlOn()){SN.on=0;return}SN.ini=1;try{await TL.api.get('uniq/LT000000');SN.on=1;NPCL.mkt[2]='ฝากขายไว้กับฉันสิ ไม่ต้องเฝ้าร้านเอง'}catch(e){if(/PERMISSION|denied|invalid_arg/i.test(String(e&&(e.code||e.message)||e))||(SN.tr=(SN.tr|0)+1)>8)SN.on=0}finally{SN.ini=0}}
/* may this piece leave my hands? '' = yes */
function snWhy(x){if(!snOn()||(!snVal(x)&&!x.sn))return'';if(!x.sn)return SN.full>now()?'วันนี้ออกเลขประจำตัวครบ 100 ชิ้นแล้ว ลองใหม่พรุ่งนี้':'กำลังออกเลขประจำตัวให้ของชิ้นนี้ รอสักครู่แล้วลองใหม่';const s=SN.st[x.sn];return s==='ok'?'':s==='bad'?'เลขของชิ้นนี้เป็นของคนอื่นหรือซ้ำกัน แลกหรือขายไม่ได้':'กำลังตรวจเลขประจำตัว รอสักครู่แล้วลองใหม่'}
const snAll=()=>[...me.inv,...STOR.inv],snKeep=x=>{if(me.inv.includes(x)){save(true);return true}if(STOR.inv.includes(x)){storSave();return true}return false};
/* one small job at a time: give numbers, look at numbers that came in */
async function snTick(){if(!me||me.gm||!snOn()||KICKED||SN.busy||now()<SN.t)return;SN.t=now()+900;const A=TL.api,U=TL.uid,own=me,L=snAll();
 const seen=new Set();for(const x of L)if(x.sn){if(seen.has(x.sn)&&SN.st[x.sn]!=='bad'){SN.st[x.sn]='bad'}seen.add(x.sn)}
 const q=L.find(x=>x.sn&&!SN.st[x.sn])||(SN.full>now()?null:L.find(x=>!x.sn&&snVal(x)));if(!q)return;SN.busy=1;
 try{if(q.sn){const s=q.sn,v=await A.get('uniq/'+s);if(me!==own)return;if(!v||v.i!==q.id){delete q.sn;snKeep(q);return}if(v.u===U){SN.st[s]='ok';return}
   if((me.tpn||[]).length||(me.mkp||[]).length&&!v.l)return;try{await A.upd({['uniq/'+s+'/u']:U,['uniq/'+s+'/n']:(v.n|0)+1,['uniq/'+s+'/r']:cl(q.r|0,0,10),['uniq/'+s+'/l']:null,['uniq/'+s+'/m']:null});SN.st[s]='ok'}catch(e){if(/PERMISSION|denied/i.test(String(e&&(e.code||e.message)||e)))SN.st[s]='bad'}return}
  const d=await A.get('uday/'+U),live=d&&d.t>A.now()-H24,n=(live?d.n|0:0)+1;if(n>100){SN.full=now()+36e5;return}const s='LT'+Array.from({length:6},()=>'0123456789ABCDEFGHJKLMNPQRSTUVWXYZ'[Math.random()*34|0]).join('');
  await A.upd({['uniq/'+s]:{u:U,i:q.id,r:cl(q.r|0,0,10),n:0,f:'@now',fu:U},['uday/'+U]:{t:live?d.t:'@now',n,s}});if(me!==own)return;if(!q.sn&&snAll().includes(q)){q.sn=s;SN.st[s]='ok';snKeep(q)}}
 catch(e){SN.t=now()+5000}finally{SN.busy=0}}
/* a piece somebody else shows me: a = [id,q,r,c,xs,sn]; 'ok' | 'bad' | 'wait' */
function snPeer(a,by,cb){if(!snOn())return'ok';const s=a[5],need=snVal({id:a[0],r:a[2]|0,c:a[3]});if(!s)return need?'bad':'ok';if(typeof s!=='string'||!SNR.test(s)||!by)return'bad';const k=s+by+a[0],c=SN.pr.get(k);if(c&&(c.r==='wait'||now()-c.t<8000)){if(c.r==='wait'&&cb)c.cb.push(cb);return c.r}
 const E={r:'wait',t:now(),cb:cb?[cb]:[]};SN.pr.set(k,E);if(SN.pr.size>300)SN.pr.delete(SN.pr.keys().next().value);TL.api.get('uniq/'+s).then(v=>{E.r=v&&v.u===by&&v.i===a[0]?'ok':'bad';E.n=v?v.n|0:0},()=>{SN.pr.delete(k);E.r='bad'}).then(()=>{E.t=now();for(const f of E.cb)try{f()}catch(e){}});return'wait'}
/* everything he offers: worst answer counts; the same number twice is a copy */
function snOffer(L,by,cb){if(!snOn())return'ok';const S=(L||[]).map(a=>a&&a[5]).filter(Boolean);if(new Set(S).size!==S.length)return'bad';let r='ok';for(const a of L||[]){const q=snPeer(a,by,cb);if(q==='bad')return'bad';if(q==='wait')r='wait'}return r}
const snTag=r=>r==='ok'?'<small class="sno">🔖 ✓ มีเลขประจำตัว</small>':r==='wait'?'<small>🔖 กำลังตรวจ…</small>':'<small class="no">⚠️ ไม่มีเลข หรือเลขไม่ตรง</small>';
const snRow=x=>{if(!snOn()||(!x.sn&&!(x.u&&snVal(x))))return'';const s=x.sn&&SN.st[x.sn];return`<div class="snr">🔖 ${x.sn?`<b>${snT(x.sn)}</b> <span class="${s==='bad'?'no':'sno'}">${s==='ok'?'✓ ของแท้ เจ้าของคือคุณ':s==='bad'?'⚠️ เลขซ้ำหรือเป็นของคนอื่น':x.u?'กำลังตรวจ…':''}</span>`:'กำลังออกเลขประจำตัว…'}</div>`};
document.head.insertAdjacentHTML('beforeend','<style>.snr{margin:6px 0 2px;padding:5px 9px;border-radius:9px;background:#eef6f0;color:#35506a;font-size:12.5px}.sno{color:#1f7a45}</style>');
setInterval(()=>{if(!me)return;if(SN.on===null)snInit();else snTick()},1000);
