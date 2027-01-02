/* ---------- GM test mode: only the page owner sees it; GM characters never touch real slots or storage ---------- */

/* ---------- GM test bots: simulated on the GM's own client, shown to others with a [BOT] tag ---------- */
const BOTS=[],BOTRE=/^b[a-z0-9]{5}$/;
const BSHARE={sw:{str:.45,vit:.25,agi:.15,dex:.15},mg:{int:.5,dex:.3,vit:.2},ar:{dex:.5,agi:.3,str:.1,vit:.1},ac:{int:.45,vit:.3,dex:.25},th:{agi:.4,str:.35,dex:.15,vit:.1},mc:{str:.45,vit:.3,dex:.25},nv:{str:.3,agi:.3,vit:.2,dex:.2}};
function botStats(c,lv){const sh=BSHARE[baseOf(c)]||BSHARE.nv,pts=ptsFor(lv);let lo=0,hi=140,best=null;for(let i=0;i<22;i++){const K=(lo+hi)/2,st={};for(const k of['str','agi','vit','int','dex','luk'])st[k]=cl(1+Math.floor((sh[k]||0)*K),1,99);if(spentSt(st)<=pts){best=st;lo=K}else hi=K}return best||{str:1,agi:1,vit:1,int:1,dex:1,luk:1}}
function botGear(c,lv,mode){const inv=[],eq={};if(mode==='none')return{inv,eq};const r=mode==='p7'?7:0,mag=['mg','ac'].includes(baseOf(c));
 const pick=(f,score)=>{let b=null,bs=-1e9;for(const[id,I]of Object.entries(IT)){if(I.k!=='eq'||!f(I)||!canJob(I,c)||(I.lv||0)>lv)continue;const sc=score(I);if(sc>bs){bs=sc;b=id}}return b};
 const w=pick(I=>I.sl==='weapon',I=>(I.atk||0)+(mag?(I.matkP||0)*2+(I.int||0)*5:0)+(I.lv||0)*.01);if(w){inv.push({u:'w',id:w,q:1,r,c:[]});eq.weapon='w'}
 const two=w&&IT[w].two;for(const sl of['armor','head','garment','shoes','shield','acc']){if(sl==='shield'&&two)continue;const id=pick(I=>I.sl===sl,I=>(I.def||0)*3+(I.mdef||0)*2+(I.hpP||0)*4+(I.atkP||0)*5+(I.matkP||0)*5+(I.str||0)+(I.int||0)+(I.agi||0)+(I.dex||0)+(I.vit||0)+(I.flee||0)+(I.lv||0)*.05);if(!id)continue;const u='x'+sl;inv.push({u,id,q:1,r:sl==='acc'?0:r,c:[]});eq[sl==='acc'?'acc1':sl]=u}
 return{inv,eq}}
function botMake(c,lv,gm){lv=cl(lv|0,1,maxLv({c,lv}));const G=botGear(c,lv,gm);let n=rndName();if(BOTS.some(b=>b.n===n))n+=BOTS.length+1;
 const b={id:'b'+uid().replace(/[^a-z0-9]/g,'0').slice(0,5),own:me,map:MAP.id,n,c,lv,jlv:Math.min(50,jmax(c)),st:botStats(c,lv),sk:{},buffs:{},sts:{},inv:G.inv,eq:G.eq,hr:R()*HAIR.length|0,hs:R()*20|0,x:me.x+R()*80-40,y:me.y+60,f:1,mode:'follow',at:0,cd:0,hcd:0,atkA:0,dead:0,rt:0,hit:{},wk:0};
 for(const sl of SLOTS)if(!(sl in b.eq))b.eq[sl]=null;const D=der(b);b.hp=D.mhp;b.mhp=D.mhp;return b}
function botHit(b,m,D){const T=MT[m.t],mg=baseOf(b.c)==='mg',cr=!mg&&R()*100<D.crit,hit=mg||cr||R()*100<cl(78+D.hit-T.lv*1.6,8,98);b.atkA=now();
 const dmg=hit?Math.max(1,Math.round((mg?D.matk*1.6:D.atk)*(.9+R()*.2)*(cr?1.4:1)*GMX())-T.lv):-1;
 pushFx(mg||D.wt==='bow'?'ar':'sw',b.x,b.y-28,m.rx,m.ry-T.r,dmg,cr?1:0);
 if(dmg>0){m.fl=now();if(isHost())hostHit(m.id,dmg,b.id);else{Q(hits,[++hs,m.id,dmg,0,0,0,b.id],30);m.hp=Math.max(1,m.hp-dmg)}}}
