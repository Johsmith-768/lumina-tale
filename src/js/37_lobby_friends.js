/* ---------- lobby: Diablo 2 style room list, shared through one global room ---------- */
const LBIC=['⚔️','🐉','🌱','🗼','🔥','❄️','💀','🏰'],LBMX=[2,4,6,8,16],LBML=[0,30,50,70];
let glob=null,globCs=0,globCh=null,lbTab='all',lbForm=null,pendChar=null;const globPeers=new Map(),lbLog=[];
const lbHash=s=>{let h=5381;for(const c of String(s))h=(h*33^c.charCodeAt(0))>>>0;return h.toString(36)};
function lbMeta(m){if(!m||typeof m!=='object'||typeof m.k!=='string')return null;const k=m.k.toLowerCase().replace(/[^a-z0-9_.-]/g,'').slice(0,20);if(!k)return null;
 return{k,t:clip(String(m.t||k),24),ic:LBIC.includes(m.ic)?m.ic:'⚔️',mx:LBMX.includes(m.mx|0)?m.mx|0:8,ml:LBML.includes(m.ml|0)?m.ml|0:0,pw:typeof m.pw==='string'?m.pw.slice(0,16):'',pv:m.pv?1:0,h:m.h?1:0,by:clip(String(m.by||''),14)}}
const MAINRM={k:'main',t:'ลานกลางลูมินา',ic:'🏰',mx:16,ml:0,pw:'',pv:0,h:0,by:''};
function lbChar(){return pendChar||(valid(slots[selSlot])?slots[selSlot]:null)}
async function globJoin(){if(glob)return;const ns=await roomP;if(!ns){lbRender();return}roomNS=roomNS||ns;try{const r=await ns.join('lf-lobby');if(glob||KICKED){r.leave().catch(()=>{});return}glob=r;r.onPeers(onGlob,()=>{if(glob===r){glob=null;globPeers.clear();lbRender();if(!KICKED)setTimeout(globJoin,4000)}})}catch(e){glob=null;if(!KICKED)setTimeout(globJoin,6000)}globPush();lbRender()}
function globPush(){if(!glob||KICKED)return;if(me&&me.gi&&cloud.gm){glob.presence({gmh:1}).catch(()=>{});return}const s=me||lbChar();glob.presence({gmh:0,n:s?clip(s.n,14):'?',c:s&&CLS[s.c]?s.c:'nv',lv:s?s.lv|0:1,st:me?1:0,mp:me&&MAP?MAP.id:'',rm:me&&me.rmeta?me.rmeta:null,ch:globCh,fid:frId(),fq:frLive(FQ),fa:frLive(FA),wh:frLive(WH),iv:frLive(IV),gs:gsOut(),ac:me?acH():'',sid:me?SESS.id:'',s0:me?SESS.t0:0}).catch(()=>{})}
setInterval(globPush,5000);
function onGlob(ch){const live=new Set();for(const p of ch.peers){if(p.sameTab||p.kind!=='viewer'||banned(p.by))continue;const pr0=p.presence;if(!pr0||typeof pr0.n!=='string')continue;if(pr0.gmh===1&&p.by&&p.by===GMS.ou)continue;const pr=Object.assign({},pr0,{__by:p.by||null});live.add(p.peer);const old=globPeers.get(p.peer);
  if(Array.isArray(pr.ch)&&(!old||!Array.isArray(old.ch)||+pr.ch[0]>+old.ch[0])&&typeof pr.ch[1]==='string'){lbLog.push(`<b>${esc(clip(pr.n,14))}:</b> ${esc(clip(pr.ch[1],60))}`);if(lbLog.length>30)lbLog.shift()}
  globPeers.set(p.peer,pr);if(me&&!KICKED&&SESS.t0&&pr.sid!==SESS.id&&+pr.s0>SESS.t0&&(p.by&&cloud.uid?p.by===cloud.uid:typeof pr.ac==='string'&&pr.ac&&pr.ac===acH()))sessKick();try{frIngest(p.peer,pr)}catch(e){}try{gsIngest(p.peer,pr)}catch(e){}}
 for(const k of[...globPeers.keys()])if(!live.has(k))globPeers.delete(k);frWatch();lbRender()}
