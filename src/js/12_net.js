/* ---------- network (room presence) ---------- */
let netMsg='',roomNS=null,lob=null,warping=false,lobT=0,lobCs=-1;const lobOthers=new Map();
function setNet(h){netMsg=h;updNet()}
function pBonus(){if(!me)return{n:1,c:1,b:0};const cls=new Set([baseOf(me.c)]);let n=1;for(const o of others.values()){const p=o.p;if(!p||p.dead||dist(+p.x,+p.y,me.x,me.y)>900)continue;n++;cls.add(baseOf(CLS[p.c]?p.c:'nv'))}for(const b of allBots())if(!b.dead&&dist(b.x,b.y,me.x,me.y)<=900){n++;cls.add(baseOf(b.c))}return{n,c:cls.size,b:n>1?Math.min(20,5*(cls.size-1)):0}}
function updNet(){if(!me||!MAP)return;const sz=updNet.z=!!(MAP.id==='field'&&inTown(me.x,me.y)),ml=`${sz?'<span class="szn" title="เขตปลอดภัย">🛡️</span>':''}<b>${esc(MAP.n)}</b>`;$('#net').classList.toggle('lg',MAP.n.length>15);
 setH($('#net'),ml);const pc=$('#pchip');if(!lob&&!rm){pc.hidden=false;setH(pc,netMsg&&netMsg.includes('ไม่ได้')?'ออฟไลน์':'เล่นคนเดียว');return}
 pc.hidden=!!((online||lob)&&!lobOthers.size&&!partyOpen);setH(pc,online||lob?`👥 ปาร์ตี้ ${lobOthers.size+1}${pBonus().b?` <b class="pbn">+${pBonus().b}%</b>`:''} ${partyOpen?'▴':'▾'}`:'เชื่อมต่อ…')}
setInterval(()=>{if(me&&MAP&&updNet.z!==(MAP.id==='field'&&inTown(me.x,me.y)))updNet()},500);
async function joinRoom(code){setNet('กำลังเชื่อมต่อ…');const ns=await roomP;
 if(!ns){setNet('โหมดเล่นคนเดียว');return}roomNS=ns;
 await lobJoin();await joinMap()}
async function lobJoin(){if(!roomNS||!me||lob||KICKED)return;const code=me.code;try{const r=await roomNS.join('lf-'+code);if(lob||!me||me.code!==code||KICKED){r.leave().catch(()=>{});return}lob=r;r.onPeers(onLobby,()=>{if(lob===r){lob=null;lobOthers.clear();updNet();setTimeout(lobJoin,3000)}})}catch(e){setTimeout(lobJoin,6000)}}
let peersSeen=true,joinTok=0,elT=0;
async function joinMap(){if(!roomNS||!me)return;const mid=MAP.id,tok=++joinTok,name=('lf-'+me.code+'.'+mid).slice(0,48);let r=null;peersSeen=false;setTimeout(()=>{if(joinTok===tok)peersSeen=true},2500);
 try{r=await roomNS.join(name)}catch(e){if(joinTok===tok){peersSeen=true;setNet('เข้าห้องแมพไม่ได้ — เล่นคนเดียว');setTimeout(()=>{if(joinTok===tok&&me&&!rm&&!KICKED&&MAP&&MAP.id===mid)joinMap()},6000)}return}
 if(tok!==joinTok||!MAP||MAP.id!==mid){r.leave().catch(()=>{});return}
 rm=r;r.onPeers(ch=>{if(rm===r){peersSeen=true;onPeers(ch)}},()=>{if(rm===r){rm=null;others.clear();hostPeer=myPeer;updNet();setTimeout(()=>{if(me&&!rm&&!KICKED&&MAP&&MAP.id===mid)joinMap()},3000)}});r.onConnection(c=>{if(rm===r){online=c;updNet()}})}
