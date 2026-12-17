/* ===== v0.9.40 Lunar Frames (จักรกลจันทรา): emergency mech, limited summons ===== */
const LFK=['knight','strider','rig','valk'],LF_DUR=40000,LF_CD=600000,LF_MAXC=3;
const LFD={
 knight:{n:'อัศวินอีเธอร์',ic:'🛡️',rl:'ถึก · ฮีล',c:'140,230,255',hx:'#8ce6ff',u:'จบเนื้อเรื่องบทที่ 2',cost:null,
  sk:[{n:'ดาบแสง',ic:'⚔️',cd:3000,d:'ฟันกวาดข้างหน้า 450%'},{n:'โล่อีเธอร์',ic:'🛡️',cd:12000,d:'ลดดาเมจที่จักรกลรับ 50% นาน 6 วิ'},{n:'แสงฟื้นฟู',ic:'✨',cd:15000,d:'ซ่อมจักรกล 25% · ฮีลทุกคนรอบตัว'}]},
 strider:{n:'สไตรเดอร์หนัก',ic:'🪖',rl:'ดาเมจแรงสุด',c:'255,170,60',hx:'#ffb850',cost:[300,500000],
  sk:[{n:'ปืนกลหมุน',ic:'🔫',cd:2500,d:'ยิงรัว 6 นัด นัดละ 110%'},{n:'จรวด 6 ลูก',ic:'🚀',cd:9000,d:'ระเบิดวงกว้าง 600%'},{n:'ปืนใหญ่',ic:'💥',cd:14000,d:'900% · มอนมึน 2 วิ'}]},
 rig:{n:'ไททันกู้ภัย',ic:'🦺',rl:'ช่วยเหลือ',c:'255,220,120',hx:'#ffd870',cost:[300,500000],
  sk:[{n:'ก้ามเหวี่ยง',ic:'🦾',cd:4000,d:'500% · มอนมึน 1.5 วิ'},{n:'ฮีลกู้ภัย',ic:'💚',cd:14000,d:'ฮีลทุกคนรอบตัว · ล้างสถานะผิดปกติ'},{n:'คลื่นกระแทก',ic:'🌀',cd:10000,d:'กระแทกรอบตัว 350% · มึน 1 วิ'}]},
 valk:{n:'วาลคิรีเวหา',ic:'✈️',rl:'เร็ว · หลบ',c:'255,60,90',hx:'#ff5a78',cost:[500,1000000],
  sk:[{n:'ไรเฟิลเจาะเกราะ',ic:'🎯',cd:2500,d:'ยิงเดี่ยว 650%'},{n:'พุ่งเจ็ต',ic:'💨',cd:7000,d:'พุ่งไปข้างหน้า · อมตะ 1 วิ · 300% รอบจุดลง'},{n:'บินหลบ',ic:'🪽',cd:15000,d:'อมตะ 3 วิ · ยิงกระหน่ำรอบตัว 4 ชุด'}]}};
let lfMapAt='',lfHudT=0,lfWarnT=0;const lfBossUsed=new Set();
const lfDay=()=>{const d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()};
function lfS(){if(!me)return null;let S=me.lfm;if(!S||typeof S!=='object'||Array.isArray(S))S=me.lfm={c:0,d:'',own:{},cd:0};if(typeof S.own!=='object'||!S.own)S.own={};S.c=cl(+S.c||0,0,LF_MAXC);S.cd=+S.cd||0;const k=lfDay();if(S.d!==k){S.d=k;S.c=Math.min(LF_MAXC,S.c+2)}if(!S.own.knight&&(sqS().c|0)>=3)S.own.knight=1;return S}
const lfOn=()=>!!(me&&me.lfk&&!me.lfk.out);
function lfBossNear(){if(!me)return null;let b=null,bd=760;for(const m of mobs.values()){const T=MT[m.t];if(!T||!T.boss||T.minion||m.pv)continue;const d=dist(m.rx,m.ry,me.x,me.y);if(d<bd){bd=d;b=m}}return b}
function lfCrowd(){let n=0;for(const m of mobs.values())if(!m.pv&&dist(m.rx,m.ry,me.x,me.y)<260)n++;return n}
const lfHasPot=()=>me.inv.some(x=>x&&(x.id==='red'||x.id==='orange'));
function lfWhy(){const S=lfS();if(!S)return'?';if(me.dead)return'หมดสติอยู่';if(!MAP||MAP.arena)return'ใช้ในลานประลองไม่ได้';if(inTown(me.x,me.y))return'ใช้ในเมืองไม่ได้';if(me.lfk)return'กำลังขับจักรกลอยู่';
 if(S.c<1)return'แกนจันทราหมด (ได้ฟรีวันละ 2)';{const w=S.cd-Date.now();if(w>0)return`พักเครื่องอีก ${Math.ceil(w/60000)} นาที`}if(lfMapAt&&lfMapAt===MAP.id)return'แมพนี้เรียกไปแล้ว ออกจากแมพก่อน';
 const b=lfBossNear();if(b&&lfBossUsed.has(b.id))return'บอสตัวนี้เรียกไปแล้ว';const D=der(me);if(me.hp<D.mhp*.35||(b&&!lfHasPot())||lfCrowd()>=5)return'';return'ใช้ได้ตอน HP ต่ำกว่า 35% · ยาหมดตอนสู้บอส · หรือโดนรุม 5 ตัวขึ้นไป'}