function roomList(){const R=new Map([['main',Object.assign({},MAINRM,{n:0,pl:[]})]]);const add=(m,pl)=>{const M=lbMeta(m);if(!M)return;let r=R.get(M.k);if(!r){r=Object.assign(M,{n:0,pl:[]});R.set(M.k,r)}else if(r.k!=='main'&&!r.by&&M.by)Object.assign(r,M,{n:r.n,pl:r.pl});r.n++;r.pl.push(pl)};
 for(const p of globPeers.values())if(p.st===1&&p.rm)add(p.rm,p);if(me&&me.rmeta)add(me.rmeta,{n:me.n,c:me.c,lv:me.lv,mp:MAP?MAP.id:''});return[...R.values()]}
function lbRender(){if($('#sxLob').hidden)return;const s=lbChar();const on=glob?globPeers.size+1:0;
 $('#lbOn').innerHTML=glob?`<span class="lbDot"></span> ออนไลน์ <b>${on}</b> คน`:roomOK===false?'🎮 โหมดเล่นคนเดียว':'<span class="lbDot"></span>กำลังเชื่อมต่อ…';{const o=$('#lbOff');if(o)o.hidden=roomOK!==false}
 $('#lbMe').innerHTML=s?`<canvas width="100" height="112" data-lbme="1"></canvas><div><div class="n">${esc(clip(s.n,14))}</div><div class="j">${(CLS[s.c]||CLS.nv).n} · Lv ${s.lv|0}</div></div>${s.ttl&&ACHM[s.ttl]?`<div class="tl">«${esc(ACHM[s.ttl][1])}»</div>`:''}`:'';
 const lv=s?s.lv|0:1,all=roomList().filter(r=>!r.h),f=all.filter(r=>lbTab==='all'||(lbTab==='lv'&&lv>=r.ml&&r.n<r.mx)||(lbTab==='open'&&!r.pw)||(lbTab==='pvp'&&r.pv));
 $('#lbTabs').innerHTML=[['all',`ทั้งหมด ${all.length}`],['lv','เข้าได้'],['open','ไม่ล็อก'],['pvp','PvP']].map(([k,n])=>`<button data-lbt="${k}" class="${lbTab===k?'on':''}">${n}</button>`).join('');
 f.sort((a,b)=>(b.k==='main')-(a.k==='main')||b.n-a.n);
 $('#lbList').innerHTML=f.map(r=>{const full=r.n>=r.mx,ok=lv>=r.ml&&!full,mp=(r.pl.find(p=>p.mp)||{}).mp,host=r.by||(r.pl[0]&&r.pl[0].n)||'';
  return`<button class="lbRm${full?' full':''}${ok&&r.ml&&lv>=r.ml?' hl':''}" data-lbj="${esc(r.k)}"><div class="ic">${r.ic}</div><div style="min-width:0"><div class="n">${esc(r.t)}${r.pv?'<span class="bd pv">PvP</span>':''}${r.pw?'<span class="bd lk">🔒</span>':''}</div><div class="m">${r.k==='main'?'ห้องรวมสำหรับทุกคน':esc(host)}${mp&&MAPS[mp]?' · '+esc(MAPS[mp].n):''}</div></div><div class="r"><div class="p">${full?'เต็ม':`${r.n}/${r.mx}`}</div><div class="lv">${r.ml?`Lv ${r.ml}+`:'ทุกเลเวล'}</div><div class="bars">${Array.from({length:Math.min(r.mx,16)},(_,i)=>`<i class="${i<r.n?'on':''}"></i>`).join('')}</div></div></button>`}).join('')||'<div class="lbEmpty">ยังไม่มีห้องในหมวดนี้ ลองสร้างห้องใหม่</div>';
 $('#lbLog').innerHTML=lbLog.slice(-12).map(x=>`<div>${x}</div>`).join('')||'<div style="opacity:.6">ยังไม่มีใครคุย</div>';$('#lbLog').scrollTop=1e5}