function onLobby(ch){const live=new Set(),dup=dupPeers(ch.peers,p=>p.jt);
 for(const p of ch.peers){if(p.sameTab||p.kind!=='viewer'||dup.has(p.peer))continue;const pr=p.presence;if(!pr||typeof pr.n!=='string')continue;live.add(p.peer);let o=lobOthers.get(p.peer);
  if(!o){o={p:pr,by:p.by||null,ch:Array.isArray(pr.ch)?+pr.ch[0]||0:0};lobOthers.set(p.peer,o);if(me)sys(`${clip(pr.n,14)} เข้ามาในปาร์ตี้`)}
  else if(o.p!==pr){if(pr.ah===1&&!(o.p&&o.p.ah===1)&&me&&MAP&&pr.map!==MAP.id&&MAPS[pr.map])sys(`⚡ ${clip(pr.n,14)} กำลังถูกอสนีกาฬล่าอยู่ที่${MAPS[pr.map].n} · ไปช่วยกัน!`);o.p=pr;if(Array.isArray(pr.ch)&&+pr.ch[0]>o.ch){o.ch=+pr.ch[0];showChat(p.peer,pr)}}}
 for(const k of[...lobOthers.keys()])if(!live.has(k)){sys(`${clip(lobOthers.get(k).p.n,14)} ออกจากปาร์ตี้`);lobOthers.delete(k)}updNet()}
function showChat(peer,pr){{const by=(others.get(peer)||{}).by||(lobOthers.get(peer)||{}).by;if(by&&gmMuted(by))return}const nm=esc(clip(pr.n,14)),em=EMO[pr.ch[2]],o=others.get(peer),far=MAPS[pr.map]&&pr.map!==MAP.id?` <span style="opacity:.75">(${esc(MAPS[pr.map].n)})</span>`:'';
 if(pr.ch[3]){if(me&&me.gd&&me.gd.id===String(pr.ch[3]))logAdd(`<span class="g">[กิลด์] <b>${nm}</b>${far}: ${esc(clip(pr.ch[1],70))}</span>`);return}
 if(em){if(o){o.emo=em;o.et=now()}logAdd(`<span class="c">* <b>${nm}</b>${far} ${esc(em)}</span>`)}else{const msg=clip(pr.ch[1],70);if(o){o.bub=msg;o.bt=now()}logAdd(`<span class="c"><b>${nm}</b>${far}: ${esc(msg)}</span>`)}}
function lobTick(){if(!lob||!me)return;const t=now();if(t<lobT&&cs===lobCs)return;lobT=t+1000;lobCs=cs;const D=der(me);
 lob.presence({jt:me.jt,n:me.n,c:me.c,lv:me.lv,jl:me.jlv,map:MAP.id,hp:Math.ceil(me.hp),mhp:D.mhp,dead:me.dead?1:0,gm:me.gm?1:0,gd:me.gd?me.gd.id:'',ah:AH.s===2?1:0,ch:myChat}).catch(()=>{})}