function lfWhyK(k){let n=0;for(const o of others.values()){const a=o.p&&o.p.lfk;if(Array.isArray(a)&&LFK[a[0]]){n++;if(LFK[a[0]]===k)return'มีคนเรียก'+LFD[k].n+'อยู่ในแมพแล้ว'}}return n>=2?'จักรกลในแมพนี้ครบ 2 ตัวแล้ว':''}
function lfJam(){const M=me.lfk,t=now();if(!M||M.jam||M.out)return;M.jam=1;M.end=t+Math.max(1500,(M.end-t)/2);addFx('txt',me.x,me.y-140,0,0,2400,{s:'📡 บอสป่วนสัญญาณ! เวลาลดครึ่ง',c:'#ff7a6a'});sfx('equip',.8)}
function lfCall(k){if(!me||!LFD[k])return;const S=lfS();if(!S.own[k]){toast('ยังไม่ได้ปลดล็อก'+LFD[k].n);return}const w=lfWhy()||lfWhyK(k);if(w){toast(w);return}
 const t=now(),D=der(me),b=lfBossNear();S.c=Math.max(0,S.c-1);S.cd=Date.now()+LF_CD;lfMapAt=MAP.id;if(b)lfBossUsed.add(b.id);
 me.lfk={k,t0:t,end:t+LF_DUR,hp:D.mhp*3,mhp:D.mhp*3,cd:[t+1200,t+1200,t+1200],sh:0,inv:t+1400,fly:0,jam:0,aa:t+1400,php:me.hp};me.lfE=null;me.cast=null;me.pend='';me.sit=false;me.melee=0;
 if(dlgKind==='lf')closeDlg();sfx('lvl');shake=7;VFX('flash',me.x,me.y-60,0,0,500,{rgb:LFD[k].c,a:.35});VFX('ray',me.x,me.y,0,0,1200,{pal:k==='valk'?'fire':k==='strider'?'gold':k==='rig'?'gold':'ice',h:420,w:40});
 toast(`🌙 เรียก${LFD[k].n}!`);logAdd(`<span class="j">🌙 เรียกจักรกลจันทรา: ${esc(LFD[k].n)}</span>`);if(b&&bPh(b)>=3)setTimeout(lfJam,1500);lfHud(1);save()}
function lfEnd(kind){const M=me&&me.lfk;if(!M)return;const t=now(),D=der(me),S=lfS();me.lfk=null;me.lfE={kind,k:M.k,t0:t};
 me.hp=Math.min(D.mhp,Math.max(me.hp,1)+Math.round(D.mhp*.3));me.lfInv=t+(kind==='boom'?3300:1300);
 if(kind==='out'){S.c=Math.min(LF_MAXC,S.c+.5);toast('ลงจากจักรกล · ได้แกนจันทราคืน ½')}else if(kind==='boom'){shake=12;sfx('mvp');VFX('boom',me.x,me.y-50,0,0,700,{pal:'fire',r:110,n:30});SHK(me.x,me.y,8,0);toast('💥 จักรกลพัง! ดีดตัวฉุกเฉิน · อมตะ 2 วิ');
  for(const m of mobs.values())if(!m.pv&&!MT[m.t].boss&&dist(m.rx,m.ry,me.x,me.y)<150){m.st=now()+1200}}else{sfx('lvl',.6);toast('⏳ จักรกลกลับคืนสู่จันทรา')}
 lfHud(1);save()}
