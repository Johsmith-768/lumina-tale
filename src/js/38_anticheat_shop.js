/* ---------- anti-cheat: every client sanity-checks the others; the owner keeps a ban list ---------- */
const BAN=new Map(),SUS=new Map();
const banned=by=>!!by&&(BAN.has(by)||gmBlk(by));
const susOf=o=>!!o&&(o.sus||(!!o.by&&SUS.has(o.by)));
function banWatch(){gmWatch();if(banWatch.on||!cloud.db)return;banWatch.on=1;try{cloud.db.doc('bans/list').onSnapshot(sn=>{let v=null;try{v=sn&&typeof sn.data==='function'?sn.data():sn}catch(e){}BAN.clear();if(v&&Array.isArray(v.ids))for(const id of v.ids.slice(0,500))if(typeof id==='string')BAN.set(id,v.n&&typeof v.n[id]==='string'?clip(v.n[id],20):'?');BAN.rdy=1;bnT=0;banApply()},()=>{})}catch(e){}}
function blockScreen(t,m){if(document.getElementById('kick'))return;const d=document.createElement('div');d.id='kick';d.innerHTML=`<div><b>${esc(t)}</b><p>${esc(m)}</p><button class="big" onclick="location.reload()">โหลดใหม่</button></div>`;document.body.appendChild(d)}
function banApply(){if(cloud.uid&&banned(cloud.uid)&&!cloud.gm){if(me){KICKED=true;for(const r of[rm,lob,glob])try{if(r)r.leave()}catch(e){}rm=null;lob=null;glob=null;others.clear()}blockScreen('บัญชีนี้ถูกระงับ','เจ้าของเกมระงับบัญชีนี้ไม่ให้เล่นออนไลน์');return}
 for(const[k,o]of[...others])if(banned(o.by))others.delete(k);for(const[k,p]of[...globPeers])if(banned(p.__by))globPeers.delete(k);if(dlgKind==='mod')modUI()}
async function banSet(by,name,on){if(!cloud.gm||!cloud.db||!by)return;const ids=[...BAN.keys()],n=Object.fromEntries(BAN);
 if(on){if(!ids.includes(by))ids.push(by);n[by]=clip(String(name||'?'),20)}else{const i=ids.indexOf(by);if(i>=0)ids.splice(i,1);delete n[by]}
 try{await cloud.db.doc('bans/list').set({ids,n,t:Date.now()});bnT=0;toast(on?`แบน ${clip(String(name||''),14)} แล้ว`:'ยกเลิกการแบนแล้ว')}catch(e){toast('บันทึกรายชื่อแบนไม่ได้ ('+(e&&e.code||'error')+')')}}
function susMark(k,o,pr,why){o.sus=true;const key=o.by||k;const old=SUS.get(key);const w=[...new Set([...(old?old.why:[]),...why])].slice(0,6);SUS.set(key,{n:clip(String(pr.n||'?'),14),why:w,by:o.by||'',t:now()});
 if(!old){sys(`⚠️ ตรวจพบความผิดปกติจาก ${clip(String(pr.n||'?'),14)} (${w.join(', ')}) — จะแลกของหรือซื้อขายกับคนนี้ไม่ได้`);if(cloud.gm)toast(`⚠️ ผู้ต้องสงสัย: ${clip(String(pr.n||'?'),14)}`)}if(TR&&TR.peer===k&&TR.s!=='cm')trCancel('อีกฝ่ายถูกตรวจพบความผิดปกติ ยกเลิกการแลก');electHost()}
