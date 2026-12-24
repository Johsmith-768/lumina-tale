/* ---------- dialogs ---------- */
let dlgNpc=null,dlgKind='',skTab='';
function openDlg(title,html,n,kind){dlgSess(title,kind);if(CF&&((kind||'')!==CF.dk||(n||null)!==CF.dn))cfClose();if(dlgKind==='trade'&&kind!=='trade'&&TR&&!TR.end&&TR.s!=='req'){if(kind!=='treq')toast('กำลังแลกของอยู่ ปิดหน้าต่างแลกก่อน');if(kind!=='treq')return;trCancel()}$('#dT').textContent=title;$('#dB').innerHTML=html;$('#dlg').classList.toggle('kafd',kind==='stor'||kind==='shop'||kind==='ref'||kind==='skill'||kind==='stat');$('#dlg').classList.toggle('fixh',kind==='shop'||kind==='stor'||kind==='skill');$('#dlg').hidden=false;dlgNpc=n||null;dlgKind=kind||'';dlgFit();ncTab();mcLazy()}
let DLS=null,DLRO=null;
function dlgReset(){const d=$('#dlg');d.style.minHeight='';d.style.top='';d.style.transform='';d.style.maxHeight=''}
function dlgSess(title,kind){const d=$('#dlg');if(!DLRO&&window.ResizeObserver){DLRO=new ResizeObserver(dlgFit);DLRO.observe(d)}const same=!d.hidden&&DLS&&DLS.ti===title&&DLS.k===(kind||'');if(same)return;DLS={ti:title,k:kind||'',h:0,pin:0};dlgReset()}
function dlgFit(){dlgFit0();try{ncTab()}catch(e){}}
function dlgFit0(){const d=$('#dlg');if(d.hidden||!DLS)return;const r=d.getBoundingClientRect();if(r.height<4)return;
 if(!DLS.pin&&!d.classList.contains('kafd')){DLS.pin=1;const tp=Math.max(8,Math.round(r.top));d.style.top=tp+'px';d.style.transform='translateX(-50%)';d.style.maxHeight=`min(84vh,calc(100% - ${tp+8}px))`}
 if(r.height>DLS.h+.5)DLS.h=r.height;else if(r.height<DLS.h-1)d.style.minHeight=Math.min(DLS.h,innerHeight*.84)+'px'}
function closeDlg(keepTrade){if(CF)cfClose();if(dlgKind==='trade'&&!keepTrade&&TR&&!TR.end&&TR.s!=='req')trCancel('ยกเลิกการแลกแล้ว');$('#dlg').hidden=true;DLS=null;dlgReset();dlgNpc=null;dlgKind='';ncTab()}
function toggleDlg(k){if(!me)return;if(!$('#dlg').hidden&&dlgKind===k){closeDlg();return}if(k==='inv'){invSel='';invUI()}else if(k==='sound')soundUI();else k==='skill'?skillUI():statUI()}
function soundUI(){const b=Math.round(AU.vol.bgm*100),f=Math.round(AU.vol.sfx*100);openDlg('ตั้งค่า',`<p style="margin:0 0 6px"><b>🌐 Language · ภาษา</b></p><div class="ia" style="gap:6px;margin-bottom:12px"><button data-lang="th" class="${LANG==='th'?'sel':''}" style="flex:1">ไทย</button><button data-lang="en" class="${LANG==='en'?'sel':''}" style="flex:1">English</button></div><p style="margin:0 0 6px"><b>ซื้อขาย</b></p><button data-qbuy="1" class="${QBUY?'sel':''}" style="width:100%;margin-bottom:12px">ซื้อยาที่ร้าน NPC ไม่ต้องยืนยัน: ${QBUY?'เปิด':'ปิด'}</button><p style="margin:0 0 6px"><b>ต่อสู้</b></p><button data-autort="1" class="${AUTORT?'sel':''}" style="width:100%;margin-bottom:4px">🛡 ตีโต้กลับอัตโนมัติเมื่อโดนมอนตี: ${AUTORT?'เปิด':'ปิด'}</button><p class="note" style="margin:0 0 12px">ตีกลับด้วยการโจมตีปกติ เฉพาะตอนยืนนิ่งและยังไม่ได้เล็งมอนตัวอื่น · ไม่ไล่ตามไกล</p>`+astHTML()+`<p style="margin:12px 0 6px"><b>กราฟิก</b></p><div class="ia" style="gap:6px">${['ต่ำ (ลื่นสุด)','กลาง','สูง'].map((n,i)=>`<button data-gfx="${i}" class="${GFX===i?'sel':''}" style="flex:1">${n}</button>`).join('')}</div><p class="note" style="margin:4px 0 0">ต่ำ: ภาพละเอียดน้อยลง ปิดเอฟเฟกต์บรรยากาศและฝุ่น · กลาง: ลดอนุภาคครึ่งหนึ่ง · ถ้ามือถือกระตุกให้ลดลง</p><p style="margin:12px 0 6px"><b>ฉากเคลื่อนไหว</b></p><div class="ia" style="gap:6px"><button data-scn="on" class="${SCN.on?'sel':''}" style="flex:1">ลม หญ้า เงาเมฆ: ${SCN.on?'เปิด':'ปิด'}</button></div><div class="ia" style="gap:6px;margin-top:6px"><button data-scn="lf" class="${SCN.lf?'sel':''}" style="flex:1">ใบไม้ปลิว: ${SCN.lf?'เปิด':'ปิด'}</button></div><p class="note" style="margin:4px 0 0">ต้นไม้ไหวตามลม หญ้าเป็นกอ เงาเมฆลอยผ่าน (ทุ่งหญ้าและป่า) · ใบไม้ปลิวเฉพาะกราฟิกสูง · กราฟิกต่ำปิดทั้งหมด · ต้นไม้จางลงเมื่อเดินไปข้างหลังเปิดเสมอ</p><p style="margin:12px 0 6px"><b>เฟรมเรต</b></p><div class="ia" style="gap:6px;flex-wrap:wrap">${[['auto','อัตโนมัติ'],['60','เต็มที่ (สูงสุด 60)'],['30','30 FPS (ประหยัดแบต)']].map(([k,n])=>`<button data-fpsc="${k}" class="${FPM===k?'sel':''}" style="flex:1">${n}</button>`).join('')}</div><p class="note" style="margin:4px 0 0">อัตโนมัติ: ถ้าเครื่องวิ่งไม่ถึง ~50 FPS จะวาดที่ 30 FPS สม่ำเสมอแทน ภาพเคลื่อนที่นุ่มกว่าเฟรมที่แกว่ง${FPM==='auto'&&FPA.cap?' (ตอนนี้: 30)':''} · 30 FPS: ประหยัดแบต เครื่องร้อนน้อยลง</p><p style="margin:12px 0 6px"><b>เอฟเฟกต์กลางคืน (พลบค่ำที่ทุ่งลูมินา)</b></p><div class="ia" style="gap:6px;flex-wrap:wrap">${[['auto','อัตโนมัติ'],['full','เต็ม'],['light','เบา'],['off','ปิด']].map(([k,n])=>`<button data-ngt="${k}" class="${NGT===k?'sel':''}" style="flex:1">${n}</button>`).join('')}</div><p class="note" style="margin:4px 0 0">เต็ม: ฟ้ามืด ไฟเรืองแสง ของตีบวกและปีกส่องแสง · เบา: ฟ้ามืดแบบเบา ไม่มีแสงเรืองบนตัวละคร · ปิด: ไม่มีกลางคืน · อัตโนมัติ: เริ่มแบบเต็ม ถ้าเครื่องหน่วงจะเปลี่ยนเป็นเบาให้${NGT==='auto'&&NLOW?' (ตอนนี้: เบา)':''}</p><p style="margin:12px 0 6px"><b>บรรยากาศ</b></p><div class="ia" style="gap:6px"><button data-amb="1" class="${AMB.on?'sel':''}" style="flex:1">🌿 ละออง หิ่งห้อย เงาเมฆ: เปิด</button><button data-amb="0" class="${AMB.on?'':'sel'}" style="flex:1">ปิด</button></div><div class="ia" style="gap:6px;margin-top:6px"><button data-shk="1" class="${AMB.shk?'sel':''}" style="flex:1">จอสั่นตอนโดนแรงๆ: เปิด</button><button data-shk="0" class="${AMB.shk?'':'sel'}" style="flex:1">ปิด</button></div><p class="note" style="margin:4px 0 0">บรรยากาศใช้เครื่องน้อยมาก และปิดเองเมื่อตั้งกราฟิกต่ำสุด</p><p style="margin:12px 0 6px"><b>ตัวเลขดาเมจ</b></p><div class="ia" style="gap:6px"><button data-dno="k" class="${DNO.k?'sel':''}" style="flex:1">ย่อเลขหลักหมื่น (12.5k): ${DNO.k?'เปิด':'ปิด'}</button></div><div class="ia" style="gap:6px;margin-top:6px"><button data-dno="o" class="${DNO.o?'sel':''}" style="flex:1">โชว์ตัวเลขของเพื่อน: ${DNO.o?'เปิด':'ปิด'}</button></div><p style="margin:12px 0 6px"><b>การควบคุม (จอสัมผัส)</b></p><div class="ia" style="gap:6px"><button data-joy="1" class="${JOYON?'sel':''}" style="flex:1">อนาล็อกเมื่อแตะแล้วลาก: ${JOYON?'เปิด':'ปิด'}</button></div><p class="note" style="margin:4px 0 0">เปิด: แตะสั้นๆ ใช้เหมือนเดิม · แตะพื้นแล้วลาก = เดินตามทิศที่ลาก ปล่อยนิ้วแล้วหยุด · ปิด: ลากแล้วเดินตามนิ้วแบบเดิม</p>`+`<p style="margin:12px 0 6px"><b>เสียง</b></p><div class="sd"><label>เพลงประกอบ <span><b id="vbV">${b}%</b></span><input type="range" min="0" max="100" value="${b}" id="vb"></label><label>เสียงเอฟเฟกต์ <span><b id="vsV">${f}%</b></span><input type="range" min="0" max="100" value="${f}" id="vs"></label><button class="big" data-mute="1" style="margin:0">${AU.mute?'เปิดเสียง':'ปิดเสียงทั้งหมด'}</button><p class="note" style="margin:0">เพลงทุกแมพแต่งใหม่สำหรับเกมนี้และสร้างสดในเบราว์เซอร์ · กด M เพื่อเปิด/ปิดเสียง${AU.ctx?'':' · เสียงจะเริ่มหลังแตะหน้าจอครั้งแรก'}</p></div><div style="margin:14px 0 0;padding:10px;border-radius:12px;background:rgba(120,140,200,.12);text-align:center"><b>เกี่ยวกับเกม</b><p class="note" style="margin:4px 0 0">Lumina Tale v${VER} Alpha · สร้างโดย <b>JohSmith1768</b><br>© 2026 JohSmith1768 · สงวนลิขสิทธิ์<br>เล่นเกมต้นฉบับได้ที่ johsmith-768.github.io/lumina-tale</p></div>`,null,'sound')}
const AST0={hp:0,hpP:40,sp:0,spP:25,loot:0,rc:0};
const astFix=a=>{a=Object.assign({},AST0,a&&typeof a==='object'?a:{});return{hp:a.hp?1:0,hpP:[25,40,60].includes(a.hpP)?a.hpP:40,sp:a.sp?1:0,spP:[15,25,50].includes(a.spP)?a.spP:25,loot:[0,1,2].includes(a.loot)?a.loot:0,rc:a.rc?1:0}};
function astHTML(){const A=me.ast=astFix(me.ast),on=v=>v?'sel':'',LT=['ปิด','เก็บทุกอย่าง','เฉพาะอุปกรณ์และการ์ด'];
 return`<p style="margin:0 0 6px"><b>ระบบช่วยเล่น</b></p><div class="ia" style="gap:6px"><button data-ast="hp" class="${on(A.hp)}" style="flex:1">กินยา HP เอง: ${A.hp?'เปิด':'ปิด'}</button><button data-astv="hpP" style="min-width:92px">เมื่อ HP ต่ำกว่า ${A.hpP}%</button></div>
 <div class="ia" style="gap:6px;margin-top:6px"><button data-ast="sp" class="${on(A.sp)}" style="flex:1">กินยาฟ้าเอง: ${A.sp?'เปิด':'ปิด'}</button><button data-astv="spP" style="min-width:92px">เมื่อ SP ต่ำกว่า ${A.spP}%</button></div>
 ${isCaster()?`<div class="ia" style="gap:6px;margin-top:6px"><button data-ast="rc" class="${on(A.rc)}" style="flex:1">ร่ายเวทหลักต่อเนื่อง: ${A.rc?'เปิด':'ปิด'}</button></div>`:''}
 <div class="ia" style="gap:6px;margin-top:6px"><button data-astv="loot" class="${on(A.loot)}" style="flex:1">เก็บของเอง: ${LT[A.loot]}</button></div>
 <p class="note" style="margin:6px 0 0">${isCaster()?'ร่ายต่อเนื่อง: แตะมอนครั้งเดียว ร่ายเวทหลักซ้ำจนมอนตาย (หยุดเมื่อแตะพื้นหรือ SP หมด) · ':''}ยา HP ใช้ยาส้มก่อน หมดแล้วใช้ยาแดง · เก็บของเฉพาะตอนไม่ได้สู้และของอยู่ใกล้ ๆ · ตั้งแยกได้ทีละตัวละคร</p>`}
function astTick(t,D){if(!me.ast||me.dead||inTown(me.x,me.y))return;const A=me.ast;
 if(t>(me.apT||0)&&A.hp&&me.sts&&(me.sts.psn||0)>t&&invCount('green')){useItem('green');me.apT=t+800}
 if(t>(me.apT||0)){if(A.hp&&me.hp<D.mhp*A.hpP/100){const id=invCount('orange')?'orange':invCount('red')?'red':'';if(id){useItem(id);me.apT=t+800}else if(t>(me.apW||0)){me.apW=t+20000;toast('ยา HP หมดแล้ว!')}}
  else if(A.sp&&me.sp<D.msp*A.spP/100){if(invCount('blue')){useItem('blue');me.apT=t+800}else if(t>(me.apW2||0)){me.apW2=t+20000;toast('ยาฟ้าหมดแล้ว!')}}}
 if(A.loot&&t>(me.alT||0)){me.alT=t+300;if(!me.at&&!me.pick&&!me.npc&&!me.cast&&dist(me.x,me.y,me.tx,me.ty)<4){const sk=me.lsk||(me.lsk=new Set());let b=null,bd=260;for(const it of gi){if(sk.has(it.k))continue;const k=IT[it.id].k;if(A.loot===2&&k!=='eq'&&k!=='card')continue;const d=dist(it.x,it.y,me.x,me.y);if(d<bd){bd=d;b=it}}if(b)me.pick=b.k}}}
function toggleMute(){AU.mute=!AU.mute;auSave();auVol();toast(AU.mute?'ปิดเสียงแล้ว':'เปิดเสียงแล้ว');if(dlgKind==='sound')soundUI()}
$('#dB').addEventListener('input',e=>{const t=e.target;if(t.id==='trz'&&TR&&TR.s==='open'){const v=String(t.value).replace(/[^0-9]/g,'').slice(0,12);if(v!==t.value)t.value=v;TR.z=cl(+v|0,0,me.z);return}if(t.id==='vb'||t.id==='vs'){const v=cl(+t.value/100,0,1);if(t.id==='vb')AU.vol.bgm=v;else AU.vol.sfx=v;$('#'+t.id+'V').textContent=Math.round(v*100)+'%';auVol();auSave()}});
$('#dB').addEventListener('change',e=>{if(e.target.id==='vs')sfx('hit')});
$('#dX').onclick=closeDlg;
const RATE=[100,100,100,100,85,65,45,30,20,12],SLZ=100000,SLR=40;
function slotHTML(x){const I=IT[x.id];if(I.sl!=='weapon')return'';const base=I.cs||0;
 if(x.xs)return`<p class="note" style="margin:12px 0 0">อาวุธนี้เจาะช่องเพิ่มแล้ว (${csOf(x)} ช่อง)</p>`;
 if(base>2)return`<p class="note" style="margin:12px 0 0">อาวุธ ${base} ช่องแล้ว เจาะเพิ่มไม่ได้</p>`;
 return`<p style="margin:14px 0 6px"><b>เจาะช่องการ์ด</b></p><div class="dv"><div><span>ช่องการ์ด</span><b>${base} → ${base+1}</b></div><div><span>ค่าเจาะ</span><b>${SLZ.toLocaleString()} z</b></div><div><span>ผลึกช่างตี</span><b>${invCount('smithc')}/1</b></div><div><span>โอกาสสำเร็จ</span><b>${SLR}%</b></div></div><p class="note" style="margin:6px 0 0">พลาดแล้วเสียเงินกับผลึก แต่อาวุธ ขั้นตีบวก และการ์ดไม่หาย · เจาะได้ครั้งเดียวต่อชิ้น · ผลึกดรอปจากมินิบอสและบอส</p><button class="big" id="doSlot">เจาะช่อง</button>`}
/* ---------- daily quests from the adventurers' guild ---------- */
const dayKey=()=>{const d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()};
let QPL=null;const qPool=()=>QPL||(QPL=(()=>{const S=new Set();return hbSpawn().filter(o=>!S.has(o.i)&&S.add(o.i))})()),qMap=t=>{const o=qPool().find(o=>o.i===t);return o&&MAPS[o.map]?MAPS[o.map].n:''};
function genQuests(){let z=[...(dayKey()+me.n)].reduce((a,c)=>(a*31+c.charCodeAt(0))%2147483647,7)||7;const r=()=>(z=z*16807%2147483647)/2147483647;
 /* v0.9.977: only monsters that really stand on a map (hbSpawn: no mini bosses, rare ones, summons, the PvP dummy) */const pool=qPool();let near=pool.filter(o=>o.T.lv>=me.lv-10&&o.T.lv<=me.lv+4);
 if(near.length<3)near=pool.slice().sort((a,b)=>Math.abs(a.T.lv-me.lv)-Math.abs(b.T.lv-me.lv)).slice(0,4);
 const list=[];for(let i=0;i<3;i++){const o=near[Math.floor(r()*near.length)],T=o.T;near=near.length>1?near.filter(x=>x!==o):near;const col=i===2&&T.dr&&T.dr[0]&&IT[T.dr[0][0]]&&IT[T.dr[0][0]].k==='etc';
  const need=col?5+Math.floor(r()*8):15+Math.floor(r()*16),f=col?1.6:.5,rw=[['orange',5],['blue',2],['fly',5],['red',15]][Math.floor(r()*4)];
  list.push({ty:col?'col':'kill',m:o.i,n:T.n,it:col?T.dr[0][0]:'',need,have:0,cl:0,exp:Math.floor(T.exp*need*f),jx:Math.floor(T.jx*need*f),z:T.lv*need*(col?12:8),rw})}
 me.qd={day:dayKey(),list,bonus:0,v:2};save()}
/* quests made before v0.9.977 that nobody can finish are swapped for a fair one, once */
function qFix(){const Q=me.qd;if(!Q||Q.v===2)return;const ok=new Set(qPool().map(o=>o.i));if(Q.list.some(q=>!q.cl&&q.ty==='kill'&&!ok.has(q.m))){const old=Q.list;genQuests();const N=me.qd.list;me.qd.bonus=Q.bonus|0;me.qd.list=old.map((q,i)=>q.cl||q.ty!=='kill'||ok.has(q.m)?q:N[i]||q)}me.qd.v=2}
function questsToday(){if(!me.qd||me.qd.day!==dayKey())genQuests();qFix();for(const q of me.qd.list)if(q.n&&(!MT[q.m]||MT[q.m].n!==q.n)){const k=MT.findIndex(T=>T.n===q.n&&!T.boss);if(k>=0)q.m=k}return me.qd.list}
const qDone=q=>q.ty==='col'?invCount(q.it)>=q.need:q.have>=q.need;
const qText=q=>q.ty==='col'?`เก็บ ${IT[q.it].n} ${Math.min(invCount(q.it),q.need)}/${q.need}`:`ล่า ${MT[q.m].n} ${Math.min(q.have,q.need)}/${q.need}`;
function questKill(t){cqKill(t);if(!me||!me.qd||me.qd.day!==dayKey())return;for(const q of me.qd.list)if(q.ty==='kill'&&q.m===t&&!q.cl&&q.have<q.need){q.have++;if(q.have===q.need){toast(`เควสต์สำเร็จ! กลับไปส่งที่กิลด์นักผจญภัย`);sfx('buff')}else if(q.have%5===0)toast(qText(q))}}
function questUI(n,msg){n=n||NPC.find(x=>x.k==='quest');if(qTab==='h'&&me.lv>=HB_MINLV){hbUI(n,msg);return}if(me.lv>=90&&qTab!=='d'){chUI(n,msg);return}const L2=questsToday(),all=L2.every(q=>q.cl);
 openDlg(n.n,qTabs()+`<p>"งานประจำวันของนักผจญภัย รีเซ็ตทุกเที่ยงคืน" · ส่งแล้วทั้งหมด <b class="gold">${me.qc|0}</b> ครั้ง</p>${msg?`<p class="gold">${esc(msg)}</p>`:''}`+
 L2.map((q,i)=>{const T=MT[q.m],have=q.ty==='col'?invCount(q.it):q.have,p=cl(have/q.need,0,1);return`<div class="qr ${q.cl?'cl':''}"><b>${q.ty==='col'?'เก็บของ':'ล่ามอน'}: ${esc(q.ty==='col'?IT[q.it].n:T.n)}</b> <small>${q.ty==='col'?`ดรอปจาก ${esc(T.n)} Lv${T.lv}`:`Lv${T.lv} · ${esc(EL[T.el])}`}${qMap(q.m)?` · 📍 ${esc(qMap(q.m))}`:''} · ${Math.min(have,q.need)}/${q.need}</small><div class="bar ex"><i style="width:${p*100}%"></i></div><small>รางวัล: ${q.exp.toLocaleString()} EXP · ${q.jx.toLocaleString()} Job · ${q.z.toLocaleString()} z · ${IT[q.rw[0]].n} x${q.rw[1]}</small>${q.cl?'<small class="ok">ส่งแล้ว</small>':`<button class="big" data-qdo="${i}" ${qDone(q)?'':'disabled'} style="min-height:42px;font-size:15px;margin-top:6px">${qDone(q)?'ส่งเควสต์':'ยังไม่ครบ'}</button>`}</div>`}).join('')+
 (all?`<p class="note">ทำครบ 3 เควสต์แล้ว พรุ่งนี้มาใหม่นะ</p>`:`<p class="note">ทำครบทั้ง 3 เควสต์รับ "กล่องของขวัญกิลด์" เพิ่ม · ส่งครบ 10 ครั้งได้ "หมวกนักผจญภัย"</p>`),n,'quest')}
