/* ---------- chat / emotes ---------- */
function chat(s){s=clip(s,70).trim();if(!s||!me)return;if(cloud.uid&&!cloud.gm&&gmMuted(cloud.uid)){toast('คุณถูกปิดแชทชั่วคราวโดยเจ้าของเกม');return}if(me.gi&&cloud.gm){toast('ล่องหนอยู่ คุยไม่ได้');return}
 if(s[0]==='/'){const k=s.split(' ')[0].toLowerCase();if(k==='/g'||k==='/กิลด์'){const msg=s.slice(k.length).trim();if(!me.gd){toast('ยังไม่มีกิลด์');return}if(!msg){toast('พิมพ์ /g ตามด้วยข้อความ');return}myChat=[++cs,msg,'',me.gd.id];logAdd(`<span class="g">[กิลด์] <b>${esc(me.n)}</b>: ${esc(msg)}</span>`);return}if(EMO[k]){if(k==='/win'&&!ncS0().h.arena){toast('ท่านี้ได้จากการ์ดมิตรภาพของผู้คุมลานประลอง');return}if(me.c==='nv'&&L(me,'basic')<2){toast('ต้องมี ทักษะพื้นฐาน Lv2 ถึงจะใช้อีโมตได้');return}myChat=[++cs,'',k];me.emo=EMO[k];me.et=now();logAdd(`<span class="c">* <b>${esc(me.n)}</b> ${esc(EMO[k])}</span>`);return}
  if(k==='/sit'){toggleSit();return}sys('คำสั่ง: '+Object.keys(EMO).join(' ')+' /sit /g ข้อความ(แชทกิลด์)');return}
 myChat=[++cs,s];me.bub=s;me.bt=now();logAdd(`<span class="c"><b>${esc(me.n)}</b>: ${esc(s)}</span>`)}
$('#emoRow').innerHTML=Object.entries(EMO).map(([k,v])=>`<button data-emo="${k}">${esc(v)}</button>`).join('');
$('#emoRow').addEventListener('click',e=>{const b=e.target.closest('button');if(b){chat(b.dataset.emo);toggleChat(false)}});
function toggleChat(on){const b=$('#chatbox');b.hidden=on===undefined?!b.hidden:!on;if(!b.hidden)$('#chatIn').focus();else $('#chatIn').blur()}
$('#chatSend').onclick=()=>{chat($('#chatIn').value);$('#chatIn').value='';toggleChat(false)};
$('#chatIn').addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Enter'){chat(e.target.value);e.target.value='';toggleChat(false)}else if(e.key==='Escape')toggleChat(false)});