function lfDmg(m,pct){let d=pd(m,pct);if(MT[m.t].wb)d=Math.max(1,Math.round(d*.5));return d}
function lfHit(m,pct,stn){if(!m||m.pv||!mobs.has(m.id))return 0;const d=lfDmg(m,pct);pushFx('n',0,0,m.rx,m.ry-MT[m.t].r,d,0);dealt(m,d,0,stn?now()+stn:0,0);return d}
function lfArea(x,y,r,pct,stn){aoe(x,y,r,m=>m.pv?0:lfDmg(m,pct),0,stn?(()=>[now()+stn,0]):null)}
function lfTgt(){let m=me.at?mobs.get(me.at):null;if(m&&(m.pv||dist(m.rx,m.ry,me.x,me.y)>460))m=null;if(!m)m=nearestMob(460);if(m&&m.pv)m=null;if(m){me.at=m.id;me.f=m.rx<me.x?-1:1}return m}
function lfSk(i){const M=me&&me.lfk;if(!M||me.dead)return;const t=now();if(t<M.cd[i])return;const k=M.k,SK=LFD[k].sk[i],need=(k==='strider')||(k==='rig'&&i===0)||(k==='valk'&&i===0);const m=lfTgt();if(need&&!m){toast('ไม่มีมอนสเตอร์ใกล้ ๆ');return}
 M.cd[i]=t+SK.cd;M.act={i,t0:t};const x=me.x,y=me.y,f=me.f||1,mx=m?m.rx:x+f*80,my=m?m.ry-MT[m.t].r:y-40;
 switch(k+i){
  case'knight0':VFX('slash',x+f*28,y-48,0,0,420,{pal:'gold',r:72,a0:-1.3,a1:1.2,rot:f<0?Math.PI:0,w:18});lfArea(x+f*55,y-10,100,450);sfx('crit',.6);break;
  case'knight1':M.sh=t+6000;VFX('circle',x,y,0,0,900,{r:64,rgb:'140,230,255'});addFx('txt',x,y-130,0,0,1500,{s:'🛡️ โล่อีเธอร์',c:'#bff4ff'});break;
  case'knight2':M.hp=Math.min(M.mhp,M.hp+M.mhp*.25);party('heal',Math.min(9999,Math.round(der(me).mhp*.2)),0);VFX('ray',x,y,0,0,900,{pal:'ice',h:320,w:34});break;
  case'strider0':for(let n=0;n<6;n++){VFX('trail',x+f*46,y-46,mx+(R()-.5)*10,my+(R()-.5)*10,160,{t0:t+n*90,pal:'gold',r:3,tl:.5});setTimeout(()=>{if(me&&me.lfk)lfHit(m,110)},n*90+140)}sfx('crit',.4);break;
  case'strider1':for(let n=0;n<6;n++){const ax=mx+(R()-.5)*90,ay=my+20+(R()-.5)*50;VFX('trail',x-20,y-92,ax,ay,520,{t0:t+n*70,pal:'fire',r:6,arc:90});VFX('boom',ax,ay,0,0,420,{t0:t+n*70+520,pal:'fire',r:40,n:10,nosmoke:1})}setTimeout(()=>{if(me&&me.lfk)lfArea(mx,my+20,120,600)},640);SHK(mx,my,5,600);break;
  case'strider2':VFX('trail',x+f*30,y-86,mx,my,260,{pal:'fire',r:10});VFX('boom',mx,my,0,0,560,{t0:t+260,pal:'fire',r:70,n:18});SHK(mx,my,7,260);setTimeout(()=>{if(me&&me.lfk)lfHit(m,900,2000)},280);break;
  case'rig0':VFX('boom',mx,my,0,0,380,{pal:'gold',r:34,n:10,nosmoke:1});SHK(mx,my,5,0);lfHit(m,500,1500);break;
  case'rig1':party('heal',Math.min(9999,Math.round(der(me).mhp*.3)),0);M.hp=Math.min(M.mhp,M.hp+M.mhp*.15);if(me.sts)for(const q in me.sts)me.sts[q]=0;VFX('ray',x,y,0,0,900,{pal:'gold',h:300,w:40});addFx('txt',x,y-130,0,0,1500,{s:'💚 ล้างสถานะ',c:'#bfffd0'});break;
  case'rig2':VFX('boom',x,y,0,0,560,{pal:'gold',r:140,n:24});SHK(x,y,8,0);lfArea(x,y,150,350,1000);break;
  case'valk0':VFX('trail',x+f*40,y-62,mx,my,180,{pal:'fire',r:4,tl:.7});VFX('flash',mx,my,0,0,160,{rgb:'255,80,90',a:.12});lfHit(m,650);break;
  case'valk1':{const tx=cl(m?m.rx-f*44:x+f*170,40,WS-40),ty=m?m.ry:y;VFX('trail',x,y-40,tx,ty-40,240,{pal:'void',r:12,tl:.9});me.x=tx;me.y=ty;me.tx=tx;me.ty=ty;M.inv=Math.max(M.inv,t+1000);setTimeout(()=>{if(me&&me.lfk){VFX('boom',me.x,me.y-20,0,0,420,{pal:'void',r:60,n:14,nosmoke:1});lfArea(me.x,me.y,110,300)}},240);break}
  case'valk2':M.inv=Math.max(M.inv,t+3000);M.fly=t+3000;for(let n=0;n<4;n++)setTimeout(()=>{if(!me||!me.lfk)return;for(let j=0;j<5;j++){const a=R()*6.28,r=40+R()*150;VFX('trail',me.x,me.y-110,me.x+Math.cos(a)*r,me.y+Math.sin(a)*r*.5,220,{pal:'fire',r:3})}lfArea(me.x,me.y,210,200)},300+n*700);break}
 lfHud(1)}