function lbModal(h){const m=$('#lbModal');if(!h){m.hidden=true;m.innerHTML='';return}m.innerHTML=`<div class="lbD">${h}</div>`;m.hidden=false}
function lbNewUI(err){const F=lbForm||(lbForm={t:(lbChar()?clip(lbChar().n,10)+' ':'')+'ปาร์ตี้',mx:8,ml:0,ic:'⚔️',pw:'',pv:0});
 lbModal(`<div class="lbDh">สร้างห้องใหม่<button data-sx="lclose">ปิด</button></div><div class="lbDb"><div class="l">ชื่อห้อง</div><input id="lbT" maxlength="24" value="${esc(F.t)}">
  <div class="l">โหมด</div><div class="lbSeg"><button data-lbf="pv" data-v="0" class="${F.pv?'':'on'}">ปกติ</button><button data-lbf="pv" data-v="1" class="${F.pv?'on':''}">⚔️ PvP</button></div>${F.pv?'<div class="note">ห้องแบบนี้ยังเล่นเหมือนห้องปกติ · อยากสู้กับผู้เล่นอื่น ไปที่ลานประลอง ทางตะวันตกของทุ่งลูมินา (Lv 30 ขึ้นไป)</div>':''}
  <div class="l">จำนวนคนสูงสุด</div><div class="lbSeg">${LBMX.slice(0,4).map(v=>`<button data-lbf="mx" data-v="${v}" class="${F.mx===v?'on':''}">${v}</button>`).join('')}</div>
  <div class="l">เลเวลขั้นต่ำ</div><div class="lbSeg">${LBML.map(v=>`<button data-lbf="ml" data-v="${v}" class="${F.ml===v?'on':''}">${v?v+'+':'ไม่จำกัด'}</button>`).join('')}</div>
  <div class="l">รหัสผ่าน (เว้นว่างถ้าไม่ล็อก)</div><input id="lbP" maxlength="12" value="${esc(F.pw)}" placeholder="ไม่ต้องใส่ก็ได้">
  <div class="l">ไอคอนห้อง</div><div class="lbSeg" style="font-size:17px">${LBIC.slice(0,6).map(v=>`<button data-lbf="ic" data-v="${v}" class="${F.ic===v?'on':''}" style="font-size:17px">${v}</button>`).join('')}</div>
  ${err?`<div class="err">${esc(err)}</div>`:''}<button class="lbB g" data-sx="lmake" style="width:100%;margin-top:14px">สร้างและเข้าห้อง</button></div>`)}
function lbSyncForm(){if(!lbForm)return;const t=$('#lbT'),p=$('#lbP');if(t)lbForm.t=t.value;if(p)lbForm.pw=p.value}
function lbJoinUI(k,err){const r=roomList().find(r=>r.k===k);if(!r){lbRender();return}const s=lbChar();if(!s)return;
 if(r.n>=r.mx){lbModal(`<div class="lbDh">${r.ic} ${esc(r.t)}<button data-sx="lclose">ปิด</button></div><div class="lbDb"><p>ห้องนี้เต็มแล้ว (${r.n}/${r.mx})</p></div>`);return}
 if((s.lv|0)<r.ml){lbModal(`<div class="lbDh">${r.ic} ${esc(r.t)}<button data-sx="lclose">ปิด</button></div><div class="lbDb"><p>ห้องนี้ต้อง Lv ${r.ml} ขึ้นไป ตอนนี้ Lv ${s.lv|0}</p></div>`);return}
 if(!r.pw&&!err){lbEnter(r);return}
 lbModal(`<div class="lbDh">${r.pw?'🔒 ':''}${esc(r.t)}<button data-sx="lclose">ปิด</button></div><div class="lbDb"><div class="note" style="margin:0 0 6px">${r.by?'ห้องของ '+esc(r.by)+' · ':''}${r.n}/${r.mx} คน${r.ml?` · Lv ${r.ml}+`:''}${r.pv?' · PvP':''}</div>
  ${r.pl.length?`<div class="note">ในห้อง: ${r.pl.slice(0,8).map(p=>`${esc(clip(p.n,12))} (${(CLS[p.c]||CLS.nv).n} ${p.lv|0})`).join(', ')}</div>`:''}
  <div class="l">ห้องนี้ล็อกไว้ ใส่รหัสผ่าน</div><input id="lbPw" maxlength="12" type="password" autocomplete="off">${err?`<div class="err">${esc(err)}</div>`:''}<button class="lbB g" data-lbjoin="${esc(r.k)}" style="width:100%;margin-top:14px">เข้าร่วม</button></div>`);setTimeout(()=>{const i=$('#lbPw');if(i)i.focus()},50)}