function questClaim(i){const q=questsToday()[i];if(!q||q.cl||!qDone(q))return;
 if(q.ty==='col'){let left=q.need;for(const x of[...me.inv])if(x.id===q.it&&left>0){const t=Math.min(left,x.q);delItem(x,t);left-=t}}
 q.cl=1;me.qc=(me.qc|0)+1;me.z+=q.z;addItem(q.rw[0],q.rw[1]);{const k=ncOn('quest')?1.1:1;gainExp(Math.floor(q.exp*k),Math.floor(q.jx*k))}sfx('lvl');logAdd(`<span class="j">ส่งเควสต์สำเร็จ! +${q.z.toLocaleString()} z · ${esc(IT[q.rw[0]].n)} x${q.rw[1]}</span>`);
 let msg='ส่งเควสต์เรียบร้อย';if(me.qd.list.every(x=>x.cl)&&!me.qd.bonus){me.qd.bonus=1;addItem('gbox',1);msg='ครบ 3 เควสต์! ได้กล่องของขวัญกิลด์'}
 if(me.qc===10){addItem('qhat',1);msg='ส่งเควสต์ครบ 10 ครั้ง! ได้หมวกนักผจญภัย';toast(msg)}
 renderBar();save(true);questUI(dlgNpc,msg)}
/* cathedral priest: daily purification + one-time priest chain */
const CPQN={n:'บาทหลวงเฝ้าวิหาร',k:'cpq',x:1205,y:2480,c:'pr',hair:'#d9d9e8'},CQNEED=50;
const CQS=[{t:'ผ้าห่อศพของผู้แสวงบุญ',s:'"วิญญาณที่นี่ยังห่มผ้าห่อศพอยู่ นำมาให้ข้า 30 ผืน ข้าจะสวดส่งพวกเขาเอง"',need:[['shroud',30]],z:20000,exp:60000,jx:48000,it:[['blue',5],['hwater',5]]},
 {t:'น้ำมนต์และคำภาวนา',s:'"อ่างน้ำมนต์ยังไม่บริสุทธิ์พอ นำน้ำมนต์ 10 ขวดกับผ้าห่อศพ 20 ผืนมา แล้วรับผ้าคลุมของข้าไป"',need:[['hwater',10],['shroud',20]],z:40000,exp:150000,jx:120000,it:[['pmantle',1]]},
 {t:'ตราผนึกราชันย์ศพ',s:'"ราชันย์ศพยังครองแท่นบูชากลางวิหาร ปราบมันแล้วนำตราผนึกมาให้ข้า"',need:[['cseal',1],['shroud',30]],z:80000,exp:400000,jx:320000,it:[['hrosary',1]]}];
function cqGet(){if(!me.cq)me.cq={st:0,day:'',k:0,cl:0};if(me.cq.day!==dayKey()){me.cq.day=dayKey();me.cq.k=0;me.cq.cl=0}return me.cq}
function cqKill(t){if(!me||t<CB||t>CB+7||!MT[t])return;const q=cqGet();if(q.cl||q.k>=CQNEED)return;q.k++;if(q.k===CQNEED){toast('ชำระวิหารครบแล้ว! กลับไปหาบาทหลวงเฝ้าวิหาร');sfx('buff')}else if(q.k%10===0)toast(`ชำระวิหาร ${q.k}/${CQNEED}`)}
function cqDailyRw(){const T=MT.slice(CB,CB+6).reduce((a,b)=>Math.abs(b.lv-me.lv)<Math.abs(a.lv-me.lv)?b:a);return{exp:Math.floor(T.exp*CQNEED*.4),jx:Math.floor(T.jx*CQNEED*.4),z:15000}}
function cqTake(need){for(const[id,n]of need){let left=n;for(const x of[...me.inv])if(x.id===id&&left>0&&!SLOTS.some(sl=>me.eq[sl]===x.u)){const t=Math.min(left,x.q);delItem(x,t);left-=t}}}
function cqHas(need){return need.every(([id,n])=>invCount(id)>=n)}
function cpqUI(n,msg){const q=cqGet(),R0=cqDailyRw(),S=CQS[q.st],p=cl(q.k/CQNEED,0,1);
 openDlg(n.n,`<p>"ขอแสงแห่งลูมินาคุ้มครองเจ้า วิหารแห่งนี้ต้องการผู้กล้าช่วยชำระ"</p>${msg?`<p class="gold">${esc(msg)}</p>`:''}`+
 `<div class="qr ${q.cl?'cl':''}"><b>ประจำวัน: ชำระวิหาร</b> <small>ปราบอันเดด/ปีศาจในมหาวิหาร ตัวไหนก็ได้ · ${Math.min(q.k,CQNEED)}/${CQNEED}</small><div class="bar ex"><i style="width:${p*100}%"></i></div><small>รางวัล: ${R0.exp.toLocaleString()} EXP · ${R0.jx.toLocaleString()} Job · ${R0.z.toLocaleString()} z · น้ำมนต์ x5</small>${q.cl?'<small class="ok">ส่งแล้ว พรุ่งนี้มาใหม่</small>':`<button class="big" data-cqd="1" ${q.k>=CQNEED?'':'disabled'} style="min-height:42px;font-size:15px;margin-top:6px">${q.k>=CQNEED?'ส่งเควสต์':'ยังไม่ครบ'}</button>`}</div>`+
 (S?`<div class="qr"><b>เส้นทางนักบวช ${q.st+1}/${CQS.length}: ${esc(S.t)}</b><small>${esc(S.s)}</small><small>ต้องใช้: ${S.need.map(([id,k])=>`${esc(IT[id].n)} ${Math.min(invCount(id),k)}/${k}`).join(' · ')}</small><small>รางวัล: ${S.exp.toLocaleString()} EXP · ${S.jx.toLocaleString()} Job · ${S.z.toLocaleString()} z · ${S.it.map(([id,k])=>`${esc(IT[id].n)}${k>1?' x'+k:''}`).join(' · ')}</small><button class="big" data-cqs="1" ${cqHas(S.need)?'':'disabled'} style="min-height:42px;font-size:15px;margin-top:6px">${cqHas(S.need)?'ส่งของ':'ของยังไม่ครบ'}</button></div>`
 :`<div class="qr cl"><b>เส้นทางนักบวช: สำเร็จแล้ว</b><small class="ok">"เจ้าคือผู้พิทักษ์แห่งวิหารนี้แล้ว"</small></div>`),n,'cpq')}
function cqDaily(){if(!dlgNpc||dlgNpc.k!=='cpq')return;const q=cqGet();if(q.cl||q.k<CQNEED)return;const r=cqDailyRw();q.cl=1;me.z+=r.z;addItem('hwater',5);gainExp(r.exp,r.jx);sfx('buff');logAdd(`<span class="j">ชำระวิหารสำเร็จ! +${r.z.toLocaleString()} z · น้ำมนต์ x5</span>`);renderBar();save(true);cpqUI(dlgNpc,'ขอบใจมาก วิญญาณเหล่านั้นได้พักแล้ว')}
function cqStep(){if(!dlgNpc||dlgNpc.k!=='cpq')return;const q=cqGet(),S=CQS[q.st];if(!S||!cqHas(S.need))return;cqTake(S.need);q.st++;me.z+=S.z;for(const[id,k]of S.it)addItem(id,k);gainExp(S.exp,S.jx);sfx('buff');const got=S.it.map(([id,k])=>IT[id].n+(k>1?' x'+k:'')).join(', ');logAdd(`<span class="j">เส้นทางนักบวช ${q.st}/${CQS.length} สำเร็จ! ได้ ${esc(got)}</span>`);if(q.st===CQS.length)toast('สำเร็จเส้นทางนักบวช! ได้ลูกประคำศักดิ์สิทธิ์');renderBar();save(true);cpqUI(dlgNpc,`ได้รับ ${got}`)}
/* crafter NPC: turns drops into useful things; recipes unlock once the source map has been visited */
const CRR=[['orange',5,[['red',5],['jel',3]],200,'pot','field'],['green',5,[['spore',4]],100,'pot','field'],['hwater',3,[['shroud',5],['blue',1]],500,'pot','cathedral'],['blue',2,[['ecto',2],['dust',3]],800,'pot','dungeon'],
 ['lure',1,[['sting',5],['fang',5],['dust',5]],2000,'mat','forest'],['smithc',1,[['core',3],['icecore',3],['escale',3]],30000,'mat','volcano'],
 ['fboots',1,[['icefang',20],['snowdust',20],['boots',1]],15000,'eq','icecastle'],['pmantle',1,[['shroud',40],['hwater',10],['mantle',1]],20000,'eq','cathedral'],['darmor',1,[['escale',40],['dfang',5],['chainm',1]],40000,'eq','volcano'],['finboots',1,[['pearl',30],['pelt',10],['boots',1]],30000,'eq','abyss'],['carmor',1,[['cshell',40],['scale',20],['chainm',1]],40000,'eq','abyss'],
 ['catband',1,[['pelt',8],['ribbon',1]],5000,'cos','forest'],['flcrown',1,[['wood',20],['dust',10]],3000,'cos','forest'],['nmask',1,[['ecto',10],['bwing',10]],8000,'cos','dungeon']].filter(r=>IT[r[0]]&&r[2].every(([m])=>IT[m]));
CRR.push(['wseraph',1,[['pshard',300]],30000,'prism','field'],['wdragon',1,[['pshard',300]],30000,'prism','field'],['wluna',1,[['pshard',300]],30000,'prism','field'],['wastral',1,[['pshard',400]],50000,'prism','field'],['wphoenix',1,[['pshard',600]],80000,'prism','field'],['wprism',1,[['pshard',800]],150000,'prism','field']);for(const i in UQT){const pc=MT[UQT[i][0]].pc;if(pc)CRR.push([pc,1,[['pshard',500]],50000,'prism','uk:'+i])}
CRR.push(['pshard',10,[['acoin',60]],0,'coin','field'],['gbox',1,[['acoin',40]],0,'coin','field'],['smithc',1,[['acoin',120]],0,'coin','field'],['wseraph',1,[['acoin',900]],0,'coin','field','m'],['wdragon',1,[['acoin',900]],0,'coin','field','m'],['wluna',1,[['acoin',900]],0,'coin','field','m'],['wastral',1,[['acoin',900]],0,'coin','field','m'],['wphoenix',1,[['acoin',900]],0,'coin','field','m'],['pshard',10,[['tcoin',30]],0,'coin','field'],['gbox',2,[['tcoin',25]],0,'coin','field'],['uegg',1,[['tcoin',400]],0,'coin','field','m']);
CRR.push(['lg_great',1,[['astcore',5],['pshard',800]],500000,'prism','et:100'],['lg_staff',1,[['astcore',5],['pshard',800]],500000,'prism','et:100'],['lg_bow',1,[['astcore',5],['pshard',800]],500000,'prism','et:100'],['lg_scep',1,[['astcore',5],['pshard',800]],500000,'prism','et:100'],['lg_katar',1,[['astcore',5],['pshard',800]],500000,'prism','et:100'],['lg_dag',1,[['astcore',5],['pshard',800]],500000,'prism','et:100'],['lg_ham',1,[['astcore',5],['pshard',800]],500000,'prism','et:100']);
CRR.push(['xz_sol',1,[['tcoin',300]],0,'coin','field','m'],['xz_aby',1,[['acoin',400]],0,'coin','field','m'],['xz_wyv',1,[['acoin',400]],0,'coin','field','m'],['xz_aut',1,[['pshard',300]],50000,'prism','field'],['xz_bph',1,[['tcoin',300]],0,'coin','field','m'],['xz_oni',1,[['tcoin',300]],0,'coin','field','m'],['xz_ser',1,[['pshard',300]],50000,'prism','field'],['xz_ver',1,[['acoin',400]],0,'coin','field','m'],['xz_jug',1,[['tcoin',300]],0,'coin','field','m'],['xz_ast',1,[['pshard',300]],50000,'prism','field']);CRR.push(['xh_abyss',1,[['tcoin',350]],0,'coin','field','m'],['xs_abyss',1,[['tcoin',350]],0,'coin','field','m'],['xh_coni',1,[['tcoin',350]],0,'coin','field','m'],['xs_coni',1,[['tcoin',350]],0,'coin','field','m'],['xh_aseraph',1,[['pshard',400]],60000,'prism','field'],['xs_aseraph',1,[['pshard',400]],60000,'prism','field'],['xh_waste',1,[['acoin',500]],0,'coin','field','m'],['xs_waste',1,[['acoin',500]],0,'coin','field','m'],['xh_void',1,[['pshard',400]],60000,'prism','field'],['xs_void',1,[['pshard',400]],60000,'prism','field'],['xh_chrono',1,[['pshard',400]],60000,'prism','field'],['xs_chrono',1,[['pshard',400]],60000,'prism','field'],['xh_valk',1,[['acoin',500]],0,'coin','field','m'],['xs_valk',1,[['acoin',500]],0,'coin','field','m'],['xh_plague',1,[['acoin',500]],0,'coin','field','m'],['xs_plague',1,[['acoin',500]],0,'coin','field','m'],['xh_shogun',1,[['tcoin',350]],0,'coin','field','m'],['xs_shogun',1,[['tcoin',350]],0,'coin','field','m']);
let crTab='all';
const crPlain=x=>!(x.r|0)&&!(x.c||[]).length&&!SLOTS.some(sl=>me.eq[sl]===x.u);
function crHave(id){const eq=IT[id].k==='eq';return me.inv.filter(x=>x.id===id&&(!eq||crPlain(x))).reduce((a,x)=>a+(x.q|0),0)}
function crOpen(r){if(String(r[5]).startsWith('et:'))return etBest(me)>=+String(r[5]).slice(3);if(String(r[5]).startsWith('uk:'))return Array.isArray(me.uk)&&me.uk.includes(+String(r[5]).slice(3));return r[5]==='field'||(Array.isArray(me.vis)&&me.vis.includes(r[5]))||(MAP&&MAP.id===r[5])}
function crCan(r){return crOpen(r)&&!crLimHit(r)&&me.z>=r[3]&&r[2].every(([m,n])=>crHave(m)>=n)}
function craftUI(n,msg){const cats=[['all','ทั้งหมด'],['can',`ทำได้ตอนนี้ (${CRR.filter(crCan).length})`],['pot','ยา'],['eq','อุปกรณ์'],['cos','ของแต่ง'],['mat','วัสดุ'],['prism','🌈 ปริซึม'],['coin','🪙 แลกเหรียญ']],L=CRR.map((r,i)=>[r,i]).filter(([r])=>(!String(r[5]).startsWith('uk:')||crOpen(r))&&(crTab==='all'||(crTab==='can'?crCan(r):r[4]===crTab)));
 openDlg(n?n.n:'ช่างประดิษฐ์',`<p style="margin:0 0 6px">"ของดรอปที่เก็บมา เอามาให้ข้าประกอบเป็นของใช้ได้นะ"</p>${msg?`<p class="gold">${esc(msg)}</p>`:''}<div class="crTabs">${cats.map(([k,t])=>`<button data-crt="${k}" class="${crTab===k?'on':''}">${t}</button>`).join('')}</div>`+
 L.map(([r,i])=>{const[id,q,mats,z,,mp]=r,op=crOpen(r),ok=crCan(r);return`<div class="crR${op?'':' lk'}"><img src="${iconURL(id)}" alt=""><div style="min-width:0"><div class="nm">${esc(IT[id].n)}${q>1?' x'+q:''}</div><div>${mats.map(([m,k])=>{const h=crHave(m);return`<span class="crM${h>=k?'':' no'}"><img src="${iconURL(m)}" alt="">${esc(IT[m].n)} <b>${Math.min(h,k)}/${k}</b></span>`}).join('')}</div><small>${op?`${r[6]?'จำกัด 1 ครั้งต่อเดือน · ':''}${z?`ค่าแรง ${z.toLocaleString()} z · `:''}โอกาสสำเร็จ 100%${IT[id].k==='eq'&&mats.some(([m])=>IT[m]&&IT[m].k==='eq')?' · ใช้อุปกรณ์ที่ไม่ได้ตีบวก/เสียบการ์ด':''}`:(String(mp).startsWith('et:')?`🔒 ผ่านหอคอยไร้ที่สิ้นสุดชั้น ${String(mp).slice(3)} ก่อน (ตอนนี้ ${etBest(me)})`:`🔒 ปลดล็อกเมื่อไปถึง ${esc((MAPS[mp]||{n:mp}).n)}`)}</small></div><button class="crB" data-crm="${i}" ${ok?'':'disabled'}>${!op?'ล็อก':crLimHit(r)?'เดือนนี้แลกแล้ว':ok?'สร้าง':me.z<z&&r[2].every(([m,k])=>crHave(m)>=k)?'เงินไม่พอ':'ขาดของ'}</button></div>`}).join('')+
 `<p class="note" style="margin:4px 0 0">ใช้วัสดุจากกระเป๋าเท่านั้น ถ้าเก็บไว้ในคลังให้ถอนออกมาก่อน</p>`,n,'craft')}
function craftDo(i){if(!dlgNpc||dlgNpc.k!=='craft')return;const r=CRR[i];if(!r||!crCan(r))return;const[id,q,mats,z]=r;
 for(const[m,n]of mats){let left=n;const eq=IT[m].k==='eq';for(const x of[...me.inv])if(x.id===m&&left>0&&(!eq||crPlain(x))){const t=Math.min(left,x.q);delItem(x,t);left-=t}}
 me.z-=z;addItem(id,q);crLimUse(r);const bk=ncCraft(r);sfx('equip');sfx('buff');logAdd(`<span class="j">ประดิษฐ์ ${esc(IT[id].n)}${q>1?' x'+q:''} สำเร็จ</span>`);renderBar();save(true);craftUI(dlgNpc,`สร้าง ${IT[id].n}${q>1?' x'+q:''} สำเร็จ!`+bk)}
function openGift(){const r=R();let got='';
 if(r<.35){addItem('orange',5);got='ยาส้ม x5'}else if(r<.55){addItem('blue',3);got='ยาฟ้า x3'}else if(r<.65){const z=2000+Math.floor(R()*4000);me.z+=z;got=z.toLocaleString()+' z'}
 else if(r<.88){const eqs=Object.keys(IT).filter(k=>IT[k].k==='eq'&&IT[k].s&&canJob(IT[k],me.c)&&(IT[k].lv||1)<=me.lv+5&&k!=='qhat');const k=eqs[Math.floor(R()*eqs.length)]||'adv';addItem(k,1);got=IT[k].n}
 else{const cs=Object.keys(IT).filter(k=>IT[k].k==='card'&&IT[k].s<=800);const k=cs[Math.floor(R()*cs.length)];addItem(k,1);got=IT[k].n;sfx('card')}
 toast('เปิดกล่องได้ '+got);logAdd(`<span class="j">เปิดกล่องของขวัญได้ ${esc(got)}</span>`)}
