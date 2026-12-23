/* ---------- HUD ---------- */
/* ---------- bottom bar: one row (menu, target, 2 pages x 9 hotkeys) ---------- */
const HOTN=18;
function hotNorm(a){const r=new Array(HOTN).fill('');(Array.isArray(a)?a:[]).slice(0,HOTN).forEach((h,i)=>{r[i]=typeof h==='string'?h:''});return r}
const hotOk=h=>!!h&&(h.startsWith('i:')?!!(IT[h.slice(2)]&&IT[h.slice(2)].k==='use'):!!(SKL[h]&&!SKL[h].pas));
function hotAdd(h){me.hot=hotNorm(me.hot);if(me.hot.includes(h))return true;let i=me.hot.findIndex((x,k)=>!x&&Math.floor(k/9)===(me.hpg|0)&&k%9<8);if(i<0)i=me.hot.findIndex((x,k)=>!x&&k%9<8);if(i<0)return false;me.hot[i]=h;return true}
function hotToggle(h){me.hot=hotNorm(me.hot);const i=me.hot.indexOf(h);if(i>=0){me.hot[i]='';return true}return hotAdd(h)}
const abbr=id=>{const w=SKL[id].n.replace(/[.'!]/g,'').split(/[\s-]+/).filter(Boolean);return w.length===1?w[0].slice(0,5):w.map(x=>x[0].toUpperCase()).join('').slice(0,3)};
let barSup=0;
/* ===== v0.9.43 basic-action hotkeys (a:atk/pick/tgt/sit/lf) · skill colours · 8-slot bar · mech skills on slots 1-3 ===== */
const BAC={atk:{n:'โจมตี',ic:'⚔️',d:'ตีเป้าหมาย หรือมอนที่ใกล้ที่สุด · กดซ้ำเพื่อหยุด'},pick:{n:'เก็บของ',ic:'🎒',d:'เก็บของชิ้นที่ใกล้ที่สุด · กดค้างแล้วปล่อยเพื่อเก็บทั้งหมดรอบตัว'},tgt:{n:'เป้า',ic:'🎯',d:'สลับไปเป้าหมายถัดไป · กดค้างแล้วปล่อยเพื่อล็อกเป้า'},sit:{n:'นั่ง',ic:'🪑',d:'นั่งพักฟื้น HP/SP เร็วขึ้น · กดซ้ำเพื่อลุก'},lf:{n:'เรียกหุ่น',ic:'🌙',d:'เรียกจักรกลจันทรา · กดค้างแล้วปล่อยเพื่อเปิดหน้าต่างจักรกล'}};
const isBA=h=>typeof h==='string'&&h.startsWith('a:')&&!!BAC[h.slice(2)];let lfBarOn=null;
function skCat(id){const s=SKL[id];if(!s)return'sup';if(skTyp(s)==='atk')return'atk';let d='';try{d=s.n+' '+s.d(1)}catch(e){d=s.n}if(/^(ฟื้น HP|ฮีล)/.test(d.replace(s.n+' ','')))return'sup';if(/(รอบตัว|ฟัน|ระเบิด|ทุบ|หมุน|ยิง|โผล่|รัศมี).{0,24}\d+%/.test(d)&&!/ATK \+|ตีเร็ว/.test(d))return'atk';return/ลดดาเมจ|ดาเมจลดลง|บล็อก|Block|อมตะ|DEF|โล่|สะท้อน|ป้องกัน|กันดาเมจ|หลบ|FLEE|ซ่อน|เกราะ/.test(d)?'def':'sup'}
const SKCM={atk:'⚔',sup:'✚',def:'🛡'};
function baDo(a,long){if(!me||me.dead)return;if(a==='lf'){if(long)lfUI();else lfQuick();return}if(me.lfk&&a!=='tgt'){toast('ขณะขับจักรกล ใช้ปุ่มสกิลจักรกล');return}
 if(a==='atk'){if(isCaster()){meleeOn();return}const cur=me.at&&mobs.get(me.at);if(cur&&!me.pend&&(me.melee||me._baA)){me.at=0;me.melee=0;me._baA=0;me.tx=me.x;me.ty=me.y;toast('หยุดโจมตี');return}const m=cur||nearestMob(360);if(!m){toast('ไม่มีมอนสเตอร์ใกล้ ๆ');return}me.at=m.id;me._baA=1;me.pend='';me.npc=null;me.pick=0;me.sit=false;hudT=0;return}
 if(a==='pick'){if(long)sweepStart();else pickNearest();return}
 if(a==='tgt'){if(long){if(!me.at){cycleTarget();if(!me.at)return}me.lk=me.lk?0:1;toast(me.lk?'🔒 ล็อกเป้าแล้ว':'ปลดล็อกเป้าแล้ว')}else cycleTarget();return}
 if(a==='sit')toggleSit()}
function lfQuick(){const S=lfS();if(!S)return;if(me.lfk){toast('กำลังขับจักรกลอยู่');return}const own=LFK.filter(k=>S.own[k]);if(!own.length){lfUI();return}const w=lfWhy();if(w){toast(w);return}if(own.length===1){lfCall(own[0]);return}
 let P=document.getElementById('lfPick');if(P)P.remove();const B=document.querySelector('#bar [data-ba="lf"]'),rc=B?B.getBoundingClientRect():{left:innerWidth/2,top:innerHeight-80,width:0};
 document.body.insertAdjacentHTML('beforeend',`<div id="lfPick" style="position:fixed;z-index:30;bottom:${innerHeight-rc.top+8}px;left:${Math.max(6,Math.min(innerWidth-246,rc.left+rc.width/2-120))}px;display:flex;gap:6px;background:rgba(14,12,34,.92);border:1px solid rgba(255,230,160,.5);border-radius:14px;padding:6px">${own.map(k=>{const x=lfWhyK(k);return`<button data-lfq="${k}" ${x?'disabled':''} style="width:54px;height:62px;border-radius:10px;border:2px solid ${x?'#555':LFD[k].hx};background:radial-gradient(#2a2438,#0c0b14);color:#fff;padding:0;opacity:${x?.45:1}"><canvas width="96" height="96" style="width:48px;height:48px;display:block;margin:0 auto"></canvas><small style="font:700 9px sans-serif">${esc(LFD[k].n.slice(0,8))}</small></button>`}).join('')}</div>`);
 P=document.getElementById('lfPick');for(const b of P.querySelectorAll('[data-lfq]')){const c=b.querySelector('canvas'),pg=g;try{g=c.getContext('2d');g.translate(48,92);g.scale(.75,.75);g.lineJoin='round';if(b.dataset.lfq==='strider'){const o=meOpts();mfPilot(o.c,o)}RBF[b.dataset.lfq](1300)}catch(e){}finally{g=pg}b.onclick=e=>{e.stopPropagation();P.remove();lfCall(b.dataset.lfq)}}
 setTimeout(()=>{const off=e=>{if(!e.target.closest('#lfPick')){const q=document.getElementById('lfPick');if(q)q.remove();removeEventListener('pointerdown',off,true)}};addEventListener('pointerdown',off,true)},0)}
function hotMig(){if(!me||(me.hotV|0)>=2)return;me.hot=hotNorm(me.hot);const put=h=>{if(me.hot.includes(h))return;const j=me.hot.findIndex((x,i)=>!x&&i%9<8);if(j>=0)me.hot[j]=h};if(!me.hotV){for(let p=0;p<2;p++){const k=p*9+8;if(me.hot[k]){const j=me.hot.findIndex((x,i)=>!x&&Math.floor(i/9)===p&&i%9<8);if(j>=0){me.hot[j]=me.hot[k];me.hot[k]=''}}}
 if((me.lv|0)<=3){put('a:atk');put('a:pick')}else if(isCaster())put('a:atk');put('a:tgt')}me.hotV=2;if((me.lv|0)>=30)put('a:lf')}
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
 CMB={i,k:0,tw:0,nx:0,t0:now(),at0:me.at||0,st:C.s.map(()=>0)};cbHud()}
function cbTick(t){if(!CMB||!me)return;const C=me.cmb[CMB.i];if(!C||me.dead||me.lfk||(MAP&&MAP.arena)){cbStop('');return}if(stunned(t)){cbStop('คอมโบหยุด: โดนควบคุม');return}
 if(CMB.k>=C.s.length){CMB.done=CMB.done||t;if(t-CMB.done>800){CMB=null;cbHud()}return}
 if(CMB.at0&&!mobs.has(CMB.at0)&&C.s.slice(CMB.k).some(id=>SKL[id]&&SKL[id].tg==='mob')){cbStop('คอมโบหยุด: เป้าหมายล้มแล้ว');return}
 if(t-CMB.t0>25000){cbStop('');return}if(me.pend&&!(me.at&&mobs.has(me.at))){me.pend='';cbStop('คอมโบหยุด: เป้าหมายล้มแล้ว');return}
 if(me.cast||me.pend||t<me.acd||t<CMB.nx)return;
 const id=C.s[CMB.k],s=SKL[id],l=L(me,id),skip=()=>{CMB.st[CMB.k]=2;CMB.k++;CMB.tw=0;cbHud()};
 if(!s||!l||me.sp<SV(s.sp,l)||(JYCD[id]&&(me[JYCD[id][0]]||0)>t+1200)||((id==='jyp'||id==='jmu')&&(me.jyS|0)<4)){skip();return}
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
 const seq=C.s.map((id,j)=>`<div class="cbq" data-cbq="${j}"><i>${j+1}</i>${tile(id,'')}<div class="cbqb">${j?`<button data-cbl="${j}" aria-label="เลื่อนไปก่อน">◀</button>`:''}<button data-cbx="${j}" aria-label="เอาออก">✕</button></div></div>`).join('<span class="cbar">›</span>')+(C.s.length<4?`${C.s.length?'<span class="cbar">›</span>':''}<div class="cbq add">＋</div>`:'');
 openDlg('⚡ คอมโบ',`<div class="cbw"><div class="cbtabs">${tabs}</div><div class="cbed"><div class="cbnm"><span class="cbic">${C.ic}</span><input id="cbName" maxlength="12" value="${esc(C.n)}"></div><div class="cbicons">${CBIC.map(x=>`<button data-cbi="${x}" class="${x===C.ic?'on':''}">${x}</button>`).join('')}</div>
 <div class="cbseq">${seq}</div><div class="cbsum">${C.s.length?`รวม <b>${sp} SP</b> · ใช้เวลาประมาณ <b>${(tm/1000).toFixed(1)} วิ</b>`:'ยังไม่มีสกิล · แตะสกิลด้านล่างเพื่อเพิ่ม'}</div></div>
 <h5 class="cbh">แตะสกิลเพื่อเพิ่มต่อท้าย (สูงสุด 4) · ลากสกิลด้านบนเพื่อสลับลำดับ</h5><div class="cbgrid">${own.map(id=>tile(id,`data-cba="${id}"`)).join('')||'<p>ยังไม่มีสกิลที่เรียนแล้ว</p>'}</div>
 <p class="cbnote">ร่ายตามคูลดาวน์และ SP จริง · SP ไม่พอหรือติดคูลดาวน์จะข้ามไปสกิลถัดไป · โดนมึน ตาย หรือเป้าล้ม คอมโบหยุด · แตะปุ่มซ้ำเพื่อยกเลิก · ใช้ในลานประลองไม่ได้</p>
 <div class="cbbtn"><button data-cbback="1">◀ กลับหน้าสกิล</button><button data-cbdel="1">ลบคอมโบ</button><button data-cbsave="1" class="p">💾 บันทึก แล้ววางลงช่อง</button></div></div>`,null,'cb');
 const q=x=>document.querySelectorAll('#dB '+x),sv=()=>{const v=(document.getElementById('cbName')||{}).value;if(v!=null&&C)C.n=String(v).trim().slice(0,12)||('คอมโบ '+(ix+1))};
 q('[data-cbq]').forEach(el=>{el.onpointerdown=e=>{if(e.button>0||e.target.closest('button'))return;const from=+el.dataset.cbq,x0=e.clientX,y0=e.clientY;let on=false,to=from,ov=null;try{el.setPointerCapture(e.pointerId)}catch(_){}
  const mv=ev=>{const dx=ev.clientX-x0,dy=ev.clientY-y0;if(!on&&Math.hypot(dx,dy)<7)return;on=true;el.classList.add('cbdrag');el.style.transform=`translate(${dx}px,${dy}px)`;el.style.visibility='hidden';const h=document.elementFromPoint(ev.clientX,ev.clientY);el.style.visibility='';const t2=h&&h.closest('[data-cbq]');if(ov&&ov!==t2)ov.classList.remove('cbov');ov=t2&&t2!==el?t2:null;if(ov)ov.classList.add('cbov');to=ov?+ov.dataset.cbq:from};
  const up=()=>{el.removeEventListener('pointermove',mv);el.removeEventListener('pointerup',up);el.removeEventListener('pointercancel',up);if(!on)return;sv();if(to!==from&&C.s[from]){const s=C.s.splice(from,1)[0];C.s.splice(to,0,s);sfx('equip',.5)}cbUI()};
  el.addEventListener('pointermove',mv);el.addEventListener('pointerup',up);el.addEventListener('pointercancel',up)}});
 q('[data-cbt]').forEach(b=>b.onclick=()=>{sv();cbUI(+b.dataset.cbt)});q('[data-cbi]').forEach(b=>b.onclick=()=>{sv();C.ic=b.dataset.cbi;cbUI()});
 q('[data-cba]').forEach(b=>b.onclick=()=>{sv();if(C.s.length>=4){toast('ใส่ได้สูงสุด 4 สกิล');return}C.s.push(b.dataset.cba);cbUI()});
 q('[data-cbx]').forEach(b=>b.onclick=()=>{sv();C.s.splice(+b.dataset.cbx,1);cbUI()});q('[data-cbl]').forEach(b=>b.onclick=()=>{sv();const j=+b.dataset.cbl;[C.s[j-1],C.s[j]]=[C.s[j],C.s[j-1]];cbUI()});
 q('[data-cbback]').forEach(b=>b.onclick=()=>{sv();save();skillUI()});
 q('[data-cbdel]').forEach(b=>b.onclick=()=>{me.cmb[ix]=null;me.hot=hotNorm(me.hot).map(h=>h==='c:'+ix?'':h);if(CMB&&CMB.i===ix)CMB=null;renderBar();save();toast('ลบคอมโบแล้ว');skillUI()});
 q('[data-cbsave]').forEach(b=>b.onclick=()=>{sv();if(!C.s.length){toast('ใส่สกิลอย่างน้อย 1 อย่างก่อน');return}const h='c:'+ix;me.hot=hotNorm(me.hot);if(!me.hot.includes(h)&&!hotAdd(h))toast('แถบสกิลเต็ม · วางเองได้จากหน้าสกิล');renderBar();save();toast(`บันทึก ${C.n} แล้ว`);skillUI()})}
