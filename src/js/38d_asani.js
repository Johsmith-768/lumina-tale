/* ===== v0.9.932 อสนีกาฬ (storm hunter) + ผู้พิทักษ์ทองคำ (golden guardians) — owner "ทำเลย, ทำสัตว์สายฟ้าพร้อมเลย".
   Hunter (wishlist #2): Lv50+, outside safe places; every 10 min while (300 own kills in 1 h OR any equipped item +9) a 1-in-8 roll → 10 s warning (blue edge, ⚡ over head)
   → 3:00 hunt. Local-only mob id AHID (-777, m.ah): skipped by host AI / net sync / adopt; hits route to ahHit; follows across maps (respawns 3 s after warp).
   Pounce: 0.5 s wind-up (red telegraph) → 0.3 s leap → 22% max HP (non-lethal). Bitten at ≤25% HP = caught: buffs cleared, SP 0, shock −20% move 5 min. 2 h cooldown.
   Escape: town zone / tower / arena / peak, or survive 3:00. Kill: เขี้ยวอสนี + ACH ผู้ปราบพายุ. me.ah {cd,gd,k,e,c}.
   Guardian: when a bite leaves HP <20%, 30% chance, once per day: one of 3 golden guardians (A ป้อมสุริยัน / B อัศวินปีกทอง / C ผู้พิทักษ์ดาวรุ่ง, spear + shield
   "สามแสงในวงพิทักษ์") stands between: hunter frozen 6 s, player immune 6 s (hurtMe wrapper) + run +40% 8 s. Never attacks. Vanishes after 6 s or when you run >520 px;
   leaves scorch + ขนนกทอง (walk over to take). Journal lines ⚡/🛡️.
   v0.9.9935: new look and light (38d2_guard_art.js); each helps in his own way (AHG); the chance adds up over the hunts, 40% > 70% > sure (me.ah.gs = misses), and a hunt without a roll gets one at the moment of being caught. ===== */
/* ---------- state ---------- */
Object.assign(IT,ITJ.asani);JIC.ah='⚡';JIC.gd='🛡️';
const AHT=MT.length;MT.push({n:'อสนีกาฬ',lv:60,hp:100000,atk:0,exp:0,jx:0,sp:150,ag:0,d:'ahunt',r:42,h:110,el:'a',sz:'l',rc:'brute',dr:[],minion:1,ahu:1});
const AHID=-777,AHDUR=180000,AHCD=7200000,AHSAY=['ไป!','ยังไม่ถึงเวลาของเจ้า','ข้าจะรับไว้เอง','วิ่ง! อย่าหันกลับมา'];
const AH={s:0,pre:0,t:0,end:0,m:null,mapId:'',lost:0,hp:0,mhp:0,kt:[],chk:0,g:null,gk:0,gr:0,fe:null,gf:0,ef:0,fr:[]};
/* how each guardian helps: hold = ms without damage and the hunter held, spd / run = speed and ms, sp = part of the max SP given back */
const AHG=[{k:'a',hold:9000,spd:1.4,run:9000,sp:0,s:'🛡 ใครบางคนยืนขวางไว้ ไม่ถอยสักก้าว… หนีไป!'},{k:'b',hold:6000,spd:1.6,run:12000,sp:0,s:'🛡 ใครบางคนรับสายฟ้าแทนคุณ ลมพัดส่งหลังคุณ… วิ่ง!'},{k:'c',hold:6000,spd:1.4,run:8000,sp:.5,s:'🛡 ใครบางคนรับสายฟ้าแทนคุณ ตามดาวบนพื้นไป!'}],AHGP=[.4,.7,1];
const ahWay=()=>{const p=MAP.id==='field'?TOWN:sqWay('field');let a=p?Math.atan2(p.y-me.y,p.x-me.x):0;const m=AH.m;if(m&&dist(m.x,m.y,me.x,me.y)<460){const h=Math.atan2(m.y-me.y,m.x-me.x),d=Math.atan2(Math.sin(a-h),Math.cos(a-h));if(Math.abs(d)<1.1)a=h+(d<0?-1.1:1.1)}/* never past the hunter */return a};
ACH.push(['asani','ผู้ปราบพายุ','ล้มอสนีกาฬได้สำเร็จ',p=>[Math.min((p.ah&&p.ah.k)|0,1),1]]);
const ahMe=()=>{if(!me.ah||typeof me.ah!=='object')me.ah={};return me.ah};
const ahSafe=()=>!MAP||MAP.tower||MAP.arena||MAP.peak||MAP.endless||inTown(me.x,me.y);
function ahKill(T){if(!T||T.boss||T.wb||T.ahu)return;const t=now();AH.kt.push(t);while(AH.kt.length&&AH.kt[0]<t-3600000)AH.kt.shift();if(AH.kt.length>400)AH.kt.splice(0,AH.kt.length-400)}
function ahElig(){if(!me||me.dead||me.lv<50||me.gi||ahSafe())return false;if(Date.now()<(ahMe().cd||0))return false;
 const kills=AH.kt.filter(x=>x>now()-3600000).length>=300,ref=eqItems(me).some(x=>(x.r|0)>=9);return kills||ref}
