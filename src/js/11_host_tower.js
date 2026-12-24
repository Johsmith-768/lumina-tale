/* ---------- host simulation ---------- */
function hostHit(id,dmg,by,prov,st,sd){const m=mobs.get(id);if(!m)return;if(m.ah){ahHit(m,dmg);return}m.lh=now();dmg=cl(+dmg|0,0,99999);{const UT=MT[m.t];if(UT.un||UT.umn){if(UT.un&&uShield(m))dmg=Math.max(1,Math.round(dmg*.2));m.dm=m.dm||{};m.dm[by]=(m.dm[by]||0)+dmg;for(const o of mobs.values())if(!o.tg&&(MT[o.t].un||MT[o.t].umn)&&MT[o.t].ub===UT.ub&&dist(o.x,o.y,m.x,m.y)<700)o.tg=by}}if(st==3){const tn=now();m.psd=Math.max(m.ps>tn?m.psd|0:0,Math.max(1,Math.round(dmg*.12)));m.ps=tn+cl(+sd||0,0,15000);m.psn=m.psn>tn?m.psn:tn+1000}if(!MT[m.t].boss){const u=now()+cl(+sd||0,0,12000);if(st==1)m.frz=u;else if(st==2)m.rt=u}if(MT[m.t].boss){m.dm=m.dm||{};m.dm[by]=(m.dm[by]||0)+dmg}m.hp-=dmg;m.fl=now();if(prov||!m.tg||R()<.3)m.tg=by;if(MT[m.t].as)for(const o of mobs.values())if(o!==m&&!o.tg&&MT[o.t].as&&(MT[o.t].d===MT[m.t].d)&&dist(o.x,o.y,m.x,m.y)<320)o.tg=by;if(m.hp<=0)killMob(m)}
function killMob(m){if(bRez(m))return;deadPos.set(m.id,{x:m.rx,y:m.ry,f:m.f});mobs.delete(m.id);const T=MT[m.t],ps=[];
 if(me&&!me.dead&&dist(me.x,me.y,m.x,m.y)<900)ps.push(my6());
 for(const[k,o]of others){const p=o.p;if(!p.dead&&dist(+p.x,+p.y,m.x,m.y)<900)ps.push(k.slice(0,6))}
 for(const b of allBots())if(!b.dead&&dist(b.x,b.y,m.x,m.y)<900)ps.push(b.id);
 if(MAP&&MAP.endless&&etHas('boom')&&!T.boss)bossEvent('lance',m.x|0,m.y|0,90,800,m.t);
 if(T.un){if(m.dm){const hit=new Set(Object.keys(m.dm));for(let i=ps.length-1;i>=0;i--)if(!hit.has(ps[i]))ps.splice(i,1)}if(MAP)uqS().cd=now()+(30+R()*30)*60000;if(uAff(m)==='burst')bossEvent('nova',m.x|0,m.y|0,220,1400,m.t)}else if(MAP&&!T.minion&&!T.boss&&!T.mini&&!m.sm&&!m.pv)uqS().k++;
 if(T.xm){XBA=now()+XBRE;if(m.dm){const hit=new Set(Object.keys(m.dm));for(let i=ps.length-1;i>=0;i--)if(!hit.has(ps[i]))ps.splice(i,1)}}
 let mvp='';if(T.boss&&m.dm){let b=0;for(const p in m.dm)if(m.dm[p]>b){b=m.dm[p];mvp=p}}const k=[m.id,m.t,m.x|0,m.y|0,ps.slice(0,8),mvp,m.ex?1:0];kills.push(k);if(kills.length>8)kills.shift();if(T.boss&&!T.wb&&!T.xm&&!m.sm)bossAt=now()+(BOSS?BOSS.re:180000);else if(m.b>=0)spawnT[m.b|0]=Math.max(spawnT[m.b|0],now()+RESPAWN);onKill(...k)}