function lbCodeUI(err){lbModal(`<div class="lbDh">ใส่รหัสห้อง<button data-sx="lclose">ปิด</button></div><div class="lbDb"><div class="note" style="margin:0 0 6px">ห้องลับไม่โชว์ในรายการ ใครใส่รหัสเดียวกันจะเจอกัน (ภาษาอังกฤษ/ตัวเลข)</div><input id="lbCode" maxlength="20" placeholder="เช่น gang99" autocomplete="off" spellcheck="false">${err?`<div class="err">${esc(err)}</div>`:''}<button class="lbB g" data-sx="lcodego" style="width:100%;margin-top:14px">เข้าห้อง</button></div>`);setTimeout(()=>{const i=$('#lbCode');if(i)i.focus()},50)}
let lbBusy=0;async function lbEnter(meta){const s=lbChar();if(!s||!cloud.ready||lbBusy)return;if(cloud.uid&&banned(cloud.uid)&&!cloud.gm){banApply();return}const M=lbMeta(meta);if(!M)return;if(!pendChar){lbBusy=1;try{await slotFresh(selSlot)}catch(e){}lbBusy=0;if(!valid(slots[selSlot]))return}if(me)return;lbModal('');const d=pendChar?pendChar:JSON.parse(JSON.stringify(slots[selSlot]));pendChar=null;d.code=M.k;$('#code').value=M.k;
 enter(d,selSlot);me.rmeta=M;globPush();if(M.pv)setTimeout(()=>{sys('⚔️ อยากสู้กับผู้เล่นอื่น ไปที่ลานประลอง ทางตะวันตกของทุ่งลูมินา (Lv 30 ขึ้นไป) · นอกลานประลองยังตีกันไม่ได้');toast('สู้กันได้ที่ลานประลอง ในทุ่งลูมินา')},1200);sys(`เข้าห้อง "${M.t}" แล้ว`)}
$('#sxLob').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const k=b.dataset.sx;if(friendClick(b))return;if(k==='lfr'){friendUI();return}
 if(b.dataset.lbt){lbTab=b.dataset.lbt;lbRender();return}
 if(b.dataset.lbj){lbJoinUI(b.dataset.lbj);return}
 if(b.dataset.lbjoin){const r=roomList().find(r=>r.k===b.dataset.lbjoin);if(!r)return;if(r.pw&&lbHash(r.k+'|'+($('#lbPw').value||''))!==r.pw){lbJoinUI(r.k,'รหัสผ่านไม่ถูก');return}lbEnter(r);return}
 if(b.dataset.lbf){lbSyncForm();const f=b.dataset.lbf,v=b.dataset.v;lbForm[f]=f==='ic'?v:+v;lbNewUI();return}
 if(k==='lback'){pendChar=null;sxShow('sel')}else if(k==='lnew'){lbForm=null;lbNewUI()}else if(k==='lclose')lbModal('');else if(k==='lhelp')lbModal(OFFH);else if(k==='lcode')lbCodeUI();
 else if(k==='lcodego'){const c=($('#lbCode').value||'').toLowerCase().replace(/[^a-z0-9_.-]/g,'').slice(0,20);if(!c){lbCodeUI('ใส่รหัสเป็นภาษาอังกฤษหรือตัวเลข');return}const r=roomList().find(r=>r.k===c);if(r&&!r.h){lbJoinUI(c);return}lbEnter({k:c,t:'ห้องลับ '+c,ic:'🔑',mx:16,ml:0,pw:'',pv:0,h:1})}
 else if(k==='lmake'){lbSyncForm();const F=lbForm,t=clip((F.t||'').trim(),24);if(!t){lbNewUI('ตั้งชื่อห้องก่อน');return}const s=lbChar();if(s&&(s.lv|0)<F.ml){lbNewUI(`เลเวลคุณ (${s.lv|0}) ต่ำกว่าขั้นต่ำที่ตั้ง`);return}const code='r'+uid().slice(0,7);const pw=(F.pw||'').trim();lbEnter({k:code,t,ic:F.ic,mx:F.mx,ml:F.ml,pw:pw?lbHash(code+'|'+pw):'',pv:F.pv,h:0,by:s?s.n:''});if(glob){globCh=[++globCs,`★ สร้างห้อง "${t}"`];globPush()}}
 else if(k==='lsend'){const v=clip(($('#lbMsg').value||'').trim(),60);if(!v||!glob)return;globCh=[++globCs,v];globPush();lbLog.push(`<b>${esc(clip((lbChar()||{n:'ฉัน'}).n,14))}:</b> ${esc(v)}`);$('#lbMsg').value='';lbRender()}});
