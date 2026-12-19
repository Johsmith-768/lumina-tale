/* ===== v0.9.72 Glowcap Wood: NPC ยายเห็ดหอม (3-step side quest, daily, exchange) + spore bloom (EXP/drop +30% for Glowcap mobs) ===== */
const MWN={n:'ยายเห็ดหอม',k:'mwq',x:1340,y:2060,c:'mg',hair:'#e8e0f0'};
const MWQS=[
 {t:'หมวกเห็ดที่หายไป',s:'"เห็ดกระโดดขโมยหมวกเห็ดของยายไปหมด! เอาคืนมาให้ยาย 20 อันนะหลาน"',need:[['mwcap',20]],z:15000,exp:90000,jx:70000,it:[['blue',5]]},
 {t:'น้ำยาเรืองแสง',s:'"ยายจะต้มน้ำยาให้ป่าสว่างขึ้น ขอผงสปอร์ม่วง 15 กับเมือกเรืองแสง 15"',need:[['mwdust',15],['mwslime',15]],z:30000,exp:200000,jx:160000,it:[['mwbloom',2]]},
 {t:'ราชาผู้หลับใหล',s:'"ราชาหมีเห็ดเรืองแสงตื่นมาแล้วคลั่ง ปราบมันให้ยาย แล้วเอาขนหมีเห็ด 10 มาด้วย"',need:[['mwfur',10]],boss:1,z:60000,exp:450000,jx:360000,it:[['mwamul',1]]}];
const MWNEED=40,MWX=[['mwbloom',1,[['mwdust',10],['mwcap',10]],3000],['green',5,[['mwcap',4]],0],['blue',3,[['mwslime',6]],500],['hwater',3,[['mwdust',5],['mwslime',3]],500]];
for(let i=0;i<5;i++)if(MT[MW0+i])MT[MW0+i].mw=1;
function mwqGet(){let q=me.mwq;if(!q||typeof q!=='object')q=me.mwq={st:0,day:'',k:0,cl:0,bk:0};if(q.day!==dayKey()){q.day=dayKey();q.k=0;q.cl=0}return q}
function mwKill(t){const T=MT[t];if(!me||!T||!T.mw)return;const q=mwqGet();if(T.mini&&q.st===2&&!q.bk){q.bk=1;toast('🍄 ปราบราชาหมีเห็ดแล้ว! กลับไปหายายเห็ดหอม');sfx('buff')}
 if(!q.cl&&q.k<MWNEED){q.k++;if(q.k===MWNEED){toast('🍄 ดูแลป่าครบแล้ว! กลับไปหายายเห็ดหอม');sfx('buff')}else if(q.k%10===0)toast(`🍄 ดูแลป่าเห็ด ${q.k}/${MWNEED}`)}}