function lfHurt(d){const M=me.lfk,t=now();if(t<M.inv){num(me.x,me.y-100,'Miss','#cfe0ff',.8);return}if(t<M.sh)d=Math.max(1,Math.round(d*.5));M.hp-=d;num(me.x,me.y-100,'-'+d,'#ffb070',.9);if(M.hp<=0)lfEnd('boom')}
function lfAuto(t){const M=me.lfk;if(t<M.aa||!me.at)return;const m=mobs.get(me.at);if(!m||m.pv||dist(m.rx,m.ry,me.x,me.y)>340)return;M.aa=t+800;const f=me.f=m.rx<me.x?-1:1,my=m.ry-MT[m.t].r,k=M.k;
 if(k==='knight')VFX('slash',m.rx,my,0,0,300,{pal:'gold',r:34,a0:-1,a1:1,rot:f<0?Math.PI:0,w:10});else VFX('trail',me.x+f*40,me.y-(k==='valk'?62:k==='rig'?60:48),m.rx,my,150,{pal:k==='valk'?'fire':k==='rig'?'ice':'gold',r:3});lfHit(m,160)}
function lfTick(t){if(!me)return;if(lfMapAt&&MAP&&MAP.id!==lfMapAt)lfMapAt='';const M=me.lfk;
 if(M){if(me.dead){me.lfk=null;lfHud(1);return}if(me.hp<M.php){M.hp-=M.php-me.hp;me.hp=M.php}else M.php=me.hp;
  if(M.hp<=0){lfEnd('boom');return}if(t>=M.end){lfEnd('time');return}if(!M.jam){const b=lfBossNear();if(b&&bPh(b)>=3)lfJam()}lfAuto(t)}
 if(t-lfHudT>250)lfHud()}
