/* ===== v0.9.923 บันทึกการเดินทาง (journal) — makes the character's own story visible.
   me.jr: [{t,k,m,s,n,b}] newest last (cap 150) · k: f first-time / b boss / fr friend / p pet / j job / s story / l level / d day milestone
   me.jdy {n days played, l last local day, g given milestones} · me.jf flags · me.jmp maps seen · me.jbs bosses beaten · me.jc job · me.jsq story chapter · me.jlm level mark.
   Detection: jrTick every 2 s (map, job, story, level, pet, day) + hooks: boss kill (jrBoss), death (jrDeath, cnt dth), first friend (frAdd wrapper).
   History before this version is not known, so the first entry says the journal starts today. ===== */
const JMTH=['ม.ค.','ก.พ.','มี.ค.','เม.ย.','พ.ค.','มิ.ย.','ก.ค.','ส.ค.','ก.ย.','ต.ค.','พ.ย.','ธ.ค.'];
const JIC={f:'🌱',b:'👑',fr:'🤝',p:'🐾',j:'🕊️',s:'📜',l:'⭐',d:'🎁',x:'💀',r:'✨'};
const JMS=[7,30,50,100,200,365];
let jrTab='all';
const jrDay=(t)=>{const d=new Date(t||Date.now());return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()};
const jrDate=t=>{const d=new Date(t);return`${d.getDate()} ${JMTH[d.getMonth()]} ${d.getFullYear()}`};
function jrAdd(k,s,n,b){if(!me)return;if(!Array.isArray(me.jr))me.jr=[];me.jr.push({t:Date.now(),k,m:MAP&&MAP.n?String(MAP.n).slice(0,24):'',s:String(s).slice(0,60),n:n?String(n).slice(0,80):'',b:b?1:0});if(me.jr.length>150)me.jr.splice(0,me.jr.length-150);
 if(b){addFx('txt',me.x,me.y-120,0,0,2000,{s:'📖 '+s,c:'#ffe7b0'})}if(dlgKind==='jr')jrUI()}
function jrInit(){if(Array.isArray(me.jr)&&me.jr.length)return;me.jr=[];me.jf=me.jf||{};me.jmp=Array.from(new Set([...(me.vis||[]),MAP?MAP.id:''].filter(Boolean)));me.jbs=me.jbs||[];me.jc=me.c;me.jsq=me.sq?me.sq.c|0:0;me.jlm=me.lv;
 me.jdy=me.jdy||{n:1,l:jrDay(),g:{}};if(me.pet)me.jf.pet=1;
 jrAdd('f','เริ่มจดบันทึกการเดินทาง',`Lv ${me.lv} ${CLS[me.c]?CLS[me.c].n:''} · "ทุกการเดินทางเริ่มจากก้าวเล็กๆ" — ลูมิ`,1)}
function jrTick(){if(!me||!MAP||me.dead)return;try{jrInit();const f=me.jf=me.jf||{};
 const today=jrDay();if(!me.jdy||typeof me.jdy!=='object')me.jdy={n:1,l:today,g:{}};if(me.jdy.l!==today){me.jdy.l=today;me.jdy.n=(me.jdy.n|0)+1;
  for(const d of JMS)if(me.jdy.n>=d&&!me.jdy.g[d]){me.jdy.g[d]=1;const z=d*2000;mailAdd({id:'jr'+d,ic:'🎁',t:`ครบ ${d} วันแห่งการผจญภัย`,s:`ขอบคุณที่ร่วมเดินทางด้วยกันมาตลอด ${d} วันนะคะ นี่คือของที่ระลึกเล็กๆ จากลูมิ`,z,it:d>=30?[['blue',5]]:[['orange',10]]});jrAdd('d',`ครบ ${d} วันแห่งการผจญภัย`,'ลูมิส่งของที่ระลึกมาทางจดหมาย',1)}}
 me.jmp=Array.isArray(me.jmp)?me.jmp:[];if(!me.jmp.includes(MAP.id)){me.jmp.push(MAP.id);jrAdd('f',`มาถึง ${MAP.n||MAP.id} ครั้งแรก`)}
 if(me.jc!==me.c){if(me.jc&&CLS[me.c])jrAdd('j',`เปลี่ยนอาชีพเป็น ${CLS[me.c].n}`,me.c==='tp'?'สาบานตนต่อหน้ารูปปั้นลูมินา':'',1);me.jc=me.c}
 const sc=me.sq?me.sq.c|0:0;if(sc>(me.jsq|0)){for(let c=Math.max(1,me.jsq|0);c<sc;c++)jrAdd('s',c>=SQN?'จบเรื่องราวของลูมินา':`จบเนื้อเรื่องลูมินา บทที่ ${c}`,'',1);me.jsq=sc}
 for(const L of[10,30,50,70,90,99,110,120])if(me.lv>=L&&(me.jlm|0)<L){jrAdd('l',`เลเวล ${L}!`,'',L>=99);me.jlm=L}
 const p=me.pet;if(p){if(!f.pet){f.pet=1;jrAdd('p',`สัตว์เลี้ยงตัวแรก: ${petName(p.d)}`+(p.n&&p.n!==petName(p.d)?` "${p.n}"`:''),'',1)}const rk='r'+p.d+(p.rc||'');if(p.rc&&!f[rk]){f[rk]=1;jrAdd('p',`ได้${petName(p.d)}${PRC[p.rc]?'สี'+PRC[p.rc].n:''} ร่างสีหายาก!`,`"${p.n}"`,1)}const mk='m'+p.d;if((p.d==='mmoth'||p.d==='sfox')&&!f[mk]){f[mk]=1;jrAdd('p',`พบสัตว์เลี้ยงลับ: ${petName(p.d)}`,'',1)}if(p.cl>=900&&!f['c'+p.d]){f['c'+p.d]=1;jrAdd('p',`${p.n} รักเรามากแล้ว`,'สนิทถึง 900 · ปลดล็อกสกิล')}}
 }catch(e){}}