$('#lbMsg').addEventListener('keydown',e=>{if(e.key==='Enter'){const b=document.querySelector('[data-sx=lsend]');if(b)b.click()}});

/* ---------- friends: requests, online status, whispers, room invites (all through the lobby room) ---------- */
const FQ=[],FA=[],WH=[],IV=[],FRQ=[],frSeen=new Map();let frS=0,frOnline=new Set(),frRel='';
const frCur=()=>me||lbChar();
function frId(){const s=frCur();if(!s)return'';if(!s.fid)s.fid=uid().slice(0,6).toUpperCase();return s.fid}
const frList=()=>{const s=frCur();if(!s)return[];if(!Array.isArray(s.fr))s.fr=[];return s.fr};
const frLive=a=>a.filter(x=>now()-x.t<10000).map(x=>x.e);
function frSave(){if(me)save(true);else{try{writeLocal()}catch(e){}}}
function frPeerByFid(f){for(const[k,p]of globPeers)if(p.fid===f)return[k,p];return null}
function frSend(arr,e){arr.push({e,t:now()});while(arr.length>10)arr.shift();globPush()}
function frRequest(fid,name){fid=String(fid||'').toUpperCase().replace(/[^A-Z0-9]/g,'').slice(0,6);if(!fid)return'ใส่รหัสเพื่อนก่อน';if(fid===frId())return'นั่นคือรหัสของคุณเอง';if(frList().some(f=>f.id===fid))return'เป็นเพื่อนกันอยู่แล้ว';
 const P=frPeerByFid(fid);if(!P)return'ตอนนี้คนนี้ไม่ได้ออนไลน์ (ต้องออนไลน์ทั้งคู่ถึงจะเพิ่มเพื่อนได้)';frSend(FQ,[++frS,fid]);return`ส่งคำขอเป็นเพื่อนถึง ${clip(P[1].n,14)} แล้ว`}
function frAdd(id,p){const L=frList();if(L.some(f=>f.id===id)||L.length>=50)return;L.push({id,n:clip(String(p.n||'?'),14),c:CLS[p.c]?p.c:'nv',lv:p.lv|0});frSave()}
function frIngest(peer,pr){const my=frId();if(!my||typeof pr.fid!=='string')return;const key=t=>peer+':'+t,seen=t=>frSeen.get(key(t))||0;
 const run=(arr,t,fn)=>{if(!Array.isArray(arr))return;let mxs=seen(t);for(const e of arr){if(!Array.isArray(e)||!(e[0]>seen(t))||e[1]!==my)continue;fn(e);mxs=Math.max(mxs,e[0])}frSeen.set(key(t),Math.max(mxs,...arr.filter(Array.isArray).map(e=>+e[0]||0)))};
 run(pr.fq,'q',()=>{if(frList().some(f=>f.id===pr.fid))return;if(!FRQ.some(r=>r.id===pr.fid)){FRQ.push({id:pr.fid,n:clip(pr.n,14),c:pr.c,lv:pr.lv|0});sfx('buff');toast(`${clip(pr.n,14)} ขอเป็นเพื่อน — เปิดเมนูเพื่อนเพื่อตอบรับ`);frBadge()}});
 run(pr.fa,'a',e=>{if(e[2]===1){frAdd(pr.fid,pr);sfx('jlvl');toast(`${clip(pr.n,14)} รับเป็นเพื่อนแล้ว!`)}else toast(`${clip(pr.n,14)} ปฏิเสธคำขอเป็นเพื่อน`);frBadge()});
 run(pr.wh,'w',e=>{if(!frList().some(f=>f.id===pr.fid))return;const m=clip(String(e[2]||''),60);if(!m)return;const h=`<span class="wh">[กระซิบ] <b>${esc(clip(pr.n,14))}</b>: ${esc(m)}</span>`;if(me)logAdd(h);lbLog.push(h);sfx('ui');toast(`💬 ${clip(pr.n,14)}: ${m}`);lbRender()});
 run(pr.iv,'i',e=>{if(!frList().some(f=>f.id===pr.fid))return;const M=lbMeta(e[2]);if(!M||(me&&me.code===M.k))return;frInvite(pr,M)})}
