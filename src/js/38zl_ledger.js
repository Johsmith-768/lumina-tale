/* ===== v0.9.9918 fair trading. Every trade and every sale between players is a record in the database: tlog/<id> {t,k,a,b,x}.
   Each side writes only its own half (a = who asked / the buyer, b = the other) and what it expects back; the rules (tools/mk_rules_v09918.py, tests/trade_rules_test.js) accept the second half only when both fit exactly.
   Both halves there = done, nobody can take it back. x = called off, possible only while one half is missing. So nothing is lost or doubled when a line drops: the save remembers the open business (me.tpn) and finishes it later.
   tday/<uid> counts zeny out / in and the number of trades over 24 hours; grow/<uid>/<character> shows the owner who rises too fast; ban/<uid> = until when (written by the owner's game, enforced by the rules).
   Without the bridge or before the rules are in place (TL.on===0) the old way stays, with the same limits counted in this browser. ===== */
const TRLV=20,TRCAP=5e6,TRNMAX=300,TRK='lumina-trday',TRDK='lumina-trdone',H24=864e5;
const TL={on:null,api:null,uid:'',day:{t:0,o:0,i:0,n:0},busy:new Set(),vs:{},rows:null,gr:null,q:'',tr:0,gt:0};
const tlOn=()=>TL.on===1,tzf=n=>(+n||0).toLocaleString();
try{const o=JSON.parse(localStorage.getItem(TRK)||'null');if(o)TL.day={t:+o.t||0,o:+o.o||0,i:+o.i||0,n:o.n|0}}catch(e){}
const tlFin=(()=>{let L=[];try{const a=JSON.parse(localStorage.getItem(TRDK)||'[]');if(Array.isArray(a))L=a.filter(x=>typeof x==='string')}catch(e){}return{has:i=>L.includes(i),add:i=>{L.push(i);L=L.slice(-80);try{localStorage.setItem(TRDK,JSON.stringify(L))}catch(e){}}}})();
const tlLive=()=>TL.day.t>Date.now()-H24?TL.day:{t:0,o:0,i:0,n:0};
const tlLeft=()=>{const d=tlLive();return{o:Math.max(0,TRCAP-d.o),i:Math.max(0,TRCAP-d.i)}};
/* why this trade or sale may not happen; '' = fine (o = I pay, i = I get) */
function tlWhy(o,i){if(!me)return'ทำไม่ได้';if((me.lv|0)<TRLV)return`แลกหรือซื้อขายกับผู้เล่นได้ตั้งแต่ Lv ${TRLV}`;const d=tlLive(),l=tlLeft();if((TL.on===null||(tlOn()&&SN.on===null))&&window.LuminaAuth)return'กำลังต่อสมุดซื้อขาย รอสักครู่แล้วลองใหม่';if(d.n>=TRNMAX)return'วันนี้แลกและซื้อขายครบจำนวนแล้ว';if(o>l.o)return`เกินเพดานจ่ายเงิน 24 ชั่วโมง เหลือจ่ายได้ ${tzf(l.o)} z`;if(i>l.i)return`เกินเพดานรับเงิน 24 ชั่วโมง เหลือรับได้ ${tzf(l.i)} z`;return''}
function tlCount(o,i){const d=tlLive();TL.day={t:d.t||Date.now(),o:d.o+o,i:d.i+i,n:d.n+1};try{localStorage.setItem(TRK,JSON.stringify(TL.day))}catch(e){}}
const tlSame=p=>(p.lg|0)===lgV(),tlOldT='เกมของอีกฝ่ายยังเป็นเวอร์ชันเก่า ให้ทั้งสองคนโหลดหน้าเกมใหม่ก่อน';
const tlNote=()=>{const l=tlLeft();return`<p class="kft">${tlOn()?'📒 มีบันทึกที่เซิร์ฟเวอร์ทุกครั้ง · ':''}24 ชั่วโมงนี้จ่ายได้อีก ${tzf(l.o)} z · รับได้อีก ${tzf(l.i)} z</p>`};
/* items travel as [id,q,refine,cards,extra slot]; the same clean-up for every way in */
function tlGive(L){let n=0;for(const a of Array.isArray(L)?L:[]){if(!Array.isArray(a)||!IT[a[0]]||IT[a[0]].nt)continue;const id=a[0],I=IT[id],q=cl(a[1]|0,1,9999);n++;if(stackable(id)){addItem(id,q);continue}const xs=a[4]===1&&I.sl==='weapon'&&(I.cs||0)<=2?1:0,c=(Array.isArray(a[3])?a[3]:[]).filter(c=>IT[c]&&IT[c].k==='card').slice(0,(I.cs||0)+xs);addItem(id,1,Object.assign({r:cl(a[2]|0,0,10),c},xs?{xs}:{},snX(a[5])))}return n}
const tlBack=L=>{for(const e of L||[]){if(!IT[e.id])continue;if(stackable(e.id))addItem(e.id,e.q);else addItem(e.id,1,Object.assign({r:e.r|0,c:e.c||[]},e.xs?{xs:1}:{},snX(e.sn)))}};
const tpnSan=a=>Array.isArray(a)?a.filter(p=>p&&typeof p.id==='string'&&(p.sd==='a'||p.sd==='b')&&Array.isArray(p.esc)).slice(0,12).map(p=>({id:p.id.slice(0,24),sd:p.sd,k:p.k==='v'?'v':'t',to:String(p.to||''),n:clip(String(p.n||'?'),16),o:String(p.o||'[]').slice(0,3000),w:String(p.w||'[]').slice(0,3000),z:cl(Math.floor(+p.z)||0,0,TRCAP),r:cl(Math.floor(+p.r)||0,0,TRCAP),esc:p.esc.filter(e=>e&&IT[e.id]).slice(0,10).map(e=>({id:e.id,q:cl(e.q|0,1,9999),r:cl(e.r|0,0,10),c:(Array.isArray(e.c)?e.c:[]).filter(c=>IT[c]).slice(0,4),xs:e.xs?1:0,...snX(e.sn)})),t:+p.t||0})):[];
/* start: does the database keep records here? */
async function tlInit(){if(TL.on!==null||TL.ini)return;TL.ini=1;const api=await guildP;if(!api||!api.last){TL.on=0;TL.ini=0;return}try{TL.uid=await api.id();const d=await api.get('tday/'+TL.uid);if(d)TL.day={t:+d.t||0,o:+d.o||0,i:+d.i||0,n:d.n|0};else TL.day={t:0,o:0,i:0,n:0};TL.api=api;TL.on=1}catch(e){if(/PERMISSION|denied|invalid_arg/i.test(String(e&&(e.code||e.message)||e))||(TL.tr=(TL.tr|0)+1)>8)TL.on=0}finally{TL.ini=0}}
/* write my half and the day count in one go; true = it is in the book */
async function tlHalf(P){const A=TL.api,U=TL.uid,mk=async()=>{const[v,d]=await Promise.all([A.get('tlog/'+P.id),A.get('tday/'+U)]);if(v&&(v[P.sd]||v.x))return null;const day=d||{t:0,o:0,i:0,n:0};return{v,day}};
 for(let k=0;k<3;k++){const c=await mk();if(!c)return;const old=!(c.day.t>A.now()-H24-(k===1?4000:k===2?-4000:0)),D=c.day,o=(old?0:D.o)+P.z,i=(old?0:D.i)+P.r,n=(old?0:D.n)+1;if(o>TRCAP||i>TRCAP||n>TRNMAX)return'cap';
  const u={['tlog/'+P.id+'/'+P.sd]:{u:U,to:P.to,n:clip(me.n,16)||'?',lv:cl(me.lv|0,1,300),o:P.o,w:P.w,z:P.z,r:P.r,t:'@now'},['tday/'+U]:{t:old?'@now':D.t,o,i,n,id:P.id,s:P.sd}};if(!c.v){u['tlog/'+P.id+'/t']='@now';u['tlog/'+P.id+'/k']=P.k}
  if(snOn()){const h=u['tlog/'+P.id+'/'+P.sd],S=snL(P.o);h.os=S.join('');h.ws=snL(P.w).join('');if(S.length)h.sn=Object.fromEntries(S.map((s,i)=>[i,s]));for(const s of S){u['uniq/'+s+'/l']=P.id;u['uniq/'+s+'/m']=null}}
  try{await A.upd(u);for(const s of snL(P.o))delete SN.st[s];TL.day={t:old?A.now():D.t,o,i,n};return}catch(e){if(!/PERMISSION|denied/i.test(String(e&&(e.code||e.message)||e)))throw e}}
 return'no'}