/* ---------- input ---------- */
function toWorld(e){const r=cv.getBoundingClientRect();return{x:(e.clientX-r.left-W/2)/Z+cam.x,y:(e.clientY-r.top-H/2)/Z+cam.y}}
let hold=false;
cvOn('pointerdown',e=>{if(!me||me.dead)return;joyDown(e);try{cv.setPointerCapture(e.pointerId)}catch(_){}const p=toWorld(e);hold=true;me.sweep=0;
 for(const n of NPCS)if(!n.fk&&(dist(p.x,p.y,n.x,n.y-26)<34||wfHit(p,n))){me.npc=n;me.at=0;me.pend='';me.pick=0;hold=false;return}
 if(TGR&&me.at&&mobs.get(me.at)&&mobs.get(me.at).t===TGR.ti&&p.x>=TGR.x0&&p.x<=TGR.x1&&p.y>=TGR.y0&&p.y<=TGR.y1){hold=false;mobInfo(TGR.ti);return}
 /* v0.99628: a tap on the body of a monster is for the monster, also with loot, a friend or me beside it, unless that is nearer to the finger */
 let best=null,bd=1e9,bo0=1e9;for(const m of mobs.values()){const T=MT[m.t],d=dist(p.x,p.y,m.rx,m.ry-T.r*(T.boss?2:1));if(d<T.r*(T.boss?2.2:1)+30&&d<bd){bd=d;best=m;bo0=d<=T.r*(T.boss?1.6:1)+8?d:1e9}}
 if(dist(p.x,p.y,me.x,me.y-26)<Math.min(20,bo0)&&!me.at&&!me.cast){hold=false;toggleSit();return}
 {let bo=null,bd3=Math.min(30,bo0);for(const[k,o]of others){const d=dist(p.x,p.y,o.rx,o.ry-26);if(d<bd3){bd3=d;bo=k}}if(bo){hold=false;playerUI(bo);return}}
 {let bi=null,bd2=Math.min(24,bo0);for(const it of gi){const d=dist(p.x,p.y,it.x,it.y-10);if(d<bd2){bd2=d;bi=it}}if(bi){me.pick=bi.k;me.at=0;me.pend='';me.npc=null;hold=false;return}}
 {const n=tsHit(p)||fokHit(p)||stHit(p);if(n){me.npc=n;me.at=0;me.pend='';me.pick=0;hold=false;return}}
 if(best){if(JS&&JS.id===e.pointerId&&!JS.on)JS.hit=1;if(me.at!==best.id)me.pend='';me.at=best.id;me.lk=0;me.melee=0;me.npc=null;me.pick=0;hold=false;if(isCaster()){const ms=mainSpell();if(ms){if(!me.cast)useSk(ms)}else if(now()>(me.msWarn||0)){me.msWarn=now()+6000;toast('อัปเวทโจมตีก่อน แล้วตั้ง "เวทหลัก" ในหน้าสกิล')}}return}
 if(JS&&JS.on&&JS.id!==e.pointerId)return;if(me.cast){me.cast=null;toast('ยกเลิกการร่าย')}{const tn=now();if(me.at&&me.lk&&tn-(me.gt||0)<380){me.at=0;me.lk=0;toast('ปลดล็อกเป้าแล้ว')}else if(me.at)me.lk=1;me.gt=tn}me.pend='';me.npc=null;me.pick=0;me.mvCmd=0;me.melee=0;me.tx=p.x;me.ty=p.y;addFx('click',p.x,p.y,0,0,450)});
cvOn('pointermove',e=>{if(joyMove(e))return;if(!hold||!me||me.dead||me.cast)return;const p=toWorld(e);me.tx=p.x;me.ty=p.y});
addEventListener('pointerup',e=>{hold=false;joyUp(e)});addEventListener('pointercancel',e=>{hold=false;joyUp(e)});
$('#bRes').onclick=respawn;
addEventListener('keydown',e=>{if(!me||(e.target.tagName==='INPUT'&&e.target.type!=='range'))return;const k=e.key.toLowerCase();
 const f=/^f([1-9])$/.exec(k);if(me.lfk&&/^[1-3]$/.test(k)){lfSk(+k-1);e.preventDefault();return}if(me.lfk&&k==='8'){lfEnd('out');e.preventDefault();return}if(f||/^[1-9]$/.test(k)){const i=(f?+f[1]:+k)-1+(me.hpg|0)*9,h=me.hot[i];if(h)isCB(h)?cbRun(+h[2]):isBA(h)?baDo(h.slice(2)):h.startsWith('i:')?useItem(h.slice(2)):useSk(h);e.preventDefault();return}
 if(k==='enter'){toggleChat(true);e.preventDefault();return}
 if(k==='tab'){cycleTarget();e.preventDefault();return}
 if(k==='z')useItem('red');else if(k==='c')useItem('orange');else if(k==='v')useItem('blue');else if(k==='g')pickNearest();else if(k==='i')toggleDlg('inv');else if(k==='l'){if(dlgKind==='log')closeDlg();else logUI()}else if(k==='m')toggleMute();else if(k==='f')meleeOn();else if(k==='x'||k==='insert')toggleSit();else if(k==='q')toggleDlg('stat');else if(k==='k')toggleDlg('skill');else if(k==='escape')closeDlg();else keys.add(k);
 if(k.startsWith('arrow'))e.preventDefault()});
