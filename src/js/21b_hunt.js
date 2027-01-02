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
/* the whole beast, cut to its own edges: no feet or weapon falls outside the frame (v0.99663) */
const HBPIC={};function hbPic(ti){if(HBPIC[ti])return HBPIC[ti];if(!MT[ti])return'';const sz=640,oc=rcv(sz,sz),sg=g;g=oc.getContext('2d',{willReadFrequently:true});g.translate(sz/2,sz*.66);g.scale(2,2);try{drawMob({t:ti,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:1,ph:0,hp:1,st:0},0,true)}catch(e){}finally{g=sg}
 return HBPIC[ti]=hbCut(oc)}
function hbCut(oc){const sz=640,d=oc.getContext('2d').getImageData(0,0,sz,sz).data;let a=sz,b=sz,c=-1,e=-1;for(let y=0;y<sz;y+=2)for(let x=0;x<sz;x+=2)if(d[(y*sz+x)*4+3]>60){if(x<a)a=x;if(x>c)c=x;if(y<b)b=y;if(y>e)e=y}
 if(c<0)return'';a=Math.max(0,a-4);b=Math.max(0,b-4);c=Math.min(sz,c+6);e=Math.min(sz,e+6);const k=Math.min(1,280/Math.max(c-a,e-b)),o=rcv(Math.ceil((c-a)*k),Math.ceil((e-b)*k));o.getContext('2d').drawImage(oc,a,b,c-a,e-b,0,0,o.width,o.height);return o.toDataURL()}
const HBCH='<svg viewBox="0 0 64 56" width="58" height="51" aria-hidden="true" style="flex:none"><path d="M7 25C7 11 14 5 23 5h18c9 0 16 6 16 20z" fill="#c9803c" stroke="#4a2810" stroke-width="2.4"/><path d="M12 20c1-7 5-10 11-10h16" fill="none" stroke="#f0b878" stroke-width="2.6" stroke-linecap="round"/><path d="M7 25h50v22a4 4 0 0 1-4 4H11a4 4 0 0 1-4-4z" fill="#a8602a" stroke="#4a2810" stroke-width="2.4"/><path d="M9 36h46" stroke="#7a4218" stroke-width="1.6"/><path d="M15 6.5v44M49 6.5v44" stroke="#4a2810" stroke-width="7.4"/><path d="M15 8v41.6M49 8v41.6" stroke="#f2c04a" stroke-width="4.4"/><path d="M6 25h52" stroke="#4a2810" stroke-width="6.4"/><path d="M7.4 25h49.2" stroke="#f2c04a" stroke-width="3.6"/><rect x="25.5" y="20" width="13" height="14" rx="3" fill="#ffe08a" stroke="#4a2810" stroke-width="2.2"/><circle cx="32" cy="26" r="2.1" fill="#4a2810"/><path d="M32 26v4.4" stroke="#4a2810" stroke-width="2"/></svg>';
function hbLeft(){const d=new Date(),n=new Date(d);n.setHours(0,0,0,0);n.setDate(n.getDate()+((8-n.getDay())%7||7));const ms=n-d,dd=Math.floor(ms/864e5),hh=Math.floor(ms%864e5/36e5);return dd?`${dd} วัน ${hh} ชม.`:`${hh} ชม.`}
function hbUI(n,msg){n=n||NPC.find(x=>x.k==='quest');const H=hbToday();if(!H){qTab='d';questUI(n,msg);return}
 const card=(x,i)=>{const T=MT[x.t]||{n:x.n,lv:0},Y=HB_TY[x.ty],w=hbRw(x),done=x.have>=x.need,M=MAPS[x.map];
  return`<div class="hbc${x.cl?' hbd':''}"><i class="hbpin"></i><div class="hbp"><img ${HBPIC[x.t]||window.__nojob?`src="${hbPic(x.t)}"`:`data-wmp="h_${x.t}" style="opacity:0"`} alt="">${x.cl?'<div class="hbs">ส่งแล้ว</div>':''}</div>
  <div class="hbx"><div class="hbt"><b>ประกาศจับ</b><span style="background:${Y.c}">${Y.nm}</span></div><div class="hbn">${esc(T.n)}</div><div class="hbm"><span>Lv${T.lv}</span> <span>${esc(M?M.n:'')}</span></div>
  <div class="hbb"><i style="width:${cl(x.have/x.need,0,1)*100}%"></i><b>${Math.min(x.have,x.need)} / ${x.need}</b></div>
  <div class="hbf"><div class="hbr"><span>EXP ${w.exp.toLocaleString()}</span><span>💰 ${w.z.toLocaleString()}</span></div>${x.cl?'':done?`<button class="big" data-hbdo="${i}">ส่งหมาย</button>`:H.rr?'':`<button data-hbrr="${i}" ${me.z>=HB_RR?'':'disabled'}>🔄 เปลี่ยน<small>${HB_RR.toLocaleString()}z</small></button>`}</div></div></div>`};
 const nd=H.b.filter(x=>x.cl).length,all=H.b.length&&nd===H.b.length;
 const h=qTabs()+`<p class="kft">ปาร์ตี้ล่าด้วยกันนับให้ทุกคน${H.rr?' · เปลี่ยนหมายแล้วสัปดาห์นี้':''}</p>
 <div class="hbw"><div class="hbg">${H.b.map(card).join('')}</div></div>
 <div class="hbch">${HBCH}<div class="hbct"><b>หีบหมายล่า</b><span>🪙 เหรียญนักผจญภัย 60</span><span>🃏 การ์ดสุ่มจากมอนในหมาย</span></div>
 ${H.ch?'<small class="ok" style="flex:none">เปิดหีบแล้ว</small>':`<button class="big" data-hbchest="1" ${all?'':'disabled'} style="flex:none;width:auto;min-width:0;padding:0 12px;min-height:40px;font-size:13px">${all?'เปิดหีบ':`ส่งแล้ว ${nd}/${H.b.length}`}</button>`}</div><p class="kft">เปิดหีบครบ 4 สัปดาห์ ได้ฉายา <b>นักล่าค่าหัว</b> (${Math.min(me.hbw|0,4)}/4)</p>`;
 winShow({n,s:`รีเซ็ตใน ${hbLeft()}`,b:'"หมายใหม่ทุกวันจันทร์"',m:msg,h},'quest','h')}
