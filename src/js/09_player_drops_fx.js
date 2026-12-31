/* ---------- player ---------- */
function newChar(n,hr,code){return Object.assign(newChar0(n,hr,code),{tut:1})}
function newChar0(n,hr,code){const w={u:uid(),id:'dagger',q:1,r:0,c:[]},a={u:uid(),id:'cotton',q:1,r:0,c:[]};return{n,c:'nv',lv:1,exp:0,jlv:1,jexp:0,skp:0,sk:{aid:1},hot:['aid','i:red'],hr,st:{str:5,agi:5,vit:5,int:5,dex:5,luk:5},free:3,z:100,inv:[w,a,{u:uid(),id:'red',q:5},{u:uid(),id:'bfly',q:1}],eq:{weapon:w.u,armor:a.u},code,ts:Date.now()}}
const SESS={id:uid(),t0:0};let KICKED=false;
function sessClaim(){SESS.t0=Date.now();try{localStorage.setItem('lumina-sess',JSON.stringify({id:SESS.id,t0:SESS.t0}))}catch(e){}}
function sessKick(){if(KICKED||!me||window.__nokick)return;KICKED=true;for(const r of[rm,lob,glob])try{if(r)r.leave()}catch(e){}rm=null;lob=null;glob=null;others.clear();const d=document.createElement('div');d.id='kick';d.innerHTML=`<div><b>บัญชีนี้ถูกเปิดเล่นที่อื่น</b><p>มีการเข้าเกมจากอีกแท็บหรืออีกเครื่อง แท็บนี้หยุดเซฟแล้ว เพื่อกันของซ้ำและข้อมูลทับกัน</p><button class="big" onclick="location.reload()">โหลดใหม่</button></div>`;document.body.appendChild(d)}
addEventListener('storage',e=>{if(e.key!=='lumina-sess'||!me||!SESS.t0)return;try{const v=JSON.parse(e.newValue||'null');if(v&&v.id!==SESS.id&&v.t0>=SESS.t0)sessKick()}catch(x){}});
const acH=()=>{const u=cloud.uid;if(!u)return'';let h=5381;for(const ch of String(u))h=(Math.imul(h,33)^ch.charCodeAt(0))>>>0;return h.toString(36)};
async function slotFresh(i){try{const o=JSON.parse(localStorage.getItem(SK2)||'null'),v=o&&Array.isArray(o.slots)?o.slots[i]:null;if(valid(v)&&(+v.ts||0)>(slots[i]?+slots[i].ts||0:0))slots[i]=v}catch(e){}
 if(cloud.db&&cloud.uid){try{const snap=await Promise.race([cloud.db.collection('data/users/'+cloud.uid).get(),new Promise(r=>setTimeout(()=>r(null),4000))]);if(snap)for(const d of snap.docs){if(d.id==='s'+i){const v=d.data();if(valid(v)&&(+v.ts||0)>(slots[i]?+slots[i].ts||0:0))slots[i]=v}else if(d.id==='stor'){const v=d.data();if(v&&(+v.ts||0)>STOR.ts)STOR=storClean(v)}}}catch(e){}}}
function enter(data,slot){sessClaim();setTimeout(rfTell,2600);me=Object.assign(migrate(data),{slot:slot|0,_eb:null,pick:0,wwarn:0,x:TOWN.x+R()*80-40,y:TOWN.y+110,tx:0,ty:0,at:0,na:0,sit:false,dead:false,f:1,wk:0,atkA:0,cast:null,pend:'',acd:0,potCd:0,npc:null,mv:false,jt:Date.now(),bub:'',bt:0,shout:null,emo:'',et:0,buffs:{}});uDedupe(me.inv);if(SANE.length){const w=SANE.slice();setTimeout(()=>{toast('🛡️ ตรวจพบข้อมูลเซฟผิดปกติ ปรับแก้แล้ว');for(const x of w)logAdd(`<span class="j">🛡️ ${esc(x)}</span>`)},1800)}bakRemind();
 if(MAP.id!==me.map)setMap(me.map);else tpGen();{const A=MAP.arrive;me.x=A.x+R()*60-30;me.y=A.y;cam.x=me.x;cam.y=me.y-26}me.tx=me.x;me.ty=me.y;me.plock=1;const D=der(me);me.hp=D.mhp;me.sp=D.msp;
 selSlot=me.slot;$('#start').hidden=true;$('#hud').hidden=false;if(!window.__noent){fadeEl.style.transition='none';fadeEl.style.opacity='1';void fadeEl.offsetWidth;fadeEl.style.transition='opacity .25s';entBegin()}try{if(me.lv<10&&!localStorage.getItem('lumina-hint-menu'))setTimeout(()=>{if(document.getElementById('mhint')||nqOn())return;const h=document.createElement('div');h.id='mhint';h.textContent='เมนู ไอเทม สกิล สเตตัส อยู่ที่ปุ่มนี้';document.body.appendChild(h);setTimeout(()=>h.remove(),9000)},1500)}catch(e){}$('#gmBtn').hidden=!me.gm;renderBar();save(true);sys(`ยินดีต้อนรับสู่ Lumina Tale, ${me.n}!`);
 if(me.c==='nv')sys('มือใหม่: เก็บ Job Lv 10 + ทักษะพื้นฐาน 9 แล้วไปหาครูฝึกอาชีพ (กดปุ่ม "สกิล")');
 if(me.free)sys(`มีแต้มสเตตัส ${me.free} แต้ม กดปุ่ม "สเตตัส" เพื่ออัป`);
 joinRoom(me.code)}
