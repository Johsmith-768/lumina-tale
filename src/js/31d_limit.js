/* ===== v0.99623 "พลังขีดสุด": the bonus of a stat at 99 counts base + job + gear (buffs do not), with base 80 or more; two of the six work at a time, and the right two give a pair power. All on the stat page.
   me.lim = the chosen stats (max 2) · limOn(p) = those that count right now · x99 (04) asks limOn, so der().x9 keeps its meaning; x9.pair = the pair power.
   Choosing: an empty place can be filled anywhere, switching one off only in town (or where the map has none). A base stat that reaches 99 fills an empty place by itself, as before v0.99623.
   Pair powers: dodge (31d limDodge, used in basic), quick (basic), stand (hurtMe), flow (begin), kind (applySup, hurtMe), eye (provK, dealt). None of them raises damage in the arena.
   A normal hit on a monster gives back .5 % of MaxSP, 3 at most. Numbers in LIMN, measured with tests/t420_balance.py. ===== */
const LIMN={base:80,dodge:1.5,dodgeCd:1000,quick:10,stand:20,standT:5000,standCd:60000,flow:.8,flowCd:.9,flowT:3000,kind:.1,kindT:10000,eye:1.25,spP:.005,spX:3};
const LIMK=['str','agi','vit','int','dex','luk'],LIMS={str:['💪','ATK +5% · ทุบเกราะ','ตีแรงขึ้น'],agi:['🍃','หลบ +10 · เดินไว','ตีไวและหลบเก่ง'],vit:['🛡️','เลือด +5% · ต้านมึน','เลือดเยอะและทน'],int:['🔮','MATK +5% · SP ฟื้นไว','เวทแรง SP เยอะ'],dex:['🎯','แม่น +20 · ร่ายไว','แม่น ร่ายเร็ว ธนูแรง'],luk:['🍀','คริ +5 · คริแรง','ติดคริบ่อย']};
const LIMP=[
 {k:'dodge',a:'agi',b:'luk',e:'🌬️',n:'หลบแล้วสวน',d:'หลบได้ ตีครั้งถัดไปแรงขึ้น 50%'},
 {k:'quick',a:'str',b:'agi',e:'⚔️',n:'มือไว',d:'ตีครบ 10 ครั้ง ครั้งต่อไปตีสองที'},
 {k:'stand',a:'str',b:'vit',e:'⛰️',n:'ยืนหยัด',d:'เลือดต่ำกว่า 30% เจ็บน้อยลง 20% นาน 5 วิ (พัก 60 วิ)'},
 {k:'flow',a:'dex',b:'int',e:'✨',n:'ร่ายลื่น',d:'สลับสกิลใน 3 วิ ร่ายไวขึ้น 20% คูลดาวน์สั้นลง 10%'},
 {k:'kind',a:'vit',b:'int',e:'💗',n:'ใจดีมีแรง',d:'ฮีลเกินเลือดเต็ม กลายเป็นโล่ สูงสุด 10% ของเลือด'},
 {k:'eye',a:'dex',b:'luk',e:'👁️',n:'ตาไว',d:'มอนโดนเราครั้งแรก แรงขึ้น 25%'}];