const fadeEl=document.createElement('div');fadeEl.style.cssText='position:fixed;inset:0;background:#0b1020;opacity:0;pointer-events:none;transition:opacity .25s;z-index:7;display:flex;align-items:center;justify-content:center;color:#c9d4f2;font-size:15px';document.body.appendChild(fadeEl);
/* v0.9.9933 ENT.on = the cover is closed and pictures are being made as fast as possible (bWarmTick, propWarm); need = jobs of monsters near you still waiting */
const ENT={on:0,t0:0,n:0,need:0,op:0,l:0,k:0,e:0};/* v0.99641 op = the game was just opened: nothing is kept yet, so the cover waits longer; l = last frame; k = which cover */
function entBegin(op){glyWarm();ENT.on=1;ENT.op=op?1:0;ENT.t0=ENT.l=performance.now();ENT.n=0;ENT.need=0;const k=++ENT.k,W=()=>{if(!ENT.on||ENT.k!==k)return;if(performance.now()-ENT.l>2100)entEnd();else setTimeout(W,400)};setTimeout(W,2200)/* no frames (hidden tab): open anyway */;fadeEl.textContent=op?'กำลังเปิดฉาก…':''}
function entEnd(){if(ENT.on)ENT.e=performance.now();ENT.on=0;ENT.op=0;PW.q.length=0;fadeEl.style.transition='opacity .25s';fadeEl.style.opacity='0'}
function entTick(){if(!ENT.on)return;const T=performance.now();ENT.l=T;ENT.n++;if(ENT.n===1)ENT.t0=T;/* v0.99641: the first frame of a map (ground, light) took 0.94 s on the owner's phone and used up the whole time, so the cover opened after one frame with nothing made. The time counts from its end */const np=NPB.n;NPB.n=0;const d=T-ENT.t0,near=np||ENT.op&&(ENT.n<3||BWQ.some(j=>j[0]!=='b'));if(d>(ENT.op||tnLeft()?2600:PW.q.some(q=>!'inP'.includes(q[0]))?1800:MAP&&MAP.peak&&!PKM.O?1400:1200/* v0.99644 was 800, or 0.2 s with the big ones still to be made: they then were made while you took your first steps */)||(!PW.q.some(q=>!'inP'.includes(q[0]))&&d>200&&ENT.n>2&&!near&&!tnLeft()&&(ENT.op&&d>1400||!BWQ.length&&!icAhead())&&ENT.need<=0&&!PWQ.length&&!(MAP&&MAP.peak&&!PKM.O)))entEnd()}
async function warp(id,x,y){if(warping||!MAPS[id]||!me)return;if(me.lfk&&!me.dead){if(now()>lfWarnT){lfWarnT=now()+2500;toast('ลงจากจักรกลก่อนถึงจะวาร์ปได้')}return}if(me.vd)vendClose();warping=true;fadeEl.style.transition='opacity .15s';fadeEl.style.opacity='1';
 const old=rm;rm=null;others.clear();hostPeer=myPeer;joinTok++;if(old)Promise.resolve().then(()=>old.leave()).catch(()=>{});
 await new Promise(r=>setTimeout(r,180));
 setMap(id);me.x=x;me.y=y;me.tx=x;me.ty=y;me.at=0;me.pend='';me.pick=0;me.npc=null;me.cast=null;me.plock=1;me.jt=Date.now();cam.x=x;cam.y=y-26;closeDlg();
 save(true);sys(`เข้าสู่ ${MAP.n}`);toast(MAP.n);warping=false;updNet();joinMap();if(window.__noent)setTimeout(entEnd,200);else entBegin()}
/* a page that was closed or lost its line stays in the room until the server notices (up to a minute). Of one account only the newest entry counts, and my own older ones never do (v0.9.9921) */
function dupPeers(L,t0){const S=new Set(),B=new Map();for(const p of L){if(p.sameTab||!p.by||!p.presence)continue;if(cloud.uid&&p.by===cloud.uid&&!window.__twins){S.add(p.peer);continue}const o=B.get(p.by),v=+t0(p.presence)||0;if(!o)B.set(p.by,{k:p.peer,v});else if(v>o.v){S.add(o.k);B.set(p.by,{k:p.peer,v})}else S.add(p.peer)}return S}
const mx=a=>Array.isArray(a)?a.reduce((v,e)=>Math.max(v,Array.isArray(e)?+e[0]||0:0),0):0;
function onPeers(ch){const live=new Set(),chg=[],dup=dupPeers(ch.peers,p=>p.jt);
 for(const p of ch.peers){if(p.sameTab){myPeer=p.peer;continue}if(dup.has(p.peer))continue;const pr=p.presence;if(!pr||typeof pr.n!=='string'||p.kind!=='viewer'||banned(p.by))continue;if(pr.gmh===1&&p.by&&p.by===GMS.ou)continue;live.add(p.peer);
  let o=others.get(p.peer);
  if(!o){o={p:pr,by:p.by||null,lu:now(),rx:+pr.x||0,ry:+pr.y||0,s:{h:mx(pr.h),su:mx(pr.su),fx:mx(pr.fx),pk:mx(pr.pk),kf:mx(pr.kf),sm:mx(pr.sm)},f:1,wk:0,bub:'',bt:0,atkA:0,shout:null,emo:'',et:0};others.set(p.peer,o);try{susCheck(p.peer,o,pr)}catch(e){}}
  else if(o.p!==pr){{const op=o.p||{},tn=now();if(pr.dead&&!op.dead)o.dtT=tn;else if(!pr.dead&&(+pr.hp||0)<(+op.hp||0))o.huT=tn;if(op.lv!=null&&((+pr.lv|0)>(+op.lv|0)||(+pr.jl|0)>(+op.jl|0)))o.chT=tn}o.p=pr;if(p.by)o.by=p.by;o.lu=now();chg.push([p.peer,o,pr]);try{susCheck(p.peer,o,pr)}catch(e){}}
  snap(o,+pr.x||0,+pr.y||0)}
 for(const k of[...others.keys()])if(!live.has(k))others.delete(k);
 electHost();for(const[k,o,pr]of chg)ingest(k,o,pr);if(!isHost()){const h=others.get(hostPeer);if(h)syncFromHost(h.p)}updNet()}