let xpLvT=0;function xpLvK(T){const d=(me.lv|0)-(T.lv|0),k=d<=10?1:d<=15?.7:d<=20?.4:.1;if(k<1&&now()-xpLvT>600000){xpLvT=now();sys(`มอนเลเวลต่ำกว่าคุณ ${d} เลเวล ได้ EXP ${Math.round(k*100)}% — ไปแผนที่ที่เลเวลใกล้ตัวจะได้ EXP เต็ม`)}return k}
/* ===== v0.9.22: star points (after max level). Third jobs at Lv 120 turn extra EXP into ⭐; each star buys a small permanent bonus ===== */
const SPN=4000000,SPR=500000,SPT=[
 ['atk','⚔️','พลังโจมตี',30,n=>`ATK +${3*n}`,(b,n)=>{b.atk=(b.atk||0)+3*n}],
 ['matk','🔮','พลังเวท',30,n=>`MATK +${n}%`,(b,n)=>{b.matkP=(b.matkP||0)+n}],
 ['hp','❤️','พลังชีวิต',30,n=>`MaxHP +${n}%`,(b,n)=>{b.hpP=(b.hpP||0)+n}],
 ['def','🛡️','ปราการ',30,n=>`DEF +${2*n} · MDEF +${n}`,(b,n)=>{b.def=(b.def||0)+2*n;b.mdef=(b.mdef||0)+n}],
 ['acc','🎯','ว่องไว',30,n=>`HIT +${2*n} · FLEE +${2*n}`,(b,n)=>{b.hit=(b.hit||0)+2*n;b.flee=(b.flee||0)+2*n}],
 ['crit','💥','คมกริบ',20,n=>`CRIT +${n}`,(b,n)=>{b.crit=(b.crit||0)+n}]],
 SPMAX=SPT.reduce((a,r)=>a+r[3],0);
const stOn=p=>!!p&&isThird(p.c)&&(p.lv|0)>=maxLv(p),stUsed=p=>SPT.reduce((a,r)=>a+((p.sta&&p.sta[r[0]])|0),0),stFree=p=>Math.max(0,(p.stp|0)-stUsed(p));
function starBon(p,b){const A=p&&p.sta;if(!A||typeof A!=='object')return;for(const r of SPT){const n=cl(A[r[0]]|0,0,r[3]);if(n)r[5](b,n)}}
function stSane(s){s.stp=cl(s.stp|0,0,SPMAX);const A=s.sta&&typeof s.sta==='object'?s.sta:{},o={};for(const r of SPT)o[r[0]]=cl(A[r[0]]|0,0,r[3]);s.sta=o;if(SPT.reduce((a,r)=>a+o[r[0]],0)>s.stp)for(const r of SPT)o[r[0]]=0}
function starTick(){if(!me||!stOn(me))return;let got=0;while(me.exp>=SPN&&(me.stp|0)<SPMAX){me.exp-=SPN;me.stp=(me.stp|0)+1;got++}if((me.stp|0)>=SPMAX)me.exp=Math.min(me.exp,SPN-1);
 if(got){if(!me.sta)stSane(me);sfx('lvl');addFx('txt',me.x,me.y-110,0,0,2200,{s:`⭐ +${got} ดาว`,c:'#ffd54a'});toast(`ได้ดาว ⭐ +${got} — กดเมนู ⭐ ดาว เพื่อเพิ่มพลัง`);logAdd(`<span class="l">⭐ ได้ดาว +${got} (มีว่าง ${stFree(me)})</span>`);save()}}
function starUI(msg){if(!me)return;stSane(me);const on=stOn(me),fr=stFree(me),pr=on?Math.min(1,me.exp/SPN):0,full=(me.stp|0)>=SPMAX;
 const rows=SPT.map(([k,ic,nm,mx,ds])=>{const n=me.sta[k]|0;return`<div style="display:flex;align-items:center;gap:8px;padding:7px 8px;border:1px solid #e1e7f5;border-radius:12px;margin:5px 0;background:${n>=mx?'#fff8e2':'#fff'}"><div style="font-size:22px;width:28px;text-align:center">${ic}</div><div style="flex:1;min-width:0"><div style="font-weight:700">${nm} <small style="color:#8a6a10">${n}/${mx}</small></div><div style="font-size:12px;color:#5a6785">${n?ds(n):'ยังไม่ได้เพิ่ม'}${n<mx?` <span style="color:#3a8a4a">→ ${ds(n+1)}</span>`:''}</div><div style="height:4px;border-radius:3px;background:#eef1f8;margin-top:4px;overflow:hidden"><div style="height:100%;width:${n/mx*100}%;background:linear-gradient(90deg,#e8b830,#ffd86a)"></div></div></div><button data-stu="${k}" ${fr&&n<mx?'':'disabled'} style="min-width:44px">+1</button><button data-stu="${k}:5" ${fr>=2&&n<mx?'':'disabled'} style="min-width:44px">+5</button></div>`}).join('');
 const head=`<div style="border-radius:14px;padding:10px 12px;background:linear-gradient(135deg,#2a2150,#5a3aa8);color:#fff;margin-bottom:6px"><div style="display:flex;justify-content:space-between;align-items:baseline"><b style="font-size:18px">⭐ ดาว ${me.stp|0}</b><span>ว่าง <b style="color:#ffd86a;font-size:18px">${fr}</b></span></div>${on?full?`<div style="font-size:12px;margin-top:4px;color:#ffe9a8">ได้ดาวครบ ${SPMAX} ดวงแล้ว 🎉</div>`:`<div style="height:8px;border-radius:5px;background:rgba(255,255,255,.18);margin-top:6px;overflow:hidden"><div style="height:100%;width:${pr*100}%;background:linear-gradient(90deg,#ffd86a,#fff3b0)"></div></div><div style="font-size:12px;margin-top:3px;opacity:.85">ดาวถัดไป ${Math.floor(pr*100)}% · ทุก ${(SPN/1e6).toLocaleString()}M EXP = 1 ดาว</div>`:`<div style="font-size:12.5px;margin-top:4px;color:#ffe9a8">🔒 ปลดล็อกเมื่ออาชีพขั้น 3 ถึง Lv ${120} — หลังจากนั้น EXP ที่ได้จะกลายเป็นดาว</div>`}</div>`;
 openDlg('⭐ ดาว',(msg?`<p class="note" style="color:#3a8a4a">${esc(msg)}</p>`:'')+head+rows+`<p class="note" style="margin:8px 0 4px">ดาวสูงสุด ${SPMAX} ดวง · พลังจากดาวติดตัวละครถาวร</p><div class="ia"><button data-stu="reset" ${stUsed(me)?'':'disabled'}>รีเซ็ตดาว (${SPR.toLocaleString()} z)</button></div>`,null,'star')}