addEventListener('keyup',e=>keys.delete(e.key.toLowerCase()));addEventListener('blur',()=>keys.clear());
setInterval(save,5000);addEventListener('pagehide',()=>save(true));
document.addEventListener('visibilitychange',()=>{if(!me)return;if(document.hidden){save(true);if(others.size&&isHost()){me.jt=Date.now()+1e12;electHost();netTick(true);updNet()}}});

/* ---------- pets ---------- */
const PETS={slime:{c:40,b:{hpP:3}},shroom:{c:35,b:{res_psn:15,vit:1}},bee:{c:30,b:{agi:2,flee:5}},wolf:{c:25,b:{atk:12,crit:3}},moth:{c:30,b:{dex:2,hit:6}},bat:{c:30,b:{flee:8,agi:1}},skel:{c:20,b:{def:4,dr_undead:5}},ghost:{c:20,b:{mdef:6,matkP:3}},iwolf:{c:18,b:{atk:15,de_w:5}},salam:{c:15,b:{atkP:3,de_f:8}},imp:{c:15,b:{matkP:5,sp:40}},drake:{c:8,b:{atk:20,hp:300}}};
const petMT=d=>{for(let i=0;i<MT.length;i++){const T=MT[i];if((T.pk?T.pk===d:T.d===d)&&!T.mini&&!T.boss&&!T.minion)return i}return -1};
const petTier=p=>!p?0:p.cl>=500?1:p.cl>=250?.5:0;
const petMood=p=>p.cl>=900?'รักมาก':p.cl>=500?'สนิทกัน':p.cl>=250?'ปกติ':p.cl>=100?'ห่างเหิน':'ไม่ไว้ใจ';
function petBonusTxt(d,k){const P=PETS[d];if(!P)return'';const L=Object.fromEntries(STK2);return Object.entries(P.b).map(([kk,v])=>`${L[kk]||kk} +${Math.round(v*(k||1))}`).join(' · ')}
function petLure(){const m=mobs.get(me.at)||nearestMob(240);if(!m){toast('เลือกมอนที่จะล่อก่อน (แตะมอนแล้วกดใช้ขนมล่อ)');return false}
 const T=MT[m.t],P=PETS[T.pk||T.d];if(!P||T.mini||T.boss||T.minion||m.ex){toast(`${T.n} เลี้ยงไม่ได้`);return false}if(me.pet&&penArr().length>=PEN_MAX){toast('มีสัตว์เลี้ยงอยู่แล้วและคอกเต็ม (6 ตัว) ปล่อยตัวเดิมก่อน (เมนู ☰ → สัตว์เลี้ยง)');return false}
 if(dist(me.x,me.y,m.rx,m.ry)>260){toast('เข้าใกล้มอนอีกนิด');return false}
 const ch=cl(P.c*(1.6-m.hp/mxh(m)),2,95);addFx('ring',m.rx,m.ry,0,0,500,{r:40,c:'#ff8ab0'});
 if(R()*100<ch){if(me.pet)penArr().push(me.pet);const pk=T.pk||T.d,rc=petRareRoll();pdexAdd(pk,rc);me.pet={d:pk,n:T.n,cl:250,hu:70};if(rc)me.pet.rc=rc;me._eb=null;dealt(m,Math.ceil(m.hp)+1);for(let i=0;i<8;i++)addFx('pt',m.rx,m.ry-20,(R()-.5)*120,-R()*120,700,{c:'#ff8ab0'});sfx('jlvl');toast(`จับ ${T.n} ได้แล้ว! ตั้งชื่อได้ที่เมนู ☰ → สัตว์เลี้ยง`);logAdd(`<span class="j">ได้สัตว์เลี้ยง: ${esc(T.n)}</span>`);me.petX=m.rx;me.petY=m.ry;save(true)}
 else{toast(`ล่อไม่สำเร็จ (โอกาส ${ch|0}%) — ตีให้เลือดลดก่อนจะง่ายขึ้น`);sfx('miss')}return true}