function ingest(peer,o,pr){const s=o.s,p6=peer.slice(0,6);if(typeof pr.v==='string'&&pr.v!==VER&&vNew(pr.v,VER))updAsk(6e4);
 if(Array.isArray(pr.pk)){const l=s.pk||0;for(const h of pr.pk)if(Array.isArray(h)&&h[0]>l&&h[1]===my6())pvHurt(peer,o,h[2]);s.pk=Math.max(l,mx(pr.pk))}
 if(Array.isArray(pr.sm)){const l=s.sm||0;for(const h of pr.sm)if(Array.isArray(h)&&h[0]>l)smnReq(peer,o,h);s.sm=Math.max(l,mx(pr.sm))}
 if(Array.isArray(pr.kf)){const l=s.kf||0;for(const h of pr.kf)if(Array.isArray(h)&&h[0]>l)pvFeed(h);s.kf=Math.max(l,mx(pr.kf))}
 if(Array.isArray(pr.h)){const l=s.h;if(!susOf(o)){const hc=hitCap(pr);for(const h of pr.h)if(Array.isArray(h)&&h[0]>l&&isHost())hostHit(+h[1],dmgChk(o,h[2],hc),typeof h[6]==='string'&&pr.gm&&BOTRE.test(h[6])?h[6]:p6,h[3]===1,+h[4]||0,+h[5]||0)}s.h=Math.max(l,mx(pr.h))}
 if(Array.isArray(pr.su)){const l=s.su;for(const h of pr.su)if(Array.isArray(h)&&h[0]>l){if(h[1]===my6())applySup(String(h[2]),h[3],h[4]);if(isHost())bSup(p6,String(h[1]))}s.su=Math.max(l,mx(pr.su))}
 if(Array.isArray(pr.fx)){const l=s.fx;for(const e of pr.fx)if(Array.isArray(e)&&e[0]>l&&typeof e[1]==='string')playFx(e.map((v,i)=>i===1?v:+v||0),o);s.fx=Math.max(l,mx(pr.fx))}
 try{ahIngest(peer,o,pr)}catch(e){}
 if(me)vendIngest(peer,o,pr)}
function electHost(){let best=me&&!(me.gi&&cloud.gm)?{peer:myPeer,jt:me.jt}:null;
 const tn=now();for(const[k,o]of others){if(tn-(o.lu||0)>4000||susOf(o))continue;const jt=+o.p.jt||9e15;if(!best||jt<best.jt||(jt===best.jt&&k<best.peer))best={peer:k,jt}}
 const was=isHost();hostPeer=best?best.peer:myPeer;if(!was&&isHost()){filled=true;for(const m of mobs.values()){if(m.pv||m.ah)continue;m.x=m.rx;m.y=m.ry;m.sn=null;adoptMob(m)}}}
