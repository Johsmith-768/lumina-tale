/* ===== v0.9.45 skill combos (c:0..c:3): one button casts up to 4 skills in order · not allowed in the arena ===== */
let CMB=null,CMBin=0,cbEd=0;const CBIC=['⚡','🔥','💥','🛡','✨','🌀','⚔️','🌙'];
function cbN(){if(!me)return[];if(!Array.isArray(me.cmb))me.cmb=[];me.cmb=me.cmb.slice(0,4);while(me.cmb.length<4)me.cmb.push(null);me.cmb=me.cmb.map(c=>c&&typeof c==='object'&&Array.isArray(c.s)?{n:String(c.n||'คอมโบ').slice(0,12),ic:CBIC.includes(c.ic)?c.ic:'⚡',s:c.s.filter(id=>SKL[id]&&!SKL[id].pas).slice(0,4)}:null);return me.cmb}
const isCB=h=>typeof h==='string'&&/^c:[0-3]$/.test(h)&&!!(me&&Array.isArray(me.cmb)&&me.cmb[+h[2]]&&me.cmb[+h[2]].s.length);
const cbName=h=>{const c=me.cmb[+h[2]];return c?c.n:''};
function cbDots(i){const C=me.cmb[i];if(!C)return'';const run=CMB&&CMB.i===i;return C.s.map((x,j)=>`<span class="${run?(j<CMB.k?(CMB.st[j]===2?'x':'d'):j===CMB.k?'c':''):''}"></span>`).join('')}
function cbSlot(k,h,key){const i=+h[2],C=me.cmb[i];return`<button class="sq cb${CMB&&CMB.i===i?' run':''}" data-slot="${k}" data-cb="${i}" aria-label="${esc(C.n)}">${key}<span class="bai">${C.ic}</span><small>${esc(C.n.slice(0,6))}</small><span class="dots">${cbDots(i)}</span></button>`}
const cbTip=h=>{const C=me.cmb[+h[2]];return`<b>${C.ic} ${esc(C.n)}</b><br><small>${C.s.map(id=>esc(SKL[id].n)).join(' › ')}</small><br><small>แตะเพื่อร่าย · แตะซ้ำเพื่อยกเลิก · ลากไปวางช่องอื่นเพื่อย้าย</small>`};
function cbStop(msg){if(!CMB)return;CMB=null;if(msg)toast(msg);cbHud()}
function cbRun(i){if(!me)return;cbN();const C=me.cmb[i];if(!C||!C.s.length){cbUI(i);return}if(MAP&&MAP.arena){toast('ใช้คอมโบในลานประลองไม่ได้');return}if(me.lfk){toast('ขณะขับจักรกลใช้คอมโบไม่ได้');return}if(me.dead)return;if(CMB&&CMB.i===i){cbStop('ยกเลิกคอมโบ');return}
 CMB={i,k:0,tw:0,nx:0,at0:me.at||0,st:C.s.map(()=>0)};cbHud()}
function cbTick(t){if(!CMB||!me)return;const C=me.cmb[CMB.i];if(!C||me.dead||me.lfk||(MAP&&MAP.arena)){cbStop('');return}if(stunned(t)){cbStop('คอมโบหยุด: โดนควบคุม');return}
 if(CMB.k>=C.s.length){CMB.done=CMB.done||t;if(t-CMB.done>800){CMB=null;cbHud()}return}
 if(CMB.at0&&!mobs.has(CMB.at0)&&C.s.slice(CMB.k).some(id=>SKL[id]&&SKL[id].tg==='mob')){cbStop('คอมโบหยุด: เป้าหมายล้มแล้ว');return}
 if(me.cast||me.pend||t<me.acd||t<CMB.nx)return;
 const id=C.s[CMB.k],s=SKL[id],l=L(me,id),skip=()=>{CMB.st[CMB.k]=2;CMB.k++;CMB.tw=0;cbHud()};
 if(!s||!l||me.sp<SV(s.sp,l)){skip();return}
 if(s.tg==='mob'&&!(me.at&&mobs.has(me.at))&&!nearestMob(450)){cbStop('คอมโบหยุด: ไม่มีมอนสเตอร์ใกล้ ๆ');return}
 if(!CMB.tw)CMB.tw=t;if(t-CMB.tw>1500){skip();return}
 const a0=me.acd,sp0=me.sp;CMB.nx=t+300;CMBin=1;try{useSk(id)}finally{CMBin=0}
 if(me.pend===id||(me.cast&&me.cast.id===id)||me.acd!==a0||me.sp<sp0){CMB.st[CMB.k]=1;CMB.k++;CMB.tw=0;CMB.nx=0;if(!CMB.at0&&me.at)CMB.at0=me.at;cbHud()}}
