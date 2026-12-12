/* ===== v0.9.52: 🎯 weekly hunt board (Lv10+). 3 bills per player each Monday: normal 60 kills, hard 30 kills (5-10 levels up), boss 2 mini-boss kills.
   Party members who share the kill get credit (questKill path). One reroll per week for zeny. All 3 → hunt chest; 4 chest weeks → title "นักล่าค่าหัว". ===== */
const HB_TY={n:{nm:'ธรรมดา',c:'#7a5a2a',need:60,f:.6,zf:10},h:{nm:'ยาก',c:'#a8401c',need:30,f:.8,zf:14},b:{nm:'หัวหน้า',c:'#5a2a7a',need:2,f:8,zf:400}},HB_RR=5000,HB_MINLV=10;
const hbSpawn=()=>{const out=[];for(const k in MAPS){const M=MAPS[k];if(!M||M.tower||M.arena||M.endless)continue;const seen=new Set();for(const B of M.bands||[])for(const e of B.t||[]){const i=e[0],T=MT[i];if(!T||seen.has(i)||T.boss||T.wb||T.mini||T.minion||T.bmin||T.un||T.d==='pvp')continue;seen.add(i);out.push({i,T,map:k})}}return out};
const hbMinis=()=>{const out=[];for(const k in MINI){const i=MINI[k]&&MINI[k].t;if(MT[i])out.push({i,T:MT[i],map:k})}return out};
function hbRng(seed){let z=[...seed].reduce((a,c)=>(a*31+c.charCodeAt(0))%2147483647,7)||7;return()=>(z=z*16807%2147483647)/2147483647}
function hbPick(ty,L,r,avoid,wide){const W=wide?1:0;const A=avoid||[],bad=o=>A.some(a=>a.t===o.i||a.map===o.map);let pool,near;
 if(ty==='b'){pool=hbMinis();near=pool.filter(o=>o.T.lv>=L-20-W*15&&o.T.lv<=L+12+W*15);if(!near.length)near=pool.slice().sort((a,b)=>Math.abs(a.T.lv-L)-Math.abs(b.T.lv-L)).slice(0,2)}
 else{pool=hbSpawn();near=ty==='n'?pool.filter(o=>o.T.lv>=L-6-W*8&&o.T.lv<=L+2+W*2):pool.filter(o=>o.T.lv>=L+4-W*2&&o.T.lv<=L+10+W*6);
  if(!near.length)near=ty==='n'?pool.filter(o=>o.T.lv<=L+2).sort((a,b)=>b.T.lv-a.T.lv).slice(0,3):pool.filter(o=>o.T.lv>L).sort((a,b)=>a.T.lv-b.T.lv).slice(0,3);
  if(!near.length)near=pool.slice().sort((a,b)=>b.T.lv-a.T.lv).slice(0,3)}
 const pref=near.filter(o=>!bad(o)),L2=pref.length?pref:near.filter(o=>!A.some(a=>a.t===o.i));const L3=L2.length?L2:near;if(!L3.length)return null;
 const o=L3[Math.floor(r()*L3.length)],Y=HB_TY[ty];return{ty,t:o.i,n:o.T.n,map:o.map,need:Y.need,have:0,cl:0}}
function hbGen(){const L=me.lv|0,r=hbRng(weekKey()+'|hb|'+me.n),b=[];for(const ty of['n','h','b']){const x=hbPick(ty,L,r,b);if(x)b.push(x)}me.hb={k:weekKey(),lv:L,b,rr:0,ch:0};save()}
function hbToday(){if(!me||me.lv<HB_MINLV)return null;if(!me.hb||me.hb.k!==weekKey()||!Array.isArray(me.hb.b))hbGen();
 for(const x of me.hb.b)if(!MT[x.t]||MT[x.t].n!==x.n){const k=MT.findIndex(T=>T.n===x.n&&!T.boss);if(k>=0)x.t=k}return me.hb}
const hbRw=x=>{const T=MT[x.t]||{exp:0,jx:0,lv:1},Y=HB_TY[x.ty];return{exp:Math.floor(T.exp*x.need*Y.f),jx:Math.floor(T.jx*x.need*Y.f),z:Math.floor(T.lv*x.need*Y.zf)}};
function hbKill(t){if(!me||!me.hb||me.hb.k!==weekKey())return;for(const x of me.hb.b)if(x.t===t&&!x.cl&&x.have<x.need){x.have++;if(x.have===x.need){toast(`🎯 หมาย${HB_TY[x.ty].nm}สำเร็จ! ส่งได้ที่กิลด์นักผจญภัย`);sfx('buff')}else if(x.ty==='b'||x.have%10===0)toast(`🎯 หมายล่า ${x.n} ${x.have}/${x.need}`)}}
function hbClaim(i){const H=hbToday(),x=H&&H.b[i];if(!x||x.cl||x.have<x.need)return;const w=hbRw(x);x.cl=1;me.z+=w.z;gainExp(w.exp,w.jx);sfx('lvl');
 logAdd(`<span class="j">🎯 ส่งหมาย${HB_TY[x.ty].nm}: ${esc(x.n)} · +${w.z.toLocaleString()} z</span>`);renderBar();save(true);hbUI(dlgNpc,'ส่งหมายเรียบร้อย'+(H.b.every(y=>y.cl)&&!H.ch?' · เปิดหีบหมายล่าได้แล้ว!':''))}