let synced=false;function syncFromHost(pr){if(!Array.isArray(pr.m)||(MAP&&MAP.arena))return;if(MAP.tower&&Array.isArray(pr.tw))TW={m:String(pr.tw[4]||'').split(',').filter(k=>ETMN[k]).slice(0,3),r:String(pr.tw[0]||'').slice(0,10),f:cl(pr.tw[1]|0,0,MAP.endless?999:TWF.length),s:cl(pr.tw[2]|0,0,MAP.endless?5:4),t:now()+cl(+pr.tw[3]||0,0,60000)};if(Array.isArray(pr.ev))for(const e of pr.ev)if(Array.isArray(e))addEv(hostPeer,e);if(typeof pr.ba==='number')bossAt=pr.ba>=0?now()+cl(pr.ba,0,3600)*1000:0;if(MAP.id==='field'&&pr.wd>0&&pr.wd===wbPhase().h)wbMark(pr.wd);const ids=new Set();
 for(const a of pr.m){if(!Array.isArray(a))continue;const[id,t,x,y,hp,tg,st]=a;if(!Number.isInteger(t)||!MT[t]||!Number.isFinite(+x)||!Number.isFinite(+y))continue;ids.add(id);let m=mobs.get(id);if(m&&m.t!==t){m.t=t;if(MT[t].un&&synced&&me)uAnnounce(m)}
  if(!m){m={id,t,x,y,rx:x,ry:y,hp,sx:x,sy:y,dx:x,dy:y,wt:0,tg:'',f:1,ph:R()*6,fl:0,cd:0,atkA:0};mobs.set(id,m);if(MT[t].mini&&synced&&me)sys(`★ ${MT[t].n} ปรากฏตัวแล้ว!`);if(MT[t].rar&&synced&&me)sys(`✦ ${MT[t].n} โผล่มาแล้ว! ระวังโดนดูด SP`);if(MT[t].boss&&synced&&me)sys(`${MT[t].n} ปรากฏตัวแล้ว!`);if(MT[t].un&&synced&&me)uAnnounce(m)}
  m.x=+x;m.y=+y;snap(m,m.x,m.y);m.hp=+hp;m.st=st===1||st===2||st===3?st:0;m.ex=a[7]===1?1:0;m.sm=typeof a[8]==='string'?a[8].slice(0,6):'';m.sme=+a[9]>0?now()+(+a[9])*1000:0;m.tg=typeof tg==='string'?tg:'';if(id>=nextId)nextId=id+1}
 for(const[id,m]of[...mobs])if(!ids.has(id)&&!m.ah){deadPos.set(id,{x:m.rx,y:m.ry,f:m.f});mobs.delete(id)}if(deadPos.size>60)deadPos.clear();
 if(!synced&&Array.isArray(pr.k))for(const k of pr.k)if(Array.isArray(k))seenK.add(k[0]);
 if(Array.isArray(pr.k))for(const k of pr.k)if(Array.isArray(k)){if(k[0]>=nextId)nextId=k[0]+1;onKill(k[0],k[1],+k[2],+k[3],k[4],k[5],k[6]===1)}synced=true}
