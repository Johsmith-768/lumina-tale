
/* ---------- v0.9.12–13 boss framework: shaped telegraphs (circle / line / ring), 3 phases, stagger window, stone armor, big HP bar ----------
   host decides moves with bossEvent(kind,x,y,r,delay,bt,angle,len,mobId); everyone draws the warning and takes their own damage.
   shapes live in "ground space" (y / .42) so what you see on the ground is exactly what hits you. */
const BZK={stomp:{s:'c',m:2.2,c:'235,150,60'},rock:{s:'c',m:1.6,c:'235,120,50'},quake:{s:'r',m:2,c:'245,135,40'},
 sball:{s:'l',m:1.8,c:'140,205,255'},blizz:{s:'c',m:.8,c:'190,232,255',slow:1},roll:{s:'l',m:2.4,c:'110,180,255'},
 sweep:{s:'k',m:2,c:'190,120,255'},bspike:{s:'l',m:1.7,c:'205,190,255'},thrust:{s:'l',m:2.3,c:'120,190,255'},rslash:{s:'r',m:2.1,c:'150,200,255'},
 pillar:{s:'l',m:1.8,c:'150,225,255',frz:1},wave:{s:'c',m:1.5,c:'170,225,255'},waver:{s:'r',m:1.5,c:'170,225,255'}};