function petFeed(){if(!me.pet){toast('ยังไม่มีสัตว์เลี้ยง');return false}const p=me.pet,h=p.hu,t0=petTier(p);p.hu=Math.min(100,h+25);p.cl=cl(p.cl+(h>90?-8:h<40?12:5),0,1000);if(petTier(p)!==t0)me._eb=null;
 me.petEmo={s:h>90?'อิ่มแล้ว…':'♥',t:now()};toast(h>90?`${p.n} อิ่มเกินไป ความสนิทลดลง`:`ให้อาหาร ${p.n} แล้ว`);return true}
setInterval(()=>{if(!me||!me.pet)return;const p=me.pet,t0=petTier(p);p.hu=Math.max(0,p.hu-.5);if(p.hu<=0)p.cl=Math.max(0,p.cl-1.25);else if(p.hu>=30)p.cl=Math.min(1000,p.cl+.5);if(petTier(p)!==t0){me._eb=null;toast(petTier(p)>t0?`${p.n} สนิทกับคุณมากขึ้น!`:`${p.n} เริ่มห่างเหิน ลองให้อาหาร`)}if(p.hu<15&&R()<.3)me.petEmo={s:'หิว…',t:now()}},15000);
function drawPet(x,y,d,f,nm,t,mv,emo,rb){const ti=petMT(d);if(ti<0)return;const b=mv?Math.abs(Math.sin(t/140))*4:0;g.save();g.translate(x,y-b);g.scale(.58,.58);if(rb&&GFX>0)g.filter=`hue-rotate(${(t/6)%360}deg) saturate(1.5)`;drawMob({t:ti,rx:0,ry:0,f,ph:x*.013,fl:0,atkA:0,id:-3,pet:1},t,true);g.restore();label(nm,x,y+15+(TXK-1)*9,'#ffd9ea',9.5);
 if(emo&&t-emo.t<2200){g.save();g.globalAlpha=Math.min(1,(2200-(t-emo.t))/400);label(emo.s,x,y-MT[ti].r*1.3-16,emo.s==='♥'?'#ff6a9a':'#fff',emo.s==='♥'?16:11);g.restore()}}
function petFollow(o,x,y,f){const tx=x-f*40,ty=y+16;if(o.petX==null){o.petX=tx;o.petY=ty}const dx=tx-o.petX,dy=ty-o.petY,dd=Math.hypot(dx,dy);if(dd>600){o.petX=tx;o.petY=ty}else if(dd>6){o.petX+=dx*.07;o.petY+=dy*.07}o.petMv=dd>10;o.petF=dx<-1?-1:dx>1?1:(o.petF||f)}