setInterval(jrTick,2000);
function jrBoss(T){try{if(!me||!T)return;me.jbs=Array.isArray(me.jbs)?me.jbs:[];const first=!me.jbs.length;if(me.jbs.includes(T.n))return;me.jbs.push(T.n);if(me.jbs.length>80)me.jbs.shift();
 jrAdd('b',first?`ล้มบอสตัวแรก: ${T.n}`:T.wb?`ล้มบอสโลก: ${T.n}`:`ล้ม ${T.n} ได้เป็นครั้งแรก`,'',first||!!T.wb)}catch(e){}}
function jrDeath(){try{cnt('dth');me.jf=me.jf||{};if(!me.jf.dth){me.jf.dth=1;jrAdd('x',`ล้มครั้งแรก… ที่${MAP&&MAP.n?MAP.n:''}`,'ลุกขึ้นใหม่ได้เสมอ')}}catch(e){}}
const frAdd0=frAdd;frAdd=function(id,p){const n0=frList().length;frAdd0(id,p);try{me.jf=me.jf||{};if(!me.jf.fr&&frList().length>n0){me.jf.fr=1;jrAdd('fr',`เพื่อนคนแรก: ${clip(String(p&&p.n||'?'),14)}`,'',1)}}catch(e){}};
function jrUI(){if(!me)return;jrInit();const L=(me.jr||[]).slice().reverse(),cn=me.cn||{},TB=[['all','ทั้งหมด'],['f','ครั้งแรก'],['b','บอส'],['fr','เพื่อน'],['p','สัตว์เลี้ยง']];
 const sel=L.filter(e=>jrTab==='all'||e.k===jrTab||(jrTab==='f'&&(e.k==='x'||e.k==='l')));
 const st=(v,n)=>`<div style="flex:1;background:#fffaf0;border:1px solid #e6d2a6;border-radius:10px;text-align:center;padding:5px 2px"><b style="display:block;font-size:16px;color:#6a4020">${v}</b><span style="font-size:10.5px;color:#8a7a5a">${n}</span></div>`;
 const nx=JMS.find(d=>(me.jdy&&me.jdy.n|0)<d);
 const rows=sel.map(e=>`<div style="position:relative;background:${e.b?'linear-gradient(90deg,#fff6d8,#fff)':'#fff'};border:1px solid ${e.b?'#e8bc4a':'#eadcbc'};border-radius:12px;padding:7px 10px 7px 12px;margin:0 0 7px 14px"><span style="position:absolute;left:-15px;top:12px;width:10px;height:10px;border-radius:50%;background:${e.b?'#e8a81a':'#c9a35a'}"></span><span style="float:right;font-size:19px">${JIC[e.k]||'📌'}</span><div style="font-size:10.5px;color:#9a8a6a">${jrDate(e.t)}${e.m?' · '+esc(e.m):''}</div><div style="font-size:13.5px;color:#3a2a14;font-weight:700">${esc(e.s)}</div>${e.n?`<div style="font-size:11.5px;color:#7a6a4a;font-style:italic">${esc(e.n)}</div>`:''}</div>`).join('')||'<p class="note">ยังไม่มีบันทึกในหมวดนี้</p>';
 openDlg(`📖 บันทึกการเดินทางของ ${esc(me.n)}`,`<button data-shelf="1" style="display:block;margin:0 0 8px;min-height:40px;padding:6px 14px;border-radius:12px;background:#efe3c8;color:#6a4020;font-size:13.5px">‹ ชั้นหนังสือ</button><div style="display:flex;gap:5px;margin-bottom:8px">${st(me.jdy?me.jdy.n|0:1,'วันที่ผจญภัย')}${st((cn.k|0).toLocaleString(),'มอนที่ล้ม')}${st(cn.dth|0,'ครั้งที่ล้ม')}${st((me.jmp||[]).length,'แมพที่ไป')}</div>
 <div style="display:flex;gap:5px;flex-wrap:wrap;margin-bottom:8px">${TB.map(([k,n])=>`<button data-jrt="${k}" style="font-size:12px;padding:4px 9px;border-radius:9px;${jrTab===k?'background:#8a5a2a;color:#fff':'background:#efe3c8;color:#6a5a3a'}">${n}</button>`).join('')}</div>
 <div style="position:relative;border-left:2px dashed #c9a35a;margin-left:4px;padding-left:6px">${rows}</div>
 ${nx?`<div style="background:linear-gradient(90deg,#3a5a8a,#5a7ab0);color:#fff;border-radius:12px;padding:8px 12px;font-size:12.5px;margin-top:6px">🎁 อีก ${nx-(me.jdy.n|0)} วันครบ <b style="color:#ffe08a">${nx} วัน</b> · ลูมิเตรียมของที่ระลึกไว้ให้</div>`:''}`,null,'jr');
 const B=$('#dB');if(B)B.querySelectorAll('[data-jrt]').forEach(b=>b.onclick=()=>{jrTab=b.dataset.jrt;jrUI()})}