const BST=new Map(),bfx=[],bfq=[],bSeen=new Set();let bHudT=0,bHudEl=null,bBanEl=null,bBanT=0;
MT[XBT].bk='snow';for(const[d,lv,k]of[['golem',25,'golem'],['sking',42,'skel'],['fknight',60,'knight'],['squeen',65,'queen']]){const gi=MT.findIndex(x=>x.d===d&&x.boss&&x.lv===lv);if(gi>=0)MT[gi].bk=k}
const BCORE=MT.length;MT.push({n:'แกนหินเรือง',lv:25,hp:900,atk:1,exp:0,jx:0,sp:0,ag:0,d:'gcore',r:22,h:52,minion:1,core:1,el:'e',sz:'s',rc:'formless',dr:[],bmin:1});
const BPILE=MT.length;MT.push({n:'กองกระดูกราชา',lv:42,hp:4000,atk:1,exp:0,jx:0,sp:0,ag:0,d:'bpile',r:26,h:40,minion:1,core:1,el:'u',sz:'m',rc:'undead',dr:[],bmin:1});
const BSKM=MT.length;MT.push(Object.assign({},MT[Math.max(0,MT.findIndex(x=>x.d==='skel'))],{minion:1,bmin:1,dr:[],mvp:null}));
const BSNM=MT.length;MT.push(Object.assign({},MT[Math.max(0,MT.findIndex(x=>x.d==='snowsp'))],{minion:1,bmin:1,dr:[],mvp:null}));
let bMvT=0,bMvX=0,bMvY=0;
function bReset(){BST.clear();bfx.length=0;bfq.length=0;bSeen.clear()}
const bPh=m=>{const f=m.hp/mxh(m);return f>.6?1:f>.3?2:3};
const bAng=(m,v)=>Math.atan2((v.y-m.y)/.42,v.x-m.x);
function bStag(m,d){bossEvent('stag',m.x,m.y,0,d,m.t,0,0,m.id)}
function bLater(m,d,fn){(m.bq||(m.bq=[])).push({at:now()+d,fn})}
/* ---- host: pick moves ---- */
function bAI(m,T,t,pl){const ph=bPh(m);if(!m.bp){m.bp=1;m.bc={a:t+2500,b:t+4500,c:t+8000}}
 if(m.bq&&m.bq.length)for(let i=m.bq.length-1;i>=0;i--)if(t>=m.bq[i].at){const q=m.bq.splice(i,1)[0];try{q.fn()}catch(e){}}
 if(ph>m.bp){for(let p=m.bp+1;p<=ph;p++){bossEvent('ph',m.x,m.y,p,0,m.t,0,0,m.id);bPhase(m,T,p,t)}m.bp=ph}
 if(T.bk==='golem'&&m.core&&!mobs.has(m.core)){m.core=0;bossEvent('arm',m.x,m.y,0,0,m.t,0,0,m.id);bStag(m,3500)}
 if(m.rezU)return;
 const S=BST.get(m.id);if((S&&S.stag>t)||m.chg)return;
 const k=ph>=3?.65:1,near=pl.filter(a=>dist(a.x,a.y,m.x,m.y)<650&&!a.hid);if(!near.length)return;const pick=()=>near[Math.floor(R()*near.length)],v=pick();
 if(T.bk==='golem'){
  if(t>m.bc.a){m.bc.a=t+7000*k;bossEvent('stomp',m.x,m.y,170,1500,m.t,0,0,m.id);if(ph>=3){bLater(m,1600,()=>bossEvent('quake',m.x,m.y,165,1300,m.t,0,340,m.id));bLater(m,2950,()=>bStag(m,1800))}}
  if(t>m.bc.b){m.bc.b=t+4800*k;bossEvent('rock',v.x,v.y,80,1400,m.t,0,0,m.id);if(ph>=2){const w=pick();bossEvent('rock',w.x+(R()-.5)*140,w.y+(R()-.5)*60,80,1650,m.t,0,0,m.id)}}}
 else if(T.bk==='snow'){
  if(t>m.bc.a){m.bc.a=t+6000*k;const a=bAng(m,v),n=ph>=3?3:1;for(let i=0;i<n;i++)bossEvent('sball',m.x,m.y,46,1300,m.t,a+(i-(n-1)/2)*.42,560,m.id)}
  if(t>m.bc.c){m.bc.c=t+15000*k;bossEvent('blizz',m.x,m.y,270,1800,m.t,0,0,m.id)}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+11000*k;const a=bAng(m,v),L=Math.min(560,Math.hypot(v.x-m.x,(v.y-m.y)/.42))+90;bossEvent('roll',m.x,m.y,70,1400,m.t,a,L,m.id);
   bCharge(m,t+1400,a,L,1050,2500)}}
 else if(T.bk==='skel'){
  if(t>m.bc.a){m.bc.a=t+6000*k;const a=bAng(m,v);bossEvent('sweep',m.x,m.y,55,1200,m.t,a,240,m.id);if(ph>=3)bLater(m,1300,()=>bossEvent('sweep',m.x,m.y,55,900,m.t,a+Math.PI,240,m.id))}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+7000*k;const a=bAng(m,v);bossEvent('bspike',m.x,m.y,40,1300,m.t,a,500,m.id)}
  if(t>m.bc.c){m.bc.c=t+16000*k;for(let i=0;i<2;i++){const a=R()*6.283;spawnMob(BSKM,cl(m.x+Math.cos(a)*130,60,WS-60),cl(m.y+Math.sin(a)*60,60,WS-60),-2)}}}
 else if(T.bk==='knight'){
  if(t>m.bc.a){m.bc.a=t+8000*k;const a=bAng(m,v),L=Math.min(520,Math.hypot(v.x-m.x,(v.y-m.y)/.42))+70;bossEvent('thrust',m.x,m.y,45,1200,m.t,a,L,m.id);bCharge(m,t+1200,a,L,1300,ph>=3?0:1300);
   if(ph>=3)bLater(m,2300,()=>{const w=pick(),b=bAng(m,w),L2=Math.min(520,Math.hypot(w.x-m.x,(w.y-m.y)/.42))+70;bossEvent('thrust',m.x,m.y,45,1000,m.t,b,L2,m.id);bCharge(m,now()+1000,b,L2,1300,1500)})}
  if(t>m.bc.c){m.bc.c=t+14000*k;bossEvent('refl',m.x,m.y,0,3000,m.t,0,0,m.id)}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+9000*k;bossEvent('rslash',m.x,m.y,80,1500,m.t,0,300,m.id)}}
 else if(T.bk==='queen'){
  if(t>m.bc.a){m.bc.a=t+6000*k;const a=bAng(m,v),n=ph>=3?3:1;for(let i=0;i<n;i++)bossEvent('pillar',m.x,m.y,38,1300,m.t,a+(i-(n-1)/2)*.5,600,m.id)}
  if(t>m.bc.c){m.bc.c=t+9000*k;bossEvent('chill',m.x,m.y,0,1600,m.t,0,0,m.id)}
  if(ph>=2&&t>m.bc.b){m.bc.b=t+14000*k;bossEvent('wave',m.x,m.y,120,1500,m.t,0,0,m.id);bLater(m,600,()=>bossEvent('waver',m.x,m.y,120,1500,m.t,0,240,m.id));bLater(m,1200,()=>bossEvent('waver',m.x,m.y,240,1500,m.t,0,360,m.id))}}}
function bCharge(m,at,a,L,sp,stag){m.chg={at,x:cl(m.x+Math.cos(a)*L,60,WS-60),y:cl(m.y+Math.sin(a)*L*.42,60,WS-60),sp,stag}}
/* Skeleton King: the first lethal hit leaves him at 1 HP for 8 s next to a bone pile; smash it → he dies for real, else he rises with 35% HP */
function bRez(m){const T=MT[m.t];if(T.bk!=='skel'||!isHost())return false;if(m.rezU){m.hp=1;return true}if(m.rez)return false;
 m.rez=1;m.hp=1;m.rezU=now()+8000;const s=R()<.5?-1:1,c=spawnMob(BPILE,cl(m.x+s*110,60,WS-60),m.y+30,-2);m.pile=c.id;bossEvent('rez',m.x,m.y,1,8000,m.t,0,0,m.id);return true}
