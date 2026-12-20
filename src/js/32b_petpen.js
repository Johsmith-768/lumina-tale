/* ===== v0.9.89 pets: pen (6 slots, hunger paused inside), pet book (every species ever caught),
   a small skill once closeness reaches 900 (heal / mana / bite), and 6 late-game pets with % bonuses. ===== */
Object.assign(PETS,{hopshr:{c:30,b:{hpP:4,vit:2}},smoth:{c:28,b:{matkP:4,dex:2}},gsprite:{c:16,b:{flee:12,agi:3}},teagle:{c:14,b:{atkP:4,crit:3}},jelly:{c:10,b:{matkP:6,mdef:6}},rdrone:{c:8,b:{atkP:6,hit:10}}});
const PSK={heal:{n:'ฮีลเจ้านาย',d:'ทุก 20 วิ ถ้า HP ต่ำกว่า 75% ฟื้น HP ให้ 4%'},mana:{n:'ส่งพลังเวท',d:'ทุก 20 วิ ถ้า SP ต่ำกว่า 75% ฟื้น SP ให้ 6%'},bite:{n:'ช่วยตี',d:'ทุก 3.5 วิ ตีมอนที่คุณกำลังสู้ 20% ของพลังโจมตี'}};
const PSKD={slime:'heal',shroom:'heal',hopshr:'heal',jelly:'heal',moth:'mana',ghost:'mana',imp:'mana',smoth:'mana',bee:'bite',wolf:'bite',bat:'bite',skel:'bite',iwolf:'bite',salam:'bite',drake:'bite',gsprite:'bite',teagle:'bite',rdrone:'bite'};
const PEN_MAX=6,PSKT={n:0};
const petSkOn=p=>!!(p&&p.cl>=900&&PSKD[p.d]);
const petName=d=>{const i=petMT(d);return i>=0?MT[i].n:d};
function penArr(){if(!Array.isArray(me.pens))me.pens=[];return me.pens}
function pdexAdd(d,rc){if(!me.pdex||typeof me.pdex!=='object')me.pdex={};if(PETS[d]){me.pdex[d]=1;if(rc)me.pdex[d+'*']=1}}
function pdexN(){const o=me.pdex||{};return Object.keys(PETS).filter(d=>o[d]).length}
function penStore(){if(!me.pet)return;const P=penArr();if(P.length>=PEN_MAX){toast('คอกเต็มแล้ว (6 ตัว)');return}const n=me.pet.n;P.push(me.pet);me.pet=null;me._eb=null;me.petX=null;save(true);toast(`พา ${n} เข้าคอกแล้ว`)}
function penSwap(i){const P=penArr(),q=P[i];if(!q)return;if(me.pet)P[i]=me.pet;else P.splice(i,1);me.pet=q;me._eb=null;me.petX=null;PSKT.n=0;pdexAdd(q.d);save(true);toast(`${q.n} ออกมาจากคอกแล้ว`)}
function petSkTick(D){const p=me&&me.pet;if(!p||me.dead||!petSkOn(p)||(MAP&&MAP.arena))return;const t=now();if(t<PSKT.n)return;const k=PSKD[p.d];
 const px=me.petX!=null?me.petX:me.x,py=me.petY!=null?me.petY:me.y;
 if(k==='heal'||k==='mana'){const hp=k==='heal',cur=hp?me.hp:me.sp,mx=hp?D.mhp:D.msp;if(!(mx>0)||cur>=mx*.75){PSKT.n=t+1000;return}
  const a=Math.max(1,Math.round(mx*(hp?.04:.06)));if(hp)me.hp=Math.min(mx,me.hp+a);else me.sp=Math.min(mx,me.sp+a);
  num(me.x+(hp?-10:16),me.y-60,'+'+a,hp?'#6dff8a':'#7ac8ff',.9);addFx('ring',px,py,0,0,500,{r:26,c:hp?'#8dffb0':'#8ccaff'});me.petEmo={s:'♥',t};PSKT.n=t+20000;return}
 const m=mobs.get(me.at);if(!m||m.pv||!(m.hp>0)||Math.hypot(m.rx-me.x,m.ry-me.y)>320||t-(me.atkA||0)>4000){PSKT.n=t+400;return}
 const dm=Math.max(1,Math.round(Math.max(D.atk||0,D.matk||0)*.2*(.9+.2*R())));dealt(m,dm);num(m.rx+12,m.ry-46,dm,'#ffb0d0',.8);addFx('ring',m.rx,m.ry,0,0,300,{r:22,c:'#ff8ab0'});PSKT.n=t+3500}
function penHtml(){const P=penArr();let h=`<div style="font-weight:700;margin:12px 0 6px">🏡 คอกสัตว์เลี้ยง (${P.length}/${PEN_MAX})</div>`;
 if(me.pet)h+=`<button data-pstore="1" style="width:100%;margin-bottom:6px"${P.length>=PEN_MAX?' disabled':''}>พา ${esc(me.pet.n)} เข้าคอก</button>`;
 if(!P.length)h+='<p class="note" style="margin:0">ยังว่าง · จับตัวใหม่ได้เลย ตัวเดิมจะเข้าคอกให้เอง · ในคอกไม่หิว</p>';
 P.forEach((p,i)=>{h+=`<div style="display:flex;align-items:center;gap:8px;padding:6px 8px;margin:4px 0;border-radius:10px;background:rgba(255,255,255,.07)"><div style="flex:1;min-width:0"><b>${esc(p.n)}</b><div class="note" style="margin:0">${p.rc&&typeof PRC!=='undefined'&&PRC[p.rc]?'✨ '+PRC[p.rc].n+' · ':''}${esc(petName(p.d))} · ${petMood(p)} (${p.cl|0})</div></div><button data-ppen="${i}">${me.pet?'สลับ':'พาออกมา'}</button></div>`});
 const o=me.pdex||{},ks=Object.keys(PETS),nr=ks.filter(d=>o[d+'*']).length;
 h+=`<div style="font-weight:700;margin:12px 0 6px">📖 สมุดสัตว์เลี้ยง ${pdexN()}/${ks.length}${nr?` · ✨ สีหายาก ${nr}`:''}</div><div style="display:flex;flex-wrap:wrap;gap:4px">`+ks.map(d=>`<span style="font-size:12px;padding:2px 7px;border-radius:8px;background:${o[d]?'rgba(255,138,176,.28)':'rgba(255,255,255,.06)'};opacity:${o[d]?1:.55}">${o[d+'*']?'✨ ':o[d]?'✓ ':''}${esc(petName(d))}</span>`).join('')+'</div>';
 return h}
const petUI0=petUI;
petUI=function(msg){petUI0(msg);const B=$('#dB');if(!B)return;let h='';const p=me.pet;
 if(p&&p.rc&&typeof PRC!=='undefined'&&PRC[p.rc])h+=`<p class="note" style="margin:8px 0 0;color:#b8860b"><b>✨ ร่างสีหายาก: ${PRC[p.rc].n}</b> — โบนัสสัตว์เลี้ยง ×1.5</p>`;
 if(p&&PSKD[p.d]){const S=PSK[PSKD[p.d]];h+=`<p class="note" style="margin:8px 0 0">✨ สกิลตอนสนิท 900: <b>${S.n}</b> — ${S.d}${petSkOn(p)?' <b style="color:#7dff9a">(ใช้งานอยู่)</b>':''}</p>`}
 B.insertAdjacentHTML('beforeend',h+penHtml())};