function ahHP(){const L=me.lv,a=MT.filter(T=>T&&!T.boss&&!T.mini&&!T.minion&&!T.wb&&!T.un&&!T.xm&&T.d!=='pvp'&&T.hp>0&&Math.abs(T.lv-L)<=8).map(T=>T.hp).sort((x,y)=>x-y);
 const med=a.length?a[a.length>>1]:Math.max(2000,L*120);return Math.max(60000,Math.round(med*30))}

/* ---------- flow ---------- */
function ahWarn(){if(AH.s)return;AH.pre=0;AH.s=1;AH.t=now()+10000;sfx('zap');bBanner('⚡ มีบางอย่างจ้องมองคุณอยู่…','ฟ้าคำราม · อีก 10 วินาที','#9fd8ff');ahEdge(1);sys('⚡ ฟ้าคำรามอยู่ไกลๆ… มีบางอย่างกำลังตามกลิ่นคุณ')}
function ahStart(){AH.s=2;AH.rd=0;AH.gr=0;AH.gk=(R()*3)|0;if(ahMe().gd!==new Date().toDateString()||AH.gf){const k=AHG[AH.gk].k;let n=0;const f=()=>{try{if(!GD3.warm(k,n++))setTimeout(f,350)}catch(e){}};setTimeout(f,1200)}AH.end=now()+AHDUR;const lv=Math.min(160,me.lv+5);AH.mhp=AH.hp=ahHP();AH.hl=new Map();Object.assign(MT[AHT],{lv,hp:AH.mhp});ahMe().cd=Date.now()+AHCD;ahSpawn();
 bBanner('⚡ อสนีกาฬ ออกล่า!','หนีเข้าเมือง · รอดให้ครบ 3 นาที · หรือล้มมัน','#9fd8ff');sfx('mvp');shake=Math.max(shake,8);ahEdge(2)}
function ahSpawn(){const a=R()*6.283;let x=cl(me.x+Math.cos(a)*620,80,WS-80),y=cl(me.y+Math.sin(a)*620,80,WS-80);
 const m={id:AHID,t:AHT,b:-2,x,y,rx:x,ry:y,hp:AH.hp,sx:x,sy:y,dx:x,dy:y,wt:0,tg:'',f:x<me.x?1:-1,ph:0,fl:0,cd:0,atkA:0,ah:1,pz:0,cd2:now()+2500,fz:0};
 mobs.set(AHID,m);AH.m=m;AH.mapId=MAP.id;AH.lost=0;for(let i=0;i<4;i++)ahBolt(x+(R()-.5)*80,y,0)}