function bPhase(m,T,p,t){if(T.bk==='knight'||T.bk==='queen'){const mn=T.mn!=null?T.mn:20;for(let i=0;i<3;i++){const a=i*2.09;spawnMob(mn,m.x+Math.cos(a)*130,m.y+Math.sin(a)*70,-2)}sys(`${T.n} เรียก${MT[mn].n}มาช่วย!`);if(p===3)m.bc.a=t+1500;return}
 if(T.bk==='golem'){if(p===2){bossEvent('arm',m.x,m.y,1,14000,m.t,0,0,m.id);const s=R()<.5?-1:1,c=spawnMob(BCORE,cl(m.x+s*130,60,WS-60),m.y+36,-2);m.core=c.id;
   bLater(m,14000,()=>{const c=m.core;m.core=0;if(c&&mobs.has(c))mobs.delete(c)})}else m.bc.a=t+1800}
 else if(T.bk==='snow'){for(let i=0;i<3;i++){const a=i*2.09+R();spawnMob(BSNM,cl(m.x+Math.cos(a)*150,60,WS-60),cl(m.y+Math.sin(a)*70,60,WS-60),-2)}m.bc.b=t+2500}}
function bMove(m,T,t,gx,gy,sp){if(m.rezU){if(!mobs.has(m.pile)){m.rezU=0;m.pile=0;bossEvent('rez',m.x,m.y,0,0,m.t,0,0,m.id);m.hp=0;killMob(m)}
  else if(t>m.rezU){m.rezU=0;const c=m.pile;m.pile=0;mobs.delete(c);m.hp=Math.round(mxh(m)*.35);bossEvent('rez',m.x,m.y,2,0,m.t,0,0,m.id)}return[m.x,m.y,0]}
 if(m.chg){if(t<m.chg.at)return[m.x,m.y,0];if(dist(m.x,m.y,m.chg.x,m.chg.y)<16){const st=m.chg.stag;m.chg=null;if(st)bStag(m,st);return[m.x,m.y,0]}return[m.chg.x,m.chg.y,m.chg.sp||1050]}
 const S=BST.get(m.id);if(S&&S.stag>t)return[m.x,m.y,0];return[gx,gy,bPh(m)>=3?sp*1.3:sp]}
/* ---- everyone: control events (stagger / armor / phase) ---- */
function bCtl(e){const k=String(e[1]);if(k!=='stag'&&k!=='arm'&&k!=='ph'&&k!=='refl'&&k!=='rez'&&k!=='chill')return false;const mid=+e[9]||0,T=MT[e[6]];if(!mid||!T)return true;const t=now(),S=BST.get(mid)||{};BST.set(mid,S);const d=cl(+e[5]||0,0,20000);
 if(k==='stag'){S.stag=t+d;bTxtAt(mid,'💫 เปิดช่อง! ดาเมจ +50%','#ffe066');sfx('buff')}
 else if(k==='arm'){if(d>0){S.arm=t+d;bTxtAt(mid,'🛡 เกราะหิน! ทำลายแกนหินเรือง','#e8d6b0')}else if(S.arm>t){S.arm=0;bTxtAt(mid,'เกราะแตก!','#ffd27a');sfxAt('hit',+e[2],+e[3],1)}}
 else if(k==='refl'){S.refl=t+d;bTxtAt(mid,'🛡 โล่สะท้อน! หยุดตี','#9fd8ff');sfx('buff')}
 else if(k==='chill'){S.chill=t+d;if(me&&dist(me.x,me.y,+e[2],+e[3])<800)addFx('txt',me.x,me.y-110,0,0,1500,{s:'❄ ขยับตัว! อย่ายืนนิ่ง',c:'#bfe8ff'})}
 else if(k==='rez'){const v=+e[4]|0;if(v===1){S.rez=t+d;bTxtAt(mid,'💀 ทุบกองกระดูกก่อนมันฟื้น!','#d6c8ff');sfx('drum')}else{S.rez=0;if(v===2){bTxtAt(mid,'ฟื้นคืนชีพ!','#ff8a8a');const m=mobs.get(mid);if(m)VFX('motes',m.rx,m.ry,0,0,1200,{r:90,n:30,shape:'spark',rgb:'200,170,255',up:-80})}}}
 else{const p=cl(+e[4]|0,1,3);S.ph=p;const txt=bPhTxt(T,p);if(txt&&me&&dist(me.x,me.y,+e[2],+e[3])<1100){bBanner(T.n,txt,p>=3?'#ff6a5a':'#ffd27a');shake=Math.max(shake,7)}}
 return true}
function bPhTxt(T,p){if(T.bk==='skel')return p===2?'กระดูกแหลมพุ่งจากพื้น! หลบเป็นแนว':'โกรธแล้ว! ฟันหน้า-หลัง และจะฟื้นคืนชีพ 1 ครั้ง';
 if(T.bk==='knight')return p===2?'ฟันวงแหวน! ยืนชิดตัวจึงปลอดภัย':'โกรธแล้ว! พุ่งแทงสองครั้ง';if(T.bk==='queen')return p===2?'คลื่นน้ำแข็งเป็นจังหวะ! หลบเข้า-ออกให้ทัน':'โกรธแล้ว! เสาน้ำแข็ง 3 แนว';if(T.bk==='golem')return p===2?'สวมเกราะหิน! ทำลายแกนหินเรืองเพื่อทำลายเกราะ':'โกรธแล้ว! กระทืบพื้นสองชั้น';if(T.bk==='snow')return p===2?'กลิ้งพุ่งชน! หลบแล้วรีบตีตอนมันมึน':'โกรธแล้ว! ปาหิมะ 3 ลูก';return ''}