/* ---------- trading between players (same map, both lock then both confirm) ---------- */
let TR=null;const trSeen=new Set();
const trName=k=>{const o=others.get(k);return o?clip(o.p.n,14):'ผู้เล่น'};
function trOffer(){return TR.offer.map(o=>{const x=invFind(o.u);return x?[x.id,o.q,x.r|0,(x.c||[]).slice(0,4),x.xs?1:0]:null}).filter(Boolean)}
const trSame=o=>{const f=o&&o.p&&typeof o.p.fid==='string'?o.p.fid:'';return!!f&&f===frId()};
function requestTrade(k){if(trSame(others.get(k))){toast('ตัวละครนี้เป็นตัวเดียวกับคุณ (โคลนจากโค้ดสำรอง) แลกของไม่ได้');return}if(susOf(others.get(k))){toast('ผู้เล่นนี้ถูกตรวจพบความผิดปกติ แลกของไม่ได้');return}if(TR&&TR.s!=='cancel'&&TR.s!=='no'&&TR.s!=='done'){toast('กำลังแลกของอยู่');return}TR={peer:k,k:uid(),s:'req',offer:[],z:0,t0:now()};closeDlg();toast(`ส่งคำขอแลกของถึง ${trName(k)} แล้ว`)}
function trCancel(msg){if(!TR||TR.s==='cm')return;TR.s='cancel';TR.end=now()+6000;if(dlgKind==='trade')closeDlg(true);if(msg)toast(msg)}
function playerUI(k){const o=others.get(k);if(!o)return;if(o.p.vd&&o.p.vd.n&&!susOf(o)){vendUI(k);return}const p=o.p,G=gdOf(p),fid=typeof p.fid==='string'?p.fid.slice(0,6):'',isF=fid&&frList().some(f=>f.id===fid);openDlg(clip(p.n,14),`<p>${esc((CLS[p.c]||CLS.nv).n)} · Base Lv ${p.lv|0}${G?`<br>${gemI(G.e)}${esc(G.n)}`:''}${isF?'<br>👥 เพื่อนของคุณ':''}</p><button class="big" data-trreq="${esc(k)}" style="margin:0">ขอแลกของ</button>${fid&&!isF?`<button class="big" data-frreq="${esc(fid)}" style="margin:6px 0 0">เพิ่มเพื่อน</button>`:''}${me.gd&&(!G||G.id!==me.gd.id)?`<button class="big" data-ginv="${esc(k)}" style="margin:6px 0 0">ชวนเข้ากิลด์ ${esc(me.gd.n)}</button>`:''}${susOf(o)?`<p class="no" style="margin:8px 0 0">⚠️ ตรวจพบความผิดปกติ: ${esc((SUS.get(o.by||k)||{why:[]}).why.join(', '))}</p>`:''}${cloud.gm&&o.by?gmPB(o.by):''}${cloud.gm&&o.by?`<button class="warn" data-ban="${esc(o.by)}" data-bn="${esc(clip(p.n,14))}" style="width:100%;margin-top:8px">${banArm===o.by?'แตะอีกครั้งเพื่อยืนยันการแบน':'🚫 แบนบัญชีนี้'}</button>`:''}<p class="note" style="margin-top:8px">ต้องอยู่แมพเดียวกันและอยู่ใกล้กัน</p>`,null,'pmenu');dlgPeer=k}
let dlgPeer='';
function trTick(t){giTick();
 for(const[k,o]of others){const q=o.p.tr;if(q&&q.w===my6()&&q.s==='req'&&!susOf(o)&&!trSame(o)&&!trSeen.has(q.k)&&(!TR||TR.s==='cancel'||TR.s==='no'||TR.s==='done')){trSeen.add(q.k);TR=null;openDlg('คำขอแลกของ',`<p><b>${esc(trName(k))}</b> ขอแลกของกับคุณ</p><div class="ia"><button class="big" data-tracc="${esc(k)}" data-trk="${esc(String(q.k).slice(0,12))}" style="margin:0;flex:1">ยอมรับ</button><button data-trno="${esc(k)}" data-trk="${esc(String(q.k).slice(0,12))}" class="warn" style="flex:1">ปฏิเสธ</button></div>`,null,'treq');sfx('buff')}}
 if(!TR)return;if(TR.end){if(t>TR.end)TR=null;return}
 if(TR.s==='cm'){trCm(t);return}
 const o=others.get(TR.peer);if(!o){trCancel('คู่แลกออกจากแมพ');return}
 const pt=o.p.tr,ok=pt&&pt.w===my6()&&pt.k===TR.k;
 if(TR.s==='req'){if(ok&&pt.s==='open'){TR.s='open';tradeUI()}else if(ok&&pt.s==='no'){TR=null;toast('อีกฝ่ายปฏิเสธ')}else if(t-TR.t0>20000){TR=null;toast('ไม่มีการตอบรับ')}return}
 if(TR.s==='done')return;
 if(!ok||pt.s==='cancel'){trCancel('อีกฝ่ายยกเลิกการแลก');return}
 if(dist(me.x,me.y,o.rx,o.ry)>350){trCancel('อยู่ห่างกันเกินไป ยกเลิกการแลก');return}
 const ph=JSON.stringify([pt.o||[],pt.z|0]);
 if(pt.s==='open'&&TR.s==='ok')TR.s='lock';
 if(TR.s==='ok'&&(pt.s==='ok'||pt.s==='cm'||pt.s==='done')&&ph===TR.okH){trCommit();return}
 const sig=ph+pt.s+TR.s;if(sig!==TR.sig){TR.sig=sig;if(dlgKind==='trade')tradeUI()}}
function trCommit(){for(const o of TR.offer){const x=invFind(o.u);if(!x||x.q<o.q||isEq(x)){trCancel('ของในข้อเสนอเปลี่ยนไป ยกเลิกการแลก');return}}if(me.z<TR.z){trCancel('เงินไม่พอ');return}
 TR.esc=[];for(const o of TR.offer){const x=invFind(o.u);TR.esc.push({id:x.id,q:o.q,r:x.r|0,c:(x.c||[]).slice(),xs:x.xs?1:0});delItem(x,o.q)}me.z-=TR.z;TR.s='cm';TR.cmT=now();TR.gone=0;TR.miss=0;me._eb=null;renderBar();save(true);netTick(true);if(dlgKind==='trade')tradeUI()}
function trCm(t){const o=others.get(TR.peer),pt=o&&o.p.tr,ok=pt&&pt.w===my6()&&pt.k===TR.k;if(ok&&(pt.s==='cm'||pt.s==='done'))TR.pcm=1;
 if(ok&&(pt.s==='cm'||pt.s==='done')){if(JSON.stringify([pt.o||[],pt.z|0])===TR.okH)trRecv(pt);return}
 if(ok&&pt.s==='cancel'){trRefund('อีกฝ่ายยกเลิกก่อนส่งของ คืนของให้แล้ว');return}
 if(!o){TR.gone=TR.gone||t;if(t-TR.gone>60000)trLost();return}TR.gone=0;
 if(!ok){TR.miss=TR.miss||t;if(t-TR.miss>90000)trLost()}else TR.miss=0}
function trLost(){if(!TR.pcm){trRefund('อีกฝ่ายหลุดก่อนส่งของ คืนของให้แล้ว');logAdd(`<span class="no">แลกของกับ ${esc(trName(TR.peer))} ไม่สำเร็จ (อีกฝ่ายหลุดก่อนยืนยัน) คืนของให้แล้ว</span>`);return}TR.s='lost';TR.end=now()+1500;if(dlgKind==='trade')closeDlg(true);toast('การแลกไม่สมบูรณ์ — อีกฝ่ายหลุดระหว่างส่งของ');logAdd(`<span class="no">แลกของกับ ${esc(trName(TR.peer))} ไม่สมบูรณ์ (อีกฝ่ายหลุด) ถ้าของหาย ให้อีกฝ่ายแลกคืน</span>`);save(true)}
function trRefund(msg){for(const e of TR.esc||[]){if(stackable(e.id))addItem(e.id,e.q);else addItem(e.id,1,Object.assign({r:e.r,c:e.c},e.xs?{xs:1}:{}))}me.z+=TR.z|0;TR.esc=[];TR.s='cancel';TR.end=now()+6000;if(dlgKind==='trade')closeDlg(true);toast(msg);renderBar();save(true)}
function trRecv(pt){for(const a of pt.o||[]){if(!Array.isArray(a)||!IT[a[0]])continue;const id=a[0],q=cl(a[1]|0,1,9999);if(stackable(id))addItem(id,q);else{const xs=a[4]===1&&IT[id].sl==='weapon'&&(IT[id].cs||0)<=2?1:0;addItem(id,1,xs?{r:cl(a[2]|0,0,10),xs,c:(Array.isArray(a[3])?a[3]:[]).filter(c=>IT[c]&&IT[c].k==='card').slice(0,(IT[id].cs||0)+1)}:{r:cl(a[2]|0,0,10),c:(Array.isArray(a[3])?a[3]:[]).filter(c=>IT[c]&&IT[c].k==='card').slice(0,IT[id].cs||0)})}}
 me.z+=cl(pt.z|0,0,1e9);me._eb=null;TR.s='done';TR.end=now()+60000;TR.esc=[];if(dlgKind==='trade')closeDlg(true);toast('แลกของสำเร็จ!');sfx('refOk');logAdd(`<span class="j">แลกของกับ ${esc(trName(TR.peer))} สำเร็จ</span>`);renderBar();save(true);netTick(true)}
function tradeUI(){if(!TR||TR.s==='req'||TR.end)return;const ae=document.activeElement,zf=ae&&ae.id==='trz'?[ae.value,ae.selectionStart]:null;const o=others.get(TR.peer),pt=o&&o.p.tr&&o.p.tr.k===TR.k?o.p.tr:{},pn=esc(trName(TR.peer)),op=TR.s==='open';
 const st=s=>({open:'กำลังเลือก',lock:'ล็อกแล้ว',ok:'กดตกลงแล้ว',cm:'กำลังส่งของ',done:'เสร็จ'}[s]||'รอ…');
 const mine=TR.offer.map((of,i)=>{const x=invFind(of.u);return x?`<div class="it"><img src="${iconURL(x.id)}" alt=""><div>${esc(inm(x))} <b>x${of.q}</b></div>${op?`<button data-trdel="${i}">เอาออก</button>`:'<span></span>'}<span></span></div>`:''}).join('')||'<p class="note">ยังไม่ได้ใส่ของ</p>';
 const theirs=(pt.o||[]).map(a=>{const I=IT[a[0]];return I?`<div class="it"><img src="${iconURL(a[0])}" alt=""><div>${a[2]?'+'+(a[2]|0)+' ':''}${esc(I.n)} <b>x${a[1]|0}</b>${Array.isArray(a[3])&&a[3].length?`<small>การ์ด: ${a[3].map(c=>IT[c]?esc(IT[c].n):'?').join(', ')}</small>`:''}</div><span></span><span></span></div>`:''}).join('')||'<p class="note">ยังไม่ได้ใส่ของ</p>';
 const pick=op&&TR.offer.length<10?me.inv.filter(x=>!isEq(x)&&!(IT[x.id]&&IT[x.id].nt)&&!TR.offer.find(o=>o.u===x.u)).map(x=>`<div class="it"><img src="${iconURL(x.id)}" alt=""><div>${esc(inm(x))}${x.q>1?` x${x.q}`:''}</div><button data-tradd="${x.u}" data-q="1">ใส่ 1</button>${x.q>1?`<button data-tradd="${x.u}" data-q="all">ทั้งหมด</button>`:'<span></span>'}</div>`).join(''):'';
 const incoming=(pt.o||[]).reduce((a,x)=>a+(IT[x[0]]?IT[x[0]].w*(x[1]|0):0),0),outW=TR.offer.reduce((a,o)=>{const x=invFind(o.u);return a+(x?IT[x.id].w*o.q:0)},0),wOk=weight(me)-outW+incoming<=der(me).maxw;
 const canOk=TR.s==='lock'&&(pt.s==='lock'||pt.s==='ok')&&wOk;
 openDlg('แลกของ',`<div class="tw"><p style="margin:0">แลกกับ <b>${pn}</b></p>
 <h4>ของคุณ <span>${st(TR.s)}</span></h4>${mine}<div class="tz">เงิน ${op?`<input type="text" id="trz" value="${TR.z|0}" inputmode="numeric" pattern="[0-9]*" autocomplete="off">`:`<b>${(TR.z|0).toLocaleString()}</b>`} z</div>
 <h4>ของ ${pn} <span>${st(pt.s)}</span></h4>${theirs}<div class="tz">เงิน <b>${(pt.z|0).toLocaleString()}</b> z</div>
 ${wOk?'':'<p class="no" style="margin:0">ของที่จะได้รับหนักเกินกระเป๋า</p>'}
 <div class="ia">${op?'<button class="big" data-trlock="1" style="margin:0;flex:1">ล็อกข้อเสนอ</button>':TR.s==='lock'?`<button data-trunlock="1">ปลดล็อก</button><button class="big" data-trok="1" style="margin:0;flex:1" ${canOk?'':'disabled'}>${canOk?'ตกลงแลก':'รออีกฝ่ายล็อก'}</button>`:`<p class="note" style="margin:0">${TR.s==='cm'?'กำลังส่งของ… อย่าปิดเกม':'รออีกฝ่ายกดตกลง…'}</p>`}${TR.s==='cm'?'':'<button class="warn" data-trcancel="1">ยกเลิก</button>'}</div>
 ${pick?`<h4>เลือกของจากกระเป๋า</h4>${pick}`:''}</div>`,null,'trade');if(zf){const z=$('#trz');if(z){z.value=zf[0];try{z.focus({preventScroll:true})}catch(e){z.focus()}try{const p=zf[1]==null?z.value.length:zf[1];z.setSelectionRange(p,p)}catch(e){}}}}
function trClick(d){
 if(d.trreq){requestTrade(d.trreq);return true}
 if(d.tracc){if(!others.get(d.tracc)){closeDlg();return true}TR={peer:d.tracc,k:d.trk,s:'open',offer:[],z:0,t0:now()};tradeUI();return true}
 if(d.trno){TR={peer:d.trno,k:d.trk,s:'no',offer:[],z:0,t0:now(),end:now()+1500};closeDlg();return true}
 if(!TR)return false;
 if(d.tradd&&TR.s==='open'){const zi=$('#trz');if(zi)TR.z=cl(+zi.value|0,0,me.z);const x=invFind(d.tradd);if(x&&!isEq(x)&&!IT[x.id].nt){TR.offer.push({u:x.u,q:d.q==='all'?x.q:1});tradeUI()}return true}
 if(d.trdel!=null&&TR.s==='open'){TR.offer.splice(+d.trdel,1);tradeUI();return true}
 if(d.trlock){const zi=$('#trz');TR.z=cl(zi?+zi.value|0:TR.z,0,me.z);TR.lockO=trOffer();TR.s='lock';tradeUI();return true}
 if(d.trunlock){TR.s='open';TR.lockO=null;tradeUI();return true}
 if(d.trok){const o=others.get(TR.peer),pt=o&&o.p.tr;if(!pt)return true;TR.okH=JSON.stringify([pt.o||[],pt.z|0]);TR.s='ok';tradeUI();return true}
 if(d.trcancel){trCancel('ยกเลิกการแลกแล้ว');return true}
 return false}
function openNpc(n){if(n.k==='cvan'){cvanUI(n);return}if((n.k==='stor'||n.k==='kout')&&oasKeyTalk(n))return;if(n.k==='fq'){fqUI(n);return}if(n.k==='mwq'){mwqUI(n);return}if(n.k==='santa'){santaUI(n);return}if(n.k==='arena'){arenaUI(n);return}if(n.k==='heal'){const D=der(me);me.hp=D.mhp;me.sp=D.msp;pushFx('hbt',me.x,me.y,0,0,D.mhp);openDlg(n.n,'<p>"ขอให้เทพธิดาคุ้มครองเจ้า! พลังกลับมาเต็มแล้วนะ"</p><p class="note">รักษาฟรีไม่จำกัด กลับมาหาป้าได้ตลอด</p>',n)}
 else if(n.k==='quest')questUI(n);else if(n.k==='shop'||n.k==='eqshop'){shopTab='buy';shCat='all';shSel='';shPick.clear();shopUI(n)}else if(n.k==='job'){jobUI(n);resetRow()}else if(n.k==='stor'||n.k==='kout'){kv='hub';kSel='';kQ='';kN=1;kPaid=null;kUseP=0;storCT=0;storUI(n);storOp(()=>'')}else if(n.k==='guild')guildUI(n);else if(n.k==='tower')towerUI(n);else if(n.k==='cpq')cpqUI(n);else if(n.k==='craft'){crTab='all';craftUI(n)}else if(n.k==='hair'){hairSel=null;me.rnArm='';hairUI(n)}else{refSel='';RF.ph='prep';RF.res=null;RF.hits=[];refineUI(n)}}
let shopTab='buy',refSel='',invTab='use',invSel='',dropArm='';
let shCat='all',shSel='',shN=1;const shPick=new Set();
const SHC={red:'hp',orange:'hp',blue:'sp',green:'etc',fly:'wing',bfly:'wing',lure:'pet',pfood:'pet'};
function shCanEq(I){return I.k==='eq'&&canJob(I,me.c)&&(!I.lv||me.lv>=I.lv)}
function shCmp(id){const I=IT[id];if(!I||I.k!=='eq')return'';if(!shCanEq(I))return'no';const sl=I.sl==='acc'?'acc1':I.sl,cu=me.eq[sl]&&invFind(me.eq[sl]);
 const sc=b=>(b.atk||0)+(b.def||0)*2+(b.mdef||0)+((b.str||0)+(b.agi||0)+(b.vit||0)+(b.int||0)+(b.dex||0)+(b.luk||0))*2+(b.matkP||0)+(b.atkP||0)*3+(b.hpP||0)*2+(b.hit||0)*.5+(b.flee||0)*.5+(b.crit||0)+(b.hp||0)/40;
 const a=sc(bonusOf({id,q:1,r:0,c:[]})),c=cu?sc(bonusOf(cu)):0;return a>c+.01?'up':a<c-.01?'dn':''}
function shCatOf(id){const I=IT[id];if(I.k!=='eq')return SHC[id]||'etc';return I.sl==='weapon'?'wp':['armor','head','garment'].includes(I.sl)?'body':['shield','shoes'].includes(I.sl)?'ss':'face'}
function shMax(id){const I=IT[id],p=Math.max(1,buyP(id));if(I.k==='eq')return me.z>=p&&weight(me)+I.w<=der(me).maxw?1:0;return Math.max(0,Math.min(999,Math.floor(me.z/p),Math.floor((der(me).maxw-weight(me))/Math.max(1,I.w))))}
function shDet(){const id=shSel,I=IT[id];if(!I)return'';const p=buyP(id),stk=I.k!=='eq',mx=shMax(id);shN=cl(shN|0,1,Math.max(1,stk?mx:1));const W=weight(me),mw=der(me).maxw,add=I.w*shN;
 let h=stk?`<div class="khd"><span class="khi">${ico({id,q:0})}</span><div><b>${esc(IT[id].n)}</b> <small>${RAR[rar(id)]?RAR[rar(id)][0]:''} · หนัก ${I.w} · มีอยู่ ${invCount(id)}</small><div class="khs">${esc(I.d||'')}</div></div><button class="kx2" data-shx="1" aria-label="ปิด">✕</button></div>`:`<div class="kip">${itemSheet({u:'',id,q:1,r:0,c:[]},'shx')}</div>`;
 if(stk)h+=`<div class="kstp"><button data-shn="-1">−</button><input id="shNum" type="number" inputmode="numeric" min="1" max="${Math.max(1,mx)}" value="${shN}"><button data-shn="1">+</button>${[10,50].map(v=>`<button data-shq="${v}" class="g${shN===v?' on':''}" ${v>mx?'disabled':''}>x${v}</button>`).join('')}<button data-shn="max" class="g">สูงสุด</button></div>`;
 h+=`<div class="kwb">น้ำหนัก <span id="shWt">+${add}</span><i><b style="width:${Math.min(100,W/mw*100).toFixed(1)}%"></b><u id="shWu" style="left:${Math.min(100,W/mw*100).toFixed(1)}%;width:${Math.min(100,add/mw*100).toFixed(1)}%"></u></i><b id="shTot" class="kpz${me.z<p*shN?' neg':''}">${(p*shN).toLocaleString()} z</b></div>`;
 if(stk)h+=`<button class="kgo g2" data-shbuy="1" id="shGo" ${mx<1?'disabled':''}>${mx<1?(me.z<p?'เงินไม่พอ':'ของจะหนักเกินไป'):`ซื้อ x${shN} · ${(p*shN).toLocaleString()} z`}</button>`;
 else{const ce=shCanEq(I);h+=`<div class="kgo2"><button class="kgo w" data-shbuy="1" ${mx<1?'disabled':''}>ซื้อเก็บไว้</button><button class="kgo g2" data-shbuy="eq" ${mx<1||!ce?'disabled':''}>${ce?'ซื้อแล้วใส่เลย':'ใส่ไม่ได้'}</button></div>`}
 return h}