function botTick(dt){if(!BOTS.length)return;if(!me||!me.gm||!MAP||BOTS[0].own!==me){BOTS.length=0;return}const t=now(),MD=der(me);
 for(const b of BOTS){if(b.map!==MAP.id){b.map=MAP.id;b.x=me.x+R()*80-40;b.y=me.y+50;b.at=0;b.hit={}}const D=der(b);b.mhp=D.mhp;
  if(b.dead){if(t>b.rt){b.dead=0;b.hp=D.mhp;b.x=me.x+R()*60-30;b.y=me.y+40}continue}
  for(const m of mobs.values()){if(m.tg!==b.id)continue;const T=MT[m.t];if(dist(m.rx,m.ry,b.x,b.y)>(T.mg?T.mg.r:T.r+40))continue;if((b.hit[m.id]||0)>t)continue;b.hit[m.id]=t+(T.boss?1500:T.mg?1900:1300);m.atkA=t;
   if(R()*100>mobHitP(T,D)){num(b.x,b.y-50,'Miss','#8fd3ff',.7);continue}const dmg=Math.max(1,Math.round(T.atk*(.9+R()*.2))-D.def);b.hp-=dmg;num(b.x,b.y-50,'-'+dmg,'#ff9a9a',.75);
   if(b.hp<=0){b.hp=0;b.dead=1;b.rt=t+8000;b.at=0;sys(`🤖 ${b.n} หมดสติ ฟื้นใน 8 วินาที`);break}}
  if(b.dead)continue;
  if(['ac','pr','ab'].includes(b.c)&&b.mode!=='stay'&&t>b.hcd){let w=null;const C=[{me:1,h:me.hp,mh:MD.mhp,x:me.x,y:me.y}].concat(BOTS.filter(o=>!o.dead).map(o=>({o,h:o.hp,mh:o.mhp,x:o.x,y:o.y})));
   for(const q of C){if(q.me&&me.dead)continue;if(q.h/q.mh<.75&&dist(q.x,q.y,b.x,b.y)<320&&(!w||q.h/q.mh<w.h/w.mh))w=q}
   if(w){const amt=Math.round(D.matk*1.4+b.lv*8);if(w.me)me.hp=Math.min(w.mh,me.hp+amt);else w.o.hp=Math.min(w.mh,w.o.hp+amt);pushFx('hbt',w.x,w.y,0,0,amt);b.hcd=t+2600;b.atkA=t}}
  let tx=null,ty=null;
  if(b.mode==='fight'){let m=b.at&&mobs.get(b.at);if(!m||dist(m.x,m.y,me.x,me.y)>650){m=null;let bd=450;for(const q of mobs.values()){const d=dist(q.x,q.y,me.x,me.y);if(d<bd){bd=d;m=q}}b.at=m?m.id:0}
   if(m){const T=MT[m.t],mg=baseOf(b.c)==='mg',rng=(mg?260:D.rng||60)+T.r*.6,d=dist(b.x,b.y,m.rx,m.ry);if(d>rng){tx=m.rx;ty=m.ry}else{b.f=m.rx<b.x?-1:1;if(t>b.cd){b.cd=t+(mg?1500:D.delay);botHit(b,m,D)}}}}
  if(tx==null&&b.mode!=='stay'){const i=BOTS.indexOf(b),a=i*1.256+.6,fx=me.x+Math.cos(a)*70,fy=me.y+Math.sin(a)*45+20;if(dist(b.x,b.y,fx,fy)>30){tx=fx;ty=fy}}
  b.mv=false;if(tx!=null){const dx=tx-b.x,dy=ty-b.y,d=Math.hypot(dx,dy),sp=Math.min(d,(d>400?330:170)*dt);if(d>1){b.x+=dx/d*sp;b.y+=dy/d*sp;if(Math.abs(dx)>2)b.f=dx<0?-1:1;b.mv=true;b.wk+=dt*10}}
  if(dist(b.x,b.y,me.x,me.y)>1200){b.x=me.x;b.y=me.y+40}
  if(!b.mv&&t-(b.lr||0)>2000){b.lr=t;b.hp=Math.min(D.mhp,b.hp+D.mhp*.01)}
  b.sit=b.mode==='stay'}}
