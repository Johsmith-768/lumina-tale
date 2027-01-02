/* ===== v0.9.990 delete account: every copy of this player's data that the game can reach (this browser, the cloud, the sign-in), after typing a word ===== */
const DELW='ลบบัญชี';let delBusy=false;
/* language stays, so the next title screen is readable */
function wipeLocal(){try{for(const k of Object.keys(localStorage))if(k.startsWith('lumina-')&&k!=='lumina-lang')localStorage.removeItem(k)}catch(e){}}
async function wipeCloud(){const late=(ms,m)=>new Promise((_,r)=>setTimeout(()=>r(new Error(m)),ms));
 const pair=await Promise.race([Promise.all([dbP,userP]),late(12000,'net')]),db=pair[0],user=pair[1];
 if(!db||!user){if(window.LuminaAuth)throw new Error('net');return 0}
 await Promise.race([guWipe(),late(20000,'net')]);await Promise.race([tlWipe(),late(15000,'net')]);await Promise.race([mkWipe(),late(20000,'net')]);await Promise.race([rpWipe(),late(15000,'net')]);const id=cloud.uid||await Promise.race([user.id(),late(8000,'net')]);if(!id){if(window.LuminaAuth)throw new Error('net');return 0}
 const col=()=>Promise.race([db.collection('data/users/'+id).get(),late(12000,'net')]);let n=0;
 for(const d of(await col()).docs){await Promise.race([db.doc(`data/users/${id}/${d.id}`).delete(),late(12000,'net')]);n++}
 if((await col()).docs.length)throw new Error('left');return n}
function delAccUI(){if(!cloud.ready||me)return;let o=document.getElementById('delUI');if(o)o.remove();o=document.createElement('div');o.id='delUI';
 const A=window.LuminaAuth,L=slots.filter(valid),W=DELW,gg=A&&!A.isGuest(),nm=L.slice(0,3).map(s=>`${esc(clip(s.n,12))} Lv ${s.lv|0}`).join(', ')+(L.length>3?` +${L.length-3}`:'');
 o.innerHTML=`<div role="dialog" aria-modal="true"><header><b>ลบบัญชีถาวร</b><button type="button" data-da="x">ปิด</button></header>${cloud.gm?`<section><p class="dbg">บัญชีเจ้าของเกมลบจากตรงนี้ไม่ได้</p><p>กันสิทธิ์ดูแลเกมหายโดยไม่ตั้งใจ</p></section>`:`<section><p class="dbg">สิ่งที่จะถูกลบ</p><ul>
 <li>ตัวละคร ${L.length} ตัว${nm?` <small>${nm}</small>`:''}</li><li>คลังของ เงิน และของทั้งหมด</li>${GU.g?'<li>ชื่อของคุณในกิลด์ <small>ถ้าเป็นหัวหน้า ตำแหน่งจะโอนให้คนที่ผลงานสูงสุด</small></li>':''}<li>เซฟ จุดสำรอง และการตั้งค่าในเครื่องนี้</li>${cloud.db||A?'<li>เซฟบนคลาวด์</li>':''}${A?`<li>บัญชีเข้าเกม${gg?' <small>บัญชี Google ของคุณยังอยู่ปกติ</small>':' (Guest)'}</li>`:''}</ul>
 <p class="wn">ลบแล้วทีมงานกู้คืนให้ไม่ได้ ถ้าเคยเล่นในเครื่องอื่น ต้องลบในเครื่องนั้นด้วย</p>
 <label for="daIn">พิมพ์คำว่า <b>${W}</b> เพื่อยืนยัน</label><input id="daIn" maxlength="20" autocomplete="off" autocapitalize="off" spellcheck="false"><p id="daMsg" role="status"></p>
 <div class="bb"><button type="button" data-da="x">เก็บบัญชีไว้</button><button type="button" class="go" data-da="go" disabled>ลบถาวร</button></div></section>`}</div>`;
 document.body.appendChild(o);const vv=window.visualViewport,fit=()=>{if(!o.isConnected){if(vv){vv.removeEventListener('resize',fit);vv.removeEventListener('scroll',fit)}return}if(vv){o.style.top=vv.offsetTop+'px';o.style.height=vv.height+'px'}};if(vv){vv.addEventListener('resize',fit);vv.addEventListener('scroll',fit)}
 const inp=o.querySelector('#daIn'),go=o.querySelector('[data-da=go]');const right=()=>inp.value.trim().toLowerCase()===W.toLowerCase();if(inp)inp.addEventListener('input',()=>{go.disabled=delBusy||!right()});
 o.addEventListener('click',e=>{if(delBusy)return;const shut=()=>{o.remove();if(o.dataset.wiped)location.reload()};if(e.target===o){shut();return}const b=e.target.closest('[data-da]');if(!b)return;if(b.dataset.da==='x')shut();else if(b.dataset.da==='go'&&right())delAccGo(o)})}
async function delAccGo(o){if(delBusy)return;delBusy=true;const say=(t,c)=>{const m=o.querySelector('#daMsg');m.textContent=t;m.className=c||''},B=[...o.querySelectorAll('button,input')];for(const b of B)b.disabled=true;let step=0;
 try{const A=window.LuminaAuth;say('กำลังลบ…');
  if(A&&A.confirmUser)await A.confirmUser();step=1; /* a Google player signs in once more here, before anything is touched */
  /* other tabs of this browser stop saving, and we leave the lobby list */
  sessClaim();KICKED=true;for(const r of[rm,lob,glob])try{if(r)r.leave()}catch(e){}rm=null;lob=null;glob=null;await new Promise(r=>setTimeout(r,350));
  await wipeCloud();step=2;
  slots=Array(NSLOT).fill(null);gmSave=null;STOR=storClean(null);DEAD=[];selSlot=0;cloud.db=null;wipeLocal();if(!o.dataset.wiped)addEventListener('pagehide',wipeLocal);o.dataset.wiped=1;
  try{renderSlots()}catch(e){}
  if(A&&A.remove)await A.remove();
  o.innerHTML=`<div role="dialog"><section class="dok"><p class="dbg">ลบบัญชีเรียบร้อยแล้ว</p><p>ขอบคุณที่มาผจญภัยด้วยกัน กลับมาเริ่มใหม่ได้เสมอ</p><div class="bb"><button type="button" class="pri" id="daEnd">กลับหน้าเกม</button></div></section></div>`;o.querySelector('#daEnd').onclick=()=>location.reload()}
 catch(e){const c=e&&e.code||'';delBusy=false;if(step===1){KICKED=false;setTimeout(globJoin,500)}for(const b of B)b.disabled=false;
  say(step===0?(/popup|cancel/.test(c)?'ยังไม่ได้ลบ ต้องเข้าบัญชี Google อีกครั้งเพื่อยืนยันตัว':c==='auth/user-mismatch'?'ยังไม่ได้ลบ บัญชี Google ที่เลือกไม่ตรงกับบัญชีนี้':'ยังไม่ได้ลบ ยืนยันตัวไม่สำเร็จ ลองใหม่อีกครั้ง'):step===1?'ลบเซฟบนคลาวด์ไม่ครบ เช็กอินเทอร์เน็ตแล้วกดลบอีกครั้ง':'ลบเซฟหมดแล้ว แต่ปิดบัญชีเข้าเกมไม่สำเร็จ กดลบอีกครั้ง','er')}}