function shSync(){const I=IT[shSel];if(!I)return;const p=buyP(shSel),mw=der(me).maxw,add=I.w*shN,a=$('#shNum');if(a&&document.activeElement!==a)a.value=shN;const t=$('#shTot');if(t){t.textContent=(p*shN).toLocaleString()+' z';t.classList.toggle('neg',me.z<p*shN)}const tl=$('#shTl');if(tl)tl.textContent=`รวม ${shN} × ${p.toLocaleString()} z`;const g2=$('#shGo');if(g2&&!g2.disabled)g2.textContent=`ซื้อ x${shN} · ${(p*shN).toLocaleString()} z`;const u=$('#shWu');if(u)u.style.width=Math.min(100,add/mw*100).toFixed(1)+'%';const wt=$('#shWt');if(wt)wt.textContent='+'+add;for(const b of document.querySelectorAll('#dB [data-shq]'))b.classList.toggle('on',+b.dataset.shq===shN)}
const shSellable=()=>me.inv.filter(x=>!isEq(x)&&IT[x.id]&&sellP(x.id)>0);
function shopUI(n,msg){const ids=SHOPS[n.k]||[],eqs=n.k==='eqshop';let b='';const W=weight(me),mw=der(me).maxw;
 const bub=shopTab==='sell'?'"มีของมาขายเหรอ เลือกได้หลายอย่างเลยนะ"':shopTab==='bb'?'"ขายพลาดใช่ไหม ซื้อคืนราคาเดิมได้นะ"':eqs?'"อาวุธกับชุดเกราะดี ๆ อยู่นี่ ลองดูก่อนได้"':'"ยาและของใช้ครบจ้า"';
 let h=`<div class="kh"><canvas id="shPor" width="186" height="186"></canvas><div class="kt"><div class="knm">${esc(n.n)}<small>${eqs?'อาวุธ · ชุด · ของแต่งตัว':'ยาและของใช้'}</small></div><div class="kbub">${bub}</div></div><button class="kx" data-kclose="1" aria-label="ปิด">✕</button></div>`+(msg?`<div class="kmsg">${esc(msg)}</div>`:'');
 b+=`<div class="kcap">💰 <b style="color:#a5761b">${me.z.toLocaleString()} z</b><span style="margin-left:auto">น้ำหนัก ${W.toLocaleString()}/${mw.toLocaleString()}</span></div><div class="kseg"><button data-stab="buy" class="${shopTab==='buy'?'on':''}">🛒 ซื้อ</button><button data-stab="sell" class="${shopTab==='sell'?'on':''}">💰 ขาย</button><button data-stab="bb" class="${shopTab==='bb'?'on':''}">↩️ ซื้อคืน${BB.length?` (${BB.length})`:''}</button></div>`;
 if(shopTab==='buy'){const CATS=eqs?[['all','ทั้งหมด'],['ok','ใส่ได้ ✓'],['wp','อาวุธ'],['body','ชุด/หมวก'],['ss','โล่/รองเท้า'],['face','ตา/ปาก']]:[['all','ทั้งหมด'],['hp','ฟื้น HP'],['sp','ฟื้น SP'],['wing','ปีก'],['pet','สัตว์เลี้ยง'],['etc','อื่น ๆ']];
  const cats=CATS.filter(([k])=>k==='all'||k==='ok'||ids.some(id=>shCatOf(id)===k));if(!cats.some(c=>c[0]===shCat))shCat='all';
  const list=ids.filter(id=>IT[id]&&(shCat==='all'||(shCat==='ok'?shCanEq(IT[id]):shCatOf(id)===shCat)));
  b+=`<div class="kch">${cats.map(([k,t])=>`<button data-shc="${k}" class="${shCat===k?'on':''}">${t}</button>`).join('')}</div><div class="kgrid">${list.map(id=>{const c=shCmp(id);return`<button class="kc pr${shSel===id?' sel':''}" data-shsel="${id}">${ico({id,q:IT[id].k!=='eq'?invCount(id):1})}${c?`<i class="ok ${c}">${c==='up'?'▲':c==='dn'?'▼':'✕'}</i>`:''}<i class="pz">${buyP(id).toLocaleString()}z</i></button>`}).join('')||'<p class="note" style="grid-column:1/-1">ไม่มีของในหมวดนี้</p>'}</div>`;
  b+=shSel&&IT[shSel]&&ids.includes(shSel)?`<div class="kdet" id="shDet">${shDet()}</div>`:`<div class="kdet kemp"><span class="kq">?</span><div><b>เลือกไอเทมด้านบน</b><small>ดูรายละเอียด เลือกจำนวน แล้วกดซื้อได้ตรงนี้${eqs?' · ▲ ดีกว่าของที่ใส่ ▼ แย่กว่า ✕ ใส่ไม่ได้':''}</small></div></div>`}
 else if(shopTab==='sell'){const xs=shSellable();for(const u of[...shPick])if(!xs.some(x=>x.u===u&&!isValuable(x)&&IT[x.id].k!=='use'))shPick.delete(u);
  b+=`<div class="qchips"><button data-shpk="mats">✓ ของสะสมทั้งหมด</button><button data-shpk="eq">✓ อุปกรณ์ที่ไม่ใช้</button><button data-shpk="clr" class="g">ล้างที่เลือก</button></div>`;
  b+=xs.length?`<div class="kgrid">${xs.map(x=>{const v=isValuable(x),u=IT[x.id].k==='use',pk=shPick.has(x.u);return`<button class="kc pr${pk?' pick':''}${v?' lock':''}" data-shpick="${x.u}">${ico(x)}${v?'<i class="lk">🔒</i>':u?'<i class="lk">🧪</i>':`<i class="ck">✓</i>`}<i class="pz">${sellP(x.id).toLocaleString()}z</i></button>`}).join('')}</div><p class="note" style="margin:0">แตะเพื่อเลือกหลายอย่าง · 🧪 ยา/ของใช้ และ 🔒 ของมีค่า แตะแล้วเลือกจำนวนและยืนยันทีละรายการ</p>`:'<p class="note">ไม่มีของที่ขายได้ (ของที่สวมอยู่ขายไม่ได้)</p>';
  if(shPick.size){const ps=xs.filter(x=>shPick.has(x.u)),tot=ps.reduce((a,x)=>a+sellP(x.id)*x.q,0),wd=ps.reduce((a,x)=>a+IT[x.id].w*x.q,0);b+=`<div class="selbar"><div class="ktot">เลือก ${ps.length} รายการ · น้ำหนัก −${wd.toLocaleString()} <b>+ ${tot.toLocaleString()} z</b></div><button class="kgo" data-shsellp="1">ขายที่เลือก</button></div>`}}
 else b+=(BB.map((e,i)=>{const m=Math.floor((now()-e.t)/60000);return`<div class="kwc"><span class="sw" style="background:#eef3ff">${ico({id:e.id,q:e.q,r:e.r,c:e.c,xs:e.xs})}</span><div><b>${esc(inm(e))}${e.q>1?` x${e.q}`:''}</b><small>${m<1?'เพิ่งขาย':`ขายเมื่อ ${m} นาทีก่อน`} · ราคาเดิม</small></div><button data-bb="${i}" ${me.z<e.p?'disabled':''}>${e.p.toLocaleString()} z</button></div>`}).join('')||'<p class="note">ยังไม่มีของที่ขายไป</p>')+'<p class="kft">ซื้อคืนได้ 10 รายการล่าสุด · หายเมื่อออกจากเกม</p>';
 openDlg(n.n,`<div class="kaf">${h}<div class="kb">${b}</div></div>`,n,'shop');
 const cv=$('#shPor');if(cv){const c=cv.getContext('2d'),og=g;g=c;c.save();c.translate(93,205);c.scale(3.6,3.6);try{drawChar(n.c,{f:1,wk:0,mv:false,sit:false,dead:false,hair:n.hair,hs:n.hs|0,skn:n.skn,wt:n.wt,wr:0,hv:'',we:'',atkA:0},900)}catch(e){}c.restore();g=og}}
function shSellMany(){if(!dlgNpc)return;const xs=shSellable().filter(x=>shPick.has(x.u)&&!isValuable(x));if(!xs.length)return;const tot=xs.reduce((a,x)=>a+sellP(x.id)*x.q,0);
 cfOpen({title:'ยืนยันการขาย',verb:'ขาย',head:`<p class="note" style="margin:0 0 4px">${xs.length} รายการ · ไม่รวมของที่สวมใส่และของมีค่า</p><div class="lst">${xs.map(x=>`<div><span><img src="${iconURL(x.id)}" alt=""> ${esc(inm(x))} x${x.q}</span><b>${(sellP(x.id)*x.q).toLocaleString()} z</b></div>`).join('')}</div>`,foot:'ขายแล้วซื้อคืนได้ที่แท็บ "ซื้อคืน" จนกว่าจะออกจากเกม',
  ok:()=>{let got=0;for(const x of xs){const y=invFind(x.u);if(!y||isEq(y))continue;const p=sellP(y.id)*y.q;bbPush(y,y.q,p);got+=p;delItem(y,y.q)}me.z+=got;shPick.clear();save();renderBar();sfx('pick',.7);shopUI(dlgNpc,`ขายได้ ${got.toLocaleString()} z`)},
  calc:()=>({rows:[['รวม',`<span class="gold">${tot.toLocaleString()} z</span>`],['เงินของคุณ',zTo(me.z,me.z+tot)]],okLabel:'ขายทั้งหมด'})})}
let RF={ph:'prep',hits:[],res:null,prot:0,tm:0,t0:0,np:.5,last:null};
const RFX=['acc','eye','mouth','wing'],RFT=[['+1 ~ +4','พลาดไม่เสียอะไร'],['+5 ~ +7','พลาด ลด 1 ขั้น'],['+8 ~ +10','พลาด แตกเป็น +0']];
function rfList(){const off=new Set([...(TR&&Array.isArray(TR.offer)?TR.offer.map(o=>o.u):[]),...(me.vd&&Array.isArray(me.vd.it)?me.vd.it.map(o=>o.u):[])]);return me.inv.filter(x=>{const I=IT[x.id];return I&&I.k==='eq'&&!RFX.includes(I.sl)&&!off.has(x.u)}).sort((a,b)=>(isEq(b)?1:0)-(isEq(a)?1:0)||(b.r|0)-(a.r|0))}
const rfCost=x=>Math.round((IT[x.id].sl==='weapon'?250:200)*((x.r|0)+1)*(1-L(me,'brf')*.1)*(ncOn('refine')?.9:1)),rfBase=x=>Math.min(100,RATE[Math.min(9,x.r|0)]+L(me,'brf')*3),rfHeat=x=>cl(x.pf|0,0,4)*5,rfBonus=()=>RF.hits.reduce((a,h)=>a+h,0),rfRate=x=>Math.min(100,rfBase(x)+rfHeat(x)+rfBonus()),rfTier=t=>t<=4?0:t<=7?1:2;
const RFH=[[.02,3,'เป๊ะ!'],[.08,2,'เข้าเป้า'],[.2,1,'ดี'],[1,0,'พลาด']];
function rfHitTxt(v){return v===3?'เป๊ะ! +3%':v===2?'เข้าเป้า +2%':v===1?'ดี +1%':'พลาด +0%'}
function rfHits(){return`<div class="rfhits">${[0,1,2].map(i=>{const h=RF.hits[i];return h==null?`<div><b>…</b>${i===RF.hits.length&&RF.ph==='hit'?'แตะเลย!':`ครั้งที่ ${i+1}`}</div>`:`<div class="${h===3?'pf':h?'gd':''}"><b>${rfHitTxt(h)}</b>ครั้งที่ ${i+1}</div>`}).join('')}</div>`}
const rfDots=()=>`<div class="dots">${[0,1,2].map(i=>{const h=RF.hits[i];return`<i class="${h==null?'':h===3?'pf':h?'on':'mi'}"></i>`}).join('')}</div>`;
const rfEmb=n=>Array.from({length:n},(_,i)=>`<i class="emb" style="left:${(i*37+11)%96}%;top:${(i*53+7)%70}%;opacity:${.35+(i%4)*.18}"></i>`).join('');
function refineUI(n,msg){const list=rfList();
 if(!list.length){openDlg(n.n,'<p>"ยังไม่มีอุปกรณ์ที่ตีบวกได้เลย ไปหามาก่อนนะ"</p>',n);return}
 if(!refSel||!list.find(x=>x.u===refSel)){refSel=list[0].u;if(RF.ph!=='res')RF.ph='prep'}
 const x=invFind(refSel),I=IT[x.id],isW=I.sl==='weapon',st=isW?'ATK':'DEF',per=isW?7:1,R0=RF.res;let ph=RF.ph;if((ph==='rev'||ph==='res')&&!R0)ph=RF.ph='prep';
 const r=x.r|0,to=r+1,cost=rfCost(x),sc=invCount('smithc'),tier=rfTier(to),hp=x.pf|0,flow=ph!=='prep';if(!flow)RF.lockH=0;
 const lv=(a,b,c)=>`<div class="lv">${esc(I.n)}<br><b>+${a}</b><i>➜</i><b style="color:${c||'#ffd54a'}">+${b}</b></div>`;
 const ring=(p,t,sm)=>`<div class="rng" style="--p:${p}"><b>${t}</b><small>${sm}</small></div>`;
 const itm=`<div class="anv"></div><img class="itm" src="${iconURL(x.id)}" alt="">`;
 const heatBar=(v)=>`<div class="heat">🔥 ไฟเตา<div class="hb">${[0,1,2,3].map(i=>`<i class="${i<v?'on':''}"></i>`).join('')}</div><b>+${v*5}%</b></div>`;
 const gauge=dim=>`<div class="rfg${dim?' dim':''}" data-rftap="1"><span style="left:4%">พลาด</span><span style="left:33%">ดี</span><span style="left:43.5%">เข้าเป้า</span><span style="left:61%">ดี</span><span style="left:84%">พลาด</span><div class="nd" id="rfNd" style="left:${((RF.np||.5)*100).toFixed(1)}%"></div></div>`;
 const nextRow=(a)=>{const t=rfTier(a+1);return`<div class="rfnext"><span>ถ้าสำเร็จ <b class="g">${st} +${a*per} → +${(a+1)*per}</b></span><span>ถ้าพลาด <b class="${t?'d':''}">${t===0?'ไม่เสียอะไร':RF.prot&&sc?'ผลึกกันไว้':t===1?'ลด 1 ขั้น':'แตกเป็น +0'}</b></span></div>`};
 let bub,stage,pan='',bar='';
 if(ph==='hit'||ph==='hold'){bub='"แตะตอนเข็มเข้าโซนทอง!"';const rt=rfRate(x),lh=RF.hits.length?RF.hits[RF.hits.length-1]:null;
  stage=`<div class="rfst" data-rftap="1">${rfEmb(18)}${lv(r,to)}${ring(rt,rt+'%',`${rfBase(x)+rfHeat(x)} + จังหวะ +${rfBonus()}`)}${itm}<div class="hm">🔨</div>${lh!=null?`<div class="rfpop ${lh===3?'pf':''}">${rfHitTxt(lh)}</div>`:''}${rfDots()}<div class="tag">ครั้งที่ ${Math.min(3,RF.hits.length+1)}/3</div></div>`;
  pan=gauge(0)+rfHits()+nextRow(r)+`<p class="kft" style="margin:0">เป๊ะ +3% · เข้าเป้า +2% · ดี +1% · เข็มเร็วขึ้นทุกครั้ง</p>`;
  bar=`<button class="kgo fire" data-rftap="1">👆 แตะเพื่อตี!</button>`}
 else if(ph==='rev'){bub='"…"';const a=R0.from;
  stage=`<div class="rfst rev" data-rfskip="1">${rfEmb(26)}${lv(a,a+1)}${ring(R0.rate,R0.rate+'%','โอกาสรวม')}${itm}<div class="hint">. . .</div>${R0.fast?'':rfDots()}<div class="tag">แตะเพื่อข้าม</div></div>`;
  pan=(R0.fast?'':gauge(1)+rfHits())+nextRow(a);
  bar=`<button class="kgo ghost wide" data-rfskip="1">แตะเพื่อข้าม ▸</button>`}
 else if(ph==='res'){const ok=R0.ok,tn=R0.to;
  if(ok){bub=tn>=7?'"สวยงาม! ทั้งเมืองต้องรู้!"':'"ติดแล้ว! เหล็กดีจริง ๆ"';
   stage=`<div class="rfst win"><div class="rays"></div>${rfEmb(10)}${itm}<div class="rbig">+${tn}!</div>${R0.fast?'':rfDots()}<div class="tag" style="color:#5a2414">${tn>=7?'ประกาศทั้งห้อง':'สำเร็จ'}</div></div>`;
   pan=`<div class="rfres"><div class="up"><span>${st} จากตีบวก</span><b>+${R0.from*per} → +${tn*per} ▲</b></div><div><span>ไฟเตา</span><b>${R0.h0?'รีเซ็ต 0%':'0%'}</b></div></div>`+(tn<10?`<div class="heat" style="background:#eef3ff;border-color:#cfd9f2;color:#41507a">ต่อไป +${tn+1} · โอกาส ${rfBase(x)+rfHeat(x)}%${rfTier(tn+1)?` · <b style="color:#d23c3c">${RFT[rfTier(tn+1)][1]}</b>`:''}</div>`:`<p class="kmsg" style="margin:0">+10 แล้ว สุดยอดที่สุดในเมือง!</p>`);
   bar=tn<10?`<div class="rfrow"><button class="kgo fire" data-rfgo="1" style="flex:1">🔨 ลุ้นต่อ +${tn+1}</button><button class="kgo ghost" data-rfback="1">พอแล้ว</button></div>`:`<button class="kgo ghost wide" data-rfback="1">กลับ</button>`}
  else{bub=R0.prot?'"เกือบไป! ผลึกช่วยไว้ทัน"':R0.to<R0.from?'"ชิ… แต่เตาร้อนขึ้นแล้วนะ!"':'"ไม่ติด… เตาร้อนขึ้นแล้ว!"';
   stage=`<div class="rfst cold">${lv(R0.from,R0.to,R0.to<R0.from?'#ff8a8a':'#fff')}${ring(0,'ไม่ติด',R0.rate+'% ก็พลาดได้')}${itm}<svg class="crk" viewBox="0 0 60 60"><path d="M30 4 L26 22 L34 28 L24 42 L30 56" stroke="#fff" stroke-width="2.5" fill="none" opacity=".85"/><path d="M34 28 L46 34" stroke="#fff" stroke-width="2" fill="none" opacity=".7"/></svg><div class="rbig rfail">เคร้ง!</div>${R0.fast?'':rfDots()}</div>`;
   pan=`<div class="rfres"><div class="${R0.to<R0.from?'dn':''}"><span>${esc(I.n)}</span><b>+${R0.from} → +${R0.to}${R0.to<R0.from?' ▼':''}</b></div><div class="up"><span>ไฟเตา (ครั้งหน้า)</span><b>+${R0.h0*5}% → +${R0.h1*5}%</b></div></div>`+(R0.prot?`<p class="kft" style="margin:0">ใช้ผลึกช่างไป 1 ก้อน ขั้นไม่ลด (เหลือ ${sc})</p>`:'')+heatBar(hp);
   bar=`<div class="rfrow"><button class="kgo fire" data-rfgo="1" style="flex:1">🔨 แก้มือ +${to} (${rfBase(x)+rfHeat(x)}%)</button><button class="kgo ghost" data-rfback="1">พอแล้ว</button></div>`}}
 else{bub=r>=10?'"ชิ้นนี้ +10 แล้ว สุดยอด!"':'"เตาร้อนกำลังดี… ลุ้นขั้นไหน?"';
  if(r>=10){stage=`<div class="rfst win"><div class="rays"></div>${itm}<div class="rbig">+10</div><div class="tag" style="color:#5a2414">${esc(I.n)}</div></div>`;pan=(msg?`<div class="kmsg" style="margin:0">${esc(msg)}</div>`:'')+slotHTML(x);bar=`<button class="kgo ghost wide" disabled>+10 แล้ว ตีเพิ่มไม่ได้</button>`}
  else{const base=rfBase(x),heat=rfHeat(x),rt=Math.min(100,base+heat),risky=tier>0;
   stage=`<div class="rfst">${rfEmb(14)}${lv(r,to)}${ring(rt,rt+'%',`ฐาน ${base}${heat?` · ไฟเตา +${heat}`:''}`)}${itm}<div class="tag">${st} +${per} ต่อขั้น</div></div>`;
   pan=(msg?`<div class="kmsg" style="margin:0">${esc(msg)}</div>`:'')+heatBar(hp)+`<div class="risk">${RFT.map((t,i)=>`<div class="${i===tier?'cur':''}"><b>${t[0]}</b>${t[1]}</div>`).join('')}</div>`+
   (risky?`<button class="rfopt${sc?'':' dis'}" data-rfprot="1" ${sc?'':'disabled'}><img src="${iconURL('smithc')}" alt=""><div style="flex:1;text-align:left"><b>ใช้ผลึกช่างกันลดขั้น</b><small>มี ${sc} · ใช้เฉพาะตอนพลาด ขั้นจะไม่ลด</small></div><span class="sw${RF.prot&&sc?'':' off'}"></span></button>`:'')+
   (rt<100?`<p class="kft" style="margin:0">ตีบวก = ตีตามจังหวะ 3 ครั้งเพิ่มโอกาสได้ถึง +9% · ตีด่วน = ข้ามมินิเกม</p>`:'')+slotHTML(x);
   bar=`<div class="ktot"><span>ค่าตี · มี ${me.z.toLocaleString()} z</span><b class="${me.z<cost?'neg':''}">${cost.toLocaleString()} z</b></div>`+(rt>=100?`<button class="kgo fire" data-rfq="1">🔨 ตีบวก +${to} (100%)</button>`:`<div class="rfrow"><button class="kgo fire" data-rfgo="1" style="flex:1">🔨 ตีบวก +${to}</button><button class="kgo ghost" data-rfq="1">⚡ ตีด่วน</button></div>`)}}
 const picks=`<div class="rfp${flow?' lock':''}">${list.map(y=>`<button class="kc${y.u===refSel?' sel':''}" data-rsel="${y.u}" ${flow?'tabindex="-1"':''}>${ico(ph==='rev'&&y.u===refSel&&R0?Object.assign({},y,{r:R0.from}):y)}${isEq(y)?'<i class="eqd">●</i>':''}</button>`).join('')}</div>`;
 const h=`<div class="kh"><canvas id="rfPor" width="186" height="186"></canvas><div class="kt"><div class="knm">${esc(n.n)}<small>ตีบวก · เจาะช่อง</small></div><div class="kbub">${bub}</div></div><button class="kx" data-kclose="1" aria-label="ปิด">✕</button></div>`;
 const sv=$('#dB').scrollTop;
 openDlg(n.n,`<div class="kaf rfk">${h}<div class="kb">${picks}${stage}<div class="rfpan">${pan}</div><div class="rfbar">${bar}</div></div></div>`,n,'ref');
 const cv=$('#rfPor');if(cv){const c=cv.getContext('2d'),og=g;g=c;c.save();c.translate(93,205);c.scale(3.6,3.6);try{drawChar(n.c,{f:1,wk:0,mv:false,sit:false,dead:false,hair:n.hair,hs:n.hs|0,skn:n.skn,wt:n.wt,wr:0,hv:'',we:'',atkA:0},900)}catch(e){}c.restore();g=og}
 if(flow){$('#dB').scrollTop=0;if(RF.lockH){const D=$('#dlg'),pn=$('#dB .rfpan'),ex=RF.lockH-D.getBoundingClientRect().height;if(pn&&ex>0)pn.style.minHeight=(pn.offsetHeight+ex)+'px'}}
 if(ph==='hit'){RF.t0=now();requestAnimationFrame(rfNeedle)}}