function ahEnd(why){const m=AH.m;if(mobs.get(AHID))mobs.delete(AHID);if(me&&me.at===AHID)me.at=0;AH.m=null;AH.s=0;AH.lost=0;ahEdge(0);ahHudSet(null);AH.chk=now()+600000;const A=ahMe();
 if(why==='safe'){A.e=(A.e|0)+1;bBanner('หนีพ้นแล้ว','อสนีกาฬคำรามแล้วหายไปในพายุ','#cfe8ff');jrAdd('ah','หนีพ้นอสนีกาฬ','มันหยุดตามที่ขอบเขตปลอดภัย… แต่ยังได้ยินเสียงฟ้าร้อง')}
 else if(why==='time'){A.e=(A.e|0)+1;bBanner('รอดแล้ว!','อสนีกาฬเลิกล่า แล้วหายไปกับสายฟ้า','#cfe8ff');jrAdd('ah','รอดจากอสนีกาฬครบ 3 นาที','มันจ้องอยู่ครู่หนึ่ง ก่อนจะหายไปกับสายฟ้า',1);if(m)for(let i=0;i<3;i++)ahBolt(m.x+(R()-.5)*60,m.y,0)}
 else if(why==='caught'){A.c=(A.c|0)+1;bBanner('ถูกจับได้…','บัฟหายหมด · SP เหลือ 0 · ช็อกไฟฟ้า 5 นาที','#ff9a9a');jrAdd('ah','ถูกอสนีกาฬจับได้','ตัวยังชาอยู่เลย… ครั้งหน้าต้องหนีให้พ้น')}
 save()}
function ahFall(m,f){AH.dd={x:m.rx,y:m.ry,f,t0:now(),map:MAP.id}}
function ahWin(m){ahFall(m,me&&me.x>m.rx?1:-1);const A=ahMe();AH.w=[(AH.w?AH.w[0]:Date.now()%1e9)+1,...[...(AH.hl||[])].filter(e=>e[1]>=AH.mhp*.02).map(e=>e[0]).slice(0,12)];AH.wT=now();try{gsPush('asani')}catch(e){}A.k=(A.k|0)+1;mobs.delete(AHID);if(me.at===AHID)me.at=0;AH.m=null;AH.s=0;ahEdge(0);ahHudSet(null);AH.chk=now()+600000;
 addItem('ah_fang');setTimeout(()=>{try{jyAsani()}catch(e){}},2600);for(let i=0;i<6;i++)ahBolt(m.x+(R()-.5)*120,m.y+(R()-.5)*40,i*80);for(let i=0;i<30;i++)addFx('pt',m.x,m.y-60,(R()-.5)*300,-R()*260,900+R()*400,{c:['#ffffff','#9fd8ff','#cfe8ff'][i%3]});
 bBanner('⚡ ล้มอสนีกาฬได้!','ได้รับ เขี้ยวอสนี · ฉายา ผู้ปราบพายุ','#ffe066');sfx('mvp');shake=Math.max(shake,10);sys(`⚡ ${me.n} ล้มอสนีกาฬได้!`);
 jrAdd('ah','ล้มอสนีกาฬได้!',AH.w.length>1?'ล้มมันได้ เพราะมีคนยืนอยู่ข้างๆ':'นักล่าแห่งพายุล้มลงต่อหน้าฉัน… มือยังสั่นอยู่เลย',1);netTick(true);try{achCheck()}catch(e){}save()}
function ahCaught(){me.buffs={};me.sp=0;me.ahShk=now()+300000;me.hp=Math.max(1,me.hp);ahEnd('caught')}

/* ---------- party help (v0.9.937) ----------
   The hunted player owns the hunter. Presence: ah [x,y,hp,mhp,facing,pz,frozen,tx,ty,lv] while it hunts, ahw [seq,…6-char ids] for 8 s after a win.
   Others in the same map get a copy (m.ah=2, m.own=peer, own negative id); their hits go out as aq [seq, owner6, dmg] and the owner applies them (same damage check as normal hits).
   Lobby presence ah:1 tells party members in other maps. Helpers who did ≥2% of its HP get 5,000 z, a fang (50%) and me.ah.h+1. */