function bTxtAt(mid,s,c){const m=mobs.get(mid);if(!m)return;const T=MT[m.t];addFx('txt',m.rx,m.ry-(T.h||60)*(T.sc||1)-24,0,0,1700,{s,c})}
const bNoAtk=mm=>{if(MT[mm.t].core)return true;const S=BST.get(mm.id),t=now();return!!(S&&(S.stag>t||S.rez>t))};
function bHitMod(m,d){const S=BST.get(m.id);if(!S)return d;const t=now();if(S.rez>t)return 1;
 if(S.refl>t&&me&&!me.dead){const D=der(me),b=Math.min(Math.round(d*.3),Math.round(D.mhp*.08));if(b>0&&t-(me.rflT||0)>250){me.rflT=t;hurtMe(b,MT[m.t],null);addFx('txt',me.x,me.y-100,0,0,900,{s:'สะท้อน -'+b,c:'#9fd8ff'})}return Math.round(d*.5)}if(S.arm>t)return Math.max(1,Math.round(d*.2));if(S.stag>t)return Math.round(d*1.5);return d}
function bWarnStart(v){if(v.k==='rock')bfq.push({at:v.at-650,fn:()=>addFx('rock',v.x-130,v.y-380,v.x,v.y,650)})}
function bIn(v,px,py){const B=BZK[v.k],gx=px-v.x,gy=(py-v.y)/.42,mg=14;
 if(B.s==='c')return Math.hypot(gx,gy)<v.r+mg;
 if(B.s==='r'){const d=Math.hypot(gx,gy);return d>v.r-mg&&d<v.L+mg}
 if(B.s==='k'){const d=Math.hypot(gx,gy);if(d>v.L+mg)return false;if(d<mg+20)return true;let q=Math.atan2(gy,gx)-v.a;q=Math.atan2(Math.sin(q),Math.cos(q));return Math.abs(q)<=v.r*Math.PI/180+mg/Math.max(d,1)}
 const c=Math.cos(v.a),s=Math.sin(v.a),u=gx*c+gy*s,w=-gx*s+gy*c;return u>-mg&&u<v.L+mg&&Math.abs(w)<v.r+mg}
function bFire(v,t){const B=BZK[v.k],T=MT[v.bt];if(!B||!T)return;const near=me&&dist(me.x,me.y,v.x,v.y)<700;
 if(v.k==='stomp'||v.k==='quake'){const r=v.k==='quake'?v.L:v.r;addFx('quake',v.x,v.y,0,0,900,{r});VFX('crack',v.x,v.y,0,0,900,{r:r*.7,n:v.k==='quake'?14:10});VFX('dust',v.x,v.y+6,0,0,900,{r,n:14});sfxAt('hit',v.x,v.y,1);if(near)shake=Math.max(shake,9)}
 else if(v.k==='rock'){VFX('dust',v.x,v.y+6,0,0,800,{r:80,n:9});VFX('shards',v.x,v.y,0,0,800,{r:90,n:10,rgb:'160,120,85',solid:'#4a3a2a',sz:6,grav:1,lift:30});sfxAt('hit',v.x,v.y,.9);if(near)shake=Math.max(shake,5)}
 else if(v.k==='sball'){bfx.push({k:'ball',x:v.x,y:v.y,a:v.a,L:v.L,t0:t,d:560});sfxAt('ice',v.x,v.y,.8)}
 else if(v.k==='roll'){VFX('dust',v.x,v.y+6,0,0,800,{r:90,n:12});bfx.push({k:'trail',x:v.x,y:v.y,a:v.a,L:v.L,t0:t,d:900});sfxAt('hit',v.x,v.y,1)}
 else if(v.k==='blizz'){addFx('ring',v.x,v.y,0,0,700,{r:v.r,c:'#e8f8ff'});VFX('motes',v.x,v.y,0,0,1500,{r:v.r,n:40,shape:'spark',rgb:'235,248,255',up:-50});VFX('shards',v.x,v.y,0,0,900,{r:v.r*.8,n:14,rgb:'210,240,255',sz:5,grav:1,lift:20});sfxAt('ice',v.x,v.y,1)}
 else if(v.k==='sweep'){bfx.push({k:'arc',x:v.x,y:v.y,a:v.a,L:v.L,h:v.r*Math.PI/180,t0:t,d:420});sfxAt('hit',v.x,v.y,1)}
 else if(v.k==='bspike'||v.k==='pillar'){const ice=v.k==='pillar';for(let u=40;u<v.L;u+=55){const x=v.x+Math.cos(v.a)*u,y=v.y+Math.sin(v.a)*u*.42;bfx.push({k:'spk',x,y,t0:t+u*.6,d:700,ice})}sfxAt(ice?'ice':'hit',v.x,v.y,1);if(near)shake=Math.max(shake,5)}
 else if(v.k==='thrust'){bfx.push({k:'trail',x:v.x,y:v.y,a:v.a,L:v.L,t0:t,d:600,c:'170,215,255'});sfxAt('hit',v.x,v.y,1)}
 else if(v.k==='rslash'){addFx('ring',v.x,v.y,0,0,600,{r:v.L,c:'#cfe8ff'});addFx('ring',v.x,v.y,0,0,450,{r:v.L*.7,c:'#ffffff'});sfxAt('hit',v.x,v.y,1);if(near)shake=Math.max(shake,6)}
 else if(v.k==='wave'||v.k==='waver'){const r=v.k==='wave'?v.r:v.L;addFx('ring',v.x,v.y,0,0,600,{r,c:'#dff4ff'});VFX('shards',v.x,v.y,0,0,800,{r,n:12,rgb:'210,240,255',sz:5,grav:1,lift:20});sfxAt('ice',v.x,v.y,.8)}
 if(me&&!me.dead&&bIn(v,me.x,me.y)){const D=der(me);shake=Math.max(shake,8);hurtMe(Math.max(1,Math.round(T.atk*B.m*(.9+R()*.2))-D.mdef),T,null);
  if(B.slow&&me.hp>0){me.slowU=t+3000;addFx('txt',me.x,me.y-95,0,0,1400,{s:'ช้าลง!',c:'#bfe8ff'})}
  if(B.frz&&me.hp>0)bFreeze(t,1500)}}