/* one open business: look, write, wait, finish. wait = ms until I call it off */
function tlOpen(P,wait,cb){me.tpn=tpnSan(me.tpn);me.tpn.push(P);save(true);return tlRun(P,wait,cb)}
async function tlRun(P,wait,cb){if(TL.busy.has(P.id))return;TL.busy.add(P.id);const own=me,A=TL.api,t0=now(),gone=()=>me!==own||KICKED||!tlOn();let v=null,off=null,wake=null,why='';
 const nap=ms=>new Promise(r=>{const t=setTimeout(r,ms);wake=()=>{clearTimeout(t);r()}});
 const end=(ok,msg)=>{const i=(me.tpn||[]).findIndex(x=>x.id===P.id);if(i<0||tlFin.has(P.id))return;me.tpn.splice(i,1);tlFin.add(P.id);SN.pr.clear();if(ok){let L=[];try{L=JSON.parse(v[P.sd==='a'?'b':'a'].o)}catch(e){}tlGive(L);me.z=Math.min(ZMAX,me.z+P.r)}else{tlBack(P.esc);me.z+=P.z}me._eb=null;renderBar();save(true);if(cb)cb(ok,msg);else{toast(ok?`การแลกกับ ${P.n} สำเร็จแล้ว ของเข้ากระเป๋าแล้ว`:`การแลกกับ ${P.n} ไม่สำเร็จ คืนของและเงินให้แล้ว`);logAdd(`<span class="${ok?'j':'no'}">${ok?'แลกหรือซื้อขายที่ค้างไว้สำเร็จ':'แลกหรือซื้อขายที่ค้างไว้ถูกยกเลิก คืนให้ครบแล้ว'} (${esc(P.n)})</span>`)}};
 try{for(let k=0;k<400&&!gone();k++){try{
   v=await A.get('tlog/'+P.id);if(gone())return;
   if(v&&v.a&&v.b){if(v[P.sd].u===TL.uid)end(true);else end(false,'บันทึกไม่ตรงกัน');return}
   if(v&&v.x){end(false,why||'อีกฝ่ายยกเลิก คืนให้ครบแล้ว');return}
   const late=P.abort||why||now()-t0>wait;
   if(!late&&!(v&&v[P.sd])){const r=await tlHalf(P);if(gone())return;if(r)why=r==='cap'?'เกินเพดาน 24 ชั่วโมง คืนให้ครบแล้ว':'เซิร์ฟเวอร์ไม่รับการแลกนี้ คืนให้ครบแล้ว';else if(!P.told){P.told=1;if(P.onHalf)P.onHalf()}if(!off)off=A.watch('tlog/'+P.id,()=>{if(wake)wake()},()=>{});continue}
   if(late){const u={['tlog/'+P.id+'/x']:{u:TL.uid,t:'@now'}};if(!v){u['tlog/'+P.id+'/t']='@now';u['tlog/'+P.id+'/k']=P.k}try{await A.upd(u);why=why||P.why||'อีกฝ่ายไม่ตอบ คืนให้ครบแล้ว'}catch(e){await nap(700)}continue}
  }catch(e){}await nap(v?2500:3000)}}
 finally{if(off)off();TL.busy.delete(P.id)}}