/* ---------- vending: players sell from a stall in town; buyer escrows zeny, seller confirms ---------- */
const VQ=[],VA=[],VP={};let vqS=0,vaS=0;
const vPush=(a,e)=>{a.push({e,t:now()});while(a.length>12)a.shift()};
const vLive=(a,ms)=>a.filter(x=>now()-x.t<(ms||15000)).map(x=>x.e);
function vWm(){const r=[];for(const[k,o]of others)if(o.s&&o.s.vq>0)r.push([k.slice(0,6),o.s.vq]);return r.slice(0,16)}
function vdOut(){if(!me.vd)return null;return{n:me.vd.n,it:me.vd.it.map(e=>{const x=invFind(e.u);return x?[e.u,x.id,e.q,x.r|0,(x.c||[]).slice(0,4),x.xs?1:0,e.pr,...snA(x)]:null}).filter(Boolean)}}
function vendStart(){const it=[];if(VS)for(const u in VS.s){const x=invFind(u);if(!x)continue;it.push({u,q:cl(Math.floor(+VS.s[u].q||1),1,x.q),pr:cl(Math.floor(+VS.s[u].pr||0),1,TRCAP)})}
 {const w=tlWhy(0,0)||it.map(e=>snWhy(invFind(e.u))).find(Boolean);if(w){vendSetupUI(w);return}}
 if(!it.length){vendSetupUI('ยังไม่ได้เลือกของ');return}if(it.length>8){vendSetupUI('เลือกได้สูงสุด 8 อย่าง');return}
 me.vdT=clip(($('#vTitle').value||'').trim(),20)||me.n+' ขายของ';const plm=vdPlace();me.vd={n:me.vdT,it};me.vdInc=0;me.sit=true;me.at=0;me.tx=me.x;me.ty=me.y;closeDlg();sfx('buff');toast((plm||'เปิดร้านแล้ว!')+' · เพื่อนแตะตัวคุณเพื่อซื้อ ปิดร้านที่เมนู ☰');renderBar();netTick(true)}
function vendClose(why){if(!me.vd)return;me.vd=null;me.sit=false;if(why)toast(why);renderBar();if(dlgKind==='vendme')closeDlg()}


let dlgVend='';
function vendBuy(k,u,n){if(me.gm){toast('ตัว GM ซื้อของผู้เล่นไม่ได้');return}const o=others.get(k);if(!o||!o.p.vd){toast('ร้านนี้ปิดแล้ว');return}if(!tlSame(o.p)){toast(tlOldT);return}if(susOf(o)){toast('ร้านนี้ถูกตรวจพบความผิดปกติ ซื้อไม่ได้');return}if(o.p.gm){toast('ร้านของ GM ซื้อไม่ได้');return}
 const a=(o.p.vd.it||[]).find(a=>Array.isArray(a)&&String(a[0])===u);if(!a||!IT[a[1]]){vendUI(k,'ของชิ้นนี้ขายไปแล้ว');return}const q=cl(n|0,1,a[2]|0),tot=q*Math.max(1,a[6]|0);
 if(me.z<tot){vendUI(k,'เงินไม่พอ');return}if(weight(me)+IT[a[1]].w*q>der(me).maxw){vendUI(k,'ของจะหนักเกินไป');return}
 {const w=tlWhy(tot,0);if(w){vendUI(k,w);return}}{const r=snPeer([a[1],q,a[3]|0,a[4],a[5]?1:0,a[7]],o.by,()=>vendBuy(k,u,n));if(r!=='ok'){vendUI(k,r==='bad'?'เลขประจำตัวของชิ้นนี้ไม่ตรงกับทะเบียน ซื้อไม่ได้':'กำลังตรวจเลขประจำตัว…');return}}if(tlOn()){if(Object.keys(TL.vs).length>3){vendUI(k,'รอรายการก่อนหน้าให้เสร็จก่อน');return}tlBuy(k,o,a,q,tot);return}
 me.z-=tot;const s=++vqS;VP[s]={k,p6:k.slice(0,6),u,q,tot,id:a[1],t0:now(),sig:JSON.stringify([a[1],q,a[3]|0,(Array.isArray(a[4])?a[4]:[]).slice(0,4),a[5]?1:0])};vPush(VQ,[s,k.slice(0,6),u,q,tot]);sfx('ui');vendUI(k,'กำลังซื้อ…');netTick(true)}