let ahq=[],ahs=0,AHN=0;const ahrOut=()=>AH.s===2&&AH.m&&AH.mapId===(MAP&&MAP.id)?(m=>[m.x|0,m.y|0,Math.max(0,Math.ceil(m.hp)),AH.mhp|0,m.pz?(m.tx2<m.x?-1:1):(me.x>m.x?1:-1),m.pz|0,m.fz>now()?1:0,m.tx2|0,m.ty2|0,MT[AHT].lv|0,AH.m.ro>now()?1:0])(AH.m):0;
const ahwOut=()=>AH.w&&now()-AH.wT<8000?AH.w:0;
function ahRemote(peer,o,pr){const e=pr.ah,ok=Array.isArray(e)&&+e[3]>0&&!pr.dead&&!(MAP&&MAP.arena)&&!susOf(o);let m=o.ahId?mobs.get(o.ahId):null;
 if(!ok){if(o.ahId){if(m&&Array.isArray(pr.ahw)&&!pr.dead)ahFall(m,m.rf||1);mobs.delete(o.ahId);if(me&&me.at===o.ahId)me.at=0;o.ahId=0}return}
 const x=cl(+e[0]||0,0,WS),y=cl(+e[1]||0,0,WS);if(!m){o.ahId=-(1000+(++AHN));m={id:o.ahId,t:AHT,b:-2,x,y,rx:x,ry:y,sx:x,sy:y,dx:x,dy:y,wt:0,tg:'',f:1,ph:0,fl:0,cd:0,atkA:0,ah:2,own:peer,pt:0,seen:now()};mobs.set(o.ahId,m);if(me&&!me.dead){toast(`⚡ อสนีกาฬกำลังล่า ${clip(pr.n,14)} · ช่วยกันตีมัน!`);sfx('zap')}}
 const hp=cl(+e[2]||0,1,1e9);if(m.hp!=null&&hp<m.hp-1)m.fl=now();m.hp=hp;m.mhp=cl(+e[3]||1,1,1e9);m.x=x;m.y=y;m.rf=e[4]<0?-1:1;const z=cl(e[5]|0,0,2);if(z===1&&m.pz!==1)m.pt=now()+500;m.pz=z;m.fz=e[6]?now()+400:0;m.tx2=+e[7]||x;m.ty2=+e[8]||y;m.lv=cl(e[9]|0,1,200);if(e[10]){if(!(m.ro>now()-500))m.ro=now()+1300}if(AH.s!==2)MT[AHT].lv=m.lv}
function ahRemTick(dt){for(const m of mobs.values())if(m.ah===2){const o=others.get(m.own);if(!o||o.ahId!==m.id||now()-(o.lu||0)>5000){if(o)o.ahId=0;mobs.delete(m.id);if(me.at===m.id)me.at=0;continue}const k=1-Math.exp(-dt*11);m.sn=null;m.rx+=(m.x-m.rx)*k;m.ry+=(m.y-m.ry)*k}}
function ahIngest(peer,o,pr){const p6=peer.slice(0,6),s=o.s;ahRemote(peer,o,pr);
 if(Array.isArray(pr.aq)){const l=s.aq||0;if(AH.s===2&&AH.m&&!susOf(o)){const hc=hitCap(pr);for(const h of pr.aq)if(Array.isArray(h)&&h[0]>l&&h[1]===my6()&&AH.m)ahHit(AH.m,dmgChk(o,h[2],hc),p6)}s.aq=Math.max(l,mx(pr.aq))}
 if(Array.isArray(pr.ahw)&&+pr.ahw[0]>(s.ahw||0)){s.ahw=+pr.ahw[0];if(pr.ahw.slice(1,20).includes(my6()))ahHelped(pr)}}
function ahHelped(pr){if(!me)return;const A=ahMe();A.h=(A.h|0)+1;me.z+=5000;const f=R()<.5;if(f)addItem('ah_fang');renderBar();bBanner('⚡ ช่วยล้มอสนีกาฬได้!',`+5,000 z${f?' · เขี้ยวอสนี':''} · ${clip(pr.n,14)} รอดเพราะคุณ`,'#ffe066');sfx('mvp');jrAdd('ah',`ช่วย ${clip(pr.n,14)} ล้มอสนีกาฬ`,'ไม่มีใครต้องหนีพายุคนเดียว',1);save()}
/* ---------- hits ---------- */
function ahHit(m,dmg,by){if(m.ah===2){dmg=cl(+dmg|0,0,99999);const w=others.get(m.own);if(!(dmg>0)||!w)return;Q(ahq,[++ahs,String(m.own).slice(0,6),dmg],30);m.fl=now();m.hp=Math.max(1,m.hp-dmg);return}
 if(by&&AH.hl&&AH.s===2)AH.hl.set(by,(AH.hl.get(by)||0)+Math.min(m.hp,cl(+dmg|0,0,99999)));
dmg=cl(+dmg|0,0,99999);if(!(dmg>0)||AH.s!==2)return;m.hp-=dmg;m.fl=now();AH.hp=m.hp;if(m.hp<=0)ahWin(m)}
function ahBite(m){if(!me||me.dead)return;if(me.ahInv>now()){num(me.x,me.y-50,'🛡','#ffe08a',.9);return}if(me.gm&&me.god){num(me.x,me.y-50,'0','#ffb0b0',.8);return}
 const D=der(me);if(me.hp<=D.mhp*.25){if(!AH.gr&&ahGuardTry(m))return;ahCaught();return}
 const d=Math.round(D.mhp*.22);me.hp=Math.max(1,me.hp-d);me.sit=false;num(me.x,me.y-58,'⚡ '+d,'#9fd8ff',1.3);sfx('hurt');shake=Math.max(shake,9);ahBolt(me.x,me.y,0);
 if(me.hp<D.mhp*.2)ahGuardTry(m)}