/* business left open by a closed page */
function tlResume(){if(!me||me.gm||!tlOn()||KICKED)return;me.tpn=me.tpn&&me.tpn._s?me.tpn:Object.defineProperty(tpnSan(me.tpn),'_s',{value:1});for(const P of [...me.tpn]){if(tlFin.has(P.id)){me.tpn.splice(me.tpn.indexOf(P),1);continue}if(!TL.busy.has(P.id))tlRun(P,0)}}
/* ---------- trade ---------- */
function tlTrade(){const pt=(others.get(TR.peer)||{p:{}}).p.tr||{},by=(others.get(TR.peer)||{}).by,T=TR,g=(pt.o||[]).filter(Array.isArray).map(a=>[a[0],a[1]|0,a[2]|0,(Array.isArray(a[3])?a[3]:[]).slice(0,4),a[4]?1:0,...(snOn()&&a[5]?[a[5]]:[])]);
 const P={id:TR.k,sd:TR.sd||'a',k:'t',to:by||'',n:trName(TR.peer),o:JSON.stringify(T.lockO||[]),w:JSON.stringify(g),z:T.z|0,r:pt.z|0,esc:T.esc,t:Date.now()};
 tlOpen(P,30000,(ok,msg)=>{T.esc=[];if(ok){T.s='done';T.end=now()+60000;if(TR===T&&dlgKind==='trade')closeDlg(true);toast('แลกของสำเร็จ!');sfx('refOk');logAdd(`<span class="j">แลกของกับ ${esc(P.n)} สำเร็จ</span>`)}else{T.s='cancel';T.end=now()+6000;if(TR===T&&dlgKind==='trade')closeDlg(true);toast(msg);logAdd(`<span class="no">แลกของกับ ${esc(P.n)} ไม่สำเร็จ คืนของให้แล้ว</span>`)}netTick(true)});T.P=P}