const botOut=()=>me&&me.gm&&BOTS.length&&BOTS[0].own===me?BOTS.map(b=>[b.id,clip(b.n,14),b.c,b.lv,b.x|0,b.y|0,Math.ceil(b.hp),b.mhp|0,b.f,b.dead?1:0,b.mv?1:0,der(b).wt,lookHv(b),shOf(b),lookEv(b),lookMv(b),b.hr,b.hs,Math.min(9999,now()-b.atkA|0),b.sit?1:0,lookGy(b)]):null;
function botsOf(p){if(!p||!p.gm||!Array.isArray(p.bo))return[];const r=[];for(const e of p.bo.slice(0,5)){if(!Array.isArray(e)||typeof e[0]!=='string'||!BOTRE.test(e[0])||!CLS[e[2]])continue;r.push({id:e[0],n:clip(String(e[1]||'bot'),14),c:e[2],lv:cl(e[3]|0,1,150),x:+e[4]||0,y:+e[5]||0,hp:Math.max(0,+e[6]||0),mhp:Math.max(1,+e[7]||1),f:e[8]===-1?-1:1,dead:!!e[9],mv:!!e[10],wt:WTS.includes(e[11])?e[11]:undefined,hv:HVS.includes(e[12])?e[12]:'',sd:typeof e[13]==='string'&&SDRE.test(e[13])?e[13]:'',ey:EVS.includes(e[14])?e[14]:'',mo:MVS.includes(e[15])?e[15]:'',hr:cl(e[16]|0,0,HAIR.length-1),hs:cl(e[17]|0,0,4),aa:+e[18]||9999,sit:!!e[19],gy:EVS.includes(e[20])&&!WEV[e[20]]?e[20]:''})}return r}
function allBots(){const r=[];if(me&&me.gm&&BOTS.length&&BOTS[0].own===me)for(const b of BOTS)r.push({id:b.id,c:b.c,x:b.x,y:b.y,dead:!!b.dead,n:b.n,hp:b.hp,mhp:b.mhp});for(const o of others.values())for(const b of botsOf(o.p))r.push(b);return r}
let gmBotC='',gmBotL=0;
let gmUI=()=>{};/* the page: 38zzt_gmrooms.js */
function gmAct(a){if(!me||!me.gm)return;const D0=der(me);let msg='',P=null;
 if(a==='full'){me.hp=D0.mhp;me.sp=D0.msp;me.dead=false;$('#dead').hidden=true;msg='ฟื้นเต็มแล้ว'}
 else if(a==='lv'){const v0={gmLv:+gmv('gmLv')|0,gmJl:+gmv('gmJl')|0};P=v0;me.lv=cl(v0.gmLv,1,maxLv(me));me.exp=0;me.jlv=cl(v0.gmJl,1,jmax(me.c));me.jexp=0;const fp=fixPts(me);msg=`ตั้งเป็น Base ${me.lv} / Job ${me.jlv} แล้ว${fp?` · ได้แต้มสเตตัสตามเลเวล +${fp}`:''}`}
 else if(a==='rdy')msg=gxReady();
 else if(a==='st'){me.free+=100;msg='ได้แต้มสเตตัส +100'}
 else if(a==='skp'){me.skp+=50;msg='ได้ Skill Point +50'}
 else if(a==='skall'){for(const[id,s]of Object.entries(SKL))if(!s.free&&canLearn(s)){if(!me.sk[id]&&!s.pas)hotAdd(id);me.sk[id]=s.max}renderBar();msg='อัปสกิลของอาชีพนี้เต็มแล้ว'}
 else if(a==='star'){if(!me.sta)stSane(me);me.stp=Math.min(SPMAX,(me.stp|0)+10);msg=`ดาว +10 (รวม ${me.stp})`}
 else if(a==='z'){me.z+=1e6;msg='ได้เงิน 1,000,000 z'}
 else if(/^gmi_/.test(a)){const id=a.slice(4),n=id==='nyfw'?20:id==='nyexp'?3:1;if(IT[id]){addItem(id,n);renderBar();msg=`เสก ${IT[id].n} x${n} แล้ว`}}else if(/^sqj_/.test(a)){const c=cl(+a.slice(4)|0,1,SQN+1);me.sq={c,s:0,n:0,g:0,nv:1};renderBar();save();msg=c>SQN?'ตั้งเป็นจบเนื้อเรื่องแล้ว (ได้พรลูมินา)':`ข้ามไปเริ่มบท ${c} แล้ว · คุยกับลูมิเพื่อเริ่ม`}else if(a==='ahgo'){if(AH.s)msg='กำลังล่าอยู่แล้ว';else if(ahSafe())msg='ออกนอกเมืองก่อน (ยอดเขา/หอคอย/อารีน่าเรียกไม่ได้)';else{AH.chk=0;ahWarn();AH.t=now()+3000;gxLlog({k:'a',a});closeDlg();return}}else if(a==='ahgf'){AH.gf=AH.gf?0:1;msg=AH.gf?'ผู้พิทักษ์จะลงมาแน่ในครั้งถัดไป':'ผู้พิทักษ์กลับเป็นโอกาส 30% วันละครั้ง'}else if(a==='ahrs'){const A=ahMe();A.cd=0;A.gd='';AH.chk=0;me.ahShk=0;save();msg='ล้างคูลดาวน์อสนีกาฬและวันผู้พิทักษ์แล้ว'}else if(a==='nmall'||a==='nmfut'){msg=nmGm(a)}else if(a==='lnup'||a==='lnrs'){msg=lnGm(a)}else if(a==='ncall'||a==='ncrs'){msg=ncGm(a)}else if(a==='ahst'){if(AH.s){mobs.delete(AHID);AH.m=null;AH.s=0;ahEdge(0);ahHudSet(null);msg='หยุดการล่าแล้ว'}}else if(a==='nyprev'){const on=!nyOn();window.__nyForce=on?1:0;try{localStorage.setItem('lumina-nyprev',on?'1':'0')}catch(e){}renderBar();msg=on?'เปิดอีเวนต์ปีใหม่ (เฉพาะเครื่องนี้) แล้ว':'ปิดตัวอย่างอีเวนต์ปีใหม่แล้ว'}else if(/^sk_/.test(a)&&IT[a]&&IT[a].sl==='skin'){addItem(a,1);renderBar();msg=`เสก ${IT[a].n} แล้ว · ใส่ได้ที่ช่องสกินใต้ตัวละครในหน้าไอเทม`}else if(a==='it'||a==='itw'){const id=gmv('gmIt'),q=cl(+gmv('gmQ')|0,1,999);if(IT[id]){const e=gfIt([id,q,+gmv('gmR')|0]);P={gmIt:id,gmQ:q,gmR:e[2]|0};const had=new Set(me.inv.map(x=>x.u));gfGive([e]);renderBar();msg=`เสก ${gfN(e)} เข้ากระเป๋าแล้ว`;if(a==='itw'){const y=me.inv.find(x=>x.id===id&&!had.has(x.u));if(y&&equip(y))msg=`เสก ${gfN(e)} และใส่ให้แล้ว`}}}
 else if(a==='mob'){if(!isHost())msg='ต้องเป็นโฮสต์แมพถึงจะเรียกมอนได้';else{const t=cl(+gmv('gmMb')|0,0,MT.length-1),q=cl(+gmv('gmMq')|0,1,20),B=MT[t].boss;P={gmMb:t,gmMq:q};for(let i=0;i<q;i++){const g2=R()*6.283,r=B?220:120+R()*160;spawnMob(t,cl(me.x+Math.cos(g2)*r,120,WS-120),cl(me.y+Math.sin(g2)*r*.6,120,WS-120),B?-1:-2)}msg=`เรียก ${MT[t].n} x${q} แล้ว`}}
 else if(a==='kill'){let n=0;for(const m of[...mobs.values()])if(dist(m.rx,m.ry,me.x,me.y)<500){dealt(m,99999);n++}msg=`ฟันมอนรอบตัว ${n} ตัว ตัวละ 99,999`}
 else if(a==='boss'){if(!isHost())msg='ต้องเป็นโฮสต์แมพ';else{bossAt=now();msg='บอสกำลังจะเกิด'}}
 else if(a==='tw'){if(!isHost())msg='ต้องเป็นโฮสต์แมพ';else{TW.t=0;msg='ข้ามเวลารอแล้ว'}}
 else if(a==='cd'){me.twT=0;msg='รับหีบหอคอยได้อีกครั้งแล้ว'}
 if(!/^(ต้อง|ออกนอก|กำลังล่า)/.test(msg))gxLlog({k:'a',a,...(P?{v:P}:{})});me._eb=null;fixHp();hudT=0;save(true);gmUI(msg)}