const ENC=new TextEncoder();let netT=0;function netTick(force){if(!rm||!me||(!force&&now()<netT))return;if(me.gi&&cloud.gm){netT=now()+400;rm.presence({gmh:1}).catch(()=>{});return}netT=now()+120;const D=der(me);
 const o={v:VER,ss:me.sts?((me.sts.stun||0)>now()?1:(me.sts.frz||0)>now()?2:(me.sts.psn||0)>now()?3:0):0,hid:me.hid>now()?1:0,hb:Date.now()/1000|0,n:me.n,c:me.c,lv:me.lv,jl:me.jlv,hr:me.hr,hs:me.hs|0,x:me.x|0,y:me.y|0,hp:Math.ceil(me.hp),mhp:D.mhp,wt:D.wt,wr:(wep(me)||{}).r|0,tl:me.ttl&&ACHM[me.ttl]?me.ttl:'',hv:lookHv(me),lus:luFull(me)?1:0,jy:jyJob(me.c)?Math.min(7,(me.jyS|0)>>1)|(me.jmh?8:0):0,ln:lnOut(),ah:ahrOut(),ahw:ahwOut(),aq:liveQ(ahq,4000),hrf:hrfOf(me),ey:lookEv(me),gy:lookGy(me),mo:lookMv(me),sd:shOf(me),we:weOf(D.el),ar:arOf(me),ws:wsOf(me),ax:axOf(me),skn:sknOf(me),pik:me.pike&&me.pkOn?1:0,...(()=>{const q=lfOut();return{lfk:q[0],lfe:q[1]}})(),pv:MAP&&MAP.arena?pvStats():0,pk:MAP&&MAP.arena?liveQ(phq,3000):0,kf:MAP&&MAP.arena?liveQ(kfq,8000):0,sm:liveQ(smq,4000),jt:me.jt,sit:me.sit?1:0,dead:me.dead?1:0,f:me.f,cast:me.cast?1:0,cg:me.cast&&me.cast.gx!=null?[me.cast.id,me.cast.gx|0,me.cast.gy|0]:0,gz:GZ.length?GZ.slice(-2).map(z=>[z.id,z.x|0,z.y|0]):0,h:liveQ(hits,4000),su:liveQ(sups,4000),fx:liveQ(fxq,2000),gm:me.gm?1:0,bo:botOut(),fid:me.fid||'',es:MAP&&MAP.endless?me.etSel|0:0,eb:etBest(me),pt:me.pet?[me.pet.d,clip(me.pet.n,12),me.pet.rb?1:0,me.pet.rc||0]:null,lg:lgV(),vd:me.vd?vdOut():null,vq:vLive(VQ),va:vLive(VA,60000),vw:vWm(),gd:me.gd?[me.gd.id,me.gd.n,me.gd.e,crFix(me.gd.cr,me.gd.e),me.gd.o?1:0]:null,gi:GI&&now()-GI.t<20000?GI:null,tr:TR?{w:TR.peer.slice(0,6),s:TR.s,k:TR.k,o:TR.s==='open'?trOffer():TR.lockO||[],z:TR.s==='open'?0:TR.z|0}:null};
 if(isHost()&&!MAP.arena){o.m=[...mobs.values()].filter(m=>!m.ah).map(m=>m.sm?[m.id,m.t,m.x|0,m.y|0,Math.ceil(m.hp),m.tg,m.st|0,m.ex?1:0,m.sm,m.sme?Math.max(1,Math.ceil((m.sme-now())/1000)):0]:m.st||m.ex?[m.id,m.t,m.x|0,m.y|0,Math.ceil(m.hp),m.tg,m.st|0,m.ex?1:0]:[m.id,m.t,m.x|0,m.y|0,Math.ceil(m.hp),m.tg]);o.k=kills;{const tn=now();o.ev=bev.filter(x=>tn-x.t<2500).map(x=>{const e=x.e.slice();e[5]=Math.max(0,e[5]-(tn-x.t));return e})}o.ba=bossAt?Math.max(0,Math.ceil((bossAt-now())/1000)):-1;{const h=wbPhase().h;o.wd=MAP.id==='field'&&wbDone(h)?h:null}o.tw=MAP.tower?[TW.r,TW.f,TW.s,Math.max(0,TW.t-now())|0,Array.isArray(TW.m)?TW.m.join(','):'']:null}else{o.m=null;o.k=null;o.ba=null;o.wd=null;o.ev=null;o.tw=null}
 const sz=()=>ENC.encode(JSON.stringify(o)).length;
 if(sz()>3800){o.fx=o.fx.slice(-4);if(o.k)o.k=o.k.slice(-4)}
 if(sz()>3800){o.h=o.h.slice(-10);o.su=o.su.slice(-4)}
 if(sz()>3900){o.fx=[];o.su=o.su.slice(-2);if(o.k)o.k=o.k.slice(-2)}
 if(sz()>4000){o.va=o.va.slice(-3);o.vw=(o.vw||[]).slice(-4);o.h=o.h.slice(-4);if(o.ev)o.ev=o.ev.slice(-2);o.gi=null;o.pt=null}
 if(sz()>4050&&o.m)while(o.m.length>10&&sz()>4050)o.m.length-=5;
 o.gmh=0;rm.presence(o).catch(()=>{})}