/* v0.9.974 bosses keep this far from the edge of town (their pictures are up to 130 px wide to each side), and in the town map they do not start on players 40+ levels below them (hitting one still makes it answer) */
const BTOWN=200;
function hostTick(dt){if(!MAP||!peersSeen||MAP.arena)return;smnTick(now());wbHost();xmHost();const t=now(),NB=BANDS.length,cnt=BANDS.map(()=>0);let boss=false;for(const m of mobs.values()){if(m.ah)continue;const T0=MT[m.t];if(T0.wb||T0.xm)continue;if(T0.boss)boss=true;else if(T0.minion||T0.mini||T0.rar||MAP.tower||m.sm){}else{if(m.b==null||m.b<0||m.b>=NB)adoptMob(m);cnt[m.b]++}}
 if(!filled){if(mobs.size===0)for(let b=0;b<NB;b++)for(let i=0;i<BANDS[b].q;i++){const s=pickSpawn(b,livePos());eliteRoll(spawnMob(s.t,s.x,s.y,b))}filled=true}
 else for(let b=0;b<NB;b++)if(cnt[b]<BANDS[b].q&&t>=spawnT[b]){const s=pickSpawn(b,livePos());uniqRoll(eliteRoll(spawnMob(s.t,s.x,s.y,b)));spawnT[b]=t+RESPAWN}
 if(MAP.tower){if(MAP.endless){if(!livePos().length){if(!twEmpty)twEmpty=t;if(t-twEmpty>20000&&TW.s){mobs.clear();TW={r:'',f:0,s:0,t:0,m:[]}}}else{twEmpty=0;etTick(t)}}else towerTick(t)}
 {const MI=MINI[MAP.id];if(MI&&filled){let alive=false;for(const m of mobs.values())if(m.t===MI.t){alive=true;break}if(alive)miniAt=0;else if(!miniAt)miniAt=t+180000+R()*120000;else if(t>miniAt){const B=BANDS.find(B=>B.t.some(e=>MT[e[0]].d===MT[MI.t].d))?BANDS.findIndex(B=>B.t.some(e=>MT[e[0]].d===MT[MI.t].d)):0,sp=pickSpawn(B,livePos());spawnMob(MI.t,sp.x,sp.y,-2);miniAt=0;sys(`★ ${MT[MI.t].n} ปรากฏตัวแล้ว!`)}}}
 rarTick(t);spTick(t);if(BOSS&&!boss){if(!bossAt)bossAt=t+BOSS.first;else if(t>bossAt){spawnMob(BOSS.t,BOSS.x,BOSS.y,-1);bossAt=0;sys(`${MT[BOSS.t].n} ปรากฏตัวแล้ว!`)}}
 const pl=[];if(me&&!me.dead&&!inTown(me.x,me.y))pl.push({p:my6(),x:me.x,y:me.y,hid:me.hid>t,cast:!!me.cast,lv:me.lv|0});
 for(const[k,o]of others){const p=o.p;if(!p.dead&&!inTown(+p.x,+p.y))pl.push({p:k.slice(0,6),x:+p.x,y:+p.y,hid:!!p.hid,cast:!!p.cast,lv:+p.lv||0})}
 for(const b of allBots())if(!b.dead&&!inTown(b.x,b.y))pl.push({p:b.id,x:b.x,y:b.y,hid:false,cast:false});
 for(const m of mobs.values()){if(m.ah)continue;const T=MT[m.t];if(T.un)uTick(m,T,t,dt,pl);if(m.ps>t&&t>=(m.psn||0)){m.psn=t+1000;m.hp-=m.psd|0;m.fl=t;pushFx('psn',0,0,m.x,m.y-T.r,m.psd|0);if(m.hp<=0){killMob(m);continue}}const seeH=T.rc==='undead'||T.rc==='demon',vis=a=>!a.hid||seeH;let tg=m.tg?pl.find(a=>a.p===m.tg&&vis(a)):null;if(T.cs&&!T.boss){const c=pl.find(a=>a.cast&&vis(a)&&dist(a.x,a.y,m.x,m.y)<420);if(c&&(!tg||tg.p!==c.p)){tg=c;m.tg=c.p}}
  if(m.tg&&(!tg||dist(m.x,m.y,m.sx,m.sy)>(T.boss?650:900))){m.tg='';tg=null}
  if(!tg&&T.ag){let bd=MAP.tower?700:T.boss?330:220;for(const a of pl){if(!vis(a)||(T.boss&&TOWN&&a.lv&&a.lv<T.lv-40))continue;const d=dist(a.x,a.y,m.x,m.y);if(d<bd){bd=d;tg=a}}if(tg)m.tg=tg.p}
  let gx,gy,sp;
  m.st=m.frz>t?1:m.rt>t?2:m.ps>t?3:0;
  if(T.bk&&tg)bAI(m,T,t,pl);
  if(T.raid&&tg&&!T.bk){const enr=m.hp<T.hp*.25;if(!m.nv)m.nv=t+5000;if(!m.ln)m.ln=t+3000;
   if(t>m.nv){m.nv=t+(enr?6500:9000);bossEvent('nova',m.x,m.y,230,1600,m.t)}
   if(t>m.ln){m.ln=t+(enr?3200:5500);const near=pl.filter(a=>dist(a.x,a.y,m.x,m.y)<650);const v=near[Math.floor(R()*near.length)];if(v)bossEvent('lance',v.x,v.y,95,1300,m.t)}
   for(const th of[.7,.4])if(m.hp<T.hp*th&&!(m.sm||[]).includes(th)){m.sm=(m.sm||[]).concat(th);const mn=T.mn!=null?T.mn:20;for(let i=0;i<3;i++){const a=i*2.09;spawnMob(mn,m.x+Math.cos(a)*130,m.y+Math.sin(a)*70,-2)}sys(`${T.n} เรียก${MT[mn].n}มาช่วย!`)}}
  if(tg){gx=tg.x;gy=tg.y;sp=dist(m.x,m.y,gx,gy)<(T.mg?T.mg.r-40:T.r+26)?0:T.sp*1.35}
  else{if(t>m.wt){const a=R()*6.283,r=R()*170;m.dx=cl(m.sx+Math.cos(a)*r,60,WS-60);m.dy=cl(m.sy+Math.sin(a)*r,60,WS-60);m.wt=t+2500+R()*4000}gx=m.dx;gy=m.dy;sp=T.sp*.5;if(!(m.ps>t))m.hp=Math.min(mxh(m),m.hp+T.hp*.02*dt)}
  if(T.bk){const o=bMove(m,T,t,gx,gy,sp);gx=o[0];gy=o[1];sp=o[2]}if(MAP.endless&&etHas('fast'))sp*=1.5;if(m.st===1||m.st===2)sp=0;const dx=gx-m.x,dy=gy-m.y,d=Math.hypot(dx,dy);if(d>2&&sp){const s=Math.min(d,sp*dt);m.x+=dx/d*s;m.y+=dy/d*s}
  const td=TOWN?dist(m.x,m.y,TOWN.x,TOWN.y):1e9;const tk=TOWN?TOWN.r+(T.boss?BTOWN:24):0;if(td<tk){const k=tk/(td||1);m.x=TOWN.x+(m.x-TOWN.x)*k;m.y=TOWN.y+(m.y-TOWN.y)*k}bfgPush2(m);}}