function cbHud(){for(const b of document.querySelectorAll('#bar [data-cb]')){const i=+b.dataset.cb;b.classList.toggle('run',!!(CMB&&CMB.i===i));const d=b.querySelector('.dots');if(d)d.innerHTML=cbDots(i)}
 let P=document.getElementById('cbPop');if(!CMB){if(P)P.hidden=true;return}const C=me.cmb[CMB.i];if(!C)return;if(!P){const h=document.getElementById('hud');if(!h)return;h.insertAdjacentHTML('beforeend','<div id="cbPop" hidden></div>');P=document.getElementById('cbPop')}
 P.hidden=false;P.innerHTML=`<b>${C.ic} ${esc(C.n)}</b> `+C.s.map((id,j)=>`<span class="${j<CMB.k?(CMB.st[j]===2?'sx':'s1'):j===CMB.k?'s2':'s0'}">${esc(SKL[id].n)}${j<CMB.k?(CMB.st[j]===2?' ✕':' ✓'):''}</span>`).join(' › ')}
function cbGroup(hot){cbN();let r='';me.cmb.forEach((C,i)=>{if(!C||!C.s.length)return;const h='c:'+i,k=hot.indexOf(h);r+=`<div class="skr${skSel===h?' sel':''}" data-sksel="${h}"><span class="sktl cbt">${C.ic}</span><div class="tx"><b>${esc(C.n)}</b>${k>=0?`<span class="hk">ช่อง ${k%9+1}${k>=9?' · หน้า 2':''}</span>`:''}<small>${C.s.map(id=>esc(SKL[id].n)).join(' › ')}</small></div><button class="skup" data-cbe="${i}" aria-label="แก้คอมโบ">✏️</button></div>`});
 const fr=me.cmb.findIndex(c=>!c||!c.s.length);return`<div class="skg"><h5>⚡ คอมโบ <small style="font-weight:400;opacity:.75">กดปุ่มเดียวร่ายหลายสกิล · ใช้ในลานประลองไม่ได้</small></h5>${r}${fr>=0?`<button class="big" data-cbe="${fr}" style="width:100%;min-height:36px;font-size:13px;background:linear-gradient(#d6c6ff,#8a6ae8);color:#fff;border-color:#5a3ad0">＋ สร้างคอมโบใหม่</button>`:''}</div>`}