/* ---- HUD ---- */
function lfHudMk(){if(document.getElementById('lfBtn'))return;const h=document.getElementById('hud');if(!h)return;
 h.insertAdjacentHTML('beforeend',`<button id="lfBtn" hidden style="position:fixed;right:10px;bottom:calc(env(safe-area-inset-bottom) + 132px);z-index:6;width:54px;height:54px;border-radius:50%;border:2px solid rgba(255,230,160,.55);background:radial-gradient(circle at 35% 30%,#3a3470,#14122a);color:#fff;font-size:24px;padding:0;box-shadow:0 2px 10px rgba(0,0,0,.45)">🌙<small id="lfC" style="position:absolute;right:-4px;top:-4px;background:#ffd25a;color:#3a2a00;border-radius:10px;font:800 11px sans-serif;padding:1px 5px">0</small></button>
<div id="lfPan" hidden style="position:fixed;left:50%;transform:translateX(-50%);bottom:calc(env(safe-area-inset-bottom) + 86px);z-index:6;display:flex;flex-direction:column;align-items:center;gap:5px;pointer-events:none"><div style="width:230px;background:rgba(10,14,30,.75);border:1px solid rgba(255,230,160,.4);border-radius:10px;padding:4px 8px;color:#fff;font:700 12px sans-serif"><div style="display:flex;justify-content:space-between"><span id="lfN"></span><span id="lfT"></span></div><div style="height:7px;background:#2a2030;border-radius:4px;margin-top:3px;overflow:hidden"><div id="lfH" style="height:100%;width:100%;background:linear-gradient(90deg,#ff8a50,#ffd25a)"></div></div></div><div style="display:flex;gap:6px;pointer-events:auto">${[0,1,2].map(i=>`<button data-lfs="${i}" style="position:relative;width:60px;height:56px;border-radius:12px;border:2px solid rgba(255,230,160,.5);background:linear-gradient(#2a2850,#141228);color:#fff;font-size:20px;padding:0;overflow:hidden"><span></span><small style="display:block;font:700 9.5px sans-serif;margin-top:1px"></small><b style="position:absolute;inset:0;display:none;align-items:center;justify-content:center;background:rgba(0,0,0,.6);font:800 16px sans-serif"></b></button>`).join('')}<button id="lfX" style="width:50px;height:56px;border-radius:12px;border:2px solid rgba(255,140,120,.6);background:linear-gradient(#4a2030,#20101a);color:#fff;font:800 11px sans-serif;padding:0">🚪<br>ลง</button></div></div>`);
 const B=document.getElementById('lfBtn');B.onclick=()=>lfUI();for(const b of document.querySelectorAll('[data-lfs]'))b.onclick=()=>lfSk(+b.dataset.lfs);document.getElementById('lfX').onclick=()=>{if(me&&me.lfk)lfEnd('out')}}
function lfHud(force){lfHudT=now();lfHudMk();const B=document.getElementById('lfBtn'),P=document.getElementById('lfPan');if(!B||!P)return;
 const vis=!!(me&&MAP&&!MAP.arena&&me.lv>=30);const M=me&&me.lfk;B.hidden=!vis||!!M;P.hidden=!M;if(!me)return;
 if(vis&&!M){const S=lfS(),ok=!lfWhy()&&Object.values(S.own).some(Boolean);document.getElementById('lfC').textContent=(S.c%1?S.c.toFixed(1):S.c);B.style.boxShadow=ok?`0 0 ${12+6*Math.sin(now()/200)}px rgba(255,220,120,.95)`:'0 2px 10px rgba(0,0,0,.45)';B.style.opacity=ok?1:.72}
 if(M){const t=now(),D=LFD[M.k];document.getElementById('lfN').textContent=D.ic+' '+D.n;document.getElementById('lfT').textContent='⏱ '+Math.max(0,Math.ceil((M.end-t)/1000))+' วิ';document.getElementById('lfH').style.width=cl(M.hp/M.mhp*100,0,100)+'%';
  document.querySelectorAll('[data-lfs]').forEach(b=>{const i=+b.dataset.lfs,s=D.sk[i],w=M.cd[i]-t;b.children[0].textContent=s.ic;b.children[1].textContent=s.n;const o=b.children[2];if(w>0){o.style.display='flex';o.textContent=Math.ceil(w/1000)}else o.style.display='none'})}}