function vendIngest(peer,o,pr){const s=o.s,p6=peer.slice(0,6),my=my6();
 /* seller side: a buyer asked for something */
 if(me.vd&&Array.isArray(pr.vq)){const l=s.vq||0;for(const r of pr.vq){if(!Array.isArray(r)||!(r[0]>l)||r[1]!==my)continue;const[sq,,u,q,tot]=r;if(tlOn()){if(pr.gm||susOf(o))vPush(VA,[sq,p6,0]);else tlSell(p6,o,pr,r);continue}let ok=0,ans=null;
   const e=me.vd&&me.vd.it.find(e=>e.u===u),x=e&&invFind(u);if(e&&x&&!isEq(x)&&!pr.gm&&!susOf(o)&&q>=1&&q<=e.q&&q<=x.q&&tot===q*e.pr&&(stackable(x.id)||q===1)&&!tlWhy(0,tot)){ok=1;tlCount(0,tot);ans=[sq,p6,1,x.id,q,x.r|0,(x.c||[]).slice(0,4),x.xs?1:0];delItem(x,q);e.q-=q;if(e.q<=0||!invFind(u))me.vd.it=me.vd.it.filter(z=>z!==e);me.z+=tot;me.vdInc=(me.vdInc||0)+tot;cnt('vs');sfx('pick');toast(`ขาย ${IT[ans[3]].n} x${q} ได้ ${tot.toLocaleString()} z`);logAdd(`<span class="s">ขาย ${esc(IT[ans[3]].n)} x${q} ให้ ${esc(clip(pr.n,14))} ได้ ${tot.toLocaleString()} z</span>`);save(true)}
   vPush(VA,ans||[sq,p6,0]);if(me.vd&&!me.vd.it.length)vendClose('ขายของหมดแล้ว ปิดร้านให้อัตโนมัติ');if(dlgKind==='vendme')vendMineUI()}s.vq=Math.max(l,mx(pr.vq))}
 /* buyer side: the seller answered */
 if(Array.isArray(pr.va)){const l=s.va||0;for(const a of pr.va){if(!Array.isArray(a)||!(a[0]>l)||a[1]!==my)continue;const T0=TL.vs[a[0]];if(T0&&T0.p6===p6&&a[2]!==1){T0.abort=1;T0.why='ของอาจขายไปแล้ว'}const P=VP[a[0]];if(!P||P.p6!==p6)continue;delete VP[a[0]];
   if(a[2]===1&&IT[a[3]]&&!vaFit(a,P)){me.z+=P.tot;toast('⚠️ ร้านส่งของไม่ตรงกับที่ซื้อ ไม่รับของ คืนเงินแล้ว');logAdd(`<span class="no">${esc(clip(pr.n,14))} ส่งของไม่ตรงกับที่ขาย ไม่รับของ คืนเงินแล้ว</span>`);susMark(peer,o,pr,['ร้านส่งของไม่ตรง']);renderBar();save(true);if(dlgKind==='vendbuy'&&dlgVend===P.k)vendUI(P.k,'ร้านส่งของไม่ตรง · คืนเงินแล้ว');continue}
   if(a[2]===1&&IT[a[3]]){tlCount(P.tot,0);const q=cl(a[4]|0,1,9999);if(stackable(a[3]))addItem(a[3],q);else addItem(a[3],1,Object.assign({r:cl(a[5]|0,0,10),c:(Array.isArray(a[6])?a[6]:[]).filter(c=>IT[c]&&IT[c].k==='card').slice(0,(IT[a[3]].cs||0)+(a[7]?1:0))},a[7]?{xs:1}:{}));sfx('pick');toast(`ซื้อ ${IT[a[3]].n} x${q} แล้ว`);logAdd(`<span class="s">ซื้อ ${esc(IT[a[3]].n)} x${q} จาก ${esc(clip(pr.n,14))} · ${P.tot.toLocaleString()} z</span>`);renderBar();save(true);if(dlgKind==='vendbuy'&&dlgVend===P.k)vendUI(P.k,'ซื้อสำเร็จ!')}
   else{me.z+=P.tot;if(dlgKind==='vendbuy'&&dlgVend===P.k)vendUI(P.k,'ซื้อไม่สำเร็จ ของอาจขายไปแล้ว · คืนเงินแล้ว');else toast('ซื้อไม่สำเร็จ คืนเงินแล้ว')}}s.va=Math.max(l,mx(pr.va))}}