const limPairOf=(a,b)=>LIMP.find(P=>P.a===a&&P.b===b||P.a===b&&P.b===a);
function limOk(p,k,add){const b=(p.st[k]|0)+(add|0);if(b<LIMN.base)return false;if(b>=99)return true;const eb=p._eb||(p._eb=eqBonus(p));return b+jobBonus(p)[k]+(eb[k]||0)>=99}
const limFix=s=>{const A=Array.isArray(s.lim)?s.lim:LIMK.filter(k=>s.st&&s.st[k]>=99);s.lim=[...new Set(A.filter(k=>LIMK.includes(k)))].slice(0,2)};
function limOn(p){if(!p||!p.st)return[];if(!Array.isArray(p.lim))return LIMK.filter(k=>p.st[k]>=99)/* bots */;return p.lim.filter(k=>limOk(p,k))}
function limX(p){const X={str:false,agi:false,vit:false,int:false,dex:false,luk:false,pair:''},L=limOn(p);for(const k of L)X[k]=true;if(L.length===2){const P=limPairOf(L[0],L[1]);if(P)X.pair=P.k}return X}
const limTown=()=>!TOWN||inTown(me.x,me.y);
/* a base stat that has just reached 99 takes a free place by itself */
function limAuto(was){const got=[];for(const k of LIMK)if(me.st[k]>=99&&(was[k]|0)<99){const on=limOn(me);if(!on.includes(k)&&on.length<2){me.lim=on.concat(k);got.push(k)}}if(got.length)limSay()}
function limSay(){const L=limOn(me),P=L.length===2&&limPairOf(L[0],L[1]);toast(P?`${P.e} เปิดพลังคู่ ${P.n} แล้ว`:`⭐ เปิดพลัง ${L.map(k=>k.toUpperCase()).join(' + ')} แล้ว`);sfx('buff',.7)}
/* what the pair powers keep in mind while playing; nothing of it is saved */
const LMS={cd:0,up:0,n:0,stT:0,stU:0,sk:'',skT:0,seen:new Set(),map:null,sh:0,shU:0};
const limDodge=()=>{const t=now();if(t>=LMS.cd&&der(me).x9.pair==='dodge'){LMS.up=t+4000;LMS.cd=t+LIMN.dodgeCd}};
const limSeen=()=>{if(LMS.map!==MAP){LMS.map=MAP;LMS.seen.clear()}return LMS.seen};
const limEye=m=>der(me).x9.pair==='eye'&&!limSeen().has(m.id)?LIMN.eye:1;
const limHit=m=>{if(der(me).x9.pair==='eye'){const S=limSeen();if(S.size>400)S.clear();S.add(m.id)}};
/* one normal blow: [strength, second blow] */
function limBlow(D,pv){const p=D.x9.pair,t=now();if(pv)return[1,false];if(p==='dodge'&&LMS.up>t){LMS.up=0;num(me.x,me.y-74,'สวน!','#9ff0c0',.95);return[LIMN.dodge,false]}if(p==='quick'&&LMS.n>=LIMN.quick){LMS.n=0;return[1,true]}return[1,false]}
function limLanded(D){LMS.n++;me.sp=Math.min(D.msp,me.sp+Math.min(LIMN.spX,D.msp*LIMN.spP))}
/* damage I take: stand = less for a while, kind = the shield goes first */
function limGuard(D,d){const t=now(),p=D.x9.pair;if(p==='stand'){if(me.hp-d<D.mhp*.3&&t>=LMS.stT){LMS.stT=t+LIMN.standCd;LMS.stU=t+LIMN.standT;num(me.x,me.y-74,'ยืนหยัด!','#ffd98a',1);sfx('equip',.6)}if(t<LMS.stU)d=Math.max(1,Math.round(d*(1-LIMN.stand/100)))}
 if(LMS.sh>0&&t<LMS.shU){const a=Math.min(LMS.sh,d);LMS.sh-=a;d-=a}return d}
function limOver(D,hp){const over=hp-D.mhp;if(over<=0||D.x9.pair!=='kind')return;const t=now(),old=t<LMS.shU?LMS.sh:0;LMS.sh=Math.min(Math.round(D.mhp*LIMN.kind),old+Math.round(over));LMS.shU=t+LIMN.kindT;if(LMS.sh>old)num(me.x,me.y-74,`โล่ ${LMS.sh}`,'#ffc2dc',.9)}
/* skill: a different one within 3 s [cast, cooldown] */
function limFlow(id){const t=now(),on=der(me).x9.pair==='flow'&&LMS.sk&&LMS.sk!==id&&t-LMS.skT<LIMN.flowT;LMS.sk=id;LMS.skT=t;return on?[LIMN.flow,LIMN.flowCd]:[1,1]}
/* ---------- the stat page ---------- */
let limList=false;
function limSet(k){const on=limOn(me);if(on.includes(k)){if(!limTown()){toast('สลับพลังได้เมื่ออยู่ในเมือง');return}me.lim=on.filter(x=>x!==k)}
 else{if(!limOk(me,k)){me.lim=(me.lim||[]).filter(x=>x!==k);return}if(on.length>1){toast('เปิดครบ 2 อย่างแล้ว แตะ ✓ ใช้ เพื่อปิดก่อน');return}me.lim=on.concat(k);limSay()}LMS.n=0;LMS.up=0;LMS.sh=0;me.lim.length>1&&(limList=false);fixHp();save()}