/* ---------- player shops ---------- */
function tlBuy(k,o,a,q,tot){const g=[a[1],q,a[3]|0,(Array.isArray(a[4])?a[4]:[]).slice(0,4),a[5]?1:0,...(snOn()&&a[7]?[a[7]]:[])],P={id:'v'+Date.now().toString(36)+uid().slice(0,8),sd:'a',k:'v',to:o.by||'',n:clip(String(o.p.n||'?'),14),o:'[]',w:JSON.stringify([g]),z:tot,r:0,esc:[],t:Date.now()},s=++vqS,u=String(a[0]);
 me.z-=tot;P.onHalf=()=>{vPush(VQ,[s,k.slice(0,6),u,q,tot,P.id]);netTick(true)};TL.vs[s]=P;P.p6=k.slice(0,6);sfx('ui');vendUI(k,'กำลังซื้อ…');
 tlOpen(P,20000,(ok,msg)=>{delete TL.vs[s];const nm=IT[g[0]].n;if(ok){sfx('pick');toast(`ซื้อ ${nm} x${q} แล้ว`);logAdd(`<span class="s">ซื้อ ${esc(nm)} x${q} จาก ${esc(P.n)} · ${tzf(tot)} z</span>`)}else toast('ซื้อไม่สำเร็จ คืนเงินแล้ว');if(dlgKind==='vendbuy'&&dlgVend===k)vendUI(k,ok?'ซื้อสำเร็จ!':msg==='อีกฝ่ายไม่ตอบ คืนให้ครบแล้ว'?'ร้านไม่ตอบ คืนเงินแล้ว':'ซื้อไม่สำเร็จ · คืนเงินแล้ว')})}
const vaNo=(sq,p6)=>{vPush(VA,[sq,p6,0]);netTick(true)};
/* the seller: read the buyer's half first (he has paid into the book), then put the goods in the book */
async function tlSell(p6,o,pr,r){const[sq,,u,q,tot,id]=r,own=me,A=TL.api;let v=null;if(typeof id!=='string'||!/^[a-z0-9]{8,24}$/i.test(id)||!tlOn()){vaNo(sq,p6);return}
 try{for(let i=0;i<4&&!v;i++){if(i)await new Promise(r=>setTimeout(r,600));try{v=await A.get('tlog/'+id)}catch(e){}}}catch(e){}
 if(me!==own||!me.vd){vaNo(sq,p6);return}
 const e=me.vd.it.find(e=>e.u===u),x=e&&invFind(u),h=v&&v.a,g=x&&[x.id,q,x.r|0,(x.c||[]).slice(0,4),x.xs?1:0,...snA(x)],w=x&&JSON.stringify([g]),y=tlWhy(0,tot);
 const ok=x&&h&&v.k==='v'&&!v.b&&!v.x&&h.u===o.by&&h.to===TL.uid&&h.z===tot&&h.r===0&&h.w===w&&h.o==='[]'&&!isEq(x)&&q>=1&&q<=e.q&&q<=x.q&&tot===q*e.pr&&(stackable(x.id)||q===1)&&!y;
 if(!ok){if(y)toast(y);vaNo(sq,p6);return}
 const nm=IT[x.id].n,bn=clip(String(pr.n||'?'),14),P={id,sd:'b',k:'v',to:o.by,n:bn,o:w,w:'[]',z:0,r:tot,esc:[{id:x.id,q,r:x.r|0,c:(x.c||[]).slice(),xs:x.xs?1:0,sn:x.sn}],t:Date.now()};
 delItem(x,q);e.q-=q;if(e.q<=0||!invFind(u))me.vd.it=me.vd.it.filter(z=>z!==e);
 tlOpen(P,15000,ok=>{if(ok){me.vdInc=(me.vdInc||0)+tot;cnt('vs');sfx('pick');toast(`ขาย ${nm} x${q} ได้ ${tzf(tot)} z`);logAdd(`<span class="s">ขาย ${esc(nm)} x${q} ให้ ${esc(bn)} ได้ ${tzf(tot)} z</span>`);save(true)}else{vaNo(sq,p6);toast('การขายไม่สำเร็จ ของกลับเข้ากระเป๋าแล้ว')}if(me.vd&&!me.vd.it.length)vendClose('ขายของหมดแล้ว ปิดร้านให้อัตโนมัติ');if(dlgKind==='vendme')vendMineUI()})}