function starAct(a){if(!me)return;stSane(me);let msg='';
 if(a==='reset'){if(!stUsed(me))return;if(me.z<SPR){toast('เงินไม่พอ');return}me.z-=SPR;for(const r of SPT)me.sta[r[0]]=0;msg='รีเซ็ตดาวแล้ว ได้ดาวคืนทั้งหมด'}
 else{const[k,q]=a.split(':'),r=SPT.find(r=>r[0]===k);if(!r)return;const n=Math.min(+q||1,stFree(me),r[3]-(me.sta[k]|0));if(n<=0)return;me.sta[k]=(me.sta[k]|0)+n;sfx('equip');msg=`${r[2]} +${n} → ${r[4](me.sta[k])}`}
 me._eb=null;fixHp();renderBar();save();starUI(msg)}
function gainExp(v,jv){if(jv&&ncOn('job'))jv=Math.floor(jv*1.05);if(me&&me.xpbU>Date.now()){v*=2;jv=(jv||0)*2}{const k=gmExpK();if(k>1){v=Math.floor(v*k);jv=Math.floor((jv||0)*k)}}me.exp+=v;num(me.x,me.y-72,`+${v} EXP`,'#a8e8ff',.75);
 while(me.lv<maxLv(me)&&me.exp>=need(me.lv)){me.exp-=need(me.lv);me.lv++;me.free+=3+(me.lv/5|0);const D=der(me);me.hp=D.mhp;me.sp=D.msp;pushFx('lvl',me.x,me.y,0,0,me.lv);toast(`Base Level Up! Lv ${me.lv} — ได้แต้มสเตตัส`);logAdd(`<span class="l">Base Level ${me.lv}!</span>`);try{mlkLv(me.lv)}catch(e){}}starTick();
 const jm=jmax(me.c);if(me.jlv<jm){me.jexp+=jv;while(me.jlv<jm&&me.jexp>=jneed(me.c,me.jlv)){me.jexp-=jneed(me.c,me.jlv);me.jlv++;me.skp++;me._eb=null;{const L2=JB[me.c],st=jbStep(me.c);if(L2&&me.jlv%st===0&&me.jlv/st<=L2.length)logAdd(`<span class="j">Job Bonus: ${L2[me.jlv/st-1].toUpperCase()} +1</span>`)}pushFx('jlvl',me.x,me.y,0,0,me.jlv);toast(`Job Level Up! Job ${me.jlv} — ได้ Skill Point`);logAdd(`<span class="j">Job Level ${me.jlv}! ได้ Skill Point +1</span>`)}if(me.jlv>=jm)me.jexp=0}
 save()}
/* ---------- drops (each player rolls their own loot, like instanced drops) ---------- */
const gi=[];let gseq=0;
function dropItem(id,x,y){const I=IT[id];if(!I)return;if(me&&me.dead){addItem(id,1);logAdd(`<span class="j">ได้ ${esc(I.n)} (ของบอสเข้ากระเป๋าให้เลย)</span>`);return}const t=now();if(I.k!=='eq'){const o=gi.find(q=>q.id===id&&dist(q.x,q.y,x,y)<80&&t-q.t<45000);if(o){o.q=(o.q||1)+1;o.t=t;o.bump=t;return}}
 const rk=rar(id);gi.push({k:++gseq,id,q:1,x:cl(x+(R()-.5)*56,40,WS-40),y:cl(y+(R()-.5)*34,40,WS-40),t,life:rk==='common'||rk==='good'?60000:120000});if(gi.length>80)gi.shift()}
function sweepNext(){let b=null,bd=300;const sk=me.lsk||(me.lsk=new Set());for(const it of gi){if(sk.has(it.k))continue;const d=dist(it.x,it.y,me.x,me.y);if(d<bd){bd=d;b=it}}if(b){me.pick=b.k;return true}me.sweep=0;return false}
function sweepStart(){if(!me||me.dead)return;if(me.sweep){me.sweep=0;me.pick=0;me.tx=me.x;me.ty=me.y;hudT=0;return}me.lsk=new Set();me.sweep=1;me.at=0;me.pend='';me.npc=null;me.melee=0;if(!sweepNext())toast('ไม่มีของตกอยู่ใกล้ ๆ');hudT=0}
function lootArrow(it,rc,t){let sx=(it.x-cam.x)*Z,sy=(it.y-cam.y)*Z;if(!sx&&!sy)return;const kx=sx>0?(W/2-22)/sx:sx<0?(-W/2+22)/sx:1e9,ky=sy>0?(H/2-130)/sy:sy<0?(-H/2+160)/sy:1e9,k=Math.min(kx,ky);if(k>=1)return;
 const ax=cam.x+sx*k/Z,ay=cam.y+sy*k/Z,an=Math.atan2(sy,sx),s=(9+2*Math.sin(t/160))/Z;g.save();g.translate(ax,ay);g.rotate(an);g.globalAlpha=.9;g.fillStyle=rc;g.strokeStyle='rgba(20,24,40,.8)';g.lineWidth=2/Z;g.beginPath();g.moveTo(s*1.4,0);g.lineTo(-s,-s);g.lineTo(-s*.4,0);g.lineTo(-s,s);g.closePath();g.stroke();g.fill();g.restore()}