function mwDailyRw(){const T=MT.slice(MW0,MW0+4).reduce((a,b)=>Math.abs(b.lv-me.lv)<Math.abs(a.lv-me.lv)?b:a);return{exp:Math.floor(T.exp*MWNEED*.4),jx:Math.floor(T.jx*MWNEED*.4),z:12000}}
const mwStepOk=(q,S)=>!!S&&cqHas(S.need)&&(!S.boss||q.bk);
function mwqUI(n,msg){const q=mwqGet(),R0=mwDailyRw(),S=MWQS[q.st],p=cl(q.k/MWNEED,0,1),bt=(a,ok,txt)=>`<button class="big" data-mwq="${a}" ${ok?'':'disabled'} style="min-height:42px;font-size:15px;margin-top:6px">${txt}</button>`;
 const need=S?S.need.map(([id,k])=>`${esc(IT[id].n)} ${Math.min(invCount(id),k)}/${k}`).concat(S.boss?[`ราชาหมีเห็ดเรืองแสง ${q.bk?1:0}/1`]:[]).join(' · '):'';
 openDlg(n.n,`<p>"ป่านี้สวยนะหลาน แต่ช่วงนี้เห็ดมันซนกันเหลือเกิน"</p>${msg?`<p class="gold">${esc(msg)}</p>`:''}`+
 `<div class="qr ${q.cl?'cl':''}"><b>ประจำวัน: ดูแลป่าเห็ด</b> <small>ปราบมอนในป่าเห็ดเรืองแสง ตัวไหนก็ได้ · ${Math.min(q.k,MWNEED)}/${MWNEED}</small><div class="bar ex"><i style="width:${p*100}%"></i></div><small>รางวัล: ${R0.exp.toLocaleString()} EXP · ${R0.jx.toLocaleString()} Job · ${R0.z.toLocaleString()} z · ${esc(IT.mwbloom.n)} x1</small>${q.cl?'<small class="ok">ส่งแล้ว พรุ่งนี้มาใหม่</small>':bt('d',q.k>=MWNEED,q.k>=MWNEED?'ส่งเควสต์':'ยังไม่ครบ')}</div>`+
 (S?`<div class="qr"><b>เรื่องของยาย ${q.st+1}/${MWQS.length}: ${esc(S.t)}</b><small>${esc(S.s)}</small><small>ต้องใช้: ${need}</small><small>รางวัล: ${S.exp.toLocaleString()} EXP · ${S.jx.toLocaleString()} Job · ${S.z.toLocaleString()} z · ${S.it.map(([id,k])=>`${esc(IT[id].n)}${k>1?' x'+k:''}`).join(' · ')}</small>${bt('s',mwStepOk(q,S),mwStepOk(q,S)?'ส่งของ':'ยังไม่ครบ')}</div>`
 :`<div class="qr cl"><b>เรื่องของยาย: สำเร็จแล้ว</b><small class="ok">"ป่าสว่างขึ้นเยอะเลย ขอบใจนะหลาน"</small></div>`)+
 `<div class="qr"><b>🍄 แลกของกับยาย</b>${MWX.map((r,i)=>{const ok=cqHas(r[2])&&me.z>=r[3];return`<div style="display:flex;align-items:center;gap:8px;margin-top:6px"><small style="flex:1">${esc(IT[r[0]].n)}${r[1]>1?' x'+r[1]:''} ← ${r[2].map(([id,k])=>`${esc(IT[id].n)} ${Math.min(invCount(id),k)}/${k}`).join(' · ')}${r[3]?' · '+r[3].toLocaleString()+' z':''}</small><button data-mwq="x${i}" ${ok?'':'disabled'} style="min-height:36px;padding:0 12px">แลก</button></div>`}).join('')}</div>`+
 `<small style="display:block;margin-top:6px;opacity:.8">${esc(mwBloomTxt())}</small>`,n,'mwq');
 for(const b of document.querySelectorAll('[data-mwq]'))b.onclick=()=>mwqDo(b.dataset.mwq)}
function mwqDo(a){if(!dlgNpc||dlgNpc.k!=='mwq')return;const q=mwqGet(),n=dlgNpc;
 if(a==='d'){if(q.cl||q.k<MWNEED)return;const r=mwDailyRw();q.cl=1;me.z+=r.z;addItem('mwbloom',1);gainExp(r.exp,r.jx);sfx('buff');logAdd(`<span class="j">ดูแลป่าเห็ดสำเร็จ! +${r.z.toLocaleString()} z · ${esc(IT.mwbloom.n)} x1</span>`);renderBar();save(true);mwqUI(n,'ขอบใจจ้ะ เห็ดพวกนั้นสงบลงแล้ว');return}
 if(a==='s'){const S=MWQS[q.st];if(!mwStepOk(q,S))return;cqTake(S.need);q.st++;q.bk=0;me.z+=S.z;for(const[id,k]of S.it)addItem(id,k);gainExp(S.exp,S.jx);sfx('buff');const got=S.it.map(([id,k])=>IT[id].n+(k>1?' x'+k:'')).join(', ');logAdd(`<span class="j">เรื่องของยาย ${q.st}/${MWQS.length} สำเร็จ! ได้ ${esc(got)}</span>`);if(q.st===MWQS.length)toast('🍄 จบเรื่องของยายเห็ดหอม! ได้จี้เห็ดเรืองแสง');renderBar();save(true);mwqUI(n,`ได้รับ ${got}`);return}
 if(a[0]==='x'){const r=MWX[+a.slice(1)];if(!r||!cqHas(r[2])||me.z<r[3])return;cqTake(r[2]);me.z-=r[3];addItem(r[0],r[1]);sfx('equip');renderBar();save(true);mwqUI(n,`แลกได้ ${IT[r[0]].n}${r[1]>1?' x'+r[1]:''}`)}}