function ahGuardTry(m){const A=ahMe(),dk=new Date().toDateString();if(A.gd===dk&&!AH.gf)return false;AH.gr=1;if(!(AH.gf||R()<AHGP[Math.min(2,A.gs|0)])){A.gs=Math.min(2,(A.gs|0)+1);save();return false}A.gd=dk;A.gs=0;AH.gf=0;
 const t=now(),K=AHG[AH.gk],dx=m.x-me.x,dy=m.y-me.y,d=Math.hypot(dx,dy)||1,gx=me.x+dx/d*Math.min(d*.6,90),gy=me.y+dy/d*Math.min(d*.6,90)+8;
 AH.g={x:gx,y:gy,t0:t,until:t+K.hold,k:AH.gk,side:dx<0?-1:1,hit:t,say:AHSAY[(R()*AHSAY.length)|0],out:0};
 m.fz=t+K.hold;m.pz=0;m.x=cl(gx+dx/d*165,40,WS-40);m.y=cl(gy+dy/d*85,40,WS-40);m.cd2=t+K.hold+1500;AH.pw=K.sp?t+K.run+4000:0;/* c: the stars stay a little longer */
 me.ahInv=t+K.hold;me.ahSpd=t+K.run;me.ahSpk=K.spd;if(K.sp)me.sp=Math.min(der(me).msp,me.sp+Math.round(der(me).msp*K.sp));AH.fe={x:gx,y:gy+4,map:MAP.id,until:t+180000};
 ahBolt(gx,gy,0);sfx('zap');sfx('buff');shake=Math.max(shake,7);toast(K.s);
 jrAdd('gd','มีใครบางคนยืนรับสายฟ้าแทนฉัน','พอหันกลับไปก็ไม่เห็นแล้ว… เหลือแค่ขนนกสีทอง',1);save();return true}

/* ---------- tick ---------- */
function ahTick(dt){if(!me||!MAP)return;const t=now();ahArtTick(t);ahRemTick(dt);
 if(AH.fe&&t>AH.fe.until)AH.fe=null;
 if(AH.fe&&AH.fe.map===MAP.id&&!me.dead&&dist(me.x,me.y,AH.fe.x,AH.fe.y)<46&&!(AH.g&&!AH.g.out)){addItem('ah_feather');toast('✨ ได้รับ ขนนกทอง');sfx('pick');AH.fe=null;save()}
 if(AH.g){const G=AH.g;if(!G.out&&t-G.hit>1500&&AH.m){G.hit=t;sfx('zap');shake=Math.max(shake,3)}if(!G.out&&(t>G.until||dist(me.x,me.y,G.x,G.y)>520)){G.out=t;for(let i=0;i<16;i++)addFx('pt',G.x,G.y-50,(R()-.5)*160,-R()*200,700+R()*300,{c:['#fff6c0','#ffd84a','#ffffff'][i%3]})}if(G.out&&t>G.out+600)AH.g=null}
 if(AH.s===0){if(AH.pre>0){if(t>=AH.pre){AH.pre=0;if(ahElig())ahWarn()}return}/* decided, but shown 36 s later: its pictures are made one by one meanwhile */if(t>AH.chk){AH.chk=t+600000;if(ahElig()&&R()<1/8)AH.pre=t+36000}return}
 if(me.dead){ahEnd('dead');return}
 if(AH.s===1){if(t>=AH.t){if(ahSafe()){AH.s=0;ahEdge(0);AH.chk=t+600000;return}ahStart()}return}
 if(ahSafe()){ahEnd('safe');return}
 if(t>=AH.end){ahEnd('time');return}
 const m=mobs.get(AHID);if(!m||AH.mapId!==MAP.id){if(m)mobs.delete(AHID);AH.m=null;if(!AH.lost)AH.lost=t+3000;else if(t>=AH.lost){ahSpawn();toast('⚡ อสนีกาฬตามมาแล้ว!');sfx('zap')}ahHudSet(t);return}
 AH.m=m;ahAI(m,dt,t);ahHudSet(t)}