/* ---------- Trial Tower: 5 floors; the host runs the waves, everyone inside shares the run ---------- */
const TWF=[{n:'ชั้น 1 · ทรายเดือด',w:[[8,4],[10,3],[9,2]]},{n:'ชั้น 2 · สุสานหลอน',w:[[11,4],[12,4],[13,2]]},{n:'ชั้น 3 · ฝูงวิญญาณ',w:[[13,4],[11,3],[9,2]]},{n:'ชั้น 4 · ลมหนาว',w:[[15,4],[17,3],[16,1]]},{n:'ชั้น 5 · ผู้คุมหอคอย',w:[[TWB,1],[18,2]]}];
const TWCD=15*60000;let TW={r:'',f:0,s:0,t:0},twEmpty=0,twLast='',twGot='';
function twSpawn(f){const F=TWF[f-1];if(!F)return;const pl=Math.max(1,livePos().length),C={x:700,y:600};
 for(const[t0,c]of F.w){const B=MT[t0].boss,q=B?c:Math.ceil(c*(1+.35*(pl-1)));for(let i=0;i<q;i++){const a=R()*6.283,r=B?0:160+R()*300;spawnMob(t0,cl(C.x+Math.cos(a)*r,140,WS-140),cl(C.y+Math.sin(a)*r*.8,140,WS-140),-2)}}}
function towerTick(t){if(!livePos().length){if(!twEmpty)twEmpty=t;if(t-twEmpty>20000&&TW.s){mobs.clear();TW={r:'',f:0,s:0,t:0}}return}twEmpty=0;
 if(TW.s===0)TW={r:uid(),f:0,s:1,t:t+12000};
 else if(TW.s===1){if(t>=TW.t){TW.f=1;TW.s=2;twSpawn(1)}}
 else if(TW.s===2){if(!mobs.size){if(TW.f>=TWF.length){TW.s=4;TW.t=t+30000}else{TW.s=3;TW.t=t+7000}}}
 else if(TW.s===3){if(t>=TW.t){TW.f++;TW.s=2;twSpawn(TW.f)}}
 else if(TW.s===4&&t>=TW.t)TW={r:'',f:0,s:0,t:0}}