function rollDrops(T,x,y,ex){const lk=me&&me.st&&me.st.luk>=99?1.1:1;for(const[id,ch]of T.dr||[])if(IT[id]&&R()<ch*gmDropK()*lk*mwBK(T)*ncDrop(id)*(ex&&IT[id].k==='card'?2:1))dropItem(id,x,y);if(ex){if(R()<.04)dropItem(ECD[T.el]||ECD.n,x,y);if(T.lv>=70&&R()<.02)dropItem('ec_x',x,y);if(R()<.01)dropItem('ec_g',x,y)}}
function lootPop(id){const r=rar(id);if(r==='common'||r==='good')return;let el2=document.getElementById('lootpop');if(!el2){el2=document.createElement('div');el2.id='lootpop';document.body.appendChild(el2)}el2.style.borderColor=RAR[r][1];el2.innerHTML=`${ico({id})}<div><small style="color:${RAR[r][1]}">${RAR[r][0]}!</small><b>${esc(IT[id].n)}</b></div>`;el2.classList.remove('on');void el2.offsetWidth;el2.classList.add('on');clearTimeout(el2._t);el2._t=setTimeout(()=>el2.classList.remove('on'),2600);sfx(r==='card'?'card':'mvp',.6)}
function pickUp(it){if(me&&me.lfk){if(now()>lfWarnT){lfWarnT=now()+2500;toast('เก็บของไม่ได้ขณะขับจักรกล')}return true}const I=IT[it.id],q=it.q||1,room=der(me).maxw-weight(me),n=I.w>0?Math.min(q,Math.floor(room/I.w)):q;if(n<1){toast('ของหนักเกินไป เก็บไม่ได้! ลองขายหรือฝากคลังก่อน');return false}
 addItem(it.id,n);if(n<q){it.q=q-n;toast(`เก็บได้ ${n} · ที่เหลือหนักเกินไป`)}else gi.splice(gi.indexOf(it),1);lootPop(it.id);if(I.k==='card')for(let i=0;i<n;i++)cnt('cd');tutEv('pick');const rare=I.k==='card'||I.k==='eq';logAdd(`<span class="${rare?'j':'s'}">ได้รับ ${esc(I.n)}${n>1?` x${n}`:''}</span>`);
 sfx(I.k==='card'?'card':'pick');if(I.k==='card'){toast(`ได้การ์ด! ${I.n}`);chat(`ได้ ${I.n} แล้ว!`)}else if(rare)toast(`ได้ ${I.n}`);save();return n===q}
function pickNearest(){if(!me||me.dead)return;if(gi.filter(it=>dist(it.x,it.y,me.x,me.y)<300).length>=2){sweepStart();return}let b=null,bd=450;for(const it of gi){const d=dist(it.x,it.y,me.x,me.y);if(d<bd){bd=d;b=it}}if(!b){toast('ไม่มีของตกอยู่ใกล้ ๆ');return}me.pick=b.k;me.at=0;me.pend='';me.npc=null}
const nameOf=p6=>{if(me&&p6===my6())return me.n;for(const[k,o]of others)if(k.slice(0,6)===p6)return clip(o.p.n,14);return'ผู้เล่น'};
function onKill(id,t,x,y,ps,mvp,ex){ex=!!ex;if(seenK.has(id))return;seenK.add(id);const T=Number.isInteger(t)?MT[t]:null;if(!T)return;if(t===RB0+5&&me&&me.fq&&me.fq.s===6&&!me.fq.core&&MAP&&MAP.id==='mfactory'&&dist(me.x,me.y,x,y)<900){me.fq.core=1;toast('⚙️ แกนปฏิกรณ์แตก! ปราบอัสตราได้แล้ว')}if(T.wb)wbMark(wbPhase().h);if(bigB(T)&&me&&Array.isArray(ps)&&!ps.includes(my6())&&dist(me.x,me.y,x,y)<900)toast('ไม่ได้รางวัลบอส เพราะไม่ได้ช่วยตี ฮีล หรือบัฟเพื่อน');
 {const dp=deadPos.get(id)||{x,y,f:1};deadPos.delete(id);addFx('corpse',dp.x,dp.y,0,0,T.boss?1400:650,{t,f:dp.f||1});fsDie(T,dp.x,dp.y);if(T.boss){shake=10;if(me&&dist(me.x,me.y,dp.x,dp.y)<700){feelStop(110,0);feelBuzz([25,50,45],1)}if(mvp)sfx('mvp');bDeath(dp,T)}}
 if(!T.boss&&GFX>0){VFX('shards',x,y-T.r,0,0,650,{r:T.r*2.2+20,n:9,rgb:'255,250,235',sz:4,grav:1,lift:50});addFx('ring',x,y-T.r*.5,0,0,350,{r:T.r*1.6+14,c:'#ffffff'})}
 for(let i=0;i<(T.boss?30:12);i++)addFx('pt',x,y-T.r,(R()-.5)*240,-R()*220,700+R()*300,{c:T.boss?'#ffd54a':['#fff','#cfe9ff','#fff3b0'][i%3]});
 if(T.boss){sys(`${T.n}ถูกล้มแล้ว!`);if(typeof mvp==='string'&&mvp){sys(`ฮีโร่: ${nameOf(mvp)}`);addFx('txt',x,y-150,0,0,2600,{s:'ฮีโร่!',c:'#ffd54a'})}}
 if(T.un)sys(`🌈 ${T.n} ถูกล้มแล้ว!`);
 if(me&&Array.isArray(ps)&&ps.includes(my6())){try{ahKill(T)}catch(e){}questKill(t);hbKill(t);sqKill(T);try{fqKill(t)}catch(e){}try{mwKill(t)}catch(e){}try{ncKill(t)}catch(e){}msDrop(T,mvp===my6());if(T.wb)lfGain(1,'ล้มบอสโลก');chKill(T,ex);const n=ps.length,dl=me.lv-T.lv,lp=T.boss||dl<=15?1:dl<=25?.7:dl<=35?.5:.35,pcs=new Set();for(const id of ps){if(id===my6())pcs.add(baseOf(me.c));else if(BOTRE.test(id)){const b=allBots().find(q=>q.id===id);if(b)pcs.add(baseOf(b.c))}else for(const[kk,o]of others)if(kk.slice(0,6)===id&&o.p){pcs.add(baseOf(CLS[o.p.c]?o.p.c:'nv'));break}}const jb=n>1?1+Math.min(.2,.05*(pcs.size-1)):1,k=(1+.25*(n-1))/n*jb*(n>1&&ncOn('guild')?1.03:1)*gBonus()*lp*(ex?3:1)*(1+(der(me).eb.expP||0)/100)*xpLvK(T)*mwBK(T);gainExp(Math.max(1,Math.floor(T.exp*k)),Math.max(1,Math.floor(T.jx*k)));if(T.un)uLoot(T,x,y);else rollDrops(T,x,y,ex);xmKill(T,x,y);if(ex)cnt('ek');cardKill();cnt('k');if(T.mini)cnt('mini');if(T.boss){cnt('b');if(!T.minion){gpAdd(15);gwAdd('b')}jrBoss(T);try{knBoss(T);jkBoss()}catch(e){}}if(T.wb){cnt('wb');wbChest()}tutEv('kill');
  if(T.boss&&mvp===my6()){cnt('mv');toast('คุณคือฮีโร่! ได้รางวัลพิเศษ');gainExp(T.exp/2|0,T.jx/2|0);for(const[id2,ch]of T.mvp||[])if(R()<ch&&!(T.wb&&me._wbr&&id2==='wbox')){addItem(id2,1);logAdd(`<span class="j">รางวัลฮีโร่: ${esc(IT[id2].n)}</span>`)}save(true)}if(me.dead)me.hp=0}}