setInterval(()=>{if(!me)return;for(const k in VP){const P=VP[k],age=now()-P.t0,o=others.get(P.k);const back=()=>{delete VP[k];me.z+=P.tot;toast('ร้านไม่ตอบ คืนเงินแล้ว');save(true)};
 if(o){const w=Array.isArray(o.p.vw)?o.p.vw:null;if(!w){if(age>20000)back();continue}const e=w.find(a=>Array.isArray(a)&&a[0]===my6()),wm=e?+e[1]||0:0;if(wm>=+k)P.seen=1;if(P.seen){if(age>90000){delete VP[k];toast('ร้านไม่ส่งของ — ยืนยันการซื้อไม่ได้')}}else if(age>20000)back()}
 else if(age>60000){delete VP[k];toast('ร้านหายไประหว่างซื้อ — ยืนยันการซื้อไม่ได้');logAdd(`<span class="no">ซื้อของไม่สมบูรณ์: ร้านหลุดระหว่างซื้อ (${P.tot.toLocaleString()} z)</span>`)}}},1000);
function drawVendSign(x,y,n){g.font='600 11px Mitr,sans-serif';const w=Math.min(150,g.measureText(n).width+20);g.fillStyle='#8a6038';g.fillRect(x-1.5,y,3,16);g.beginPath();g.roundRect?g.roundRect(x-w/2,y-18,w,20,5):g.rect(x-w/2,y-18,w,20);g.fillStyle='#fff3c8';g.fill();g.lineWidth=1.5;g.strokeStyle='#a8681a';g.stroke();g.fillStyle='#5a3a10';g.textAlign='center';g.fillText('🛒 '+n,x,y-4)}

/* ---------- card special effects ---------- */
function cardProc(m,d){const D=der(me),e=D.eb||{},T=MT[m.t];if(!T||(m.pv&&R()<.5))return;
 if(e.ls&&d>0){const h=Math.max(1,Math.round(d*e.ls/100));me.hp=Math.min(D.mhp,me.hp+h);num(me.x,me.y-64,'+'+h,'#6dff8a',.7)}
 if(e.sdr&&d>0&&me.sp<D.msp){const h=Math.max(1,Math.min(Math.round(d*e.sdr/100),Math.round(D.msp*.03)+2));me.sp=Math.min(D.msp,me.sp+h);num(me.x+14,me.y-58,'+'+h+' SP','#6ab8ff',.7)}
 const ac=(k,fx,el,nm)=>{if(!e[k]||R()*100>=e[k])return false;
  if(fx==='fball'){pushFx('fball',me.x,me.y-30,m.rx,m.ry-T.r,0);aoe(m.rx,m.ry,100,mm=>md(mm,250,'f'),320)}
  else{let dd=0;for(let i=0;i<3;i++)dd+=md(m,100,el);pushFx(fx,me.x,me.y-30,m.rx,m.ry-T.r,dd,3);dealt(m,dd)}me.shout={s:'Auto '+nm+'!!',t:now()};return true};
 ac('acF','fb','f','ศรเพลิง')||ac('acC','cb','w','ศรน้ำแข็ง')||ac('acL','lb','a','ศรสายฟ้า')||ac('acM','fball','f','Meteor')||msProc(m,e)||luswProc(m,e)}
function cardHurt(){const e=(der(me).eb)||{};if(e.acN&&R()*100<e.acN){pushFx('sg',0,0,me.x,me.y,0);me.shout={s:'Auto Frost Nova!!',t:now()};aoe(me.x,me.y,120,mm=>md(mm,150,'w'),0,()=>[1,3000])}}
function cardKill(){const D=der(me),e=D.eb||{};if(e.kh)me.hp=Math.min(D.mhp,me.hp+e.kh);if(e.ks)me.sp=Math.min(D.msp,me.sp+e.ks)}