/* the buyer without records: what came must be what was on the stall */
const vaFit=(a,P)=>JSON.stringify([a[3],a[4]|0,a[5]|0,(Array.isArray(a[6])?a[6]:[]).slice(0,4),a[7]?1:0])===P.sig;
/* ---------- growth: the newest numbers of my character, for the owner ---------- */
async function growTick(){if(!me||me.gm||!tlOn()||KICKED||now()<TL.gt||!/^[A-Z0-9]{6}$/.test(me.fid||''))return;TL.gt=now()+3e5;const own=me,p='grow/'+TL.uid+'/'+me.fid,N={n:clip(me.n,16)||'?',c:me.c,lv:cl(me.lv|0,1,300),z:Math.max(0,Math.floor(me.z))};
 try{const d=await TL.api.get(p);if(me!==own)return;if(!d){await TL.api.upd({[p]:Object.assign(N,{t:'@now',f:'@now',lv1:N.lv,lv0:N.lv,z0:N.z,t0:'@now',gl:0,gz:0})});return}
  const nw=d.t0<TL.api.now()-H24-5000,lv0=nw?d.lv:d.lv0,z0=nw?d.z:d.z0;if(!nw&&d.lv===N.lv&&d.z===N.z&&d.n===N.n)return;await TL.api.upd({[p]:Object.assign(N,{t:'@now',f:d.f,lv1:d.lv1,lv0,z0,t0:nw?'@now':d.t0,gl:Math.max(d.gl,N.lv-lv0),gz:Math.max(d.gz,N.z-z0)})})}catch(e){}}