function ahAI(m,dt,t){AH.hp=m.hp;m.sn=null;if(m.fz>t)return;const dx=me.x-m.x,dy=me.y-m.y,d=Math.hypot(dx,dy)||1;
 if(m.ro>t)return;if(!AH.rd&&!m.pz&&(d<230||(Math.abs(dx)<W/Z/2-70&&Math.abs(dy)<H/Z/2-110))){AH.rd=1;m.ro=t+1300;m.cd2=Math.max(m.cd2,t+1300);sfx('zap');shake=Math.max(shake,8);return}
 if(m.pz===1){if(t>=m.pt){m.pz=2;m.pt=t+300;m.px0=m.x;m.py0=m.y;sfx('swing')}return}
 if(m.pz===2){const k=Math.min(1,1-(m.pt-t)/300);m.x=m.px0+(m.tx2-m.px0)*k;m.y=m.py0+(m.ty2-m.py0)*k;if(k>=1){m.pz=0;m.cd2=t+3200;addFx('pt',m.x,m.y,0,0,1,{c:'#fff'});for(let i=0;i<10;i++)addFx('pt',m.x,m.y-10,(R()-.5)*260,-R()*120,500+R()*200,{c:i%2?'#9fd8ff':'#ffffff'});shake=Math.max(shake,5);if(dist(me.x,me.y,m.x,m.y)<72)ahBite(m)}return}
 if(me.dead)return;
 if(d<270&&t>m.cd2){m.pz=1;m.pt=t+500;m.tx2=cl(me.x+dx/d*55,40,WS-40);m.ty2=cl(me.y+dy/d*55,40,WS-40);m.f=dx<0?-1:1;return}
 const sp=(d>900?280:152)*dt,mv=Math.min(sp,Math.max(0,d-46));m.x=cl(m.x+dx/d*mv,40,WS-40);m.y=cl(m.y+dy/d*mv,40,WS-40)}

/* ---------- hud ---------- */
let ahEdgeEl=null,ahHudEl=null;
function ahEdge(k){if(!ahEdgeEl){ahEdgeEl=document.createElement('div');ahEdgeEl.id='ahEdge';ahEdgeEl.style.cssText='position:fixed;inset:0;pointer-events:none;z-index:40;transition:opacity .6s;opacity:0;box-shadow:inset 0 0 70px 18px rgba(80,170,255,.75);animation:ahPulse 1.2s ease-in-out infinite';document.body.appendChild(ahEdgeEl);const st=document.createElement('style');st.textContent='@keyframes ahPulse{0%,100%{filter:brightness(1)}50%{filter:brightness(1.6)}}';document.head.appendChild(st)}ahEdgeEl.style.opacity=k===1?'1':k===2?'.45':'0'}
function ahHudSet(t){if(!ahHudEl){ahHudEl=document.createElement('div');ahHudEl.id='ahHud';ahHudEl.style.cssText='position:fixed;left:50%;bottom:calc(env(safe-area-inset-bottom,0px) + 132px);transform:translateX(-50%);z-index:41;pointer-events:none;background:rgba(10,16,36,.78);border:1.5px solid #6fb8ff;border-radius:12px;padding:5px 12px 7px;color:#e8f6ff;font:700 13px sans-serif;text-align:center;min-width:170px;box-shadow:0 0 14px rgba(80,170,255,.5)';document.body.appendChild(ahHudEl)}
 if(t==null||AH.s!==2){ahHudEl.hidden=true;return}ahHudEl.hidden=false;const left=Math.max(0,AH.end-t)/1000|0,m=AH.m,d=m?dist(me.x,me.y,m.x,m.y):900,k=cl(1-d/900,0,1),col=k>.7?'#ff6a6a':k>.4?'#ffd84a':'#7fd0ff';
 const h=`⚡ อสนีกาฬ ${(left/60)|0}:${String(left%60).padStart(2,'0')}${me.ahInv>t?' · 🛡':''}<div style="height:6px;border-radius:4px;background:#22304a;margin-top:4px;overflow:hidden"><div style="height:100%;width:${(k*100)|0}%;background:${col}"></div></div>`;if(ahHudEl._h!==h){ahHudEl._h=h;ahHudEl.innerHTML=h}}