function twWatch(){if(!MAP||!MAP.tower||!me)return;if(MAP.endless){etWatch();return}const key=TW.r+':'+TW.f+':'+TW.s;if(key===twLast)return;twLast=key;const F=TWF[TW.f-1];
 if(TW.s===1)sys('หอคอยบททดสอบ: ชั้น 1 จะเริ่มในอีกไม่กี่วินาที รวมพลให้พร้อม!');
 else if(TW.s===2&&F){me.twr=TW.r;addFx('txt',me.x,me.y-120,0,0,2200,{s:F.n,c:'#ffd54a'});sys(`หอคอย: ${F.n}`);sfx('buff')}
 else if(TW.s===3)sys(`ผ่านชั้น ${TW.f} แล้ว! พักหายใจแป๊บนึง`);
 else if(TW.s===4&&me.twr===TW.r&&twGot!==TW.r){twGot=TW.r;if(me.dead)toast('หมดสติอยู่ เลยไม่ได้รางวัลหอคอยรอบนี้');else twReward()}}
function twReward(){const t=Date.now();if(t<(me.twT||0)){toast(`พิชิตหอคอยแล้ว! รับหีบรางวัลได้อีกครั้งใน ${Math.ceil((me.twT-t)/60000)} นาที`);return}me.twT=t+TWCD;cnt('tw');
 const z=3000+me.lv*80;me.z+=z;addItem('orange',10);addItem('blue',5);addItem('gbox',1);const got=[`${z.toLocaleString()} z`,'ยาส้ม x10','ยาฟ้า x5',IT.gbox.n];
 const eqp=['frostblade','lbow','astaff','hmace','fplate','scape','srobe','fboots','qring','ftiara','tsword'].filter(id=>IT[id]);if(R()<.4){const id=eqp[R()*eqp.length|0];addItem(id,1);got.push(IT[id].n)}
 const cards=Object.keys(IT).filter(id=>IT[id].k==='card');if(R()<.12){const id=cards[R()*cards.length|0];addItem(id,1);got.push(IT[id].n)}
 gainExp(Math.max(1,Math.floor(need(me.lv)*.08)),Math.max(1,Math.floor(jneed(me.c,me.jlv)*.08)));
 sfx('mvp');shake=6;addFx('txt',me.x,me.y-130,0,0,2600,{s:'พิชิตหอคอย!',c:'#ffd54a'});toast('พิชิตหอคอย! ได้หีบรางวัล');logAdd(`<span class="j">หีบรางวัลหอคอย: ${esc(got.join(', '))}</span>`);save(true)}
function towerUI(n){n=n||NPC.find(x=>x.k==='tower');if(twMode==='e'&&me.lv>=90){etUI(n);return}const cd=Math.max(0,(me.twT||0)-Date.now()),a=me.lv>=30;
 openDlg(n.n,twTabs()+`<p>"หอคอยบททดสอบมี 5 ชั้น ล้างมอนให้หมดทุกชั้นแล้วล้มผู้คุมหอคอยที่ชั้นบนสุด"</p><div class="req"><div><span>Base Level 30 ขึ้นไป</span><span class="${a?'ok':'no'}">${a?'ผ่าน':`ตอนนี้ ${me.lv}`}</span></div><div><span>หีบรางวัล (ทุก 15 นาที)</span><span class="${cd?'no':'ok'}">${cd?`อีก ${Math.ceil(cd/60000)} นาที`:'พร้อมรับ'}</span></div></div><p class="note">• ทุกคนในหอคอยสู้รอบเดียวกัน ยิ่งคนเยอะมอนยิ่งเยอะ<br>• ต้องอยู่ในหอคอยตอนเริ่มชั้นใดชั้นหนึ่งและอยู่จนจบ ถึงจะได้หีบ<br>• หีบมีเงิน ยา กล่องของขวัญ ลุ้นอุปกรณ์น้ำแข็งและการ์ด</p><button class="big" data-twgo="1" ${a?'':'disabled'}>เข้าหอคอย</button>`,n,'tower')}