function rfNeedle(){const e=$('#rfNd');if(!e||RF.ph!=='hit'||dlgKind!=='ref')return;const per=[1300,1000,780][RF.hits.length]||780,p=((now()-RF.t0)%per)/per,v=p<.5?p*2:2-p*2;RF.np=v;e.style.left=(v*100).toFixed(2)+'%';requestAnimationFrame(rfNeedle)}
function rfStart(fast){const x=invFind(refSel);if(!x||!dlgNpc)return;if((x.r|0)>=10)return;const c=rfCost(x);if(me.z<c){RF.ph='prep';refineUI(dlgNpc,'เงินไม่พอ ไปล่ามอนก่อนนะ');return}
 if(!RF.lockH)RF.lockH=$('#dlg').getBoundingClientRect().height;RF.hits=[];RF.res=null;clearTimeout(RF.tm);if(fast||rfBase(x)+rfHeat(x)>=100){rfResolve(true);return}RF.ph='hit';refineUI(dlgNpc)}
function rfTap(){if(RF.ph!=='hit'||RF.hits.length>=3||RF.busy)return;const d=Math.abs(RF.np-.5),h=RFH.find(z=>d<=z[0]);RF.hits.push(h[1]);sfx(h[1]===3?'rfPerf':'anvil');
 const sd=$('#dB .rfst');if(sd){sd.classList.remove('strk');void sd.offsetWidth;sd.classList.add('strk')}
 if(RF.hits.length>=3){RF.busy=1;RF.ph='hold';refineUI(dlgNpc);setTimeout(()=>{RF.busy=0;if(dlgKind==='ref')rfResolve(false)},380)}else{refineUI(dlgNpc);const s2=$('#dB .rfst');if(s2)s2.classList.add('strk')}}
function rfResolve(fast){const x=invFind(refSel);if(!x||!dlgNpc){RF.ph='prep';return}const r=x.r|0;if(r>=10)return;const c=rfCost(x);if(me.z<c){RF.ph='prep';refineUI(dlgNpc,'เงินไม่พอ ไปล่ามอนก่อนนะ');return}
 const rate=rfRate(x),h0=x.pf|0;me.z-=c;const ok=R()*100<rate;let to=r,prot=false;
 if(ok){to=r+1;x.r=to;delete x.pf}
 else{const t=rfTier(r+1);if(t>0){const cr=RF.prot&&me.inv.find(y=>y.id==='smithc');if(cr){delItem(cr,1);prot=true}else to=t===1?r-1:0}x.r=to;x.pf=Math.min(4,h0+1)}
 RF.res={ok,from:r,to,rate,h0,h1:x.pf|0,prot,fast,id:x.id};me._eb=null;fixHp();save(true);renderBar();
 RF.ph='rev';refineUI(dlgNpc);const dur=fast?450:Math.min(2000,900+Math.max(0,r+1-4)*180);RF.tm=setTimeout(rfShow,dur);
 if(!fast){let k=0;const dr=()=>{if(RF.ph!=='rev'||k>14)return;sfx('drum');k++;setTimeout(dr,Math.max(70,150-k*7))};dr()}}
function rfShow(){clearTimeout(RF.tm);const R0=RF.res;if(!R0||RF.ph==='res')return;RF.ph='res';const I=IT[R0.id];
 if(R0.ok){sfx('refOk');addFx('burst',me.x,me.y-30,0,0,600,{c:'#ffd54a'});if(R0.to>=7){chat(`ตีบวก ${I.n} +${R0.to} สำเร็จ!`);const a=document.createElement('div');a.className='rfann';a.textContent=`📢 ${me.n} ตีบวก ${I.n} +${R0.to} สำเร็จ!`;document.body.appendChild(a);setTimeout(()=>a.remove(),3400)}}
 else{sfx('refFail');addFx('burst',me.x,me.y-30,0,0,500,{c:'#888'})}
 if(dlgKind==='ref'&&dlgNpc)refineUI(dlgNpc)}
document.addEventListener('pointerdown',e=>{if(RF.ph!=='hit'||dlgKind!=='ref')return;const b=e.target.closest&&e.target.closest('[data-rftap]');if(!b)return;e.preventDefault();rfTap()});
addEventListener('keydown',e=>{if(e.code==='Space'&&RF.ph==='hit'&&dlgKind==='ref'&&!e.repeat){e.preventDefault();rfTap()}});

const STK2=[['atk','ATK'],['def','DEF'],['mdef','MDEF'],['matkP','MATK %'],['atkP','ATK %'],['hp','MaxHP'],['hpP','MaxHP %'],['sp','MaxSP'],['str','STR'],['agi','AGI'],['vit','VIT'],['int','INT'],['dex','DEX'],['luk','LUK'],['crit','CRIT'],['flee','FLEE'],['hit','HIT'],['szs','vs ตัวเล็ก %'],['szm','vs ตัวกลาง %'],['szl','vs ตัวใหญ่ %'],['elw','vs ธาตุน้ำ %'],['elf','vs ธาตุไฟ %'],['ele','vs ธาตุดิน %'],['ela','vs ธาตุลม %'],['elu','vs อันเดด(ธาตุ) %']];
for(const r in RCN)STK2.push(['r_'+r,`vs เผ่า${RCN[r]} %`]);
STK2.push(['ls','ดูดเลือด %'],['kh','ฆ่ามอนได้ HP'],['ks','ฆ่ามอนได้ SP'],['acF','ร่าย ศรเพลิง เอง %'],['acC','ร่าย ศรน้ำแข็ง เอง %'],['acL','ร่าย ศรสายฟ้า เอง %'],['acM','ร่าย Meteor เอง %'],['acN','โดนตีร่าย Frost Nova %']);
STK2.push(['aef','ดาเมจธาตุไฟของเรา %'],['aew','ดาเมจธาตุน้ำของเรา %'],['mvs','เดินเร็วขึ้น %'],['cst','ร่ายเร็วขึ้น %'],['expP','EXP %'],['sdr','ดูด SP %']);
STK2.push(['dr_brute','ลดดาเมจจากสัตว์ %'],['dr_dragon','ลดดาเมจจากมังกร %'],['dr_undead','ลดดาเมจจากอันเดด %'],['dr_demon','ลดดาเมจจากปีศาจ %'],['de_f','ลดดาเมจธาตุไฟ %'],['de_w','ลดดาเมจธาตุน้ำ %'],['de_u','ลดดาเมจธาตุอันเดด %'],['res_stun','ต้านมึน %'],['res_psn','ต้านพิษ %'],['res_frz','ต้านแช่แข็ง %'],['healP','ฮีลแรงขึ้น %']);
function bonusOf(x){const I=IT[x.id],b={};const add=(o,m)=>{for(const[k]of STK2)if(o[k])b[k]=(b[k]||0)+(m&&m<1?Math.round(o[k]*m):o[k])};add(I);const cn={};for(const c of x.c||[])if(IT[c]){cn[c]=(cn[c]||0)+1;add(IT[c],CDIM[Math.min(3,cn[c]-1)])}if(x.r){if(I.sl==='weapon')b.atk=(b.atk||0)+x.r*7;else b.def=(b.def||0)+x.r}return b}
function itemPanel(x,brief){const h=itemPanel0(x,brief);if(brief)return h;const e=vsInfo(x);return e&&h.endsWith('</div>')?h.slice(0,-6)+e+'</div>':h}
function itemPanel0(x,brief){const I=IT[x.id],r=rar(x.id),b=bonusOf(x);let cmp=null;if(I.k==='eq'&&!isEq(x)){const sl=I.sl==='acc'?'acc1':I.sl,cu=me.eq[sl]&&invFind(me.eq[sl]);cmp=cu?bonusOf(cu):{}}
 const keys=STK2.filter(([k])=>b[k]||(cmp&&cmp[k]));const rows=keys.map(([k,n])=>{const v=b[k]||0,d=cmp?v-(cmp[k]||0):0;return`<div class="sr2"><span>${n}</span><b>${v>0&&k!=='atk'&&k!=='def'&&k!=='mdef'?'+':''}${v}</b>${cmp&&d?`<i class="${d>0?'up':'dn'}">${d>0?'▲ +'+d:'▼ '+d}</i>`:''}</div>`}).join('');
 const req=[];if(I.k==='eq'){if(I.jobs)req.push([canJob(I,me.c),'อาชีพ: '+I.jobs.split(' ').map(j=>CLS[j].n).join(' / ')]);if(I.lv)req.push([me.lv>=I.lv,`Base Lv ${I.lv} ขึ้นไป`]);if(I.two)req.push([true,'อาวุธสองมือ (ถือโล่ไม่ได้)']);if(I.el)req.push([true,EL[I.el]]);if(I.wt&&WTN[I.wt])req.push([true,WTN[I.wt]])}
 if(I.k==='card')req.push([true,'เสียบที่: '+SLN[I.for]]);if(isSig(x.id))req.push([true,'✦ อาวุธเอกลักษณ์: ถือแล้วมีรูปทรงพิเศษ']);if(AXV[x.id])req.push([true,'✦ ใส่แล้วเห็นบนตัวละคร']);
 const SI=SETOF[x.id],setL=SI?`<p class="setl">✨ ${esc(SI.n)} (ใส่อยู่ ${setCnt(me,SI)}/${SI.t[SI.t.length-1][0]}) · ${SI.t.map(([n,o])=>`ครบ ${n}: ${setTxt(o)}`).join(' · ')}</p>`:'';const same=cmp&&rows&&keys.every(([k])=>(b[k]||0)===(cmp[k]||0)),cmpN=cmp&&rows?`<p class="note" style="margin:2px 0 0">${same?'＝ เท่ากับของที่ใส่อยู่':'▲▼ เทียบกับของที่ใส่อยู่'}</p>`:'';
 if(brief){const bad=req.find(([ok])=>!ok);return`<div class="ipn br"><div class="iph">${ico(x,'big')}<div><b style="color:${RAR[r][1]}">${esc(inm(x))}</b><small>${RAR[r][0]}${I.k==='eq'?' · '+SLN[I.sl]:''} · หนัก ${I.w}${I.s?` · ขาย ${(I.s).toLocaleString()} z`:''}</small></div></div>${I.k==='card'?mcImg(x.id,'cdart sm'):rows?`<div class="srs">${rows}</div>`:I.d?`<p class="note" style="margin:6px 0 0">${esc(I.d)}</p>`:''}${cmpN}${setL}${bad?`<p class="rq2 no">✕ ${esc(bad[1])}</p>`:''}</div>`}
 return`<div class="ipn"><div class="iph">${ico(x,'big')}<div><b style="color:${RAR[r][1]}">${esc(inm(x))}</b><small>${RAR[r][0]}${I.k==='eq'?' · '+SLN[I.sl]:''} · หนัก ${I.w}${I.s?` · ขาย ${(I.s).toLocaleString()} z`:''}</small></div></div>${I.k==='card'?mcImg(x.id):''}${I.d?`<p class="note" style="margin:6px 0">${esc(I.d)}</p>`:''}${rows?`<div class="srs">${rows}</div>`:''}${cmpN}${setL}${csOf(x)?`<p class="note" style="margin:4px 0 0">ช่องการ์ด ${(x.c||[]).length}/${csOf(x)}${x.xs?' (เจาะเพิ่มแล้ว)':''}${(x.c||[]).length?' · '+x.c.map(c=>IT[c]?IT[c].n:'?').join(', '):''}</p>`:''}${req.map(([ok,t])=>`<p class="rq2 ${ok?'':'no'}">${ok?'':'✕ '}${esc(t)}</p>`).join('')}</div>`}
let invSort='type',DETX=0;try{DETX=localStorage.getItem('lumina-detx')==='1'?1:0}catch(e){}
function itemMore(x){const I=IT[x.id];const more=!!(I.d&&STK2.some(([k])=>bonusOf(x)[k]))||(I.k==='eq'&&(I.jobs||I.lv||I.two||I.el||I.wt))||I.k==='card'||!!csOf(x);return more}
function itemSheet(x,close){return`<div class="shh"><button class="shg" data-${close}="1" aria-label="ปิด"><i></i></button><button class="shx" data-${close}="1" aria-label="ปิด">✕</button></div>${itemPanel(x,!DETX)}${itemMore(x)?`<button class="dmore" data-dmore="1">${DETX?'ย่อรายละเอียด ▴':'ดูรายละเอียดทั้งหมด ▾'}</button>`:''}`}
/* three small cells under the doll: NPC card (not open yet) · wings · helper item (me.hlp: 'ln' = the lantern, '' = taken out) */
function xslRow(){const w=me.eq.wing&&invFind(me.eq.wing),s=lnS(),on=s&&hlpOn('ln'),c=(cls,at,ic,h,n,em)=>`<button class="eqs pc ${cls}" ${at}>${ic}<span class="pt"><small>${h}</small><b class="${em?'emp':''}">${n}</b></span></button>`;
 return`<div class="xsl">${c('xn','data-nco="1"',me.nc&&me.nc.e&&NCD[me.nc.e]?`<img class="xi" src="${ncThumb(me.nc.e)}" alt="">`:'<span class="pe">💗</span>','การ์ด NPC',me.nc&&me.nc.e&&NCD[me.nc.e]?ncName(me.nc.e):'ว่าง',!(me.nc&&me.nc.e))}${c('xw'+(w&&invSel===w.u?' on':''),w?`data-isel="${w.u}"`:'data-itab="eq"',w?ico(w,'sm'):'<span class="pe">🪽</span>','ปีก',w?esc(inm(w)):'ว่าง',!w)}${c('xh','data-hlp="1"',on?`<img class="xi" src="${lnIcon(s)}" alt="">`:'<span class="pe">🏮</span>','ช่วยเหลือ',on?'ตะเกียง':'ว่าง',!on)}</div>`}
function invUI(msg){const D=der(me),w=weight(me),wp=w/D.maxw,tabOf=x=>{const k=IT[x.id].k;return k==='use'?'use':k==='eq'?'eq':'etc'};
 const pcell=(sl,r)=>{const x=me.eq[sl]&&invFind(me.eq[sl]),hd=sl==='head'||sl==='eye'||sl==='mouth';return`<button class="eqs pc${r?' r':''}${hd?' hd':''}${x&&invSel===x.u?' on':''}" data-isel="${x?x.u:''}" ${x?'':'disabled'}>${x?ico(x,'sm'):`<span class="pe">${{head:'🎩',eye:'👓',mouth:'👄',garment:'🧣',acc1:'💍',acc2:'💍',weapon:'⚔️',shield:'🛡️',armor:'👕',shoes:'👢'}[sl]}</span>`}<span class="pt"><small>${SLN[sl]}</small><b class="${x?'':'emp'}">${x?esc(inm(x)):'ว่าง'}</b></span></button>`};
 const eqH=`<div class="pdoll"><div class="pcol">${['head','eye','mouth','garment','acc1'].map(sl=>pcell(sl,0)).join('')}</div><div class="pch">${(()=>{const x=me.eq.skin&&invFind(me.eq.skin);return`<button class="skh${me.skh?' off':''}" data-skh="1" title="ซ่อน/แสดงสกิน">${me.skh?'🙈':'👁'}</button><canvas id="ivPor" width="300" height="600"></canvas><button class="eqs skc${x&&invSel===x.u?' on':''}" data-isel="${x?x.u:''}" ${x?'':'disabled'}>${x?ico(x,'sm'):'<span class="pe">👘</span>'}<small>${x?esc(inm(x)):'สกิน'}</small></button>`})()}</div><div class="pcol">${['weapon','shield','armor','shoes','acc2'].map(sl=>pcell(sl,1)).join('')}</div></div>${xslRow()}<div class="pst">${[['ATK',D.atk],['MATK',D.matk],['DEF',D.def],['MDEF',D.mdef],['HIT',D.hit],['FLEE',D.flee]].map(([k,v])=>`<div>${Math.round(v||0)}<small>${k}</small></div>`).join('')}</div>${SETS.map(S=>{const n=setCnt(me,S);if(!n)return'';const act=S.t.filter(([q])=>n>=q),nx=S.t.find(([q])=>n<q);return`<div class="setc${act.length?' on':''}">✨ <b>${esc(S.n)}</b> ${n}/${S.t[S.t.length-1][0]}${act.length?` · ${setTxt(Object.assign({},...act.map(a=>a[1])))}`:''}${nx?` <span>(ครบ ${nx[0]}: ${setTxt(nx[1])})</span>`:''}</div>`}).join('')}`;
 const sx=invSel&&invFind(invSel),eqAct=sx&&isEq(sx)?`<div class="isheet">${itemSheet(sx,'iclose')}<div class="ia"><button data-iuneq="${SLOTS.find(sl=>me.eq[sl]===sx.u)}" class="pri">ถอด</button></div></div>`:'';
 const RO={card:0,boss:1,rare:2,good:3,common:4},list=me.inv.filter(x=>tabOf(x)===invTab&&!isEq(x));
 if(invSort==='rar')list.sort((a,b)=>RO[rar(a.id)]-RO[rar(b.id)]);else if(invSort==='price')list.sort((a,b)=>(IT[b.id].s||IT[b.id].b||0)*b.q-(IT[a.id].s||IT[a.id].b||0)*a.q);else list.sort((a,b)=>(IT[a.id].sl||'').localeCompare(IT[b.id].sl||'')||a.id.localeCompare(b.id));
 const grid=list.length?`<div class="igrid">${list.map(x=>`<button class="eqs tile ${invSel===x.u?'on':''}" data-isel="${x.u}" aria-label="${esc(inm(x))}">${ico(x)}</button>`).join('')}</div>`:'<p class="note">ไม่มีของในหมวดนี้</p>';
 const x=sx&&!isEq(sx)?sx:null;let a='';if(x){const I=IT[x.id];
  if(I.k==='use')a=`<button data-iuse="${x.id}">ใช้</button><button data-ihot="${x.id}">${me.hot.includes('i:'+x.id)?'เอาออกจากช่องลัด':'ใส่ช่องลัด'}</button>`;
  else if(I.k==='eq'){const ok=canJob(I,me.c)&&(!I.lv||me.lv>=I.lv);a=`<button data-ieq="${x.u}" ${ok?'':'disabled'}>${ok?'สวมใส่':'ใส่ไม่ได้'}</button>`}
  else if(I.k==='card'){const tg=me.inv.filter(e=>IT[e.id].k==='eq'&&IT[e.id].sl===I.for&&(e.c||[]).length<csOf(e));a=tg.length?tg.map(e=>`<button data-icard="${x.u}" data-into="${e.u}">เสียบที่ ${esc(inm(e))}</button>`).join(''):`<small>ไม่มี${SLN[I.for]}ที่มีช่องการ์ดว่าง</small>`}
  a+=`<button data-idrop="${x.u}" class="warn">🗑️ ทำลาย</button>`}
 const rows=grid+(x?`<div class="isheet">${itemSheet(x,'iclose')}<div class="ia" style="flex-wrap:wrap">${a}</div></div>`:'');
 openDlg('ไอเทม',`<p>น้ำหนัก <b class="${wp>=.5?'no':''}">${w} / ${D.maxw}</b> · <span class="gold">${me.z.toLocaleString()} z</span></p>${msg?`<p class="gold">${esc(msg)}</p>`:''}${invTab==='eq'?wsSec():''}${eqH}<div class="tabs">${[['use','ใช้'],['eq','อุปกรณ์'],['etc','การ์ด/อื่น ๆ']].map(([k,nm])=>`<button data-itab="${k}" class="${invTab===k?'on':''}">${nm}</button>`).join('')}</div><div class="isort">เรียง: ${[['type','ประเภท'],['rar','ความหายาก'],['price','ราคาขาย']].map(([k,nm])=>`<button data-isort="${k}" class="${invSort===k?'sel':''}">${nm}</button>`).join('')}</div>${rows}${eqAct}`,null,'inv');ivPort()}
function ivPort(){const cv=$('#ivPor');if(!cv||!me)return;const D=der(me),o={c:me.c,f:1,wk:0,mv:false,sit:false,dead:false,hair:HAIR[me.hr],hs:me.hs|0,wr:(wep(me)||{}).r|0,hrf:hrfOf(me),sd:shOf(me),wt:D.wt,hv:lookHv(me),ey:lookEv(me),gy:lookGy(me),mo:lookMv(me),we:weOf(D.el),ar:arOf(me),ws:wsOf(me),ax:axOf(me),skn:sknOf(me),atkA:0};
 const T=document.createElement('canvas');T.width=T.height=360;const og=g;let x0=360,y0=360,x1=0,y1=0;try{g=T.getContext('2d');g.translate(180,270);g.scale(3.5,3.5);drawChar(o.c,o,0);const d=g.getImageData(0,0,360,360).data;for(let y=0;y<360;y+=2)for(let x=0;x<360;x+=2)if(d[(y*360+x)*4+3]>24){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}}catch(e){}g=og;
 if(x1<=x0)return;const bw=(x1-x0)/3.5,bh=(y1-y0)/3.5,lx=(x0-180)/3.5,ty=(y0-270)/3.5,sc=Math.min(cv.width/bw,cv.height/bh)*.9,c=cv.getContext('2d');c.clearRect(0,0,cv.width,cv.height);
 g=c;try{c.save();c.translate(cv.width/2-(lx+bw/2)*sc,cv.height/2-(ty+bh/2)*sc);c.scale(sc,sc);drawChar(o.c,o,0);c.restore()}catch(e){}g=og}