/* ---- dialog ---- */
function lfUI(msg){if(!me)return;const S=lfS(),why=lfWhy(),ac=invCount('acoin');
 const card=k=>{const D=LFD[k],own=!!S.own[k],w=own?(why||lfWhyK(k)):'';let btn;
  if(own)btn=`<button class="big" data-lfc="${k}" ${w?'disabled':''} style="min-height:34px;font-size:13px">${w?'ยังเรียกไม่ได้':'🌙 เรียกเลย'}</button>`;
  else if(D.cost)btn=`<button class="big" data-lfu="${k}" ${ac>=D.cost[0]&&me.z>=D.cost[1]?'':'disabled'} style="min-height:34px;font-size:12px">ปลดล็อก 🪙${D.cost[0]} + ${D.cost[1].toLocaleString()}z</button>`;
  else btn=`<small style="color:#a06a00">🔒 ${D.u}</small>`;
  return`<div style="display:flex;gap:8px;align-items:center;background:#fff;border:1px solid #dfe6f5;border-radius:12px;padding:6px;margin:6px 0"><canvas data-lft="${k}" width="140" height="150" style="width:70px;height:75px;background:radial-gradient(#2a2438,#0c0b14);border-radius:10px;flex:none"></canvas><div style="flex:1;min-width:0"><b>${D.ic} ${D.n}</b> <small style="color:#6a7590">${D.rl}</small><div style="font-size:11.5px;color:#4a5570;line-height:1.35;margin:2px 0">${D.sk.map(s=>`${s.ic} ${s.n}: ${s.d}`).join('<br>')}</div>${btn}</div></div>`};
 const buy=S.c<LF_MAXC?`<button class="big" data-lfb="1" ${ac>=80?'':'disabled'} style="min-height:32px;font-size:12px;margin-top:4px">ซื้อแกนจันทรา 1 อัน · 🪙80</button>`:'';
 const gm=me.gm?`<div style="margin-top:6px"><button data-lfg="1" style="font-size:11px">GM: +3 แกน · ปลดล็อกทั้งหมด · ล้างเวลารอ</button></div>`:'';
 openDlg('🌙 จักรกลจันทรา',`${msg?`<p style="color:#1a7a3a;font-weight:700">${esc(msg)}</p>`:''}<div style="background:linear-gradient(135deg,#2a2450,#141230);color:#fff;border-radius:12px;padding:8px 10px;font-size:12.5px;line-height:1.5"><b style="font-size:15px">แกนจันทรา ${S.c%1?S.c.toFixed(1):S.c} / ${LF_MAXC}</b> <small>(ฟรีวันละ 2)</small><br>${why?'❌ '+esc(why):'✅ เรียกได้ตอนนี้!'}</div>${buy}
 ${LFK.map(card).join('')}<details style="font-size:11.5px;color:#4a5570"><summary>เงื่อนไขการเรียก</summary>• ใช้ได้ตอน HP ต่ำกว่า 35% · ยาหมดตอนสู้บอส · หรือโดนรุม 5 ตัวขึ้นไป<br>• 1 แมพเรียกได้ 1 ครั้ง (ออกจากแมพก่อนถึงเรียกใหม่ได้) · บอส 1 ตัวเรียกได้ 1 ครั้ง<br>• พักเครื่อง 10 นาทีหลังเรียก · ในแมพมีจักรกลได้ไม่เกิน 2 ตัว และห้ามตัวซ้ำ<br>• อยู่ได้ 40 วิ · HP จักรกล = 3 เท่าของผู้เล่น · ใช้ยา สกิลตัวเอง เก็บของ และวาร์ปไม่ได้<br>• ลงเองได้แกนคืน ½ · จบแล้วได้ HP คืน 30% · พังแล้วอมตะ 2 วิ<br>• บอสเฟส 3 ป่วนสัญญาณ เวลาลดครึ่ง · ดาเมจใส่บอสโลก 50% · ใช้ในเมืองและลานประลองไม่ได้<br>• แกนเพิ่ม: ภารกิจประจำสัปดาห์ · ล้มบอสโลก</details>${gm}`,null,'lf');
 for(const c of document.querySelectorAll('[data-lft]')){const pg=g;try{g=c.getContext('2d');g.save();g.translate(70,142);g.scale(1.25,1.25);g.lineJoin='round';RBF[c.dataset.lft](1300)}catch(e){}finally{g.restore();g=pg}}
 for(const b of document.querySelectorAll('[data-lfc]'))b.onclick=()=>lfCall(b.dataset.lfc);
 for(const b of document.querySelectorAll('[data-lfu]'))b.onclick=()=>{const k=b.dataset.lfu,D=LFD[k];if(S.own[k]||!D.cost)return;const x=me.inv.find(y=>y.id==='acoin');if(!x||invCount('acoin')<D.cost[0]||me.z<D.cost[1])return;delItem(x,D.cost[0]);me.z-=D.cost[1];S.own[k]=1;sfx('mvp');save(true);lfUI('ปลดล็อก '+D.n+' แล้ว!')};
 for(const b of document.querySelectorAll('[data-lfb]'))b.onclick=()=>{const x=me.inv.find(y=>y.id==='acoin');if(!x||invCount('acoin')<80||S.c>=LF_MAXC)return;delItem(x,80);S.c=Math.min(LF_MAXC,S.c+1);sfx('equip');save(true);lfUI('ได้แกนจันทรา +1')};
 for(const b of document.querySelectorAll('[data-lfg]'))b.onclick=()=>{S.c=LF_MAXC;S.cd=0;lfMapAt='';lfBossUsed.clear();for(const k of LFK)S.own[k]=1;lfUI('GM: พร้อมใช้')}}