function frInvite(pr,M){const h=`<p style="margin:0 0 8px"><b>${esc(clip(pr.n,14))}</b> ชวนคุณเข้าห้อง</p><p class="note" style="margin:0 0 10px">${M.ic} ${esc(M.t)}${M.pv?' · PvP':''}${M.pw?' · ไม่ต้องใส่รหัส':''}</p><button class="big" data-frjoin='${esc(JSON.stringify(M))}' style="margin:0">เข้าร่วม</button>`;
 sfx('mvp',.6);if(me)openDlg('คำชวนเข้าห้อง',h,null,'frinv');else lbModal(`<div class="lbDh">คำชวนเข้าห้อง<button data-sx="lclose">ปิด</button></div><div class="lbDb">${h.replace('class="big"','class="lbB g" style="width:100%;margin-top:6px"')}</div>`)}
function frSwitch(M){if(!me){lbEnter(M);return}if(me.vd)vendClose();if(TR)trCancel('ย้ายห้อง');closeDlg();
 if(lob){const o=lob;lob=null;lobOthers.clear();o.leave().catch(()=>{})}if(rm){const o=rm;rm=null;others.clear();hostPeer=myPeer;o.leave().catch(()=>{})}
 me.code=M.k;me.rmeta=M;$('#code').value=M.k;save(true);joinRoom(M.k);globPush();sys(`ย้ายไปห้อง "${M.t}" แล้ว`);toast(`เข้าห้อง ${M.t}`)}
function frBadge(){const n=FRQ.length,v=n?String(n):'';for(const b of document.querySelectorAll('[data-act=friend],[data-sx=lfr]'))if(b.dataset.frb!==v)b.dataset.frb=v}
function frWatch(){const L=frList();if(!L.length)return;const on=new Set();for(const p of globPeers.values())if(p.fid&&L.some(f=>f.id===p.fid)){on.add(p.fid);const f=L.find(f=>f.id===p.fid);if(f&&(f.lv!==(p.lv|0)||f.c!==p.c||f.n!==p.n)){f.lv=p.lv|0;f.c=CLS[p.c]?p.c:f.c;f.n=clip(p.n,14)}}
 for(const id of on)if(!frOnline.has(id)){const f=L.find(f=>f.id===id);if(f&&frOnline.size+on.size>0&&frWatch.ready)toast(`🟢 ${f.n} ออนไลน์แล้ว`)}frOnline=on;frWatch.ready=true}