function bFreeze(t,d){if(me.gm&&me.god)return;me.sts=me.sts||{};me.sts.frz=Math.max(me.sts.frz||0,t+d);me.cast=null;me.pend='';me.sit=false;addFx('txt',me.x,me.y-95,0,0,1400,{s:'แข็งตัว!',c:'#bfe8ff'})}
/* ---- drawing: warnings on the ground ---- */
function bWarn(v,t){const B=BZK[v.k],p=cl((t-v.start)/((v.at-v.start)||1),0,1),c=B.c,pl=.7+.3*Math.sin(t/70);g.save();g.translate(v.x,v.y);g.scale(1,.42);
 if(B.s==='c'){const gr=g.createRadialGradient(0,0,0,0,0,v.r);gr.addColorStop(0,`rgba(${c},${.08+.1*p})`);gr.addColorStop(.8,`rgba(${c},${.16+.18*p})`);gr.addColorStop(1,`rgba(${c},${.34+.3*p})`);g.fillStyle=gr;g.beginPath();g.arc(0,0,v.r,0,7);g.fill();
  g.fillStyle=`rgba(255,240,215,${.2+.25*p})`;g.beginPath();g.arc(0,0,v.r*p,0,7);g.fill();g.strokeStyle=`rgba(255,250,240,${pl})`;g.lineWidth=4;g.beginPath();g.arc(0,0,v.r,0,7);g.stroke()}
 else if(B.s==='r'){g.fillStyle=`rgba(${c},${.18+.22*p})`;g.beginPath();g.arc(0,0,v.L,0,7);g.arc(0,0,v.r,0,7,true);g.fill();
  g.fillStyle=`rgba(255,240,215,${.22+.2*p})`;g.beginPath();g.arc(0,0,v.L,0,7);g.arc(0,0,v.L-(v.L-v.r)*p,0,7,true);g.fill();
  g.strokeStyle=`rgba(255,250,240,${pl})`;g.lineWidth=4;g.beginPath();g.arc(0,0,v.L,0,7);g.stroke();
  g.setLineDash([14,10]);g.strokeStyle='rgba(150,255,170,.85)';g.lineWidth=3;g.beginPath();g.arc(0,0,v.r,0,7);g.stroke();g.setLineDash([])}
 else if(B.s==='k'){const h=v.r*Math.PI/180;g.fillStyle=`rgba(${c},${.18+.22*p})`;g.beginPath();g.moveTo(0,0);g.arc(0,0,v.L,v.a-h,v.a+h);g.closePath();g.fill();
  g.fillStyle=`rgba(255,240,235,${.2+.22*p})`;g.beginPath();g.moveTo(0,0);g.arc(0,0,v.L*p,v.a-h,v.a+h);g.closePath();g.fill();g.strokeStyle=`rgba(255,250,240,${pl})`;g.lineWidth=4;g.beginPath();g.moveTo(0,0);g.arc(0,0,v.L,v.a-h,v.a+h);g.closePath();g.stroke()}
 else{g.rotate(v.a);const w=v.r;g.fillStyle=`rgba(${c},${.16+.2*p})`;g.fillRect(0,-w,v.L,w*2);g.fillStyle=`rgba(255,245,225,${.22+.22*p})`;g.fillRect(0,-w,v.L*p,w*2);
  g.strokeStyle=`rgba(255,250,240,${pl})`;g.lineWidth=4;g.strokeRect(0,-w,v.L,w*2);g.strokeStyle=`rgba(255,255,255,${.5+.3*p})`;g.lineWidth=5;g.lineCap='round';
  const o=(t/6)%60;for(let x=o;x<v.L-20;x+=60){g.beginPath();g.moveTo(x,-w*.45);g.lineTo(x+16,0);g.lineTo(x,w*.45);g.stroke()}}
 g.restore()}