function jobUI(n){if(isThird(me.c)){openDlg(n.n,`<p>"${CLS[me.c].n}… ข้าไม่มีอะไรจะสอนเจ้าอีกแล้ว"</p><p class="note">Base Lv ${me.lv} / 120 · Job Lv ${me.jlv} / 50</p>${me.c==='jm'?jyRow()+jmRow():''}`,n,'job');return}
 if(isSecond(me.c)){const nx=NEXT[me.c],a=me.jlv>=45,b=me.lv>=60,c=skDone(),ok=a&&b&&c;
  openDlg(n.n,`<p>"${CLS[me.c].n}ผู้กล้า! พร้อมจะก้าวสู่<b>${CLS[nx].n}</b>หรือยัง?"</p><div class="req"><div><span>Base Level 60 ขึ้นไป</span><span class="${b?'ok':'no'}">${b?'ผ่าน':`ตอนนี้ ${me.lv}`}</span></div><div><span>Job Level 45 ขึ้นไป</span><span class="${a?'ok':'no'}">${a?'ผ่าน':`ตอนนี้ ${me.jlv}`}</span></div><div><span>ใช้ Skill Point ให้หมด</span><span class="${c?'ok':'no'}">${c?(me.skp?`สกิลตันครบ · ยก ${me.skp} แต้มไปต่อ`:'ผ่าน'):`เหลือ ${me.skp}`}</span></div></div>`+
  (ok?`<div class="jobs"><button data-job="${nx}" style="grid-column:1/3"><b>เปลี่ยนเป็น ${CLS[nx].n}</b><small>${CLS[nx].d} · Base Level สูงสุดเพิ่มเป็น 120</small></button></div>`:`<p class="note">อาชีพขั้นสามเลเวลตันได้ถึง 120 และมีสกิลใหม่ 3 อย่าง ลองไปปราสาทน้ำแข็งหรือหอคอยบททดสอบเพื่อเก็บเลเวล</p>`)+(me.c==='jy'?jyRow():''),n,'job');return}
 if(me.c!=='nv'){const nxs=[].concat(NEXT[me.c]).filter(c=>c!=='tp'),nx=nxs[0],a=me.jlv>=40,b=skDone(),ok=a&&b;
  openDlg(n.n,`<p>"เจ้าพร้อมจะเป็น<b>${nxs.map(c=>CLS[c].n).join(' หรือ ')}</b>หรือยัง?"</p><div class="req"><div><span>Job Level 40 ขึ้นไป</span><span class="${a?'ok':'no'}">${a?'ผ่าน':`ตอนนี้ ${me.jlv}`}</span></div><div><span>ใช้ Skill Point ให้หมด</span><span class="${b?'ok':'no'}">${b?(me.skp?`สกิลตันครบ · ยก ${me.skp} แต้มไปต่อ`:'ผ่าน'):`เหลือ ${me.skp}`}</span></div></div>`+
  (me.c==='sw'?'<p class="note">🌙 อีกทาง: สาบานตนเป็นเทมพลาร์ที่รูปปั้นลูมินาในสวนดอกไม้นอกด่านพัก มุมซ้ายบน (ต้องจบเควสลูมินาบท 2)</p>':'')+(ok?`<div class="jobs">${nxs.map(c=>`<button data-job="${c}" ${nxs.length===1?'style="grid-column:1/3"':''}><b>เปลี่ยนเป็น ${CLS[c].n}</b><small>${CLS[c].d} · Job Level เริ่มใหม่ที่ 1 สกิลเดิมยังอยู่ครบ</small></button>`).join('')}</div>`:`<p class="note">เก็บ Job EXP ให้ถึง Job 40 และอัปสกิลให้ใช้แต้มหมดก่อน (ถึง Job 50 ก่อนเปลี่ยนจะได้แต้มสกิลไปใช้มากกว่า)</p>`),n,'job');return}
 const a=me.jlv>=10,b=L(me,'basic')>=9,ok=a&&b;
 openDlg(n.n,`<p>"อยากเป็นอะไรล่ะเจ้าหนู? พิสูจน์ตัวเองให้ข้าเห็นก่อน"</p><div class="req"><div><span>Job Level 10</span><span class="${a?'ok':'no'}">${a?'ผ่าน':`ตอนนี้ ${me.jlv}`}</span></div><div><span>ทักษะพื้นฐาน Lv 9</span><span class="${b?'ok':'no'}">${b?'ผ่าน':`ตอนนี้ ${L(me,'basic')}`}</span></div></div>`+
 (ok?`<div class="jobs">${['sw','mg','ar','ac','th','mc'].map(c=>`<button data-job="${c}"><b>${CLS[c].n}</b><small>${CLS[c].d}</small></button>`).join('')}</div><p class="note" style="margin-top:8px">เลือกแล้วเปลี่ยนไม่ได้ · Base Level และสเตตัสคงเดิม</p>`:`<p class="note">ล่ามอนรอบเมืองเพื่อเก็บ Job EXP แล้วใช้ Skill Point อัป ทักษะพื้นฐาน (ปุ่ม "สกิล")</p>`),n,'job')}
const rsCost=()=>Math.max(1000,me.lv*500);let rsArm=0,skArm=0;
const skSpent=()=>{let n=skmSum(me.skm);for(const[id,l]of Object.entries(me.sk||{}))if(SKL[id]&&!SKL[id].free&&id!=='basic')n+=l|0;return n},skrCost=()=>me.skr?rsCost():0;
function statSpent(){let n=0;for(const k of['str','agi','vit','int','dex','luk'])for(let x=1;x<me.st[k];x++)n+=stCost(x);return n}
function resetRow(){rsArm=0;if(!dlgNpc||dlgNpc.k!=='job')return;const sp=statSpent();$('#dB').insertAdjacentHTML('beforeend',`<div style="border-top:1px solid rgba(80,100,140,.25);margin-top:12px;padding-top:10px"><p style="margin:0 0 4px"><b>รีเซ็ตสเตตัส</b></p><p class="note" style="margin:0 0 6px">คืนแต้มทั้งหมด (${sp} แต้ม) กลับมาจัดใหม่ สเตตัสทุกตัวกลับเป็น 1 · ค่าบริการ ${rsCost().toLocaleString()} z${me.c==='nv'?' (มือใหม่ฟรี)':''}</p><button data-sreset="1" ${sp?'':'disabled'} style="width:100%">รีเซ็ตสเตตัส</button></div>`);skArm=0;const kp=skSpent(),kc=skrCost();$('#dB').insertAdjacentHTML('beforeend',`<div style="border-top:1px solid rgba(80,100,140,.25);margin-top:12px;padding-top:10px"><p style="margin:0 0 4px"><b>รีเซ็ตสกิล</b>${kc?'':' <span class="ok">ฟรีครั้งแรก</span>'}</p><p class="note" style="margin:0 0 6px">คืนแต้มสกิลทั้งหมด (${kp} แต้ม) ไปเลือกเรียนใหม่ · เก็บ ทักษะพื้นฐาน ไว้ · ${kc?`ค่าบริการ ${kc.toLocaleString()} z`:'ครั้งแรกไม่เสียเงิน ครั้งต่อไปคิดเท่ารีเซ็ตสเตตัส'}</p><button data-kreset="1" ${kp?'':'disabled'} style="width:100%">รีเซ็ตสกิล</button></div>`)}
const JWT={dagger:'มีด',sword:'ดาบ',staff:'คทา/ไม้เท้า',bow:'ธนู',mace:'กระบอง',katar:'คาทาร์'};
function jobConfirm(c){const n=dlgNpc,C=CLS[c];if(!C||!me)return;const from=CLS[me.c],first=me.c==='nv',t3=isThird(c);
 const wts=[];for(const I of Object.values(IT))if(I.k==='eq'&&I.sl==='weapon'&&I.wt&&canJob(I,c)&&!wts.includes(I.wt))wts.push(I.wt);
 const sk=Object.entries(SKL).filter(([id,S])=>S.j===c&&!S.pas).slice(0,3).map(([id,S])=>S.n),nx=[].concat(NEXT[c]||[]).filter(x=>CLS[x]);
 const lost=first?0:Math.max(0,50-me.jlv),w=me.eq.weapon&&me.inv.find(q=>q.u===me.eq.weapon),W=w&&IT[w.id],gift={sw:'sword',mg:'rod',ar:'bow',ac:'mace',th:'dagger',mc:'mace'}[c],warn=[];
 if(lost)warn.push(`<b>เสียแต้มสกิล ${lost} แต้มถาวร</b><br>ตอนนี้ Job ${me.jlv} · ถ้าเก็บถึง Job 50 ก่อนจะได้ครบ`);
 if(first&&gift&&IT[gift])warn.push(`ครูฝึกจะมอบ <b>${esc(IT[gift].n)}</b> และใส่แทนอาวุธเดิม`);else if(W&&!canJob(W,c))warn.push(`<b>${esc(inm(w))} ใช้ไม่ได้</b> จะถูกถอดเก็บเข้ากระเป๋า`);
 warn.push(first?'<b>เลือกแล้วเปลี่ยนอาชีพไม่ได้อีก</b>':[].concat(NEXT[me.c]).length>1?'<b>เลือกแล้วเปลี่ยนไปอีกสายไม่ได้</b>':'<b>เปลี่ยนแล้วย้อนกลับไม่ได้</b>');
 openDlg(n?n.n:'ครูฝึกอาชีพ',`<div class="jcf"><div class="hd"><span class="bd">${esc(from.n)} → ${esc(C.n)}</span><canvas id="jcC" width="300" height="340"></canvas><div class="nm"><b>${esc(C.n)}</b><small>${esc(C.d)}</small></div></div>
 <div class="wn">${warn.map(x=>`<div>⚠️ ${x}</div>`).join('')}</div>
 <h5>⚔️ อาวุธที่ใช้ได้</h5><div class="cs">${wts.map(x=>`<span>${esc(JWT[x]||x)}</span>`).join('')}</div>
 ${sk.length?`<h5>✨ สกิลเด่น</h5><div class="cs">${sk.map(x=>`<span>${esc(x)}</span>`).join('')}</div>`:''}
 ${nx.length?`<h5>🌟 สายต่อยอด</h5><div class="cs">${nx.map(x=>`<span>${esc(CLS[x].n)} · ${isThird(x)?'Lv60 + Job 45':'Job 40'}</span>`).join('')}</div>`:''}
 <div class="two"><div class="keep"><b>✅ คงเดิม</b>Base Lv ${me.lv} · สเตตัส<br>สกิลเดิมทั้งหมด · ของในกระเป๋า</div><div class="rst"><b>🔄 เริ่มใหม่</b>Job Level → 1<br>ชุดและท่าทางเปลี่ยนตามอาชีพ</div></div>
 <div class="jft"><button class="hbtn" id="jcH" data-c="${c}"><i></i><span>✋ กดค้างเพื่อเป็น${esc(C.n)}<small>ปล่อยก่อนแถบเต็ม = ยกเลิก</small></span></button>
 <button class="jbk" data-jback="1">‹ กลับไปเลือกใหม่</button></div></div>`,n,'jobc');
 const cv=document.getElementById('jcC');if(cv){const x=cv.getContext('2d'),og=g,t0=now();
  const loop=()=>{if(!cv.isConnected)return;const t=now();x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,300,340);x.setTransform(3.5,0,0,3.5,150,316);g=x;try{drawChar(c,{f:1,wk:0,mv:false,sit:false,dead:false,hair:me.hair,hs:me.hs,hv:me.hv,we:'',wr:0,atkA:0,chT:t0+Math.floor((t-t0)/2200)*2200,x:0,c},t)}catch(e){}finally{g=og}requestAnimationFrame(loop)};loop()}
 const hb=document.getElementById('jcH');if(hb){let st=0,rq=0;const bar=hb.querySelector('i'),lb=hb.querySelector('span');const reset=()=>{st=0;cancelAnimationFrame(rq);bar.style.width='0';hb.classList.remove('on')};
  const tick=()=>{if(!st)return;const q=Math.min(1,(now()-st)/1000);bar.style.width=(q*100)+'%';if(q>=1){st=0;hb.classList.add('done');lb.firstChild.textContent='✓ ';changeJob(c);return}rq=requestAnimationFrame(tick)};
  hb.addEventListener('pointerdown',e=>{e.preventDefault();if(st)return;st=now();hb.classList.add('on');sfx&&sfx('click');tick()});for(const ev of['pointerup','pointerleave','pointercancel'])hb.addEventListener(ev,()=>{if(st)reset()});hb.addEventListener('contextmenu',e=>e.preventDefault())}}
function changeJob(c){if(!CLS[c])return;if(c==='tp'&&!tpReady())return;
 if(isSecond(c)){const t3=isThird(c);if(![].concat(NEXT[me.c]).includes(c)||me.jlv<(t3?45:40)||(t3&&me.lv<60)||!skDone())return;me.c=c;me.jlv=1;me.jexp=0;me._eb=null;for(const sl in me.eq){const x=me.eq[sl]&&me.inv.find(q=>q.u===me.eq[sl]);if(x&&IT[x.id]&&!canJob(IT[x.id],c)){me.eq[sl]=null;logAdd(`<span class="j">ถอด ${esc(inm(x))} เก็บเข้ากระเป๋า (${esc(CLS[c].n)}ใช้ไม่ได้)</span>`)}}addItem('orange',10);if(c==='tp'&&IT.bshield&&!me.eq.shield){const x=addItem('bshield',1);if(x&&equip(x))logAdd('<span class="j">ได้โล่อัศวินติดตัวไว้ใช้ โล่พิพากษา</span>')}if(c==='jy'){if(me.eq.shield){me.eq.shield=null;logAdd('<span class="j">ถอดโล่เก็บเข้ากระเป๋า (จอมยุทธใช้กระบี่มือเดียว)</span>')}if(!jyArm(me)){const x=addItem('sword',1);if(x&&equip(x))logAdd('<span class="j">ได้ดาบมือเดียวติดตัวไว้ใช้</span>')}}if(c==='as'){const x=addItem('jur',1);if(x&&equip(x))logAdd('<span class="j">ได้กรงเล็บเหล็ก (คาทาร์) ติดตัวไว้ใช้ ฟันพริบตา</span>')}const D=der(me);me.hp=D.mhp;me.sp=D.msp;pushFx('jlvl',me.x,me.y,0,0,1);addFx('txt',me.x,me.y-110,0,0,2000,{s:CLS[me.c].n+'!',c:'#ffe14a'});
  toast(`ยินดีด้วย! คุณเป็น${CLS[c].n}แล้ว`);logAdd(`<span class="j">เลื่อนขั้นเป็น ${CLS[c].n}! ได้ยาส้ม x10 เป็นของขวัญ</span>`);chat(`เลื่อนขั้นเป็น${CLS[c].n}แล้ว!`);renderBar();save(true);closeDlg();skTab=c;skillUI();return}
 if(me.c!=='nv')return;me.c=c;me.jlv=1;setTimeout(()=>tutEv('job'),50);me.jexp=0;me.skp=0;me._eb=null;{const wid={sw:'sword',mg:'rod',ar:'bow',ac:'mace',th:'dagger',mc:'mace'}[c],x=addItem(wid,1);if(x&&equip(x))logAdd(`<span class="j">ครูฝึกมอบ ${IT[wid].n} ให้</span>`)}const D=der(me);me.hp=D.mhp;me.sp=D.msp;pushFx('jlvl',me.x,me.y,0,0,1);
 toast(`ยินดีด้วย! คุณเป็น${CLS[c].n}แล้ว`);logAdd(`<span class="j">เปลี่ยนอาชีพเป็น ${CLS[c].n}!</span>`);chat(`เปลี่ยนอาชีพเป็น${CLS[c].n}แล้ว!`);renderBar();save(true);closeDlg();skTab=c;skillUI()}
Object.assign(SKL,{
 dsc:{n:'ต่อราคา',j:'mc',max:10,pas:1,d:l=>`ซื้อของจากร้าน NPC ถูกลง ${2*l}%`},
 ovc:{n:'ขายแพง',j:'mc',max:10,pas:1,d:l=>`ขายของให้ร้าน NPC ได้เงินเพิ่ม ${2*l}%`},
 enw:{n:'แบกหนัก',j:'mc',max:10,pas:1,d:l=>`แบกของได้เพิ่ม ${200*l}`},
 mam:{n:'ทุบถุงทอง',j:'mc',max:10,sp:5,tg:'mob',acd:600,d:l=>`ทุบด้วยถุงเงิน ${150+50*l}% · ใช้เงิน ${100*l} z ต่อครั้ง`},
 crv:{n:'เหวี่ยงรถเข็น',j:'mc',max:10,sp:12,tg:'mob',acd:900,req:{enw:3},d:l=>`เหวี่ยงรถเข็นใส่เป้าและรอบข้าง ${150+15*l}%`},
 wpr:{n:'วิจัยอาวุธ',j:'bs',max:10,pas:1,d:l=>`ATK +${3*l} · HIT +${2*l}`},
 brf:{n:'ชำนาญตีบวก',j:'bs',max:5,pas:1,d:l=>`ตีบวกที่ช่างโอกาสสำเร็จ +${3*l}% · ค่าตีถูกลง ${10*l}%`},
 adrn:{n:'เลือดเดือด',j:'bs',max:5,sp:l=>17+3*l,tg:'self',acd:1000,d:l=>`${30*l} วิ ตีเร็วขึ้น 30%`},
 pwt:{n:'พลังทุบ',j:'bs',max:5,sp:l=>18+2*l,tg:'self',acd:1000,req:{wpr:2},d:l=>`${20*l} วิ ATK +${5*l}%`},
 ctm:{n:'รถเข็นถล่ม',j:'bs',max:10,sp:l=>15+l,tg:'mob',acd:800,req:{adrn:1},d:l=>`ทุบด้วยรถเข็น ${150+45*l}% · ของที่แบกทุก 1,000 แรงขึ้น +100% (สูงสุด 1,200%)`},
 hmf:{n:'ค้อนสะเทือนพื้น',j:'bs',max:5,sp:10,tg:'self',acd:900,d:l=>`ทุบพื้นรอบตัว ${150+30*l}% มอนติดอยู่กับที่ ${1+l*.5} วิ`},
 mcm:{n:'ชำนาญกลเกราะ',j:'mt',max:10,pas:1,d:l=>`ATK +${6*l} · MaxHP +${2*l}%`},
 acn:{n:'ปืนใหญ่แขน',j:'mt',max:10,sp:l=>40+4*l,tg:'mob',rng:360,cast:300,acd:1400,d:l=>`ยิงปืนใหญ่แขน ${600+100*l}% ระเบิดรอบเป้า`},
 axt:{n:'พายุขวาน',j:'mt',max:10,sp:l=>18+2*l,tg:'self',acd:700,d:l=>`หมุนขวานรอบตัว ${400+60*l}%`},
 fln:{n:'พ่นไฟ',j:'mt',max:10,sp:l=>30+3*l,tg:'mob',rng:300,acd:1200,d:l=>`พ่นไฟใส่เป้าและรอบข้าง ${500+60*l}% ธาตุไฟ`}});