function friendHTML(msg){const L=frList(),my=frId(),inRoom=me&&me.rmeta;
 const rows=L.map(f=>{const P=frPeerByFid(f.id),p=P&&P[1],on=!!p,rmT=p&&p.st===1&&p.rm?(p.rm.h?'ห้องลับ':clip(String(p.rm.t||''),18)):p?'อยู่ในล็อบบี้':'',mp=p&&p.mp&&MAPS[p.mp]?MAPS[p.mp].n:'',same=on&&inRoom&&p.rm&&p.rm.k===me.code;
  return`<div class="vrow"><span style="font-size:15px">${on?'🟢':'⚪'}</span><span class="vn"><b>${esc(f.n)}</b> <small>${(CLS[f.c]||CLS.nv).n} Lv ${f.lv}</small><br><small>${on?esc(rmT)+(mp?' · '+esc(mp):''):'ออฟไลน์'}</small></span>${on?`<button data-frwh="${f.id}">กระซิบ</button>`:''}${on&&inRoom&&!same?`<button data-friv="${f.id}">ชวน</button>`:''}<button data-frdel="${f.id}" class="warn" style="padding:0 8px">${frRel===f.id?'ยืนยันลบ':'ลบ'}</button></div>`}).join('');
 return`<div class="dv"><div><span>รหัสเพื่อนของคุณ</span><b style="letter-spacing:2px">${esc(my)}</b></div></div>
  ${FRQ.length?`<p style="margin:10px 0 4px"><b>คำขอเป็นเพื่อน</b></p>${FRQ.map(r=>`<div class="vrow"><span class="vn"><b>${esc(r.n)}</b> <small>${(CLS[r.c]||CLS.nv).n} Lv ${r.lv}</small></span><button data-frok="${r.id}">รับ</button><button data-frno="${r.id}" class="warn">ไม่รับ</button></div>`).join('')}`:''}
  <p style="margin:10px 0 4px"><b>เพื่อน ${L.length}/50</b> · ออนไลน์ ${L.filter(f=>frPeerByFid(f.id)).length}</p>${rows||'<p class="note">ยังไม่มีเพื่อน แตะตัวผู้เล่นในเกมแล้วกด "เพิ่มเพื่อน" หรือใส่รหัสเพื่อนด้านล่าง</p>'}
  <div style="display:flex;gap:6px;margin-top:10px"><input id="frCode" maxlength="6" placeholder="รหัสเพื่อน 6 ตัว" style="flex:1;min-width:0;font:15px Mitr,sans-serif;padding:6px 10px;border-radius:9px;border:2px solid #c9d4ee;text-transform:uppercase"><button data-fradd="1">เพิ่ม</button></div>
  ${msg?`<p style="font-weight:600;margin:8px 0 0">${esc(msg)}</p>`:''}<p class="note" style="margin:8px 0 0">ต้องออนไลน์ทั้งคู่ถึงจะเพิ่มเพื่อน กระซิบ หรือชวนเข้าห้องได้ · คำชวนเข้าห้องข้ามรหัสผ่านให้</p>`}
function friendUI(msg){frBadge();if(me)openDlg('เพื่อน',friendHTML(msg),null,'friend');else lbModal(`<div class="lbDh">เพื่อน<button data-sx="lclose">ปิด</button></div><div class="lbDb" style="max-height:70vh;overflow:auto">${friendHTML(msg)}</div>`)}
function friendClick(b){const d=b.dataset;
 if(d.fradd){const v=(document.getElementById('frCode')||{}).value||'';friendUI(frRequest(v));return true}
 if(d.frok){const r=FRQ.find(r=>r.id===d.frok);if(r){frAdd(r.id,r);FRQ.splice(FRQ.indexOf(r),1);frSend(FA,[++frS,r.id,1]);toast(`เป็นเพื่อนกับ ${r.n} แล้ว`)}friendUI();return true}
 if(d.frno){const r=FRQ.find(r=>r.id===d.frno);if(r){FRQ.splice(FRQ.indexOf(r),1);frSend(FA,[++frS,r.id,0])}friendUI();return true}
 if(d.frwh){const f=frList().find(f=>f.id===d.frwh);if(!f)return true;const m=prompt(`กระซิบถึง ${f.n}`,'');if(m&&m.trim()){const v=clip(m.trim(),60);frSend(WH,[++frS,f.id,v]);const h=`<span class="wh">[ถึง ${esc(f.n)}] ${esc(v)}</span>`;if(me)logAdd(h);lbLog.push(h)}friendUI();return true}
 if(d.friv){const f=frList().find(f=>f.id===d.friv);if(f&&me&&me.rmeta){frSend(IV,[++frS,f.id,me.rmeta]);friendUI(`ส่งคำชวนถึง ${f.n} แล้ว`)}return true}
 if(d.frdel){if(frRel!==d.frdel){frRel=d.frdel;friendUI();setTimeout(()=>{frRel=''},4000);return true}const L=frList(),i=L.findIndex(f=>f.id===d.frdel);if(i>=0){L.splice(i,1);frSave()}frRel='';friendUI();return true}
 if(d.frjoin){let M=null;try{M=lbMeta(JSON.parse(d.frjoin))}catch(e){}if(M){lbModal('');frSwitch(M)}return true}
 if(d.frreq){friendUI(frRequest(d.frreq));return true}
 return false}