const hitCap=pr=>{if(pr.gm)return 99999;const lv=cl(+pr.lv|0,1,120);return cl(18*lv*lv,3000,99999)};
function dmgChk(o,d,hc){d=cl(+d|0,0,99999);if(d<=hc)return d;const A=o.ac,t=now();if(A&&(!A.dt||t-A.dt>1000)){A.dt=t;A.k.push([t,'ดาเมจสูงเกินเลเวล'])}return hc}
function susCheck(k,o,pr){if(pr.gm)return;const t=now(),A=o.ac||(o.ac={st:t,d:0,j:0,js:t,hs:-1,ht:t,k:[]}),why=[];const c=pr.c,lv=+pr.lv,jl=+pr.jl;
 if(CLS[c]){if(!(lv>=1&&lv<=(isThird(c)?120:99)))why.push('เลเวลเกินเพดาน');if(!(jl>=1&&jl<=jmax(c)))why.push('Job Lv เกินเพดาน')}
 if((+pr.wr||0)>10)why.push('ตีบวกเกิน +10');if(+pr.mhp>3e6||+pr.hp>(+pr.mhp||1)*1.25+100)why.push('HP ผิดปกติ');
 const bad=(a,ri,ci)=>Array.isArray(a)&&((+a[ri]||0)>10||(Array.isArray(a[ci])&&a[ci].length>5)||(IT[a[ri-2]]&&IT[a[ri-2]].k==='eq'&&(+a[ri-1]||0)>1&&!stackable(a[ri-2])));
 if(pr.tr&&Array.isArray(pr.tr.o)&&pr.tr.o.some(a=>bad(a,2,3)))why.push('ของในข้อเสนอผิดปกติ');
 if(pr.vd&&Array.isArray(pr.vd.it)&&pr.vd.it.some(a=>Array.isArray(a)&&((+a[3]||0)>10||(Array.isArray(a[4])&&a[4].length>5))))why.push('ของในร้านผิดปกติ');
 const x=+pr.x,y=+pr.y;if(Number.isFinite(x)&&Number.isFinite(y)){if(A.px!=null&&!pr.dead){const d=Math.hypot(x-A.px,y-A.py);if(d>320)A.j++;else if(d>80)A.b=(A.b||0)+1;else A.d+=d}A.px=x;A.py=y}
 if(t-A.st>=3000){if(A.d/((t-A.st)/1000)>165*1.8)A.k.push([t,'เดินเร็วผิดปกติ']);A.d=0;A.st=t}
 if(t-A.js>=30000){if(A.j>10)A.k.push([t,'วาร์ปถี่ผิดปกติ']);if((A.b||0)>60)A.k.push([t,'เคลื่อนที่กระโดดผิดปกติ']);A.j=0;A.b=0;A.js=t}
 if(Array.isArray(pr.h)&&pr.h.length){const sq=mx(pr.h);if(A.hs<0){A.hs=sq;A.ht=t}else if(t-A.ht>=5000){if((sq-A.hs)/((t-A.ht)/1000)>80)A.k.push([t,'โจมตีถี่ผิดปกติ']);A.hs=sq;A.ht=t}}
 A.k=A.k.filter(e=>t-e[0]<60000);if(A.k.length>=3)why.push(A.k[A.k.length-1][1]);if(why.length)susMark(k,o,pr,why)}
function modUI(){if(!cloud.gm)return;const S=[...SUS.values()],B=[...BAN.entries()];
 openDlg('🛠️ เครื่องมือเจ้าของเกม',gmTabsH()+`<p style="margin:0 0 4px"><b>ผู้ต้องสงสัยที่เจอในรอบนี้</b></p>${S.length?S.map(e=>`<div class="vrow"><span class="vn"><b>${esc(e.n)}</b><br><small>${esc(e.why.join(', '))}</small></span>${e.by&&!BAN.has(e.by)?`<button class="warn" data-ban="${esc(e.by)}" data-bn="${esc(e.n)}">แบน</button>`:''}</div>`).join(''):'<p class="note">ยังไม่พบ</p>'}
  <p style="margin:12px 0 4px"><b>ถูกแบน ${B.length} บัญชี</b></p>${B.length?B.map(([id,n])=>`<div class="vrow"><span class="vn"><b>${esc(n)}</b><br><small>${esc(id.slice(0,10))}…</small></span><button data-unban="${esc(id)}">ยกเลิกแบน</button></div>`).join(''):'<p class="note">ยังไม่มี</p>'}
  <p class="note" style="margin:10px 0 0">ทุกเครื่องช่วยตรวจค่าของผู้เล่นคนอื่น ถ้าผิดปกติจะขึ้น ⚠️ และแลกของหรือซื้อขายด้วยไม่ได้ · คนที่ถูกแบนจะหายไปจากเกมของทุกคน และเข้าเล่นออนไลน์ไม่ได้ (แบนตามบัญชี สร้างตัวใหม่ก็ไม่หลุด)${tlOn()?' · 🛡️ เซิร์ฟเวอร์กันบัญชีที่ถูกแบนให้ด้วย':''} · แตะตัวผู้เล่นเพื่อแบนได้โดยตรง</p>`,null,'mod')}
let banArm='';