/* ---------- art ---------- */
function ahBolt(x,y,delay){AH.fr.push({x,y,t0:now()+(delay||0),s:(R()*1e6)|0})}
function ahJag(c,x0,y0,x1,y1,s,w){let S=s||1;const r=()=>(S=(S*16807)%2147483647)/2147483647;c.save();c.lineJoin='round';c.shadowColor='#8fd0ff';c.shadowBlur=16;c.strokeStyle='rgba(120,200,255,.55)';c.lineWidth=w*2.6;const P=[[x0,y0]];for(let i=1;i<8;i++){const k=i/8;P.push([x0+(x1-x0)*k+(r()-.5)*36,y0+(y1-y0)*k+(r()-.5)*10])}P.push([x1,y1]);c.beginPath();P.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.stroke();c.strokeStyle='#fff';c.lineWidth=w;c.stroke();c.restore()}
function ahDraw(m,t){const[pk,pi]=ahPose(m,t),fz=m.fz>t;
 if(m.pz===1){const k=1-(m.pt-t)/500;g.save();g.globalAlpha=.35+.4*k;g.strokeStyle='#ff7070';g.lineWidth=3;g.setLineDash([8,6]);g.beginPath();g.moveTo(m.rx,m.ry);g.lineTo(m.tx2,m.ty2);g.stroke();g.setLineDash([]);g.fillStyle='rgba(255,90,90,.25)';g.beginPath();g.ellipse(m.tx2,m.ty2,72*k,30*k,0,0,7);g.fill();g.restore()}
 g.save();g.translate(m.rx,m.ry);const f=m.ah===2?m.rf||1:m.pz?(m.tx2<m.rx?-1:1):(me&&me.x>m.rx?1:-1);
 if(m.pz===1)g.translate((R()-.5)*2,0);else if(m.pz===2){const k=cl(1-(m.pt-t)/300,0,1);g.translate(0,-Math.sin(k*3.1416)*16)}
 if(fz)g.globalAlpha=.75;if(t-m.fl<120)g.translate((R()-.5)*5,0);ahPut(ahPic(pk,pi),0,0,f);g.restore();
 const bw=110,hp=cl(m.hp/((m.ah===2?m.mhp:AH.mhp)||1),0,1);g.fillStyle='rgba(10,14,30,.8)';g.fillRect(m.rx-bw/2,m.ry-186,bw,8);g.fillStyle='#7fd0ff';g.fillRect(m.rx-bw/2+1,m.ry-185,(bw-2)*hp,6);
 g.font='bold 13px sans-serif';g.textAlign='center';g.fillStyle='#cfe8ff';g.strokeStyle='rgba(0,0,0,.7)';g.lineWidth=3;const nm=`⚡ อสนีกาฬ Lv${m.ah===2?m.lv:MT[AHT].lv}`;g.strokeText(nm,m.rx,m.ry-192);g.fillText(nm,m.rx,m.ry-192);
 if(fz){g.save();g.globalAlpha=.5+.3*Math.sin(t/90);g.fillStyle='#cfe8ff';g.font='bold 22px sans-serif';g.fillText('⚡',m.rx+(R()-.5)*30,m.ry-90);g.restore()}}