function bGround(t){for(let i=bfq.length-1;i>=0;i--)if(t>=bfq[i].at){const q=bfq.splice(i,1)[0];try{q.fn()}catch(e){}}
 for(let i=bfx.length-1;i>=0;i--){const e=bfx[i],p=(t-e.t0)/e.d;if(p>=1){if(e.k==='ball'){const ex=e.x+Math.cos(e.a)*e.L,ey=e.y+Math.sin(e.a)*e.L*.42;VFX('shards',ex,ey,0,0,800,{r:80,n:12,rgb:'235,248,255',sz:7,grav:1,lift:40})}bfx.splice(i,1);continue}if(p<0)continue;
  if(e.k==='ball'){const u=p*e.L,x=e.x+Math.cos(e.a)*u,y=e.y+Math.sin(e.a)*u*.42,R0=34;g.save();g.fillStyle='rgba(0,0,0,.2)';el(x,y+4,R0,R0*.36);g.translate(x,y-R0);
   const gr=g.createRadialGradient(-10,-12,4,0,0,R0);gr.addColorStop(0,'#ffffff');gr.addColorStop(.7,'#e6f2ff');gr.addColorStop(1,'#a9c4e6');g.fillStyle=gr;g.beginPath();g.arc(0,0,R0,0,7);g.fill();
   g.rotate(u/R0*(Math.cos(e.a)<0?-1:1));g.strokeStyle='rgba(150,180,220,.55)';g.lineWidth=3;for(let k=0;k<3;k++){g.beginPath();g.arc(0,0,R0*(.35+k*.2),k,k+1.6);g.stroke()}g.restore()}
  else if(e.k==='spk'){const q=p<.25?p/.25:p>.75?(1-p)/.25:1,hh=(e.ice?46:34)*q;g.save();g.translate(e.x,e.y);g.fillStyle='rgba(0,0,0,.18)';el(0,2,16,6);
   for(const[dx,s0]of[[-9,.7],[0,1],[9,.8]]){g.fillStyle=e.ice?'#bfe6ff':'#ece4d6';g.strokeStyle=e.ice?'#5b9fd0':'#6d6255';g.lineWidth=1.5;g.beginPath();g.moveTo(dx-6*s0,0);g.lineTo(dx,-hh*s0);g.lineTo(dx+6*s0,0);g.closePath();g.fill();g.stroke()}g.restore()}
  else if(e.k==='arc'){const a=(1-p)*.75;g.save();g.translate(e.x,e.y-20);g.scale(1,.42);g.strokeStyle=`rgba(220,190,255,${a})`;g.lineCap='round';for(let i=0;i<3;i++){g.lineWidth=10-i*3;g.beginPath();g.arc(0,0,e.L*(.55+i*.18)*(.8+.2*p),e.a-e.h*(.2+p*.8),e.a+e.h*(.2+p*.8));g.stroke()}g.restore()}
  else if(e.k==='trail'){const a=(1-p)*.5;g.save();g.translate(e.x,e.y);g.scale(1,.42);g.rotate(e.a);g.fillStyle=`rgba(${e.c||'235,245,255'},${a})`;g.fillRect(0,-50,e.L*Math.min(1,p*2.2),100);g.restore()}}
 if(me){if(Math.abs(me.x-bMvX)+Math.abs(me.y-bMvY)>3){bMvT=t;bMvX=me.x;bMvY=me.y}
  for(const[mid,S]of BST)if(S.chill&&t>=S.chill){S.chill=0;const m=mobs.get(mid);if(m&&!me.dead&&dist(me.x,me.y,m.rx,m.ry)<800&&t-bMvT>1200){bFreeze(t,2000);const T=MT[m.t],D=der(me);hurtMe(Math.max(1,Math.round(T.atk*.8)-D.mdef),T,null)}}}
 if(t-bHudT>120){bHudT=t;bHud(t)}}