/* ---------- buy / sell confirmation sheet, valuables guard, buy-back ---------- */
let CF=null,QBUY=false;try{QBUY=localStorage.getItem('lumina-qbuy')==='1'}catch(e){}
const BB=[];
const isValuable=x=>!!x&&((x.r|0)>0||(Array.isArray(x.c)&&x.c.length>0)||!!x.xs||['rare','boss','card'].includes(rar(x.id)));
function cfClose(){CF=null;const a=$('#cfS'),b=$('#cfB');if(a)a.remove();if(b)b.remove()}
function cfOpen(o){cfClose();CF=Object.assign({q:1,min:1,max:1,dk:dlgKind,dn:dlgNpc},o);CF.max=Math.max(CF.min,CF.max|0);CF.q=cl(CF.q|0,CF.min,CF.max);
 const bk=document.createElement('div');bk.id='cfB';bk.addEventListener('click',cfClose);document.body.appendChild(bk);
 const d=document.createElement('div');d.id='cfS';d.className='win';d.addEventListener('click',cfClick);document.body.appendChild(d);cfRender();sfx('ui',.6)}
function cfItem(x,sub,val){return`<div class="itm${val?' val':''}"><img src="${iconURL(x.id)}" alt=""><div><b>${esc(inm(x))}</b>${sub?`<small>${sub}</small>`:''}</div></div>`}
function cfRender(){const d=$('#cfS');if(!d||!CF)return;const r=CF.calc(CF.q)||{};
 const qty=CF.max>1?`<div class="qty"><button data-cfq="-1">−</button><div class="v">${CF.q}</div><button data-cfq="1">+</button><button data-cfs="1">1</button><button data-cfs="10">10</button><button data-cfs="max">สูงสุด</button></div>`:'';
 d.innerHTML=`<h3>${esc(CF.title)}${CF.val?' <span class="tag">ของมีค่า</span>':''}</h3>${CF.head||''}${qty}${r.alert||''}${(r.rows||[]).map(([a,b])=>`<div class="row"><span>${a}</span><b>${b}</b></div>`).join('')}${CF.foot?`<p class="note" style="margin:6px 0 0">${CF.foot}</p>`:''}${r.err?`<p class="cfErr">${esc(r.err)}</p>`:''}
 <div class="btns"><button data-cfx="1">ยกเลิก</button>${CF.val?`<button class="hold" data-cfhold="1"${r.err?' disabled':''}><i></i><span>กดค้างไว้เพื่อ${esc(CF.verb)}</span></button>`:`<button class="ok${CF.danger?' danger':''}" data-cfok="1"${r.err?' disabled':''}>${esc(r.okLabel||CF.verb)}</button>`}</div>`;
 const hb=d.querySelector('[data-cfhold]');if(hb&&!r.err)cfHold(hb)}
function cfDo(){if(!CF)return;const f=CF.ok,q=CF.q;cfClose();f(q)}
function cfClick(e){const b=e.target.closest('button');if(!b||!CF||b.disabled)return;const k=b.dataset;
 if(k.cfx){cfClose();return}if(k.cfq){CF.q=cl(CF.q+(+k.cfq),CF.min,CF.max);cfRender();return}
 if(k.cfs){CF.q=k.cfs==='max'?CF.max:cl(+k.cfs,CF.min,CF.max);cfRender();return}if(k.cfok)cfDo()}
function cfHold(b){let t0=0,raf=0;const bar=b.querySelector('i'),stop=()=>{t0=0;cancelAnimationFrame(raf);if(bar)bar.style.width='0'};
 const step=()=>{if(!t0||!CF)return;const p=Math.min(1,(now()-t0)/1000);if(bar)bar.style.width=(p*100)+'%';if(p>=1){t0=0;cfDo();return}raf=requestAnimationFrame(step)};
 b.addEventListener('pointerdown',e=>{e.preventDefault();t0=now();step()});for(const ev of['pointerup','pointerleave','pointercancel'])b.addEventListener(ev,stop);
 b.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();cfDo()}})}