function cbBind(){for(const b of document.querySelectorAll('#dB [data-cbe]'))b.onclick=e=>{e.stopPropagation();cbUI(+b.dataset.cbe)}}
function cbUI(i){if(!me)return;cbN();if(i!=null)cbEd=i;const ix=cbEd;let C=me.cmb[ix];if(!C)C=me.cmb[ix]={n:'คอมโบ '+(ix+1),ic:CBIC[ix]||'⚡',s:[]};
 const tile=(id,extra)=>{const s=SKL[id],l=Math.max(1,L(me,id));return`<div class="cbs c-${skCat(id)}" ${extra}><b>${esc(s.n)}</b><small>${SV(s.sp,l)} SP</small></div>`};
 const own=Object.keys(SKL).filter(id=>!SKL[id].pas&&L(me,id)>0),sp=C.s.reduce((a,id)=>a+SV(SKL[id].sp,Math.max(1,L(me,id))),0),tm=C.s.reduce((a,id)=>a+Math.max(SKL[id].acd||500,SV(SKL[id].cast||0,Math.max(1,L(me,id)))),0);
 const tabs=me.cmb.map((c,j)=>`<button data-cbt="${j}" class="cbtab${j===ix?' on':''}">${c&&c.s.length?`${c.ic} ${esc(c.n)}`:'＋ ว่าง'}</button>`).join('');
 const seq=C.s.map((id,j)=>`<div class="cbq"><i>${j+1}</i>${tile(id,'')}<div class="cbqb">${j?`<button data-cbl="${j}" aria-label="เลื่อนไปก่อน">◀</button>`:''}<button data-cbx="${j}" aria-label="เอาออก">✕</button></div></div>`).join('<span class="cbar">›</span>')+(C.s.length<4?`${C.s.length?'<span class="cbar">›</span>':''}<div class="cbq add">＋</div>`:'');
 openDlg('⚡ คอมโบ',`<div class="cbw"><div class="cbtabs">${tabs}</div><div class="cbed"><div class="cbnm"><span class="cbic">${C.ic}</span><input id="cbName" maxlength="12" value="${esc(C.n)}"></div><div class="cbicons">${CBIC.map(x=>`<button data-cbi="${x}" class="${x===C.ic?'on':''}">${x}</button>`).join('')}</div>
 <div class="cbseq">${seq}</div><div class="cbsum">${C.s.length?`รวม <b>${sp} SP</b> · ใช้เวลาประมาณ <b>${(tm/1000).toFixed(1)} วิ</b>`:'ยังไม่มีสกิล · แตะสกิลด้านล่างเพื่อเพิ่ม'}</div></div>
 <h5 class="cbh">แตะสกิลเพื่อเพิ่มต่อท้าย (สูงสุด 4)</h5><div class="cbgrid">${own.map(id=>tile(id,`data-cba="${id}"`)).join('')||'<p>ยังไม่มีสกิลที่เรียนแล้ว</p>'}</div>
 <p class="cbnote">ร่ายตามคูลดาวน์และ SP จริง · SP ไม่พอหรือติดคูลดาวน์จะข้ามไปสกิลถัดไป · โดนมึน ตาย หรือเป้าล้ม คอมโบหยุด · แตะปุ่มซ้ำเพื่อยกเลิก · ใช้ในลานประลองไม่ได้</p>
 <div class="cbbtn"><button data-cbback="1">◀ กลับหน้าสกิล</button><button data-cbdel="1">ลบคอมโบ</button><button data-cbsave="1" class="p">💾 บันทึก แล้ววางลงช่อง</button></div></div>`,null,'cb');
 const q=x=>document.querySelectorAll('#dB '+x),sv=()=>{const v=(document.getElementById('cbName')||{}).value;if(v!=null&&C)C.n=String(v).trim().slice(0,12)||('คอมโบ '+(ix+1))};
 q('[data-cbt]').forEach(b=>b.onclick=()=>{sv();cbUI(+b.dataset.cbt)});q('[data-cbi]').forEach(b=>b.onclick=()=>{sv();C.ic=b.dataset.cbi;cbUI()});
 q('[data-cba]').forEach(b=>b.onclick=()=>{sv();if(C.s.length>=4){toast('ใส่ได้สูงสุด 4 สกิล');return}C.s.push(b.dataset.cba);cbUI()});
 q('[data-cbx]').forEach(b=>b.onclick=()=>{sv();C.s.splice(+b.dataset.cbx,1);cbUI()});q('[data-cbl]').forEach(b=>b.onclick=()=>{sv();const j=+b.dataset.cbl;[C.s[j-1],C.s[j]]=[C.s[j],C.s[j-1]];cbUI()});
 q('[data-cbback]').forEach(b=>b.onclick=()=>{sv();save();skillUI()});
 q('[data-cbdel]').forEach(b=>b.onclick=()=>{me.cmb[ix]=null;me.hot=hotNorm(me.hot).map(h=>h==='c:'+ix?'':h);if(CMB&&CMB.i===ix)CMB=null;renderBar();save();toast('ลบคอมโบแล้ว');skillUI()});
 q('[data-cbsave]').forEach(b=>b.onclick=()=>{sv();if(!C.s.length){toast('ใส่สกิลอย่างน้อย 1 อย่างก่อน');return}const h='c:'+ix;me.hot=hotNorm(me.hot);if(!me.hot.includes(h)&&!hotAdd(h))toast('แถบสกิลเต็ม · วางเองได้จากหน้าสกิล');renderBar();save();toast(`บันทึก ${C.n} แล้ว`);skillUI()})}