/* spore bloom: shared window 4 min every 30 min (minutes :23–:26 and :53–:56), or 3 min from a bloom bottle (own only) */
function mwBloomEnd(){const t=Date.now(),m=Math.floor(t/60000),c=(m+7)%30;return Math.max(c<4?(m-c+4)*60000:0,(me&&me.mwb)||0)}
function mwNextBloom(){const m=Math.floor(Date.now()/60000),c=(m+7)%30;return (m+(30-c))*60000}
function mwBloom(){return !!(MAP&&MAP.id==='mushwood'&&mwBloomEnd()>Date.now())}
const mwBK=T=>T&&T.mw&&mwBloom()?1.3:1;
function mwBloomTxt(){const e=mwBloomEnd()-Date.now();if(e>0){const s=Math.ceil(e/1000);return`🍄 สปอร์บาน! EXP/ดรอป +30% · เหลือ ${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}`}return`🍄 สปอร์บานครั้งถัดไป อีก ${Math.max(1,Math.ceil((mwNextBloom()-Date.now())/60000))} นาที`}
function mwHudTxt(){const e=mwBloomEnd()-Date.now();if(e>0){const s=Math.ceil(e/1000);return`🍄 สปอร์บาน +30% · ${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}`}return`🍄 สปอร์บานอีก ${Math.max(1,Math.ceil((mwNextBloom()-Date.now())/60000))} นาที`}
function mwUseBloom(){if(!MAP||MAP.id!=='mushwood'){toast('ใช้ได้ในป่าเห็ดเรืองแสงเท่านั้น');return false}const t=Date.now();me.mwb=Math.min(t+600000,Math.max(t,me.mwb||0)+180000);mwHud.on=0;sfx('buff');VFX('motes',me.x,me.y-30,0,0,1600,{r:120,n:40,shape:'spark',rgb:'210,150,255'});return true}
function mwHud(){let E=document.getElementById('mwT');const on=!!(me&&MAP&&MAP.id==='mushwood');if(!on){if(E)E.hidden=true;mwHud.on=0;return}
 const b=mwBloom();if(b&&!mwHud.on){toast('🍄 สปอร์บาน! มอนป่าเห็ดให้ EXP และดรอป +30%');sfx('buff')}mwHud.on=b;
 if(!E){const h=document.getElementById('hud');if(!h)return;h.insertAdjacentHTML('beforeend','<div id="mwT"></div>');E=document.getElementById('mwT')}E.hidden=false;E.classList.toggle('on',b);const v=mwHudTxt();if(E.textContent!==v)E.textContent=v}
/* bloom visuals (ground layer, called from mwProps) */
function mwBloomFx(t){if(!mwBloom())return;const vw=W/Z/2+200,vh=H/Z/2+200;g.save();g.globalCompositeOperation='lighter';
 for(const m of mobs.values()){const T=MT[m.t];if(!T||!T.mw||m.hp<=0)continue;const x=m.rx||m.x,y=m.ry||m.y;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;const r=(T.r||20)*2.2,pu=.55+.45*Math.sin(t/300+m.x);const G=g.createRadialGradient(x,y,0,x,y,r);G.addColorStop(0,`rgba(190,120,255,${.38*pu})`);G.addColorStop(1,'rgba(190,120,255,0)');g.fillStyle=G;g.save();g.translate(x,y);g.scale(1,.45);g.translate(-x,-y);g.beginPath();g.arc(x,y,r,0,7);g.fill();g.restore()}
 for(let i=0;i<(GFX>1?90:45);i++){const x=(i*461+Math.sin(t/1500+i)*80)%WS,y=((i*829-t*.06)%WS+WS)%WS;if(Math.abs(x-cam.x)>vw||Math.abs(y-cam.y)>vh)continue;g.globalAlpha=.35+.45*Math.sin(t/260+i);g.fillStyle=['#d9a8ff','#a8f0ff','#ffe2a8'][i%3];g.beginPath();g.arc(x,y,2+(i%3),0,7);g.fill()}
 g.restore()}