const zTo=(a,b)=>`${a.toLocaleString()} → <span class="${b<a?'neg':'pos'}">${b.toLocaleString()} z</span>`;
function doBuy(id,q,eqNow){const I=IT[id];if(!I||!dlgNpc)return;q=cl(q|0,1,999);const c=buyP(id)*q;if(me.z<c){shopUI(dlgNpc,'เงินไม่พอจ้า');return}if(weight(me)+I.w*q>der(me).maxw){shopUI(dlgNpc,'ของจะหนักเกินไป');return}me.z-=c;const x=addItem(id,q);let msg=`ซื้อ${I.n} x${q} แล้ว`;if(eqNow&&x&&I.k==='eq'&&equip(x))msg=`ซื้อและสวม${I.n}แล้ว`;save();renderBar();sfx('pick',.7);shopUI(dlgNpc,msg)}
function cfBuy(id,q0,eqNow){const I=IT[id];if(!I)return;const p=Math.max(1,buyP(id)),stk=I.k!=='eq',room=Math.floor((der(me).maxw-weight(me))/Math.max(1,I.w)),mx=stk?Math.max(1,Math.min(999,Math.floor(me.z/p),room)):1;
 cfOpen({title:'ยืนยันการซื้อ',verb:'ซื้อ',q:q0,max:mx,head:cfItem({id,q:1},esc(itemDesc({id,q:1}))),ok:q=>doBuy(id,q,eqNow),
  calc:q=>{const c=p*q,w0=weight(me),w1=w0+I.w*q,mw=der(me).maxw;return{rows:[['ราคาต่อชิ้น',`${p.toLocaleString()} z`],['ราคารวม',`<span class="gold">${c.toLocaleString()} z</span>`],['เงินของคุณ',zTo(me.z,me.z-c)],['น้ำหนัก',`${w0.toLocaleString()} → <span class="${w1>mw?'neg':''}">${w1.toLocaleString()}</span> / ${mw.toLocaleString()}`]],err:me.z<c?'เงินไม่พอ':w1>mw?'ของจะหนักเกินไป':'',okLabel:stk?`ซื้อ x${q}`:'ซื้อ'}}})}
function bbPush(x,q,p){BB.unshift({id:x.id,q,r:x.r|0,c:Array.isArray(x.c)?x.c.slice():[],xs:x.xs?1:0,sn:x.sn,p,t:now()});if(BB.length>10)BB.length=10}
function doSell(u,q){const x=invFind(u);if(!x||x.lk||isEq(x)||!dlgNpc||IT[x.id].nt)return;q=cl(q|0,1,x.q);const p=sellP(x.id)*q;bbPush(x,q,p);me.z+=p;delItem(x,q);save();renderBar();sfx('pick',.7);shopUI(dlgNpc,`ขายได้ ${p.toLocaleString()} z`)}
function cfSell(u,all){const x=invFind(u);if(!x||x.lk||isEq(x))return;if(IT[x.id]&&IT[x.id].nt){toast('ไอเทมผูกกับตัวละคร ขายไม่ได้');return}const p=sellP(x.id),val=isValuable(x),nc=Array.isArray(x.c)?x.c.length:0;
 const why=[(x.r|0)>0?`ตีบวก +${x.r}`:'',nc?`มีการ์ด ${nc} ใบเสียบอยู่`:'',x.xs?'เจาะช่องเพิ่มแล้ว':'',!(x.r|0)&&!nc&&!x.xs?'เป็นของหายาก':''].filter(Boolean).join(' · ');
 cfOpen({title:'ยืนยันการขาย',verb:'ขาย',val,q:all?x.q:1,max:x.q,head:cfItem(x,nc?x.c.map(c=>'['+esc(IT[c].n)+']').join(' '):'',val),foot:'ขายแล้วซื้อคืนได้ที่แท็บ "ซื้อคืน" จนกว่าจะออกจากเกม',ok:q=>doSell(u,q),
  calc:q=>{const g=p*q;return{alert:val?`<div class="alert">⚠️ ไอเทมนี้${esc(why)}${nc?'<br><b>การ์ดจะหายไปพร้อมกับไอเทม</b>':''}</div>`:'',rows:[['ขายได้',`<span class="gold">${g.toLocaleString()} z</span>`],['เงินของคุณ',zTo(me.z,me.z+g)]],okLabel:x.q>1?`ขาย x${q}`:'ขาย'}}})}