function die(){jrDeath();me.sts={};me.dtT=now();me.dead=true;me.hp=0;me.at=0;me.pend='';me.sit=false;me.cast=null;me.pick=0;me.npc=null;closeDlg();
 if(me.c==='nv'){$('#deadTxt').textContent='มือใหม่ไม่เสีย EXP เมื่อหมดสติ · ครั้งหน้าเลือดเหลือน้อย แตะขวดยาที่แถวล่าง'}else{me.exp=Math.max(0,me.exp-Math.floor(need(me.lv)*.03));$('#deadTxt').textContent='คุณถูกมอนสเตอร์ล้ม เสีย Base EXP 3%'}
 if(bHope())$('#deadTxt').textContent+=' · ถ้าเพื่อนล้มบอสได้ใน 3 นาที คุณยังได้รางวัล อย่าเพิ่งกลับเมือง';
 $('#dead').hidden=false;sys('คุณหมดสติ…');save()}
function respawn(){me.dead=false;$('#dead').hidden=true;setTimeout(()=>toast('🏮 แสงพาคุณกลับมา'),MAP.id==='field'?150:1600);me.hp=ncOn('heal')?der(me).mhp:der(me).mhp/2|0;const A=MAPS.field.arrive;if(MAP.id!=='field')warp('field',A.x+R()*60-30,A.y);else{me.x=A.x+R()*60-30;me.y=A.y;me.tx=me.x;me.ty=me.y}}

/* ---------- fx (also sent to party) ---------- */
const FXN={mam:'ทุบถุงทอง!!',ctm:'รถเข็นถล่ม!!',hl:'แสงศักดิ์สิทธิ์!!',hh:'ฮีลสวรรค์!!',kbl:'พรอัศวิน!!',crv:'เหวี่ยงรถเข็น!!',hmf:'ค้อนสะเทือนพื้น!!',acn:'ปืนใหญ่แขน!!',axt:'พายุขวาน!!',fln:'พ่นไฟ!!',b_adrn:'เลือดเดือด!!',b_pwt:'พลังทุบ!!',snb:'ฟันพริบตา!!',grm:'เขี้ยวเงา!!',env:'แทงพิษ!!',b_epo:'อาบยาพิษ!!',bst:'แทงลับหลัง!!',raid:'จู่โจมเงา!!',cxi:'กากบาทพิฆาต!!',rct:'ใบมีดหมุน!!',dil:'มายาเงา!!',tsh:'ยิงสามทิศ!!',fmn:'เงามรณะ!!',ib:'ระเบิดอัคคี!!',hsp:'หอกร้อยแทง!!',crk:'หินเพลิงโลกันตร์!!',sxp:'วิญญาณแตกกระจาย!!',aim:'ศรเล็งตาย!!',ars:'พายุศร!!',adr:'แสงพิพากษา!!',thq:'เร่งดาบ!!',pierce:'แทงทะลวง!!',bb:'ฟาดกวาดลาน!!',sg:'พายุหิมะ!!',ms:'ฝนอุกกาบาต!!',lov:'อสนีถล่มฟ้า!!',jt:'ลูกบอลอสนี!!',blitz:'เหยี่ยวจู่โจม!!',snare:'กับดักบ่วง!!',clay:'กับดักระเบิด!!',b_kyrie:'โล่ศรัทธา!!',b_impo:'หัตถ์ประทานพลัง!!',sanct:'เขตศักดิ์สิทธิ์!!',magnus:'วงแหวนชำระบาป!!',resu:'ชุบชีวิต!!',b_thq:'เร่งดาบ!!',bash:'ฟาดแรง!!',prov:'ยั่วยุ!!',mb:'ดาบระเบิดเพลิง!!',fb:'ศรเพลิง!!',cb:'ศรน้ำแข็ง!!',lb:'ศรสายฟ้า!!',nb:'ระเบิดวิญญาณ!!',fball:'บอลเพลิง!!',ts:'พายุฟ้าคะนอง!!',ds:'ยิงคู่!!',as:'ฝนธนู!!',heal:'ฮีล!!',b_agi:'พรวายุ!!',b_bless:'อวยพร!!',b_ang:'พรเทวา!!',b_end:'อดทน!!',b_ic:'สมาธิพราน!!',aid:'ปฐมพยาบาล'};
function pushFx(k,x1,y1,x2,y2,dmg,c){const e=[++fs,k,x1|0,y1|0,x2|0,y2|0,dmg|0,c|0];Q(fxq,e,16);playFx(e,null)}
/* v0.99631: SFXN = kinds that only the new fight sounds know (38zzi) */const SFXN={};
const SFXK={snb:1,cxi:1,rct:1,raid:1,fmn:1,grm:1,env:1,bst:1,dil:1,tsh:1,hide:1,ib:1,hsp:1,crk:1,sxp:1,aim:1,ars:1,adr:1,pierce:1,bb:1,sg:1,ms:1,lov:1,jt:1,blitz:1,snare:1,clay:1,sanct:1,magnus:1,resu:1,sw:1,ar:1,ds:1,bash:1,fb:1,cb:1,lb:1,ts:1,fball:1,mb:1,nb:1,as:1,prov:1,heal:1,aid:1,lvl:1,jlvl:1,warp:1};
function fxSound(k,x1,y1,x2,y2,dmg,c,o){const v=o?.55:1,at=(s,x,y,vv)=>o?sfxAt(s,x,y,(vv||1)*v):sfx(s,vv);
 if(k==='sw'){at('swing',x1,y1);if(dmg<0)at('miss',x2,y2);else at(c&1?'crit':'hit',x2,y2);if(c&2)setTimeout(()=>{at('swing',x1,y1,.8);at(c&1?'crit':'hit',x2,y2,.9)},130)}
 else if(k==='ar'||k==='ds'){at('arrow',x1,y1);if(dmg<0)setTimeout(()=>at('miss',x2,y2),180);else setTimeout(()=>at(c===1?'crit':'hit',x2,y2,.8),190)}
 else if(k==='bash')at('crit',x2,y2);else if(k==='fb'||k==='fball'||k==='mb')at('fire',x2||x1,y2||y1);else if(k==='cb')at('ice',x2,y2);else if(k==='lb'||k==='ts')at('zap',x2,y2);
 else if(k==='nb')at('hit',x2,y2);else if(k==='as'){for(let i=0;i<3;i++)setTimeout(()=>at('arrow',x2,y2,.6),i*90)}else if(k==='prov')at('buff',x2,y2,.6);
 else if(k==='pierce'||k==='bb')at('crit',x2,y2);else if(k==='sg')at('ice',x2,y2);else if(k==='ms'||k==='clay'){at('fire',x2,y2);setTimeout(()=>at('fire',x2,y2,.7),300)}else if(k==='lov'||k==='jt')at('zap',x2,y2);
 else if(k==='blitz'){at('swing',x1,y1);setTimeout(()=>at('hit',x2,y2),380)}else if(k==='snare')at('equip',x2,y2);else if(k==='sanct'||k==='magnus')at('heal',x1||x2,y1||y2);else if(k==='resu')at('jlvl',x1,y1);
 else if(k==='ib'){at('fire',x1,y1);setTimeout(()=>at('fire',x1,y1,.8),250)}else if(k==='hsp'){for(let i=0;i<4;i++)setTimeout(()=>at('swing',x2,y2,.7),i*110);setTimeout(()=>at('crit',x2,y2),480)}else if(k==='crk'){at('cast',x2,y2,.6);setTimeout(()=>{at('fire',x2,y2);at('die',x2,y2,.8)},650)}else if(k==='sxp'){at('cast',x2,y2,.5);setTimeout(()=>at('hit',x2,y2),600)}else if(k==='aim'){at('arrow',x1,y1);setTimeout(()=>at('crit',x2,y2),260)}else if(k==='ars'){for(let i=0;i<6;i++)setTimeout(()=>at('arrow',x2,y2,.6),i*110)}else if(k==='adr'){at('heal',x2,y2);setTimeout(()=>at('zap',x2,y2,.7),150)}
 else if(k==='snb'||k==='cxi'||k==='rct'||k==='raid'||k==='fmn'){for(let i=0;i<3;i++)setTimeout(()=>at('swing',x2||x1,y2||y1,.7),i*110);setTimeout(()=>at('crit',x2||x1,y2||y1),360)}else if(k==='grm'||k==='env'||k==='bst'||k==='dil'||k==='tsh')at('crit',x2,y2);else if(k==='hide')at('warp',x1,y1,.5);
 else if(k==='heal'||k==='aid')at('heal',x1,y1,.8);else if(k.startsWith('b_'))at('buff',x1,y1,.8);else if(k==='lvl'||k==='jlvl'){const kk=k==='lvl'?'gdB':'gdJ',w=now(),sk=kk+(o?'|'+(o.p&&o.p.n||'o'):'');if(!(LVSND[sk]>w-1500)){LVSND[sk]=w;at(kk,x1,y1)}}else if(k==='warp')at('warp',x1,y1)}