function lfGain(n,why){const S=lfS();if(!S)return;const b=S.c;S.c=Math.min(LF_MAXC,S.c+n);if(S.c>b)logAdd(`<span class="j">🌙 ได้แกนจันทรา +${S.c-b} (${esc(why)})</span>`)}
/* ---- drawing (me + others) ---- */
function lfNet(o,p,t){const a=p.lfk;if(Array.isArray(a)&&LFK[a[0]]){const k=LFK[a[0]];if(!o._lfk||o._lfk.k!==k)o._lfk={k,t0:t-(+a[1]||0)};o._lfk.end=t+(+a[2]||0);o._lfk.hpP=cl(+a[3]||0,0,100);o._lfk.fly=a[4]?t+500:0;o._lfk.sh=a[5]?t+500:0}else o._lfk=null;
 const e=p.lfe;if(Array.isArray(e)&&LFK[e[1]]&&['time','boom','out'][e[0]]){const kind=['time','boom','out'][e[0]];if(!o._lfe||o._lfe.kind!==kind||Math.abs(o._lfe.t0-(t-(+e[2]||0)))>1500)o._lfe={kind,k:LFK[e[1]],t0:t-(+e[2]||0)}}else if(o._lfe&&t-o._lfe.t0>2000)o._lfe=null;return o}