const canLearn=s=>s.j===me.c||s.j===baseOf(me.c)&&s.j!==me.c||(isThird(me.c)&&s.j===CLS[me.c].prev)||(s.j==='nv'&&me.c==='nv');
const skRoom=()=>Object.entries(SKL).some(([k,s])=>!s.free&&canLearn(s)&&L(me,k)<s.max),skDone=()=>!me.skp||!skRoom();
const reqOk=(s)=>!s.req||Object.entries(s.req).every(([k,v])=>L(me,k)>=v);
let skSel='',skF='all',skPg=0;
const skTyp=s=>s.pas?'pas':s.tg==='mob'?'atk':'buf';
const skAb=id=>{const w=SKL[id].n.replace(/[.'!]/g,'').split(/[\s-]+/).filter(Boolean);return(w.length>1?w[0][0]+w[1][0]:w[0].slice(0,2)).toUpperCase()};
function meOpts(){const D=der(me);return{c:me.c,f:1,wk:0,mv:false,sit:false,dead:false,hair:HAIR[me.hr],hs:me.hs|0,wr:(wep(me)||{}).r|0,hrf:hrfOf(me),sd:shOf(me),wt:D.wt,hv:lookHv(me),ey:lookEv(me),gy:lookGy(me),mo:lookMv(me),we:weOf(D.el),ar:arOf(me),ws:wsOf(me),ax:axOf(me),skn:sknOf(me),atkA:0}}
function mePor(){const cv=$('#mePor');if(!cv)return;const c=cv.getContext('2d'),og=g;g=c;c.clearRect(0,0,cv.width,cv.height);c.save();c.translate(93,205);c.scale(3.6,3.6);try{const o=meOpts();drawChar(o.c,o,0)}catch(e){}c.restore();g=og}
const meHead=(t,sub,right)=>`<div class="kh"><canvas id="mePor" width="186" height="186"></canvas><div class="kt"><div class="knm">${t}<small>${sub}</small></div><div class="kspb">${right}</div></div><button class="kx" data-kclose="1" aria-label="ปิด">✕</button></div>`;
const skPips=(l,m)=>`<span class="pips">${Array.from({length:m},(_,i)=>`<i class="${i<l?'on':''}"></i>`).join('')}</span>`;
function skillUI(){const tabs=me.c==='nv'?['nv']:isThird(me.c)?[me.c,CLS[me.c].prev,baseOf(me.c),'nv']:isSecond(me.c)?[me.c,baseOf(me.c),'nv']:[me.c,'nv'];
 const fresh=dlgKind!=='skill';if(fresh){skSel='';skPg=me.hpg|0}if(skF!=='all'&&!tabs.includes(skF))skF='all';
 const ids=Object.keys(SKL).filter(id=>tabs.includes(SKL[id].j)&&(skF==='all'||SKL[id].j===skF)).sort((a,b)=>tabs.indexOf(SKL[a].j)-tabs.indexOf(SKL[b].j));
 cbN();if(skSel&&!ids.includes(skSel)&&!isBA(skSel)&&!isCB(skSel))skSel='';const hot=hotNorm(me.hot),gr={atk:[],buf:[],pas:[]};ids.forEach(id=>gr[skTyp(SKL[id])].push(id));const ms=mainSpell(),D=der(me);
 const canUp=id=>{const s=SKL[id],l=L(me,id);return me.skp>0&&l<s.max&&reqOk(s)&&!s.free&&canLearn(s)};
 const row=id=>{const s=SKL[id],l=L(me,id),ro=reqOk(s),t=skTyp(s),k=hot.indexOf(id),sel=id===skSel,lv=Math.max(l,1),sp=SV(s.sp,lv),ca=SV(s.cast,lv);
  const rq=s.req?Object.entries(s.req).map(([a,v])=>`${SKL[a].n} Lv${v}`).join(', '):'';
  const det=sel?`<div class="skx">${l<s.max&&!s.free?`<div class="nx"><b>Lv ${l+1}:</b> ${esc(s.d(l+1))}</div>`:(skmOk(s,id,me.sk)?`<div class="nx"><b>★ ชำนาญ ${skmN(id)}/${SKM_MAX}:</b> ดาเมจ +${skmN(id)*2}% · คูลดาวน์ −${skmN(id)}%${skmN(id)<SKM_MAX?` · ใช้แต้มสกิลที่เหลืออัปเพิ่มได้ (+2% / −1% ต่อแต้ม)`:' · เต็มแล้ว'}</div>`:'<div class="nx">เลเวลเต็มแล้ว</div>')}${s.pas?'':`<div class="meta"><span>SP ${sp}</span><span>${ca?`ร่าย ${(ca*castK(D)/1000).toFixed(2)} วิ`:'ใช้ทันที'}</span>${s.acd?`<span>คูลดาวน์ ${(s.acd*(1-.01*skmN(id))/1000).toFixed(1)} วิ</span>`:''}<span>${GAOE[id]?'ลงพื้น · ลากปุ่มขึ้นเพื่อเล็งเอง':s.tg==='mob'?'ใส่มอนสเตอร์':s.tg==='party'?'ทั้งปาร์ตี้':'ตัวเอง'}</span></div>`}${isCaster()&&s.tg==='mob'&&l?`<button data-main="${id}" class="skb${ms===id?' on':''}">${ms===id?'✓ เวทหลัก':'ตั้งเป็นเวทหลัก'}</button>`:''}</div>`:'';
  return`<div class="skr${sel?' sel':''}" data-sksel="${id}"><span class="sktl ${t}${ro||l?'':' lock'}">${esc(skAb(id))}</span><div class="tx"><b>${esc(s.n)}</b>${k>=0?`<span class="hk">ช่อง ${k%9+1}${k>=9?' · หน้า 2':''}</span>`:''}${ms===id?'<span class="hk mn">เวทหลัก</span>':''}<div class="pl">${skPips(l,s.max)}<span>${l}/${s.max}${s.pas?' · ติดตัว':` · SP ${sp}`}${skmN(id)?` · <b class="skm">★${skmN(id)}</b>`:''}</span></div><small>${ro||l?esc(s.d(lv)):'🔒 ต้องมี '+esc(rq)}</small>${det}</div>${s.free?'':skmOk(s,id,me.sk)?`<button class="skup mst" data-mst="${id}" ${me.skp>0&&skmN(id)<SKM_MAX?'':'disabled'} aria-label="ชำนาญ ${esc(s.n)}">★</button>`:`<button class="skup" data-up="${id}" ${canUp(id)?'':'disabled'} aria-label="อัป ${esc(s.n)}">+</button>`}</div>`};
 const GN={atk:'⚔️ โจมตี',buf:'✨ บัฟ / ฟื้นฟู',pas:'🛡️ ติดตัว'};
 let b=`<div class="kch skc"><button data-skc="all" class="${skF==='all'?'on':''}">ทั้งหมด</button>${tabs.map(c=>{const n=Object.keys(SKL).filter(id=>SKL[id].j===c&&canUp(id)).length;return`<button data-skc="${c}" class="${skF===c?'on':''}">${CLS[c].n}${n?`<i>${n}</i>`:''}</button>`}).join('')}</div>`;
 for(const k of['atk','buf','pas'])if(gr[k].length)b+=`<div class="skg"><h5>${GN[k]}</h5>${gr[k].map(row).join('')}</div>`;
 b+=`<div class="skg"><h5>🧩 ปุ่มพื้นฐาน</h5>${Object.keys(BAC).map(a=>{const B=BAC[a],h='a:'+a,k=hot.indexOf(h);return`<div class="skr${skSel===h?' sel':''}" data-sksel="${h}"><span class="sktl ba">${B.ic}</span><div class="tx"><b>${esc(B.n)}</b>${k>=0?`<span class="hk">ช่อง ${k%9+1}${k>=9?' · หน้า 2':''}</span>`:''}<small>${esc(B.d)}</small></div></div>`}).join('')}</div>`;
 b+=cbGroup(hot);
 if(me.c==='nv')b+=`<p class="note" style="margin:0">ครบ Job 10 + ทักษะพื้นฐาน 9 แล้วไปหา "ครูฝึกอาชีพ" ทางซ้ายล่างของเมือง</p>`;
 const sB=isBA(skSel)||isCB(skSel),sS=skSel&&(SKL[skSel]||(sB?{n:isCB(skSel)?cbName(skSel):BAC[skSel.slice(2)].n}:null)),selOk=sB||!!(sS&&!sS.pas&&L(me,skSel));
 const hint=selOk?`แตะช่องเพื่อวาง <b>${esc(sS.n)}</b> · แตะช่องที่วางอยู่เพื่อเอาออก`:sS&&sS.pas?'สกิลติดตัวทำงานเอง ไม่ต้องวางช่องลัด':sS?'ต้องเรียนก่อนถึงจะวางช่องลัดได้':'เลือกสกิล แล้วแตะช่องเพื่อวางลงช่องลัด';
 let sl='';for(let k=skPg*9;k<skPg*9+8;k++){const h=hot[k],em=`<em>${k%9+1}</em>`;if(isCB(h)){sl+=`<button class="hs cbh${h===skSel?' cur':''}" data-hs="${k}" aria-label="${esc(cbName(h))}">${em}${me.cmb[+h[2]].ic}</button>`;continue}if(isBA(h)){sl+=`<button class="hs ba${h===skSel?' cur':''}" data-hs="${k}" aria-label="${esc(BAC[h.slice(2)].n)}">${em}${BAC[h.slice(2)].ic}</button>`;continue}
  if(!h)sl+=`<button class="hs emp${selOk?' tgt':''}" data-hs="${k}" aria-label="ช่องว่าง ${k%9+1}">${em}${selOk?'<b>+</b>':''}</button>`;
  else if(h.startsWith('i:')){const id=h.slice(2);sl+=`<button class="hs it" data-hs="${k}" aria-label="${esc((IT[id]||{}).n||'')}">${em}<img src="${iconURL(id)}" alt=""></button>`}
  else sl+=`<button class="hs ${SKL[h]?skTyp(SKL[h])+' c-'+skCat(h):''}${h===skSel?' cur':''}" data-hs="${k}" aria-label="${esc(SKL[h]?SKL[h].n:'')}">${em}${SKL[h]?esc(skAb(h)):''}</button>`}
 b+=`<div class="skbar"><div class="hint">${hint}</div><div class="hrow">${sl}<button class="hs pg" data-hspg="1">${skPg+1}/2<small>หน้า</small></button></div></div>`;
 const sv=fresh?0:$('#dlg').scrollTop;
 openDlg(`สกิล · ${CLS[me.c].n} Job ${me.jlv}`,`<div class="kaf skw">${meHead('สกิล',`${CLS[me.c].n} · Job ${me.jlv}`,`<span class="spb">แต้มสกิล <b>${me.skp}</b></span>`)}<div class="kb">${b}</div></div>`,null,'skill');mePor();$('#dlg').scrollTop=sv;cbBind()}

function statUI_jb(){const jb=jobBonus(me),t=Object.entries(jb).filter(([,v])=>v).map(([k,v])=>`${k.toUpperCase()} +${v}`).join(' · '),nx=nextJb(me);return`<b>Job Bonus:</b> ${t||'ยังไม่มี'}${nx?` <span style="opacity:.75">(ถัดไป Job ${nx.lv}: ${nx.s.toUpperCase()} +1)</span>`:me.c==='nv'?' <span style="opacity:.75">(เริ่มได้เมื่อเปลี่ยนอาชีพ)</span>':''}`}
function statBonusInfo(D){const s=D.s,bow=D.wt==='bow',main=bow?'DEX':'STR',mv=bow?s.dex:s.str,nx=(Math.floor(mv/10)+1)*10,gain=(nx/10)**2-(mv/10|0)**2;
 return`<p class="note" style="margin:6px 0 0">${statUI_jb()}<br>${st99Info()}<br><b>เวลาร่าย:</b> เร็วขึ้น ${Math.round((1-castK(D))*100)}% จาก DEX ${s.dex} (DEX 150 = ร่ายทันที)<br><b>โบนัสเลขกลม:</b> ATK +${statAtk(s,bow)} จาก ${main} ทุก 10 แต้ม (ยกกำลังสอง) และ ${bow?'STR':'DEX'}/LUK ทุก 5 แต้ม${mv<200?` · ${main} ถึง ${nx} ได้ ATK อีก +${gain}`:''}</p>`}
let STP={};
function stSpent(){let t=0;for(const k in STP){const v=me.st[k];for(let i=0;i<STP[k];i++)t+=stCost(v+i)}return t}
function stAdd(k){const p=STP[k]|0,v=me.st[k]+p,c=stCost(v);if(v>=99||me.free-stSpent()<c)return false;STP[k]=p+1;return true}
function statUI(){const S=['str','agi','vit','int','dex','luk'];if(dlgKind!=='stat')STP={};if(stSpent()>me.free)STP={};
 const D=der(me),sp=stSpent(),left=me.free-sp,st0=me.st;me.st={...st0};for(const k in STP)me.st[k]+=STP[k];const D1=der(me);me.st=st0;
 const L1=S.map(k=>{const v=me.st[k],p=STP[k]|0,bn=D.s[k]-v,c=stCost(v+p),can=v+p<99&&left>=c;return`<div class="r"><span class="k">${k.toUpperCase()}${v>=99?' ⭐':''}<small>ใช้ ${c}</small></span><span class="v">${v}${bn?`<u> +${bn}</u>`:''}</span><span class="p">${p?'+'+p:''}</span><button class="sb m" data-stm="${k}" ${p?'':'disabled'} aria-label="ลด ${k.toUpperCase()}">−</button><button class="sb" data-stp="${k}" ${can?'':'disabled'} aria-label="เพิ่ม ${k.toUpperCase()}">+</button></div>`}).join('');
 const dv=(a,b,f)=>{const x=f?f(a):a,y=f?f(b):b;return x===y?'':(+b>+a?'+':'')+(f?'':'')};
 const R=[['ATK',D.atk,D1.atk],['MATK',D.matk,D1.matk],['HIT',D.hit,D1.hit],['FLEE',D.flee,D1.flee,v=>v+(v===D1.flee&&D1.xf?` (+${D1.xf})`:'')],['CRIT',D.crit,D1.crit,v=>v.toFixed(1)+'%'],['DEF',D.def,D1.def],['MDEF',D.mdef,D1.mdef],['MaxHP',D.mhp,D1.mhp],['MaxSP',D.msp,D1.msp],['ตี/วิ',1000/D.delay,1000/D1.delay,v=>v.toFixed(2)+(v>=3.99?' (เต็ม)':'')],['ร่ายเร็ว',(1-castK(D))*100,(1-castK(D1))*100,v=>Math.round(v)+'%'],['น้ำหนัก',D.maxw,D1.maxw]];
 const L2=R.map(([n,a,b2,f])=>{const fa=f?f(a):a,fb=f?f(b2):b2,d=b2-a;let dl='';if(fa!==fb&&d>0)dl=f?'+'+(n==='CRIT'?d.toFixed(1)+'%':n==='ตี/วิ'?d.toFixed(2):Math.round(d)+'%'):'+'+Math.round(d);return`<div class="r d"><span>${n}</span><b>${fa}${dl?`<u>${dl}</u>`:''}</b></div>`}).join('');
 const plan=Object.entries(STP).filter(([,p])=>p).map(([k,p])=>`${k.toUpperCase()} +${p}`).join(' · ');
 const b=(me.lv<=30?`<p class="note stw0">STR ตีแรง · AGI ตีไวและหลบ · VIT เลือดเยอะ · INT เวทแรง · DEX แม่นและยิงแรง · LUK คริ</p>`:'')+`<div class="two"><div class="cl"><h6>ค่าสถานะ${sp?' (วางแผน)':''}</h6>${L1}</div><div class="cl"><h6>ค่าที่ได้${sp?' (พรีวิว)':''}</h6>${L2}<div class="r d"><span>ระยะตี</span><b>${D.rng}</b></div><div class="r d"><span>ธาตุอาวุธ</span><b>${EL[D.el]}</b></div></div></div>
 <div class="stinfo">${statBonusInfo(D)}</div><button class="kgo ghost wide" data-gui="1">${me.gd?gemI(me.gd.e)+'กิลด์ '+esc(me.gd.n):'กิลด์'}</button>
 <div class="stbar"><div class="plan">${sp?`วางแผน ${plan} = ใช้ <b>${sp}</b> แต้ม`:'แตะ + เพื่อวางแผน · กดค้างเพื่อเพิ่มรัว · ยังไม่เสียแต้มจนกดยืนยัน'}</div><div class="rfrow"><button class="kgo ghost" data-stclr="1" ${sp?'':'disabled'}>ล้าง</button><button class="kgo fire" data-stok="1" style="flex:1" ${sp?'':'disabled'}>ยืนยัน${sp?` (${sp} แต้ม)`:''}</button></div></div>`;
 const sv=$('#dlg').scrollTop,keep=dlgKind==='stat';
 openDlg('สเตตัส',`<div class="kaf stw">${meHead('สเตตัส',`${CLS[me.c].n} · Lv ${me.lv}`,`<span class="spb">แต้มเหลือ <b>${me.free}</b>${sp?` → <b class="o">${left}</b>`:''}</span>`)}<div class="kb">${b}</div></div>`,null,'stat');mePor();$('#dlg').scrollTop=keep?sv:0}
let stRep=null;
document.addEventListener('pointerdown',e=>{const b=e.target.closest&&e.target.closest('[data-stp]');if(!b||dlgKind!=='stat'||b.disabled)return;const k=b.dataset.stp;clearTimeout(stRep&&stRep.t);clearInterval(stRep&&stRep.i);stRep={k,n:0};stRep.t=setTimeout(()=>{stRep.i=setInterval(()=>{if(dlgKind!=='stat'||!stAdd(k)){clearInterval(stRep.i);return}stRep.n++;statUI()},85)},380)});
for(const ev of['pointerup','pointercancel'])document.addEventListener(ev,()=>{if(!stRep)return;clearTimeout(stRep.t);clearInterval(stRep.i);if(!stRep.n)stRep=null;else setTimeout(()=>{stRep=null},60)});
$('#gmBtn').addEventListener('click',()=>{if(!me||!me.gm)return;if(dlgKind==='gm')closeDlg();else gmUI()});
$('#dB').addEventListener('click',e=>{if(!me)return;const b=e.target.closest('button');
 if(!b){const ml=e.target.closest('[data-mlo]');if(ml&&dlgKind==='mail'){mailClick({mlo:ml.dataset.mlo});return}const sk=e.target.closest('[data-sksel]');if(sk&&dlgKind==='skill'){skSel=skSel===sk.dataset.sksel?'':sk.dataset.sksel;skillUI();return}const row=e.target.closest('.ir[data-isel]');if(row){invSel=invSel===row.dataset.isel?'':row.dataset.isel;dropArm='';invUI()}return}const d=b.dataset;
 if(d.hlp){lnUI();return}if(d.nco){ncUI();return}if(d.ncq||d.ncc)return;
 if(b.classList.contains('eqs')&&!d.itab){invSel=invSel===d.isel?'':d.isel||'';dropArm='';invUI();return}
 if(d.iclose){invSel='';dropArm='';invUI();return}
 if(d.dmore){DETX=DETX?0:1;try{localStorage.setItem('lumina-detx',DETX?'1':'0')}catch(e){}if(dlgKind==='stor'){const dt=$('#kDet');if(dt)dt.innerHTML=kDet()}else if(dlgKind==='inv')invUI();else if(dlgKind==='shop'&&dlgNpc)shopUI(dlgNpc);return}
 if(d.kdx){kSel='';const g2=$('#kGrid'),dt=$('#kDet');if(g2)g2.innerHTML=kGrid();if(dt)dt.innerHTML=kDet();return}
 if(d.isort){invSort=d.isort;invUI();return}if(d.sqt){sqTalk();if(sqLN&&dlgKind==='stor')storUI(sqLN);else closeDlg();return}if(d.sqnav){const q=sqS();q.nv=q.nv?0:1;save();sqUI();return}if(d.stu){starAct(d.stu);return}if(d.skh){me.skh=me.skh?0:1;sfx('equip');save();invUI();toast(me.skh?'ซ่อนสกินแล้ว (คนอื่นเห็นชุดปกติ)':'แสดงสกินแล้ว');return}
 if(d.itab){invTab=d.itab;invSel='';invUI()}
 else if(d.iuse){useItem(d.iuse);if(dlgKind!=='mp')invUI()}
 else if(d.ihot){const h='i:'+d.ihot;if(!hotToggle(h))toast('ช่องลัดเต็มทั้ง 2 หน้าแล้ว');renderBar();save();invUI()}
 else if(d.ieq){const x=invFind(d.ieq);if(x&&equip(x))invSel='';invUI()}
 else if(d.iuneq){unequip(d.iuneq);invSel='';invUI()}
 else if(d.icard){insertCard(d.icard,d.into);invSel='';invUI()}
 else if(d.idrop){const u=d.idrop,x=invFind(u);if(!x||isEq(x))return;const val=isValuable(x),sp=sellP(x.id);
  cfOpen({title:'ทำลายไอเทม',verb:'ทำลาย',danger:1,val,q:1,max:x.q,head:cfItem(x,'',val),foot:`ของที่ทำลายจะหายไปถาวร กู้คืนไม่ได้${sp>0?` · ถ้าขายที่ร้านจะได้ ${sp.toLocaleString()} z ต่อชิ้น`:''}`,
   calc:q=>({alert:`<div class="alert">🗑️ ทำลาย ${esc(inm(x))} x${q} ถาวร${val?'<br><b>ไอเทมนี้เป็นของมีค่า</b>':''}</div>`,rows:[['ทำลาย',`x${q}`],['เหลือในกระเป๋า',`x${x.q-q}`]],okLabel:`ทำลาย x${q}`}),
   ok:q=>{const y=invFind(u);if(y&&!isEq(y)){delItem(y,Math.min(q,y.q));renderBar();save();toast(`ทำลาย ${IT[y.id].n} x${q} แล้ว`)}invSel='';invUI()}})}
 else if(d.stab){shopTab=d.stab;shSel='';shPick.clear();shopUI(dlgNpc)}
 else if(d.shc){shCat=d.shc;shopUI(dlgNpc)}
 else if(d.shsel){shSel=shSel===d.shsel?'':d.shsel;const I=IT[shSel];shN=I&&I.k!=='eq'?Math.min(10,Math.max(1,shMax(shSel))):1;shopUI(dlgNpc)}
 else if(d.shx){shSel='';shopUI(dlgNpc)}
 else if(d.shn){const mx=Math.max(1,shMax(shSel));shN=d.shn==='max'?mx:cl((shN|0)+(+d.shn),1,mx);shSync()}
 else if(d.shq){shN=cl(+d.shq|0,1,Math.max(1,shMax(shSel)));shSync()}
 else if(d.shbuy){const I=IT[shSel];if(!I||!dlgNpc)return;const eqN=d.shbuy==='eq';if(QBUY&&I.k==='use')doBuy(shSel,shN);else cfBuy(shSel,I.k==='eq'?1:shN,eqN)}
 else if(d.shpick){const x=invFind(d.shpick);if(!x)return;if(isValuable(x)||IT[x.id].k==='use'){cfSell(x.u,false);return}if(shPick.has(x.u))shPick.delete(x.u);else shPick.add(x.u);shopUI(dlgNpc)}
 else if(d.shpk){if(d.shpk==='clr')shPick.clear();else for(const x of shSellable())if(!isValuable(x)&&(d.shpk==='mats'?IT[x.id].k==='etc':IT[x.id].k==='eq'))shPick.add(x.u);shopUI(dlgNpc)}
 else if(d.shsellp)shSellMany();
 else if(d.buy){const I=IT[d.buy];if(!I||!dlgNpc)return;const q=cl(Math.floor(+d.q)||1,1,99);if(QBUY&&I.k==='use')doBuy(d.buy,q);else cfBuy(d.buy,q)}
 else if(d.sell){cfSell(d.sell,d.q==='all')}
 else if(d.sellall){cfSellAll()}
 else if(d.bb!=null&&d.bb!==''){bbBuy(+d.bb)}
 else if(d.qbuy){QBUY=!QBUY;try{localStorage.setItem('lumina-qbuy',QBUY?'1':'0')}catch(e){}soundUI()}
 else if(d.autort){AUTORT=!AUTORT;try{localStorage.setItem('lumina-autort',AUTORT?'1':'0')}catch(e){}if(!AUTORT&&me&&me.rt){if(me.at===me.rt){me.at=0;me.melee=0;me.pend=''}me.rt=0}soundUI()}
 else if(d.rsel){refSel=d.rsel;RF.ph='prep';RF.res=null;refineUI(dlgNpc)}
 else if(d.rfgo)rfStart(false);
 else if(d.rfq)rfStart(true);
 else if(d.rfprot){RF.prot=RF.prot?0:1;refineUI(dlgNpc)}
 else if(d.rfskip){if(RF.ph==='rev')rfShow()}
 else if(d.rfback){RF.ph='prep';RF.res=null;refineUI(dlgNpc)}
 else if(d.qdo!=null)questClaim(+d.qdo);
 else if(d.qtab){qTab=d.qtab;questUI(dlgNpc)}else if(d.hbdo!=null)hbClaim(+d.hbdo);else if(d.hbrr!=null)hbReroll(+d.hbrr);else if(d.hbchest)hbChest();else if(d.chdo!=null)chClaim(+d.chdo);else if(d.wkdo)wkClaim();
 else if(d.alt){albTab=d.alt;albSel='';albumUI()}else if(d.alc){albSel=albSel===d.alc?'':d.alc;albumUI()}
 else if(d.crt){crTab=d.crt;craftUI(dlgNpc)}else if(d.crm){craftDo(+d.crm)}else if(d.xmr!=null&&d.xmr!==''){santaDo(+d.xmr)}else if((d.mlo||d.mlc||d.mlb||d.mlall||d.mlt||d.mlw||d.mld||d.mls||d.mlf)&&mailClick(d)){}
 else if(d.cqd)cqDaily();else if(d.cqs)cqStep();
 else if(d.kw){const w=KW.find(x=>x[0]===d.kw);if(!w||!dlgNpc||dlgNpc.k!=='stor'||MAP.id!=='field')return;if(!kOpenMap(w[0])){storUI(dlgNpc,'ต้องเดินไปถึงแมพนี้ด้วยตัวเองก่อนค่ะ');return}
  if(kUseP&&!me.gm){if((STOR.kp|0)<100){storUI(dlgNpc,'แต้มไม่พอค่ะ');return}STOR.kp-=100;storSave()}else if(!me.gm){if(me.z<w[1]){storUI(dlgNpc,'เงินไม่พอค่ะ');return}me.z-=w[1];kEarn(w[1])}
  me.lw=w[0];save(true);closeDlg();const A=MAPS[w[0]].kwa||MAPS[w[0]].arrive;warp(w[0],A.x+R()*60-30,A.y)}
 else if(d.kret){if(!dlgNpc||dlgNpc.k!=='kout'||MAP.id==='field')return;if(!me.gm&&!kPay(300)){storUI(dlgNpc,'เงินไม่พอค่ะ (300 z)');return}closeDlg();const A=MAPS.field.arrive;warp('field',A.x+R()*60-30,A.y)}
 else if(d.kopen){const n=dlgNpc;if(!n||me.gm)return;if(n.k==='kout'&&kPaid!==n){if(!kPay(50)){storUI(n,'เงินไม่พอค่ะ (ค่าเปิดคลัง 50 z)');return}kPaid=n}kv=d.kopen==='bank'?'bank':'stor';storOp(()=>'')}
 else if(d.kv){if(!dlgNpc)return;kv=d.kv;kSel='';if(kv==='stor'||kv==='bank')storOp(()=>'');else storUI(dlgNpc)}
 else if(d.kclose)closeDlg();
 else if(d.kside){kSide=d.kside==='bag'?'bag':'stor';kSel='';kN=1;if(dlgNpc)storUI(dlgNpc)}
 else if(d.kcat){kCat=d.kcat;kSel='';if(dlgNpc)storUI(dlgNpc)}
 else if(d.ksort){kSort={new:'name',name:'qty',qty:'new'}[kSort]||'new';if(dlgNpc)storUI(dlgNpc)}
 else if(d.ksel){if(kSel!==d.ksel){kSel=d.ksel;const x=kCur();kN=x?x.q:1}else kSel='';const g2=$('#kGrid'),dt=$('#kDet');if(g2)g2.innerHTML=kGrid();if(dt)dt.innerHTML=kDet()}
 else if(d.kn){const x=kCur();if(x){kN=d.kn==='all'?x.q:cl((kN|0)+(+d.kn),1,x.q);kSync()}}
 else if(d.kmove){const u=kSel,q=kN,sd=kSide;storOp(()=>{const r=sd==='stor'?storGet(u,q):storPut(u,q);if(!kCur())kSel='';return r})}
 else if(d.kdep){const n=dlgNpc;if(n)storOp(()=>kDep(n))}
 else if(d.kup){kUseP=kUseP?0:1;if(dlgNpc)storUI(dlgNpc)}
 else if(d.kx){const k=d.kx;storOp(()=>kExch(k))}
 else if(d.kzq!=null){const el=$('#stZ');if(el)el.value=+d.kzq?(Math.floor(+el.value||0)+(+d.kzq)):''}
 else if(d.kzall){const p=d.kzall==='put';storOp(()=>storZ(p,p?me.z:STOR.z))}
 else if(d.sttab){stTab=d.sttab;if(dlgNpc)storUI(dlgNpc)}
 else if(d.sput){const a=d.sput,q=d.q==='all';storOp(()=>storPut(a,q))}
 else if(d.sget){const a=d.sget,q=d.q==='all';storOp(()=>storGet(a,q))}
 else if(d.szput||d.szget){const p=!!d.szput;storOp(()=>storZ(p))}
 else if(d.gui)guildUI(null);
 else if(d.gem!=null){gSel=cl(+d.gem|0,0,GEM.length-1);for(const x of document.querySelectorAll('#dB [data-gem]'))x.classList.toggle('sel',+x.dataset.gem===gSel)}
 else if(d.gmk){const nm=String(($('#gName')||{}).value||'').replace(/\s+/g,' ').trim();if(!dlgNpc||me.gd)return;if(nm.length<2||nm.length>16){toast('ชื่อกิลด์ต้องยาว 2–16 ตัวอักษร');return}if(me.lv<15||me.z<5000)return;me.z-=5000;me.gd={id:uid(),n:nm,e:gSel};save(true);sfx('mvp');addFx('txt',me.x,me.y-110,0,0,2000,{s:'ก่อตั้งกิลด์!',c:'#8dffb0'});chat(`ก่อตั้งกิลด์ ${nm} แล้ว!`);guildUI(dlgNpc,'ก่อตั้งกิลด์สำเร็จ!')}
 else if(d.gleave){if(!gArm){gArm=1;b.textContent='แตะอีกครั้งเพื่อยืนยันออกจากกิลด์';return}const n0=me.gd&&me.gd.n;myChat=me.gd?[++cs,'ออกจากกิลด์แล้ว','',me.gd.id]:myChat;me.gd=null;save(true);closeDlg();toast(`ออกจากกิลด์ ${n0||''} แล้ว`)}
 else if(d.ginv){if(!me.gd)return;GI={w:d.ginv.slice(0,6),k:uid(),g:[me.gd.id,me.gd.n,me.gd.e],t:now()};closeDlg();toast(`ส่งคำเชิญเข้ากิลด์ถึง ${trName(d.ginv)} แล้ว`)}
 else if(d.gacc){if(!GIP)return;me.gd=GIP;GIP=null;save(true);closeDlg();sfx('mvp');toast(`เข้าร่วมกิลด์ ${me.gd.n} แล้ว!`);myChat=[++cs,'เข้าร่วมกิลด์แล้ว ฝากตัวด้วย!','',me.gd.id];logAdd(`<span class="g">[กิลด์] เข้าร่วม ${esc(me.gd.n)} แล้ว</span>`)}
 else if(d.gno){GIP=null;closeDlg()}
 else if(d.gmt){if(!me.gm||!['god','isp'].includes(d.gmt))return;me[d.gmt]=me[d.gmt]?0:1;save();gmUI()}
 else if(d.gmdx){if(!me.gm)return;me.dmx=({1:10,10:100,100:1})[GMX()]||1;save();gmUI()}
 else if(d.gmb){if(!me.gm)return;if(d.gmb==='add'){if(BOTS.length>=5)return;if(BOTS.length&&BOTS[0].own!==me)BOTS.length=0;const c=($('#gmBc')||{}).value,lv=+($('#gmBl')||{}).value||me.lv,gq=($('#gmBg')||{}).value||'p7';if(!CLS[c])return;gmBotC=c;gmBotL=lv;const b=botMake(c,lv,gq);BOTS.push(b);gmUI(`เรียก ${b.n} (${CLS[c].n} Lv${b.lv}) แล้ว`)}else if(d.gmb==='clear'){BOTS.length=0;gmUI('ไล่บอตออกหมดแล้ว')}else{for(const b of BOTS)b.mode=d.gmb==='fight'?'fight':'follow';gmUI()}}
 else if(d.gmbm){if(!me.gm)return;const[id,md]=String(d.gmbm).split(':'),b=BOTS.find(q=>q.id===id);if(b&&['follow','fight','stay'].includes(md)){b.mode=md;b.at=0}gmUI()}
 else if(d.gmbx){const i=BOTS.findIndex(q=>q.id===d.gmbx);if(i>=0)BOTS.splice(i,1);gmUI()}
 else if(d.gmc){if(!me.gm||!CLS[d.gmc])return;me.c=d.gmc;me._eb=null;me.lv=Math.min(me.lv,maxLv(me));me.jlv=Math.min(me.jlv,jmax(me.c));const D=der(me);me.hp=D.mhp;me.sp=D.msp;renderBar();save(true);gmUI(`เปลี่ยนเป็น ${CLS[me.c].n} แล้ว`)}
 else if(d.gmw){if(!me.gm||!MAPS[d.gmw])return;closeDlg();const A=MAPS[d.gmw].arrive;if(MAP.id===d.gmw)teleport(A.x,A.y);else warp(d.gmw,A.x,A.y)}
 else if(d.gma)gmAct(d.gma);
 else if(d.kreset){if(!dlgNpc||dlgNpc.k!=='job')return;const cost=skrCost(),kp=skSpent();if(!kp)return;if(me.z<cost){toast('เงินไม่พอค่าบริการรีเซ็ต');return}if(!skArm){skArm=1;b.textContent=`แตะอีกครั้งเพื่อยืนยัน (คืน ${kp} แต้มสกิล${cost?` · ${cost.toLocaleString()} z`:' · ฟรี'})`;return}skArm=0;me.z-=cost;me.skr=(me.skr|0)+1;me.skm={};for(const id of Object.keys(me.sk))if(SKL[id]&&!SKL[id].free&&id!=='basic')delete me.sk[id];me.skp+=kp;me.hot=hotNorm(me.hot).map(h=>SKL[h]&&!SKL[h].free&&!L(me,h)?'':h);me._eb=null;fixHp();renderBar();save(true);sfx('buff');toast(`รีเซ็ตสกิลแล้ว ได้แต้มสกิลคืน ${kp} แต้ม`);closeDlg();skillUI()}
 else if(d.sreset){if(!dlgNpc||dlgNpc.k!=='job')return;const cost=me.c==='nv'?0:rsCost(),sp=statSpent();if(!sp)return;if(me.z<cost){toast('เงินไม่พอค่าบริการรีเซ็ต');return}if(!rsArm){rsArm=1;b.textContent=`แตะอีกครั้งเพื่อยืนยัน (คืน ${sp} แต้ม${cost?` · ${cost.toLocaleString()} z`:''})`;return}rsArm=0;me.z-=cost;me.free+=sp;for(const k of['str','agi','vit','int','dex','luk'])me.st[k]=1;me._eb=null;fixHp();renderBar();save(true);sfx('buff');toast(`รีเซ็ตแล้ว ได้แต้มคืน ${sp} แต้ม`);statUI()}
 else if(d.twgo){if(me.lv<30)return;closeDlg();warp('tower',700+R()*60-30,1180)}
 else if(d.twm){twMode=d.twm;towerUI(dlgNpc)}
 else if(d.etgo){if(me.lv<90)return;me.etSel=cl(+d.etgo|0,1,etMaxStart());closeDlg();warp('etower',700+R()*60-30,1180)}
 else if(trClick(d))return;
 else if(d.mute)toggleMute();
 else if(d.gfx!=null){setGfx(+d.gfx);soundUI()}
  else if(d.ngt){setNight(d.ngt);soundUI()}
  else if(d.amb!=null){AMB.on=d.amb==='1';ambSave();soundUI()}
  else if(d.shk!=null){AMB.shk=d.shk==='1';ambSave();soundUI()}
  else if(d.fpsc!=null){setFpm(d.fpsc==='1'?'30':d.fpsc==='0'?'60':d.fpsc);soundUI()}
 else if(d.pstore){penStore();petUI()}
 else if(d.ppen!=null){penSwap(+d.ppen);petUI()}
 else if(d.pfeed){if(!invCount('pfood')){petUI('ไม่มีอาหาร ซื้อได้ที่ร้านยา');return}const x=me.inv.find(y=>y.id==='pfood');if(petFeed()){delItem(x,1);save()}petUI()}
 else if(d.pname){if(!me.pet)return;const n=prompt('ตั้งชื่อสัตว์เลี้ยง',me.pet.n);if(n!=null){me.pet.n=clip(n.trim(),12)||me.pet.n;save()}petUI()}
 else if(d.prel){if(!me.pet)return;if(!me.petRel){me.petRel=1;petUI();setTimeout(()=>{me.petRel=0},4000);return}me.petRel=0;const n=me.pet.n;me.pet=null;me._eb=null;me.petX=null;save(true);toast(`ปล่อย ${n} กลับสู่ธรรมชาติแล้ว`);closeDlg()}
 else if(d.lang){if(d.lang!==LANG){save(true);toast('…');setTimeout(()=>setLang(d.lang),500)}}
 else if(cloud.gm&&GMCK.some(k=>d[k]!=null)){gmClick(d)}
 else if(d.ban){if(banArm!==d.ban){banArm=d.ban;if(dlgKind==='pmenu')playerUI(dlgPeer);else{toast('แตะอีกครั้งเพื่อยืนยันการแบน');}setTimeout(()=>{banArm=''},4000);return}banArm='';banSet(d.ban,d.bn,true).then(()=>{if(dlgKind==='mod')modUI();else closeDlg()})}
 else if(d.unban){banSet(d.unban,'',false).then(()=>{if(dlgKind==='mod')modUI()})}
 else if(d.vstart)vendStart();
 else if(friendClick(b)){}
 else if(d.hhr!=null){hairSel.hr=+d.hhr;hairUI(dlgNpc)}
 else if(d.hhs!=null){hairSel.hs=+d.hhs+5*(hairSel.hs/5|0);hairUI(dlgNpc)}
 else if(d.hes!=null){hairSel.hs=hairSel.hs%5+5*(+d.hes);hairUI(dlgNpc)}
 else if(d.hok)hairOk();else if(d.hrn)rnOk();
 else if(d.nyc!==undefined){nyClaim()}else if(d.ttl!==undefined){me.ttl=d.ttl&&ACHM[d.ttl]&&me.ach&&me.ach[d.ttl]?d.ttl:'';save(true);netTick(true);achUI()}
 else if(d.vclose)vendClose('ปิดร้านแล้ว');
 else if(d.vbuy){cfVend(d.vbuy,d.vu,+d.vn||1)}
 else if(d.joy){JOYON=!JOYON;try{localStorage.setItem('lumina-joy',JOYON?'1':'0')}catch(e){}joyUp();soundUI()}
 else if(d.scn){SCN[d.scn]=SCN[d.scn]?0:1;scnSave();soundUI()}
 else if(d.dno){DNO[d.dno]=DNO[d.dno]?0:1;try{localStorage.setItem('lumina-dn',JSON.stringify(DNO))}catch(e){}soundUI()}
 else if(d.ast){me.ast=astFix(me.ast);me.ast[d.ast]=me.ast[d.ast]?0:1;save();soundUI()}
 else if(d.astv){const A=me.ast=astFix(me.ast),C={hpP:[25,40,60],spP:[15,25,50],loot:[0,1,2]}[d.astv];if(C){A[d.astv]=C[(C.indexOf(A[d.astv])+1)%C.length];if(d.astv==='hpP')A.hp=1;if(d.astv==='spP')A.sp=1;save();soundUI()}}
 else if(d.st){const s=d.st,c=stCost(me.st[s]);if(me.free>=c&&me.st[s]<99){me.free-=c;me.st[s]++;save();statUI();tutEv('stat')}}
 else if(d.tab){skTab=d.tab;skillUI()}
 else if(d.skc){skF=d.skc;skSel='';skillUI();$('#dlg').scrollTop=0}
 else if(d.hspg){skPg=skPg?0:1;skillUI()}
 else if(d.hs!=null&&d.hs!==''){const k=+d.hs|0;me.hot=hotNorm(me.hot);const h=me.hot[k],sS=skSel&&(SKL[skSel]||(isBA(skSel)||isCB(skSel)?{ba:1}:null));
  if(sS&&(sS.ba||!sS.pas&&L(me,skSel))){if(h===skSel)me.hot[k]='';else{const o=me.hot.indexOf(skSel);if(o>=0)me.hot[o]='';me.hot[k]=skSel}renderBar();save();skillUI()}
  else if(h&&(SKL[h]||isBA(h)||isCB(h))){skSel=h;skillUI()}else toast('เลือกสกิลก่อน แล้วแตะช่องเพื่อวาง')}
 else if(d.stp){if(stRep&&stRep.n)return;stRep=null;if(stAdd(d.stp))statUI()}
 else if(d.stm){const k=d.stm;if(STP[k]){STP[k]--;if(!STP[k])delete STP[k]}statUI()}
 else if(d.stclr){STP={};statUI()}
 else if(d.stok){let n=0;for(const k in STP)for(let i=0;i<STP[k];i++){const c=stCost(me.st[k]);if(me.free>=c&&me.st[k]<99){me.free-=c;me.st[k]++;n++}}STP={};if(n){save();renderBar();toast('อัปสเตตัสแล้ว');tutEv('stat')}statUI()}
 else if(d.up){const id=d.up,s=SKL[id],l=L(me,id);if(me.skp>0&&l<s.max&&reqOk(s)&&!s.free&&canLearn(s)){me.sk[id]=l+1;me.skp--;if(!l&&!s.pas)hotAdd(id);if(id==='basic'&&l+1===2)toast('ใช้อีโมตได้แล้ว! ลอง /gg ในแชท');if(id==='basic'&&l+1===3)toast('นั่งพักได้แล้ว!');renderBar();save();skillUI();if(id==='basic')tutEv('skill')}}
 else if(d.mst){const id=d.mst,s=SKL[id];if(me.skp>0&&skmOk(s,id,me.sk)&&skmN(id)<SKM_MAX){me.skm=me.skm||{};me.skm[id]=skmN(id)+1;me.skp--;sfx('buff',.6);toast(`★ ชำนาญ ${s.n} ${me.skm[id]}/${SKM_MAX}: ดาเมจ +${me.skm[id]*2}% · คูลดาวน์ −${me.skm[id]}%`);renderBar();save();skillUI()}}
 else if(d.main){me.ms=d.main;save();toast(`ตั้ง ${SKL[d.main].n} เป็นเวทหลักแล้ว: แตะมอนเพื่อร่าย`);skillUI();renderBar()}
 else if(d.hot){const id=d.hot;if(!hotToggle(id))toast('ช่องลัดเต็มทั้ง 2 หน้าแล้ว');renderBar();save();skillUI()}
 else if(d.wssave){wsSave(d.wssave);invUI()}else if(d.job)jobConfirm(d.job);else if(d.jback){const n=dlgNpc;if(n&&n.k==='tpst')tpStUI();else if(n)openNpc(n)}
});
document.addEventListener('click',e=>{const b=e.target.closest('#doSlot');if(!b||!me||!dlgNpc)return;const x=invFind(refSel);if(!x)return;const I=IT[x.id];if(I.sl!=='weapon'||x.xs||(I.cs||0)>2)return;
 if(me.z<SLZ){refineUI(dlgNpc,'เงินไม่พอค่าเจาะ');return}const cr=me.inv.find(y=>y.id==='smithc');if(!cr){refineUI(dlgNpc,'ต้องมีผลึกช่างตี 1 ชิ้น');return}
 me.z-=SLZ;delItem(cr,1);if(R()*100<SLR){x.xs=1;sfx('refOk');addFx('burst',me.x,me.y-30,0,0,600,{c:'#ffcf6a'});refineUI(dlgNpc,`สำเร็จ! ${I.n} มี ${csOf(x)} ช่องแล้ว`);chat(`เจาะช่อง ${I.n} สำเร็จ!`)}
 else{sfx('refFail');addFx('burst',me.x,me.y-30,0,0,500,{c:'#888'});refineUI(dlgNpc,'เจาะไม่ติด… เสียผลึกไป 1 ชิ้น')}save(true);renderBar()});