function hbReroll(i){const H=hbToday(),x=H&&H.b[i];if(!x||x.cl||H.rr)return;if(me.z<HB_RR){hbUI(dlgNpc,'เงินไม่พอ');return}
 const r=hbRng(weekKey()+'|rr|'+me.n+'|'+i),y=hbPick(x.ty,me.lv|0,r,H.b.filter((_,j)=>j!==i).concat([{t:x.t,map:''}]),1);if(!y||y.t===x.t){hbUI(dlgNpc,'ไม่มีหมายอื่นให้เปลี่ยนตอนนี้');return}
 me.z-=HB_RR;H.b[i]=y;H.rr=1;sfx('equip');renderBar();save(true);hbUI(dlgNpc,`เปลี่ยนเป็น ${y.n} แล้ว`)}
function hbChest(){const H=hbToday();if(!H||H.ch||!H.b.length||!H.b.every(y=>y.cl))return;H.ch=1;me.hbw=(me.hbw|0)+1;addItem('acoin',60);
 const C=[];for(const x of H.b)for(const e of (MT[x.t]&&MT[x.t].dr)||[])if(IT[e[0]]&&IT[e[0]].k==='card')C.push(e[0]);const cd=C.length?C[Math.floor(R()*C.length)]:null;if(cd)addItem(cd,1);
 sfx('mvp');const g=`🪙 60${cd?' · '+IT[cd].n:''}`;logAdd(`<span class="j">🧰 หีบหมายล่า: ${esc(g)}</span>`);if(me.hbw===4)toast('🏅 ได้ฉายา นักล่าค่าหัว!');save(true);hbUI(dlgNpc,'ได้รับ '+g)}
const HBPIC={};function hbPic(ti){if(HBPIC[ti])return HBPIC[ti];const T=MT[ti];if(!T)return'';const sz=200,oc=rcv(sz*2,sz*2),sg=g;g=oc.getContext('2d');g.translate(sz,sz*1.55);g.scale(2,2);try{drawMob({t:ti,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:1,ph:0,hp:1,st:0},0,true)}catch(e){}finally{g=sg}return HBPIC[ti]=oc.toDataURL()}
function hbLeft(){const d=new Date(),n=new Date(d);n.setHours(0,0,0,0);n.setDate(n.getDate()+((8-n.getDay())%7||7));const ms=n-d,dd=Math.floor(ms/864e5),hh=Math.floor(ms%864e5/36e5);return dd?`${dd} วัน ${hh} ชม.`:`${hh} ชม.`}
function hbUI(n,msg){n=n||NPC.find(x=>x.k==='quest');const H=hbToday();if(!H){qTab='d';questUI(n,msg);return}
 const card=(x,i)=>{const T=MT[x.t]||{n:x.n,lv:0},Y=HB_TY[x.ty],w=hbRw(x),done=x.have>=x.need,ht=Math.round(Math.min(230,Math.max(118,118*30/(T.r||30)))),M=MAPS[x.map];
  return`<div class="hbc" style="transform:rotate(${[-1.2,.8,-.5][i]||0}deg)"><i class="hbpin"></i><div class="hbt">ประกาศจับ</div><div class="hbl" style="background:${Y.c}">หมาย${Y.nm}</div>
  <div class="hbp"><img src="${hbPic(x.t)}" alt="" style="height:${ht}px;margin-top:${Math.round(ht*.05)}px"></div><div class="hbn">${esc(T.n)}</div><div class="hbm">Lv${T.lv} · ${esc(M?M.n:'')}</div>
  <div class="hbb"><i style="width:${cl(x.have/x.need,0,1)*100}%"></i></div><div class="hbk">${Math.min(x.have,x.need)} / ${x.need} ${x.ty==='b'?'ครั้ง':'ตัว'}</div>
  <div class="hbr">EXP ${w.exp.toLocaleString()} · 💰 ${w.z.toLocaleString()}</div>
  ${x.cl?'':done?`<button class="big" data-hbdo="${i}" style="margin-top:5px;width:100%;min-height:32px;font-size:12px">ส่งหมาย</button>`:H.rr?'':`<button data-hbrr="${i}" style="margin-top:5px;width:100%;min-height:28px;font-size:10.5px;opacity:.85" ${me.z>=HB_RR?'':'disabled'}>🔄 เปลี่ยน ${HB_RR.toLocaleString()}z</button>`}
  ${x.cl?'<div class="hbs">สำเร็จ!</div>':''}</div>`};
 const nd=H.b.filter(x=>x.cl).length,all=H.b.length&&nd===H.b.length;
 const h=qTabs()+`<p style="margin:0 0 8px;font-size:13px">"หมายใหม่ทุกวันจันทร์ · ปาร์ตี้ล่าด้วยกันนับให้ทุกคน" · รีเซ็ตใน <b>${hbLeft()}</b>${H.rr?' · เปลี่ยนหมายแล้วสัปดาห์นี้':''}</p>${msg?`<p class="gold">${esc(msg)}</p>`:''}
 <div class="hbw"><div class="hbg">${H.b.map(card).join('')}</div></div>
 <div class="hbch"><div style="font-size:34px;flex:none">🧰</div><div style="flex:1;min-width:0;font-size:12px;line-height:1.35"><b>หีบหมายล่า</b> (ส่งครบ ${H.b.length} ใบ)<br>🪙 เหรียญนักผจญภัย 60 · การ์ดสุ่มจากมอนในหมาย<br><span style="color:#7a5a30">ส่งแล้ว ${nd}/${H.b.length} · ครบ 4 สัปดาห์ได้ฉายา <b>นักล่าค่าหัว</b> (${Math.min(me.hbw|0,4)}/4)</span></div>
 ${H.ch?'<small class="ok" style="flex:none">เปิดแล้ว</small>':`<button class="big" data-hbchest="1" ${all?'':'disabled'} style="flex:none;width:auto;min-width:0;padding:0 12px;min-height:40px;font-size:13px">${all?'เปิดหีบ':'ยังไม่ครบ'}</button>`}</div>`;
 openDlg(n.n,h,n,'quest')}