/* what the owner should look at: levels per day matter late in the game, zeny any time */
const growBad=(g,f0)=>{const w=[];if((g.lv0>=60&&g.gl>=25)||(g.lv0>=90&&g.gl>=10))w.push('เลเวลขึ้นเร็วมาก');if(g.gz>=2e7)w.push('เงินเพิ่มเร็วมาก');if(g.lv1>=60&&g.f>f0+3*H24&&g.t-g.f<3*H24)w.push('เลเวลสูงตั้งแต่ครั้งแรกที่เห็น');return w};
/* ---------- owner: bans for the server ---------- */
let bnT=0;async function banSync(){if(!cloud.gm||!tlOn()||now()<bnT)return;bnT=now()+60000;if(!BAN.rdy||!gmWatch.rdy)return;const W={},t=Date.now();for(const id of BAN.keys())W[id]=4e15;for(const[id,s]of Object.entries(GMS.sanc||{}))if((s.k==='ban'||s.k==='kick')&&s.until>t&&!W[id])W[id]=s.until;
 try{const C=await TL.api.get('ban')||{},u={};for(const id in W)if(/^[^.#$\[\]\/]+$/.test(id)&&id!==TL.uid&&C[id]!==W[id])u['ban/'+id]=W[id];for(const id in C)if(!W[id])u['ban/'+id]=null;if(Object.keys(u).length)await TL.api.upd(u);TL.bn=Object.keys(W).length}catch(e){}}
/* ---------- owner: the book and the growth list ---------- */
const lgIt=s=>{let L=[];try{L=JSON.parse(s)}catch(e){}return(Array.isArray(L)?L:[]).filter(a=>Array.isArray(a)&&IT[a[0]]).map(a=>`${esc(inm({id:a[0],q:1,r:a[2]|0,c:Array.isArray(a[3])?a[3]:[]}))} x${a[1]|0}`)},lgSide=h=>[...lgIt(h.o),...(h.z?[tzf(h.z)+' z']:[])].join(', ')||'ไม่ให้อะไร';
const lgWhen=t=>new Date(t).toLocaleString(LANG==='en'?'en-GB':'th-TH',{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'});
const lgBan=(u,n)=>u&&u!==TL.uid?BAN.has(u)?`<small class="no">แบนแล้ว · ${esc(n)}</small>`:`<button class="warn" data-ban="${esc(u)}" data-bn="${esc(n)}">แบน ${esc(n)}</button>`:'';
function ledgUI(msg){if(!cloud.gm)return;let h=(msg?`<p class="gold">${esc(msg)}</p>`:'')+gmTabsH();
 if(!tlOn())h+='<p class="note">ยังไม่เปิดใช้ ต้องวางกฎ Firebase ชุดใหม่ก่อน และเปิดเกมจากเว็บ GitHub</p>';
 else if(!TL.rows){h+='<p class="note">กำลังเปิดสมุด…</p>';TL.api.last('tlog','t',200).then(v=>{TL.rows=Object.entries(v||{}).sort((a,b)=>b[1].t-a[1].t);if(gmTab==='log'&&dlgKind==='gmt')ledgUI()},()=>{TL.rows=[];if(gmTab==='log'&&dlgKind==='gmt')ledgUI('เปิดสมุดไม่ได้ ลองใหม่อีกครั้ง')})}
 else{const q=TL.q.trim().toLowerCase(),R=TL.rows.filter(([id,v])=>!q||id.toLowerCase().includes(q)||['a','b'].some(s=>v[s]&&(String(v[s].n).toLowerCase().includes(q)||v[s].u===TL.q||lgIt(v[s].o).join(' ').toLowerCase().includes(q))));
  h+=`<input id="lgQ" class="kin" maxlength="24" autocomplete="off" placeholder="ค้นชื่อผู้เล่นหรือของ" value="${esc(TL.q)}"><p class="note" style="margin:6px 0">ล่าสุด 200 รายการ · พบ ${R.length}</p><div id="lgL">`+(R.slice(0,60).map(([id,v])=>{const S=['a','b'].map(k=>v[k]).filter(Boolean),dn=v.a&&v.b;return`<div class="lgr${dn?'':' x'}"><small>${v.k==='v'?'🏪 ซื้อจากร้าน':'🤝 แลกของ'} · ${lgWhen(v.t)} · ${dn?'สำเร็จ':v.x?'ยกเลิก':'ค้างอยู่'}</small>${S.map(s=>`<p><b>${esc(s.n)}</b> Lv ${s.lv|0} ให้ ${lgSide(s)}</p>`).join('')}<div class="ia">${S.map(s=>lgBan(s.u,s.n)).join('')}</div></div>`}).join('')||'<p class="note">ยังไม่มีรายการ</p>')+'</div>'+`<div class="ia" style="margin-top:8px"><button data-lgre="1">โหลดใหม่</button><button data-lgclr="1">ลบรายการเก่ากว่า 60 วัน</button></div>`}
 openDlg('🛠️ เครื่องมือเจ้าของเกม',h,null,'gmt')}
function growUI(msg){if(!cloud.gm)return;let h=(msg?`<p class="gold">${esc(msg)}</p>`:'')+gmTabsH();
 if(!tlOn())h+='<p class="note">ยังไม่เปิดใช้ ต้องวางกฎ Firebase ชุดใหม่ก่อน และเปิดเกมจากเว็บ GitHub</p>';
 else if(!TL.gr){h+='<p class="note">กำลังโหลด…</p>';TL.api.get('grow').then(v=>{const L=[];for(const u in v||{})for(const f in v[u])L.push(Object.assign({u},v[u][f]));const f0=Math.min(...L.map(g=>g.f));for(const g of L)g.w=growBad(g,f0);TL.gr=L.sort((a,b)=>b.w.length-a.w.length||b.gz-a.gz||b.gl-a.gl);if(gmTab==='grow'&&dlgKind==='gmt')growUI()},()=>{TL.gr=[];if(gmTab==='grow'&&dlgKind==='gmt')growUI('โหลดไม่ได้ ลองใหม่อีกครั้ง')})}
 else{const b=TL.gr.filter(g=>g.w.length).length;h+=`<p class="note" style="margin:0 0 6px">ตัวละคร ${TL.gr.length} ตัว · น่าสงสัย ${b} · ตัวเลขคือที่เพิ่มมากสุดใน 1 วัน ใช้ดูประกอบก่อนแบน เพราะขายของได้เยอะก็ขึ้นได้</p>`+(TL.gr.slice(0,60).map(g=>`<div class="lgr${g.w.length?' w':''}"><p><b>${esc(g.n)}</b> · ${esc((CLS[g.c]||CLS.nv).n)} Lv ${g.lv|0} · ${tzf(g.z)} z</p><small>เลเวลขึ้นมากสุด +${g.gl|0} · เงินเพิ่มมากสุด +${tzf(g.gz)} z · เห็นครั้งแรก Lv ${g.lv1|0} (${lgWhen(g.f)})</small>${g.w.length?`<p class="no">⚠️ ${g.w.map(esc).join(' · ')}</p>`:''}<div class="ia">${lgBan(g.u,g.n)}</div></div>`).join('')||'<p class="note">ยังไม่มีข้อมูล</p>')+'<div class="ia" style="margin-top:8px"><button data-grre="1">โหลดใหม่</button></div>'}
 openDlg('🛠️ เครื่องมือเจ้าของเกม',h,null,'gmt')}
$('#dB').addEventListener('click',async e=>{const b=e.target.closest&&e.target.closest('button');if(!b||!me||dlgKind!=='gmt'||!cloud.gm)return;const d=b.dataset;if(d.lgre){TL.rows=null;ledgUI()}else if(d.grre){TL.gr=null;growUI()}
 else if(d.lgclr){if(!b.dataset.arm){b.dataset.arm=1;b.textContent='แตะอีกครั้งเพื่อลบ';return}try{const v=await TL.api.first('tlog','t',300,Date.now()-60*H24),u={};for(const k in v||{})u['tlog/'+k]=null;const n=Object.keys(u).length;if(n)await TL.api.upd(u);TL.rows=null;ledgUI(n?`ลบแล้ว ${n} รายการ`:'ไม่มีรายการเก่ากว่า 60 วัน')}catch(x){ledgUI('ลบไม่ได้ ลองใหม่อีกครั้ง')}}});
$('#dB').addEventListener('change',e=>{if(e.target.id==='lgQ'&&dlgKind==='gmt'){TL.q=e.target.value;ledgUI()}});
document.head.insertAdjacentHTML('beforeend','<style>.lgr{border:1px solid #cfd9ee;border-radius:10px;padding:7px 9px;margin:0 0 6px;background:#fff}.lgr p{margin:3px 0 0;overflow-wrap:anywhere}.lgr small{color:#5a6684}.lgr.x{opacity:.65}.lgr.w{border-color:#e08a2a;background:#fff8ec}.lgr .ia{gap:6px;flex-wrap:wrap;margin-top:5px}.lgr .ia:empty{display:none}.lgr .ia button{font-size:12px;padding:4px 10px}</style>');
/* account deletion: my growth numbers go, the day count goes when it is over; finished records stay as proof for the other side */
async function tlWipe(){if(TL.on===null)await tlInit();if(!tlOn())return;await TL.api.upd({['grow/'+TL.uid]:null});if(!(TL.day.t>Date.now()-H24))await TL.api.upd({['tday/'+TL.uid]:null}).catch(()=>{})}
setInterval(()=>{if(!me)return;if(TL.on===null){tlInit();return}if(!tlOn())return;tlResume();growTick();banSync()},2000);