const lfOut=()=>{const t=now(),M=me.lfk,E=me.lfE;return[M?[LFK.indexOf(M.k),(t-M.t0)|0,Math.max(0,M.end-t)|0,Math.round(cl(M.hp/M.mhp*100,0,100)),M.fly>t?1:0,M.sh>t?1:0]:0,E&&t-E.t0<1800?[['time','boom','out'].indexOf(E.kind),LFK.indexOf(E.k),(t-E.t0)|0]:0]};
function lfStar(x,y,r,c){g.beginPath();for(let i=0;i<8;i++){const q=i*Math.PI/4,rr=i%2?r*.28:r;g.lineTo(x+Math.cos(q)*rr,y+Math.sin(q)*rr)}g.closePath();g.fillStyle=c;g.fill()}
function lfSide(k,o,t,f){g.save();g.scale(f,1);LFS[k](t);g.restore()}
function lfDraw(c,o,t){const M=o.lfk;
 if(M&&LFS[M.k]){const a=t-M.t0,C=LFD[M.k].c,f=(o.f||1)<0?-1:1;
  if(a<1500){const u=a/1500;g.save();if(a<250){g.globalAlpha=a/250;g.translate(0,-(1-a/250)*60)}const ag=a<900?1:Math.max(0,1-(a-900)/600);g.save();g.globalAlpha*=ag;RBA.back(M.k,t);g.restore();if(a<1050)RBF[M.k](t);else{g.globalAlpha*=Math.min(1,(a-1050)/200);lfSide(M.k,o,t,f)}g.save();g.globalAlpha*=ag;RBA.front(M.k,t);g.restore();g.restore()}
  else{const fy=M.fly>t?-18:0,bob=o.mv?Math.abs(Math.sin(t/140))*-2:0;g.save();g.translate(0,fy+bob);lfSide(M.k,o,t,f);g.restore();
   if(M.sh>t){g.strokeStyle=`rgba(140,230,255,${.5+.25*Math.sin(t/120)})`;g.lineWidth=2;g.fillStyle='rgba(140,230,255,.1)';g.beginPath();g.ellipse(0,-50,40,58,0,0,7);g.fill();g.stroke()}
   if(GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(0,-62+fy,16+4*Math.sin(t/220),C,.45);g.restore()}}
  const left=M.end-t,hp=M.hpP!=null?M.hpP/100:cl(M.hp/M.mhp,0,1);g.fillStyle='rgba(0,0,0,.55)';g.fillRect(-26,-124,52,5);g.fillStyle=hp>.35?'#ffc850':'#ff5a40';g.fillRect(-25.5,-123.5,51*hp,4);
  if(left<5000&&left>0){const n=Math.ceil(left/1000),p=(left%1000)/1000;g.save();g.font='800 26px sans-serif';g.textAlign='center';g.globalAlpha=.6+.4*p;g.lineWidth=4;g.strokeStyle='rgba(0,0,0,.7)';g.strokeText(n,0,-132);g.fillStyle=`rgb(${C})`;g.fillText(n,0,-132);g.restore();if(GFX>0&&Math.floor(t/120)%2){g.save();g.globalCompositeOperation='lighter';cGlow(0,-62,34,C,.6);g.restore()}}
  return true}
 const E=o.lfe;if(!E||!LFS[E.k])return false;const a=t-E.t0,C=LFD[E.k].c,f=(o.f||1)<0?-1:1;
 if(E.kind==='time'){const v=a/1500;if(v>=1)return false;if(v<.6){const cy=-(v/.6)*112;g.save();g.beginPath();g.rect(-80,-200,160,200+cy);g.clip();lfSide(E.k,o,t,f);g.restore();g.save();g.globalCompositeOperation='lighter';for(let i=0;i<14;i++){const r1=Math.sin(i*91.7+Math.floor(t/60))*.5+.5,r2=Math.sin(i*13.1)*.5+.5;lfStar((r2-.5)*60,cy-r1*30,1.5+r2*2.5,`rgba(${i%3?C:'255,240,200'},${.9*r1})`)}cGlow(0,cy,40,C,.4);g.restore();g.translate(0,-45*(1-v/.6));g.globalAlpha*=Math.min(1,v*2.2)}
  else{const w=(v-.6)/.4;g.save();g.globalAlpha*=1-w;g.globalCompositeOperation='lighter';cGlow(0,-72,22,'255,230,160',.7);g.beginPath();g.arc(0,-76,7,0,7);g.arc(2.6,-78,6,0,7,true);g.fillStyle='rgba(255,240,200,.9)';g.fill('evenodd');g.restore()}return false}
 if(E.kind==='boom'){const v=a/1300;if(v<.35&&GFX>0){g.save();g.globalCompositeOperation='lighter';cGlow(0,-50,40+v*300,'255,170,60',.8*(1-v/.35));g.restore()}if(v<.9){for(let i=0;i<10;i++){const an=i*.63+1.3,sp=60+i%4*25,tt=v*1.3,px=Math.cos(an)*sp*tt,py=-50+Math.sin(an)*sp*tt*.6-60*tt+160*tt*tt;if(py>4)continue;g.save();g.globalAlpha*=Math.max(0,1-v);g.translate(px,py);g.rotate(tt*6*(i%2?1:-1));g.fillStyle=i%3?'#4a505c':`rgb(${C})`;g.strokeStyle='#14161a';g.lineWidth=1;g.fillRect(-4,-2.5,8,5);g.strokeRect(-4,-2.5,8,5);g.restore()}}
  if(v<1){const jt=Math.min(1,v/.55);g.translate(0,-80*Math.sin(jt*Math.PI)*(1-jt*.2));if(v>.55&&Math.floor(t/90)%2)g.globalAlpha*=.4}return false}
 if(E.kind==='out'){const v=a/1100;if(v>=1)return false;g.save();g.globalAlpha*=v<.4?1:Math.max(0,1-(v-.4)/.6);g.translate(0,Math.min(v,.4)*20);lfSide(E.k,o,t,f);if(GFX>0){g.globalCompositeOperation='lighter';cGlow(f*8,-72,26,C,.7*(v<.4?v/.4:1));for(let i=0;i<10;i++){const L=(v*1.3+i*.1)%1;lfStar(Math.sin(i*7.3)*40,-20-L*90,1.5+i%3,`rgba(${C},${1-L})`)}}g.restore();
  if(v<.75){const jt=Math.min(1,Math.max(0,(v-.15)/.6));g.translate(f*12*(1-jt),-70*(1-jt)-26*Math.sin(jt*Math.PI))}return false}
 return false}