function limPairSet(k){const P=LIMP.find(q=>q.k===k);if(!P)return;const on=limOn(me);if(!limOk(me,P.a)||!limOk(me,P.b)){toast(`ต้องมี ${P.a.toUpperCase()} และ ${P.b.toUpperCase()} รวมถึง 99 และอัปเองถึง ${LIMN.base}`);return}if(on.includes(P.a)&&on.includes(P.b))return;if(on.some(x=>x!==P.a&&x!==P.b)&&!limTown()){toast('สลับพลังได้เมื่ออยู่ในเมือง');return}me.lim=[P.a,P.b];LMS.n=0;LMS.up=0;LMS.sh=0;limList=false;limSay();fixHp();save()}
function limClick(d){if(d.limo){limList=!limList;statUI();return true}if(d.lim){limSet(d.lim);statUI();return true}if(d.limp){limPairSet(d.limp);statUI();return true}return false}
function statUI(){if(dlgKind!=='stat'){STP={};limList=false}if(stSpent()>me.free)STP={};
 const D=der(me),sp=stSpent(),left=me.free-sp,st0=me.st,jb=jobBonus(me),eb=me._eb||{},low=me.lv<=50,on=limOn(me);me.st={...st0};for(const k in STP)me.st[k]+=STP[k];const E=der(me);me.st=st0;
 const P=on.length===2?limPairOf(on[0],on[1]):null,nm=on.map(k=>k.toUpperCase()).join(' + ');
 const top=low?'':`<button class="yt${on.length===2?'':' n'}" data-limo="1" aria-expanded="${limList}"><em>${P?P.e:'⭐'}</em><span><b>${on.length===2?nm+(P?' · '+P.n:''):`พลังขีดสุด ${on.length}/2`}</b><small>${P?P.d:on.length===2?'คู่นี้ไม่มีพลังคู่ แตะดูคู่ที่มี':`รวมถึง 99 และอัปเองถึง ${LIMN.base} เปิดได้ 2 อย่าง`}</small></span><i>${limList?'⌃':'⌄'}</i></button>`;
 const list=low||!limList?'':`<div class="yp">${LIMP.map(q=>{const u=q===P,no=[q.a,q.b].filter(k=>!limOk(me,k));return`<button data-limp="${q.k}" class="${u?'on':no.length?'':'y'}"><em>${q.e}</em><div><b>${q.n}</b><small>${q.a.toUpperCase()} + ${q.b.toUpperCase()} · ${q.d}</small></div><span>${u?'ใช้อยู่':no.length?'รอ '+no.map(k=>k.toUpperCase()).join(' '):'แตะเปิด'}</span></button>`}).join('')}</div>`;
 const rows=LIMK.map(k=>{const b=me.st[k],p=STP[k]|0,j=jb[k],g2=eb[k]||0,bf=D.s[k]-b-j-g2,t=b+p+j+g2,mx=Math.max(99,t),c=stCost(b+p),can=b+p<99&&left>=c,u=on.includes(k),ok=limOk(me,k),so=!ok&&limOk(me,k,p),K=k.toUpperCase(),i=(c2,v)=>v>0?`<i class="${c2}" style="width:${v/mx*100}%"></i>`:'';
  const chip=low&&!ok&&!u?'':u?`<button class="c on" data-lim="${k}">✓ ใช้</button>`:ok?`<button class="c" data-lim="${k}">เปิด</button>`:so?'<span class="c">พร้อม</span>':'<span class="c0"></span>';
  return`<div class="yr${u?' on':''}${low&&!chip?' w':''}"><div class="m"><span class="t"><em>${LIMS[k][0]}</em><b>${K}</b><strong>${t}</strong>${j+g2?`<small>${b}+${j+g2}</small>`:''}${bf>0?`<s>+${bf}</s>`:''}${p?`<u>+${p}</u>`:''}</span><span class="yb">${i('a',b)}${i('p',p)}${i('j',j)}${i('k',g2)}</span><span class="f">${LIMS[k][low?2:1]}</span></div>${chip}<button class="sb m" data-stm="${k}" ${p?'':'disabled'} aria-label="ลด ${K}">−</button><button class="sb" data-stp="${k}" ${can?'':'disabled'} aria-label="เพิ่ม ${K}">+${b+p<99?`<small>${c}</small>`:''}</button></div>`}).join('');
 const r1=v=>+v.toFixed(1),cs=q=>Math.round((1-castK(q))*100),R=[['ATK',D.atk,E.atk],['MATK',D.matk,E.matk],['เลือด',D.mhp,E.mhp],['SP',D.msp,E.msp],['DEF',D.def,E.def],['MDEF',D.mdef,E.mdef],['แม่น',D.hit,E.hit],['หลบ',D.flee,E.flee],['คริ',r1(D.crit),r1(E.crit),'%'],['ตี/วิ',+(1000/D.delay).toFixed(2),+(1000/E.delay).toFixed(2)],['ร่ายเร็ว',cs(D),cs(E),'%'],['น้ำหนัก',D.maxw,E.maxw]];
 const grid=R.map(([n,a,b,s])=>`<div${b>a?' class="up"':''}><small>${n}</small><b>${b}${s||''}</b></div>`).join('')+`<div class="w2"><small>ระยะตี</small><b>${D.rng}</b></div><div class="w2"><small>ธาตุอาวุธ</small><b>${EL[D.el]}</b></div>`;
 const gain=R.filter(([,a,b])=>b>a).map(([n,a,b,s])=>`${n} +${r1(b-a)}${s||''}`).join(' · '),plan=Object.entries(STP).filter(([,p])=>p).map(([k,p])=>`${k.toUpperCase()} +${p}`).join(' · ');
 const bar=sp?`<div class="plan">วางแผน ${plan} = ใช้ <b>${sp}</b> แต้ม${gain?`<br><span class="g">${gain}</span>`:''}</div><div class="rfrow"><button class="kgo ghost" data-stclr="1">ล้าง</button><button class="kgo fire" data-stok="1" style="flex:1">ยืนยัน (${sp} แต้ม)</button></div>`:`<div class="plan c">${me.free?'แตะ + วางแผน กดค้างเพิ่มรัว · เลขใต้ + คือแต้มที่ใช้':'แต้มหมดแล้ว ได้เพิ่มเมื่อเลเวลอัป'}</div>`;
 const b=`${top}${list}<div class="yl">${rows}</div><div class="yz"><span><i class="a"></i>อัปเอง</span><span><i class="j"></i>อาชีพ</span><span><i class="k"></i>อุปกรณ์</span></div><div class="yg">${grid}</div><div class="stinfo">${statBonusInfo(D)}</div><button class="kgo ghost wide" data-gui="1">${me.gd?gemI(me.gd)+'กิลด์ '+esc(me.gd.n):'กิลด์'}</button><div class="stbar${sp?'':' s'}">${bar}</div>`;
 const sv=$('#dlg').scrollTop,keep=dlgKind==='stat';
 openDlg('สเตตัส',`<div class="kaf stw">${meHead('สเตตัส',`${CLS[me.c].n} · Lv ${me.lv}`,`<span class="spb">แต้มเหลือ <b>${me.free}</b>${sp?` → <b class="o">${left}</b>`:''}</span>`)}<div class="kb">${b}</div></div>`,null,'stat');mePor();$('#dlg').scrollTop=keep?sv:0}