const FXA={hl:'adr',heu:'adr',hh:'heal',kbl:'heal',hbt:'heal',ctm:'bash',mam:'bash',crv:'mb',hmf:'mb',acn:'fball',axt:'rct',fln:'fball',b_adrn:'b_end',b_pwt:'b_end'};
function playFx(e,o){let[,k,x1,y1,x2,y2,dmg,c]=e;if(k==='h3'){h3Play(x1,y1,x2,y2,dmg,c,o);return}if(k==='brk'){const m=mobs.get(dmg);if(m){m.brkU=now()+5000;addFx('txt',x1,y1-26,0,0,1300,{s:'💥 ทุบเกราะ!',c:'#ffb070'})}return}if(k==='nyfw'){nyBurst(x1,y1,dmg);return}if(k==='smn'){smnBanner(o||me,dmg===1);return}const k0=k,t=now(),who=o||me;if((k==='lvl'||k==='jlvl')&&who)who.chT=t;k=FXA[k]||k;if(o)tryCopy(k0,o);if(SFXK[k]||k.startsWith('b_')||SFXN[k]&&fsOn())fxSound(k,x1,y1,x2,y2,dmg,c,o);
 if(dmg>0&&(k==='sw'||k==='ar'||k==='ds'||k==='bash'))for(let i=0;i<((c&1)||k==='bash'?9:(c&2)?8:5);i++)addFx('pt',x2,y2,(R()-.5)*160,-R()*140,320,{c:i%2?'#fff3b0':'#ffffff',t0:t+(k==='sw'||k==='bash'?0:185)});
 const shownum=delay=>{if(o&&!DNO.o)return;if(dmg<0){num(x2,y2-10,'Miss','#8fd3ff',o?.75:.9,delay);return}if(!(dmg>0))return;
  const crit=!!(c&1)&&(k==='sw'||k==='ar'),E=!o&&lastEK&&t-lastEK.t<400?lastEK:null;if(E)lastEK=null;let col=E&&E.mg?'#e0b0ff':'#fff',big=1,tag='',tc='#fff';
  if(crit){col='#ffde3b';big=1.3}
  if(!o){if(E&&E.k>1.01){tag='แพ้ทาง!';tc='#7dffb0'}else if(E&&E.k<.99){tag='ต้านทาน';tc='#b8c0d0'}
   dAvg=dAvg?dAvg*.92+dmg*.08:dmg;big*=cl(.92+.28*Math.log2(dmg/dAvg),.85,1.6);if(crit&&dmg>dAvg*2.5)shake=Math.max(shake,3);feelHit(dmg,crit,delay);comboAdd(x2,y2,dmg,delay)}else big*=.8;
  num(x2,y2-10,fmtD(dmg),col,big,delay,{b:crit?1:0,tag,tc})};
 if(o&&k!=='n')o.atkA=t;if(FXN[k0]&&who)who.shout={s:fkShout(k0,c)||FXN[k0],t};
 const _F=MFX[k0]||MFX[k];if(_F){vQual=GFX===0?0:Math.min((o||GFX<2||CROWD)?1:2,vPerf>40?0:vPerf>24?1:2);let r=null;try{r=_F(x1,y1,x2,y2,c,t,dmg)}finally{vQual=2}if(r!=null)shownum(r)}
 else if(k==='sw'&&(c&2)&&dmg>0){addFx('slash',x2,y2,0,0,220);addFx('slash',x2+7,y2-5,0,0,220,{t0:t+130});if(o)setTimeout(()=>{o.atkA=now()},130);
  if(!(o&&!DNO.o)){const cr=!!(c&1),cc=cr?'#ffde3b':'#fff',h1=Math.floor(dmg/2),h2=dmg-h1,sc=o?.75:.95;if(!o&&lastEK&&t-lastEK.t<400)lastEK=null;
   num(x2-12,y2-8,fmtD(h1),cc,sc,0,{b:cr?1:0});num(x2+12,y2-20,fmtD(h2),cc,sc,130,{b:cr?1:0});num(x2,y2-84,fmtD(dmg),'#ffc93a',o?.95:1.25,280,{tot:1,b:cr?1:0,tag:'Double!',tc:'#ffe08a'});if(!o){dAvg=dAvg?dAvg*.92+dmg*.08:dmg;comboAdd(x2,y2,dmg,0)}}}
 else if(k==='sw'){addFx('slash',x2,y2,0,0,220);shownum(0)}
 else if(k==='ar'){addFx('arrow',x1,y1,x2,y2,180);shownum(180)}
 else if(k==='ds'){addFx('arrow',x1,y1-4,x2,y2,170);addFx('arrow',x1,y1+4,x2,y2,230);shownum(200)}
 else if(k==='bash'){addFx('burst',x2,y2,0,0,380,{c:'#ffd54a'});shownum(0)}
 else if(k==='fb'||k==='cb'||k==='lb'){const n=cl(c,1,6);for(let i=0;i<n;i++){if(k==='lb')addFx('zap',x2+(R()-.5)*16,y2,0,0,260,{t0:t+i*110});else addFx('bolt',x2+(R()-.5)*20,y2,0,0,260,{t0:t+i*110,c:k==='fb'?'#ff7a2a':'#a8ecff'})}shownum(n*110+160)}
 else if(k==='nb'){addFx('ring',x2,y2,0,0,450,{r:70,c:'#c08cff'})}
 else if(k==='fball'){addFx('fire',x1,y1,x2,y2,320);addFx('ring',x2,y2,0,0,480,{r:95,c:'#ff8a2a',t0:t+320})}
 else if(k==='ts'){const n=cl(c*2,2,14);for(let i=0;i<n;i++)addFx('zap',x2+(R()-.5)*200,y2+(R()-.5)*110,0,0,260,{t0:t+i*130})}
 else if(k==='mb'){addFx('ring',x1,y1,0,0,500,{r:115,c:'#ff7a2a'});for(let i=0;i<14;i++)addFx('pt',x1,y1-10,(R()-.5)*260,-R()*120,500,{c:'#ffb24a'})}
 else if(k==='as'){for(let i=0;i<11;i++)addFx('rain',x2+(R()-.5)*150,y2+(R()-.5)*80,0,0,300,{t0:t+i*45})}
 else if(k==='prov'){addFx('txt',x2,y2-30,0,0,900,{s:'!!',c:'#ff4a4a'})}
 else if(k==='n'){shownum(c*10)}
 else if(k==='heal'||k==='aid'){addFx('heal',x1,y1,0,0,900);num(x1,y1-60,'+'+dmg,'#6dff8a',1.05)}
 else if(k.startsWith('b_')){addFx('buffs',x1,y1,0,0,1100)}
 else if(k==='lvl'||k==='jlvl'){const t0=now();let e=fxs.find(f=>(f.k==='lvl'||f.k==='jlvl')&&!f.rs&&f.fo===who);if(!e){e={k,x:x1,y:y1,x2:0,y2:0,t0,d:2700,fo:who,mine:!o};fxs.push(e)}else e.d=Math.max(e.d,t0-e.t0+2200);const S=k==='lvl'?'B':'Jb';if(e[S])e[S].l=Math.max(e[S].l,dmg);else e[S]={l0:dmg-1,l:dmg}}
 else if(k==='pierce'){addFx('burst',x2,y2,0,0,380,{c:'#ffffff'});shownum(0)}
 else if(k==='bb'){addFx('ring',x2,y2,0,0,450,{r:95,c:'#ffd54a'});addFx('burst',x2,y2,0,0,400,{c:'#ffd54a'})}
 else if(k==='sg'){addFx('ring',x2,y2,0,0,1200,{r:165,c:'#bfe8ff'});for(let i=0;i<18;i++)addFx('bolt',x2+(R()-.5)*300,y2+(R()-.5)*160,0,0,320,{t0:t+i*60,c:'#dff6ff'})}
 else if(k==='ms'){const n=cl(c,1,6);for(let i=0;i<n;i++){const mx=x2+(R()-.5)*180,my=y2+(R()-.5)*100;addFx('fire',mx-120,my-220,mx,my,420,{t0:t+i*170});addFx('ring',mx,my,0,0,420,{r:70,c:'#ff8a2a',t0:t+i*170+420})}}
 else if(k==='lov'){addFx('ring',x2,y2,0,0,1100,{r:155,c:'#fff7c0'});for(let i=0;i<16;i++)addFx('zap',x2+(R()-.5)*290,y2+(R()-.5)*150,0,0,240,{t0:t+i*70})}
 else if(k==='jt'){addFx('fire',x1,y1,x2,y2,300,{c:'#9fd8ff',orb:1});for(let i=0;i<Math.min(c,5);i++)addFx('burst',x2,y2,0,0,220,{c:'#bfe8ff',t0:t+300+i*70});shownum(320)}
 else if(k==='blitz'){addFx('bird',x1,y1,x2,y2,760)}
 else if(k==='snare'){addFx('ring',x2,y2,0,0,500,{r:40,c:'#c9a640'})}
 else if(k==='clay'){addFx('ring',x2,y2,0,0,520,{r:95,c:'#ff6a2a'});for(let i=0;i<16;i++)addFx('pt',x2,y2-10,(R()-.5)*260,-R()*180,600,{c:i%2?'#ffb24a':'#ff5a2a'})}
 else if(k==='sanct'){addFx('zone',x1,y1,0,0,Math.max(1000,dmg*100))}
 else if(k==='magnus'){addFx('ring',x2,y2,0,0,1000,{r:115,c:'#ffffff'});for(let i=0;i<5;i++)addFx('pillar',x2+(R()-.5)*160,y2+(R()-.5)*80,0,0,800,{t0:t+i*120})}
 else if(k==='resu'){addFx('lvl',x1,y1,0,0,1600,{rs:1});addFx('txt',x1,y1-90,0,0,1400,{s:'ฟื้นคืนชีพ!',c:'#fff3b0'})}
 else if(k==='ib'){addFx('rune',x1,y1,0,0,750,{r:170});for(let i=0;i<10;i++){const a=i/10*6.283;addFx('fire',x1,y1-10,x1+Math.cos(a)*170,y1+Math.sin(a)*75,380,{t0:t+250})}for(let i=0;i<22;i++)addFx('pt',x1,y1-10,(R()-.5)*360,-R()*200,650,{c:i%2?'#ffb24a':'#ff5a2a',t0:t+250})}
 else if(k==='hsp'){for(let i=0;i<9;i++)addFx('spear',x1,y1,x2+(R()-.5)*16,y2+(R()-.5)*16,170,{t0:t+i*55});addFx('burst',x2,y2,0,0,420,{c:'#ffe7a0',t0:t+480});shownum(500)}
 else if(k==='crk'){addFx('rock',x2-160,y2-320,x2,y2,650);addFx('quake',x2,y2,0,0,900,{r:170,t0:t+650});for(let i=0;i<24;i++)addFx('pt',x2,y2-10,(R()-.5)*420,-R()*260,700,{c:i%3?'#ff7a2a':'#ffd25a',t0:t+650});if(me&&dist(me.x,me.y,x2,y2)<520)setTimeout(()=>{shake=Math.max(shake,7)},650)}
 else if(k==='sxp'){for(let i=0;i<6;i++)addFx('soul',x2,y2,0,0,600,{a:i/6*6.283});addFx('ring',x2,y2,0,0,450,{r:80,c:'#c08cff',t0:t+600});addFx('burst',x2,y2,0,0,380,{c:'#e0c0ff',t0:t+600})}
 else if(k==='aim'){addFx('abolt',x1,y1,x2,y2,260);addFx('burst',x2,y2,0,0,380,{c:'#c8ffb0',t0:t+260});shownum(270)}
 else if(k==='ars'){addFx('ring',x2,y2,0,0,700,{r:150,c:'#c8f0a0'});for(let i=0;i<28;i++)addFx('rain',x2+(R()-.5)*290,y2+(R()-.5)*140,0,0,300,{t0:t+i*28})}
 else if(k==='adr'){addFx('beam',x2,y2,0,0,750);for(let i=0;i<12;i++)addFx('pt',x2,y2-20,(R()-.5)*200,-R()*160,600,{c:i%2?'#fff3b0':'#ffffff',t0:t+150});shownum(200)}
 else if(k==='snb'){for(let i=0;i<8;i++)addFx('slash',x2+(R()-.5)*24,y2+(R()-.5)*24,0,0,200,{t0:t+i*60});addFx('burst',x2,y2,0,0,380,{c:'#ff5a6a',t0:t+480});shownum(500)}
 else if(k==='cxi'){addFx('spear',x2-70,y2-60,x2+30,y2+26,220);addFx('spear',x2+70,y2-60,x2-30,y2+26,220,{t0:t+140});for(let i=0;i<5;i++)addFx('slash',x2+(R()-.5)*30,y2+(R()-.5)*30,0,0,200,{t0:t+200+i*50});addFx('burst',x2,y2,0,0,420,{c:'#c08cff',t0:t+460});shownum(480)}
 else if(k==='rct'||k==='raid'){addFx('ring',x1,y1,0,0,500,{r:k==='rct'?150:140,c:k==='rct'?'#9a5aff':'#5a4a6a'});for(let i=0;i<10;i++){const a=i/10*6.283;addFx('slash',x1+Math.cos(a)*90,y1-20+Math.sin(a)*40,0,0,220,{t0:t+i*30})}}
 else if(k==='grm'){addFx('ring',x2,y2,0,0,450,{r:80,c:'#9a5aff'});for(let i=0;i<8;i++)addFx('pt',x2,y2,(R()-.5)*180,-R()*120,500,{c:'#c08cff'})}
 else if(k==='env'||k==='bst'){addFx('slash',x2,y2,0,0,220);addFx('burst',x2,y2,0,0,380,{c:k==='env'?'#7dff6a':'#ff6a6a'});if(k==='env')for(let i=0;i<8;i++)addFx('pt',x2,y2,(R()-.5)*120,-R()*100,600,{c:'#7dff6a'});shownum(0)}
 else if(k==='dil'){addFx('ring',x1,y1,0,0,450,{r:45,c:'#9a5aff'});addFx('ring',x2,y2,0,0,450,{r:45,c:'#9a5aff'})}
 else if(k==='tsh'){for(let i=0;i<3;i++)addFx('arrow',x1,y1+(i-1)*6,x2,y2+(i-1)*6,170,{t0:t+i*70});shownum(320)}
 else if(k==='fmn'){addFx('ring',x2,y2,0,0,500,{r:120,c:'#c8343a'});addFx('burst',x2,y2,0,0,420,{c:'#ff5a6a',t0:t+150})}
 else if(k==='hide'){addFx('ring',x1,y1,0,0,500,{r:40,c:'#6a6a7a'});for(let i=0;i<8;i++)addFx('pt',x1,y1-20,(R()-.5)*80,-R()*60,500,{c:'#8a8a9a'})}
 else if(k==='psn'){if(!o||DNO.o)num(x2,y2-10,fmtD(dmg),'#ffa64a',.8,0,{tag:'พิษ',tc:'#ffc98a'})}
 else if(k==='warp'){addFx('ring',x1,y1,0,0,600,{r:60,c:'#8fd3ff'});for(let i=0;i<10;i++)addFx('pt',x1,y1-20,(R()-.5)*120,-R()*160,600,{c:'#cfefff'})}}