/* ---- drawing: on the boss itself (armor rocks, dizzy stars, enrage aura) ---- */
function bDecor(m,T,t){const S=BST.get(m.id),sc=T.sc||1,h=(T.h||60)*sc,r=T.r*sc;if(T.core){const a=.35+.25*Math.sin(t/160);g.save();g.globalCompositeOperation='lighter';g.fillStyle=`rgba(255,190,90,${a})`;el(m.rx,m.ry-h*.45,r*1.3,r*1.3);g.restore();return}
 if(T.bk&&bPh(m)>=3){const a=.35+.25*Math.sin(t/120);g.strokeStyle=`rgba(255,70,50,${a+.2})`;g.lineWidth=4;g.beginPath();g.ellipse(m.rx,m.ry,r*1.25,r*.45,0,0,7);g.stroke();
  if(GFX>0&&R()<.25)addFx('pt',m.rx+(R()-.5)*r*1.6,m.ry-h*R(),(R()-.5)*30,-60-R()*60,600,{c:'#ff8a6a'})}
 if(!S)return;
 if(S.arm>t){const cx=m.rx,cy=m.ry-h*.5;g.save();g.fillStyle='rgba(120,105,90,.22)';el(cx,cy,r*1.35,h*.62);for(let i=0;i<8;i++){const a=t/900+i*.785,x=cx+Math.cos(a)*r*1.35,y=cy+Math.sin(a)*h*.4,z=Math.sin(a);if(z<-.2)continue;
  g.fillStyle=i%2?'#7a6450':'#8f7a62';g.strokeStyle='#3a2c22';g.lineWidth=2;g.beginPath();for(let k=0;k<6;k++){const b=k/6*6.283,q=(9+(k%2)*4)*(.8+.2*z);g.lineTo(x+Math.cos(b)*q,y+Math.sin(b)*q)}g.closePath();g.fill();g.stroke()}g.restore()}
 if(S.refl>t){const a=.45+.2*Math.sin(t/90);g.save();g.strokeStyle=`rgba(150,215,255,${a+.3})`;g.fillStyle=`rgba(150,215,255,${a*.35})`;g.lineWidth=3;g.beginPath();g.ellipse(m.rx,m.ry-h*.5,r*1.6,h*.7,0,0,7);g.fill();g.stroke();g.restore()}
 if(S.rez>t){g.save();g.fillStyle='rgba(60,30,90,.45)';el(m.rx,m.ry-h*.45,r*1.4,h*.6);g.fillStyle='#e9d8ff';g.font='bold 15px sans-serif';g.textAlign='center';g.fillText('💀 '+Math.ceil((S.rez-t)/1000),m.rx,m.ry-h-10);g.restore()}
 if(S.stag>t){const cy=m.ry-h-14;for(let i=0;i<3;i++){const a=t/260+i*2.09,x=m.rx+Math.cos(a)*r*.7,y=cy+Math.sin(a)*8;g.fillStyle='#ffe066';g.strokeStyle='#8a5a00';g.lineWidth=1.5;g.beginPath();for(let k=0;k<10;k++){const b=k/10*6.283-1.57,q=k%2?4:9;g.lineTo(x+Math.cos(b)*q,y+Math.sin(b)*q)}g.closePath();g.fill();g.stroke()}}}
/* ---- HUD: big boss bar + intro / phase banners ---- */
function bCss(){if(bHudEl)return;const st=document.createElement('style');st.textContent=`#bhud{position:fixed;left:50%;bottom:calc(env(safe-area-inset-bottom,0px) + 146px);transform:translateX(-50%);width:min(300px,60vw);z-index:6;pointer-events:none;color:#fff;text-shadow:0 1px 2px #000,0 0 3px #000;display:none}
#bhud .n{display:flex;justify-content:space-between;align-items:baseline;font-size:12.5px;font-weight:700;margin-bottom:2px}#bhud .n small{font-weight:400;color:#ffe9a8;font-size:11px}
#bhud .b{position:relative;height:10px;border-radius:6px;background:rgba(10,10,20,.62);border:1.5px solid rgba(255,214,140,.85);overflow:hidden}#bhud .f{height:100%;background:linear-gradient(90deg,#d8282f,#ff7a3a);transition:width .15s}#bhud .f.e{background:linear-gradient(90deg,#9a0a1a,#ff3a3a)}
#bhud .m{position:absolute;top:0;bottom:0;width:2px;background:rgba(255,255,255,.75)}#bhud .t{font-size:11px;margin-top:3px;text-align:center;min-height:14px}
#bban{position:fixed;left:0;right:0;top:30%;text-align:center;pointer-events:none;z-index:7;color:#fff;opacity:0;transition:opacity .35s,transform .35s;transform:scale(.92)}#bban.on{opacity:1;transform:scale(1)}
#bban .h{font-size:26px;font-weight:800;letter-spacing:.5px;text-shadow:0 2px 6px #000,0 0 14px rgba(255,120,60,.8)}#bban .s{font-size:14px;margin-top:4px;text-shadow:0 1px 3px #000}#bban .ln{height:2px;width:62%;margin:6px auto;background:linear-gradient(90deg,transparent,#ffd27a,transparent)}`;
 document.head.appendChild(st);bHudEl=document.createElement('div');bHudEl.id='bhud';document.body.appendChild(bHudEl);bBanEl=document.createElement('div');bBanEl.id='bban';document.body.appendChild(bBanEl)}