function cfSellAll(){if(!dlgNpc)return;const xs=me.inv.filter(x=>IT[x.id]&&IT[x.id].k==='etc'&&!isEq(x)&&!x.lk&&!isValuable(x)&&sellP(x.id)>0);if(!xs.length){shopUI(dlgNpc,'ไม่มีของหมวดอื่น ๆ ให้ขาย');return}
 const tot=xs.reduce((a,x)=>a+sellP(x.id)*x.q,0),n=xs.reduce((a,x)=>a+x.q,0);
 cfOpen({title:'ขายของหมวด "อื่น ๆ" ทั้งหมด',verb:'ขายทั้งหมด',head:`<p class="note" style="margin:0 0 4px">${xs.length} รายการ · ${n} ชิ้น · ไม่รวมของที่สวมใส่ การ์ด และของมีค่า</p><div class="lst">${xs.map(x=>`<div><span><img src="${iconURL(x.id)}" alt=""> ${esc(inm(x))} x${x.q}</span><b>${(sellP(x.id)*x.q).toLocaleString()} z</b></div>`).join('')}</div>`,
  calc:()=>({rows:[['รวม',`<span class="gold">${tot.toLocaleString()} z</span>`],['เงินของคุณ',zTo(me.z,me.z+tot)]],okLabel:'ขายทั้งหมด'}),
  ok:()=>{if(!dlgNpc)return;let p=0;for(const x of xs){const y=invFind(x.u);if(!y||isEq(y))continue;const v=sellP(y.id)*y.q;bbPush(y,y.q,v);p+=v;delItem(y,y.q)}me.z+=p;save();renderBar();sfx('pick',.7);shopUI(dlgNpc,p?`ขายได้ ${p.toLocaleString()} z`:'ไม่มีของหมวดอื่น ๆ ให้ขาย')}})}
function bbBuy(i){const e=BB[i|0];if(!e||!dlgNpc)return;if(me.z<e.p){shopUI(dlgNpc,'เงินไม่พอจ้า');return}if(weight(me)+(IT[e.id]?IT[e.id].w:0)*e.q>der(me).maxw){shopUI(dlgNpc,'ของจะหนักเกินไป');return}
 me.z-=e.p;if(stackable(e.id))addItem(e.id,e.q);else addItem(e.id,1,Object.assign({r:e.r,c:e.c},e.xs?{xs:1}:{},snX(e.sn)));BB.splice(i|0,1);save();renderBar();sfx('pick',.7);shopUI(dlgNpc,`ซื้อคืน ${IT[e.id].n} แล้ว`)}
function cfVend(k,u,n0){const o=others.get(k);if(!o||!o.p.vd){toast('ร้านนี้ปิดแล้ว');return}const a=(o.p.vd.it||[]).find(a=>Array.isArray(a)&&String(a[0])===u);if(!a||!IT[a[1]]){vendUI(k,'ของชิ้นนี้ขายไปแล้ว');return}
 const id=a[1],pr=Math.max(1,a[6]|0),st=Math.max(1,a[2]|0),x={id,q:1,r:a[3]|0,c:Array.isArray(a[4])?a[4].filter(c=>IT[c]):[],xs:a[5]?1:0},stk=stackable(id);
 const npc=Object.values(SHOPS).some(L=>L.includes(id))?buyP(id):0,ratio=npc?pr/npc:0;
 cfOpen({title:'ซื้อจากร้านผู้เล่น',verb:'ซื้อ',q:n0,max:stk?Math.max(1,Math.min(st,Math.floor(me.z/pr)||1)):1,ok:q=>vendBuy(k,u,q),
  head:`<div class="row" style="margin-top:-4px"><span>🏪 ${esc(clip(String(o.p.vd.n||''),20))}</span><b>โดย ${esc(clip(String(o.p.n||''),14))}</b></div>`+cfItem(x,(x.c.length?x.c.map(c=>'['+esc(IT[c].n)+']').join(' ')+' · ':'')+`เหลือในร้าน ${st}`),
  calc:q=>{const c=pr*q,w1=weight(me)+IT[id].w*q,mw=der(me).maxw;return{alert:ratio>=3?`<div class="alert o">⚠️ ราคาชิ้นละ ${pr.toLocaleString()} z <b>${(r=>LANG==='en'?`${r}× the NPC price`:`แพงกว่าร้าน NPC ${r} เท่า`)(ratio>=10?Math.round(ratio):Math.round(ratio*10)/10)}</b> (ร้านในเมืองขาย ${npc.toLocaleString()} z)</div>`:'',
   rows:[['ราคาต่อชิ้น',`${pr.toLocaleString()} z`],['ราคารวม',`<span class="gold">${c.toLocaleString()} z</span>`],['เงินของคุณ',zTo(me.z,me.z-c)]],err:me.z<c?'เงินไม่พอ':w1>mw?'ของจะหนักเกินไป':'',okLabel:stk?`ซื้อ x${q}`:'ซื้อ'}}})}