function ahOver(t){ahFallDraw(t);
 if(AH.fe&&AH.fe.map===MAP.id){const F=AH.fe;g.save();const sc=g.createRadialGradient(F.x,F.y,2,F.x,F.y,52);sc.addColorStop(0,'rgba(30,20,10,.5)');sc.addColorStop(1,'rgba(30,20,10,0)');g.fillStyle=sc;g.beginPath();g.ellipse(F.x,F.y,60,20,0,0,7);g.fill();
  if(!(AH.g&&!AH.g.out)){g.translate(F.x+6,F.y-6+Math.sin(t/400)*2);g.rotate(-.5);g.shadowColor='#ffe066';g.shadowBlur=14+6*Math.sin(t/250);g.beginPath();g.moveTo(0,-13);g.quadraticCurveTo(6,-3,0,12);g.quadraticCurveTo(-6,-3,0,-13);const q=g.createLinearGradient(0,-13,0,12);q.addColorStop(0,'#fffbe0');q.addColorStop(.5,'#ffd84a');q.addColorStop(1,'#b87410');g.fillStyle=q;g.fill();g.strokeStyle='#6e4206';g.lineWidth=1;g.stroke()}g.restore()}
 if(AH.pw>t&&AH.s===2&&!me.dead){g.save();g.globalAlpha=Math.min(1,(AH.pw-t)/600);g.translate(me.x,me.y);GD3.path(t,ahWay());g.restore()}
 if(AH.g&&MAP.id===AH.mapId){const G=AH.g,k=AHG[G.k].k,s=G.side,a=G.out?Math.max(0,1-(t-G.out)/600):Math.min(1,(t-G.t0)/250),hit=G.out?0:Math.max(0,1-(t-G.hit)/520),O={side:s,lo:!(GFX>0)},m=AH.m;
  g.save();g.globalAlpha=a;g.save();g.translate(G.x,G.y);g.scale(GDZ,GDZ);GD3.auraBack(k,t,hit,O);g.fillStyle='rgba(0,0,0,.28)';g.beginPath();g.ellipse(0,2,44,9,0,0,7);g.fill();
  g.save();if((k==='b')===(s<0))g.scale(-1,1);g.drawImage(GD3.img(k),-115,-165,230,190);g.restore();GD3.auraFront(k,t,hit,O);g.restore();
  if(hit>.35&&m&&!G.out){const x1=G.x+s*36,y1=G.y-38,q=(G.hit|0)%9973+1;GD3.bolt(m.rx-s*18,m.ry-96,x1,y1,q,2.4);GD3.bolt(m.rx-s*24,m.ry-40,x1,y1+16,q+77,1.6)}
  if(t-G.t0<2600&&!G.out){g.font='bold 15px sans-serif';const w=g.measureText(G.say).width+20,bx=G.x,by=G.y-122;g.fillStyle='rgba(255,252,236,.96)';g.strokeStyle='#c9952a';g.lineWidth=1.5;g.beginPath();g.roundRect?g.roundRect(bx-w/2,by-24,w,28,10):g.rect(bx-w/2,by-24,w,28);g.fill();g.stroke();g.fillStyle='#3a2a10';g.textAlign='center';g.fillText(G.say,bx,by-5)}
  g.restore()}
 for(let i=AH.fr.length-1;i>=0;i--){const B=AH.fr[i],k=(t-B.t0)/420;if(k<0)continue;if(k>1){AH.fr.splice(i,1);continue}g.save();g.globalAlpha=1-k;ahJag(g,B.x+(B.s%40-20),B.y-420,B.x,B.y-6,B.s,3);g.fillStyle='rgba(220,240,255,.6)';g.beginPath();g.ellipse(B.x,B.y,40*(1-k*.5),12,0,0,7);g.fill();g.restore()}
 if(AH.s===1&&me&&!me.dead&&(t/250|0)%2===0){g.save();g.font='bold 26px sans-serif';g.textAlign='center';g.shadowColor='#8fd0ff';g.shadowBlur=12;g.fillStyle='#e8f8ff';g.fillText('⚡',me.x,me.y-104);g.restore()}}

/* ---------- hooks ---------- */
{const _h=hurtMe;hurtMe=function(d,T,m,cr){if(me&&me.ahInv>now()){num(me.x,me.y-50,'🛡','#ffe08a',.9);return}return _h(d,T,m,cr)}}
{const _d=drawMob;drawMob=function(m,t,b){if(m&&m.ah){try{ahDraw(m,t)}catch(e){}return}return _d(m,t,b)}}
window.__ahGo=()=>{if(me){AH.chk=0;ahWarn()}};