function bBanner(h,s,c){bCss();bBanEl.innerHTML=`<div class="h" style="color:${c||'#fff'}">${esc(h)}</div><div class="ln"></div><div class="s">${esc(s)}</div>`;bBanEl.classList.add('on');clearTimeout(bBanT);bBanT=setTimeout(()=>bBanEl&&bBanEl.classList.remove('on'),2400)}
function bHud(t){if(!me||!MAP){if(bHudEl)bHudEl.style.display='none';return}let b=null,bd=900;for(const m of mobs.values()){const T=MT[m.t];if(!T.boss)continue;const d=dist(me.x,me.y,m.rx,m.ry);if(d<bd){bd=d;b=m}}
 bCss();if(!b){bHudEl.style.display='none';return}const T=MT[b.t];
 if(!bSeen.has(b.id)&&bd<700){bSeen.add(b.id);bBanner('⚠ '+T.n,'Lv '+T.lv+' · บอส',T.xm?'#bfe8ff':'#ffd27a');sfx('drum')}
 const f=cl(b.hp/mxh(b),0,1),S=BST.get(b.id),ph=T.bk?bPh(b):0,tags=[];if(S&&S.arm>t)tags.push('🛡 เกราะหิน · ดาเมจ -80% · ตีแกนหินเรือง');if(S&&S.stag>t)tags.push('💫 เปิดช่อง! ดาเมจ +50%');if(S&&S.refl>t)tags.push('🛡 โล่สะท้อน! หยุดตี');if(S&&S.rez>t)tags.push('💀 ทุบกองกระดูกก่อนมันฟื้น!');if(S&&S.chill>t)tags.push('❄ ขยับตัว! อย่ายืนนิ่ง');if(!tags.length&&ph>=3)tags.push('🔥 โกรธ');
 bHudEl.style.display='block';bHudEl.innerHTML=`<div class="n"><span>${esc(T.n)} <small>Lv${T.lv}</small></span><small>${Math.ceil(f*100)}%</small></div><div class="b"><div class="f${ph>=3?' e':''}" style="width:${(f*100).toFixed(1)}%"></div>${T.bk?'<div class="m" style="left:60%"></div><div class="m" style="left:30%"></div>':''}</div><div class="t">${esc(tags.join('  '))}</div>`}
function bDeath(dp,T){if(T.bk&&isHost())for(const[id,m]of[...mobs])if(MT[m.t].bmin&&dist(m.x,m.y,dp.x,dp.y)<1400){mobs.delete(id);deadPos.delete(id)}VFX('boom',dp.x,dp.y-40,0,0,800,{pal:'gold',r:90,n:26});VFX('flash',dp.x,dp.y,0,0,220,{rgb:'255,230,160',a:.12});VFX('shards',dp.x,dp.y-30,0,0,1100,{r:160,n:18,rgb:'255,220,120',sz:6,grav:1,lift:60});
 if(me&&dist(me.x,me.y,dp.x,dp.y)<1100)bBanner('พิชิต '+T.n+'!','',T.xm?'#bfe8ff':'#ffe066')}
NMOB.gcore=function(t,ph,s){const y=-30+Math.sin(ph)*4,a=Math.sin(t/600)*.2,pu=.7+.3*Math.sin(t/220);if(GFX>0)cGlow(0,y,20,'255,190,90',.5*pu);
 nCrys(-8,y+9,4,15,-.45+a,'#ffcf6a');nCrys(8,y+9,4,14,.45+a,'#ffcf6a');nCrys(0,y+11,6,26,a*.5,'#ffe9a8');g.fillStyle='rgba(255,255,240,.9)';el(0,y-4,3+pu*1.5,3+pu*1.5)};
NMOB.bpile=function(t,ph,s){const pu=.6+.4*Math.sin(t/200);g.fillStyle='#d9d0c0';g.strokeStyle='#5d5446';g.lineWidth=1.5;
 for(const[x,y,r]of[[-14,-6,.4],[12,-5,-.5],[-4,-12,.9],[6,-14,-.2],[-10,-16,-.8],[14,-15,.3]]){g.save();g.translate(x,y);g.rotate(r);g.beginPath();g.rect(-11,-2.5,22,5);g.fill();g.stroke();g.beginPath();g.arc(-11,0,3.2,0,7);g.arc(11,0,3.2,0,7);g.fill();g.restore()}
 if(GFX>0)cGlow(0,-24,16,'190,140,255',.5*pu);g.fillStyle='#efe6d6';g.beginPath();g.arc(0,-26,10,0,7);g.fill();g.stroke();g.fillStyle=`rgba(170,110,255,${.6+.4*pu})`;el(-3.5,-27,2.4,2.8);el(3.5,-27,2.4,2.8)};
