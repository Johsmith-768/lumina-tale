P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
data=open(P+'tools/v0818_data.js').read();code=open(P+'tools/v0818.js').read()
# 1 data after the PvP pseudo-monster (all MT/IT tables are complete here)
i=s.index("const PVLV=30,PVT=MT.push(");j=s.index("\n",i)+1;s=s[:j]+data+s[j:]
# 2 code
rep("function drawPlayer(o,x,y,t,mine){g.save();",code+"\nfunction drawPlayer(o,x,y,t,mine){if(WEV[o.ey]&&!o.__w&&!o.dead){wingPlayer(o,x,y,t,()=>{o.__w=1;try{drawPlayer(o,x,y,t,mine)}finally{o.__w=0}},GFX>0&&(mine||(GFX>1&&!CROWD)));return}g.save();")
# 3 eye codes + prism glasses
rep("const EVS=['gl','pt','sg','ig','hg','ms']","const EVS=['gl','pt','sg','ig','hg','ms','pg','ws','wd','wl','wa','wp','wr']")
rep("\n if(e==='gl'||e==='ig'){","\n if(e==='pg'){g.lineWidth=.8;g.strokeStyle='#c8a050';for(const x of[5.2,-.8]){g.beginPath();g.moveTo(x,-43.1);g.lineTo(x+2.9,-40.2);g.lineTo(x,-37.3);g.lineTo(x-2.9,-40.2);g.closePath();const gr=g.createLinearGradient(x-2.9,-43,x+2.9,-37.4);RBC.forEach((c,i)=>gr.addColorStop(i/5,c));g.fillStyle=gr;g.fill();g.stroke()}g.beginPath();g.moveTo(2.1,-40.4);g.lineTo(2.3,-40.4);g.moveTo(-3.7,-40.4);g.lineTo(-10.6,-42.2);g.stroke()}\n if(e==='gl'||e==='ig'){")
# 4 icons
rep(" case'card':iconCard(I,id,col);break;"," case'pwing':{const W=WNG[WEV[I.ev]];if(W){g.save();g.translate(0,10);g.scale(.27,.27);for(const sd of[-1,1]){g.save();g.translate(sd*3,-30);g.scale(sd,1);g.rotate(-.12);W.draw(400,false);g.restore()}g.restore()}break}\n case'pshard':case'uprism':case'ucloak':case'uglass':case'uegg':g.save();g.translate(-24,-24);g.scale(.6,.6);UIC[I.ic](g);g.restore();break;\n case'card':iconCard(I,id,col);if(I.prism){g.save();g.setTransform(2,0,0,2,48,48);g.beginPath();g.roundRect?g.roundRect(-14,-18,28,36,4):g.rect(-14,-18,28,36);const gr=g.createLinearGradient(-14,-18,14,18);RBC.forEach((c,i)=>gr.addColorStop(i/5,c));g.strokeStyle=gr;g.lineWidth=2.6;g.stroke();g.restore()}break;")
rep("function rar(id){const I=IT[id];if(!I)return'common';","function rar(id){const I=IT[id];if(!I)return'common';if(I.uq)return'boss';")
rep("function cardTier(id){const I=IT[id];if(!I||I.k!=='card')return'';","function cardTier(id){const I=IT[id];if(!I||I.k!=='card')return'';if(I.prism)return'b';")
rep("const BK=['aef',","const BK=['prz','ucl','pgl','aef',")
# 5 spawning + host AI
rep("eliteRoll(spawnMob(s.t,s.x,s.y,b));spawnT[b]=t+RESPAWN","uniqRoll(eliteRoll(spawnMob(s.t,s.x,s.y,b)));spawnT[b]=t+RESPAWN")
rep("for(const m of mobs.values()){const T=MT[m.t];if(m.ps>t&&t>=(m.psn||0))","for(const m of mobs.values()){const T=MT[m.t];if(T.un)uTick(m,T,t,dt,pl);if(m.ps>t&&t>=(m.psn||0))")
rep("m.lh=now();dmg=cl(+dmg|0,0,99999);","m.lh=now();dmg=cl(+dmg|0,0,99999);{const UT=MT[m.t];if(UT.un||UT.umn){if(UT.un&&uShield(m))dmg=Math.max(1,Math.round(dmg*.2));m.dm=m.dm||{};m.dm[by]=(m.dm[by]||0)+dmg;for(const o of mobs.values())if(!o.tg&&(MT[o.t].un||MT[o.t].umn)&&MT[o.t].ub===UT.ub&&dist(o.x,o.y,m.x,m.y)<700)o.tg=by}}")
rep("\n let mvp='';if(T.boss&&m.dm)","\n if(T.un){if(m.dm){const hit=new Set(Object.keys(m.dm));for(let i=ps.length-1;i>=0;i--)if(!hit.has(ps[i]))ps.splice(i,1)}if(MAP)uqS().cd=now()+(30+R()*30)*60000;if(uAff(m)==='burst')bossEvent('nova',m.x|0,m.y|0,220,1400,m.t)}else if(MAP&&!T.minion&&!T.boss&&!T.mini&&!m.sm&&!m.pv)uqS().k++;\n let mvp='';if(T.boss&&m.dm)")
rep("rollDrops(T,x,y,ex);","if(T.un)uLoot(T,x,y);else rollDrops(T,x,y,ex);")
rep(" if(me&&Array.isArray(ps)&&ps.includes(my6())){questKill(t);"," if(T.un)sys(`🌈 ${T.n} ถูกล้มแล้ว!`);\n if(me&&Array.isArray(ps)&&ps.includes(my6())){questKill(t);")
rep("if(MT[t].boss&&synced&&me)sys(`${MT[t].n} ปรากฏตัวแล้ว!`)}","if(MT[t].boss&&synced&&me)sys(`${MT[t].n} ปรากฏตัวแล้ว!`);if(MT[t].un&&synced&&me)uAnnounce(m)}")
rep("ids.add(id);let m=mobs.get(id);","ids.add(id);let m=mobs.get(id);if(m&&m.t!==t){m.t=t;if(MT[t].un&&synced&&me)uAnnounce(m)}")
# 6 monster drawing
rep("const ex=!!m.ex&&!m.dying,EK=ex?1.22:1,erg=ex?ERGB[T.el]||ERGB.n:'';","const ex=!!m.ex&&!m.dying,EK=ex?1.22:1,erg=ex?ERGB[T.el]||ERGB.n:'';const UT=!!T.un&&!m.dying&&!m.pet,UM=!!T.umn&&!m.dying,USH=UT&&uShield(m);if(UT&&GFX>0)unUnder(m,T,t,USH);")
rep("if(ex&&GFX>0){const G2=eGlow(S,erg);","if(UT&&GFX>0)unGlow(S,t);else if(UM&&GFX>0)unGlow(S,t,m.id);if(ex&&GFX>0){const G2=eGlow(S,erg);")
rep("g.restore();\n if(ex&&GFX>0)for(let i=0;i<4;i++)","g.restore();if(UT&&GFX>0)unSpark(m,T,t,USH);\n if(ex&&GFX>0)for(let i=0;i<4;i++)")
rep("if(m.hp<MH||tg||T.boss||m.ex){const w=T.boss?90:m.ex?52:40;","if(m.hp<MH||tg||T.boss||m.ex||T.un){const w=T.boss||T.un?90:m.ex?52:40;")
rep("g.fillStyle=T.boss?'#c34cff':m.ex?`rgb(${ERGB[T.el]||ERGB.n})`:'#f04a4a';","g.fillStyle=T.un?`hsl(${(t/6)%360},90%,62%)`:T.boss?'#c34cff':m.ex?`rgb(${ERGB[T.el]||ERGB.n})`:'#f04a4a';")
rep(" if(m.ex&&!T.boss){label("," if(T.un)label(`🌈 ${T.n} · ${UAFN[uAff(m)]} Lv${T.lv}`,m.rx,top,`hsl(${(t/6)%360},100%,82%)`,12);else if(m.ex&&!T.boss){label(")
rep("if(!T||!(T.boss||T.mini||m.ex||m.pv)||","if(!T||!(T.boss||T.mini||m.ex||m.pv||T.un)||")
rep("for(const m of mobs.values()){const B=MT[m.t].boss;q.fillStyle=B?'#b04cff':'#e04848';","const UGL=me&&der(me).eb.pgl;for(const m of mobs.values()){const B=MT[m.t].boss;if(UGL&&MT[m.t].un){q.fillStyle=`hsl(${(t/4)%360},95%,60%)`;q.beginPath();q.arc(m.rx*s,m.ry*s,6,0,7);q.fill();q.strokeStyle='#fff';q.lineWidth=1.5;q.stroke();continue}q.fillStyle=B?'#b04cff':'#e04848';")
# 7 player side effects
rep("function dealt(m,dmg,prov,st,sd){m.fl=now();if(m.pv){pvHit(m,dmg);return}","function dealt(m,dmg,prov,st,sd){m.fl=now();if(m.pv){pvHit(m,dmg);return}dmg=uHitMod(m,dmg);")
rep("me.hp-=d;me.sit=false;if(cr)","me.hp-=d;me.sit=false;if(me.hp>0&&D.eb.ucl&&me.hp<D.mhp*.25&&!(me.uclT>now())){me.uclT=now()+90000;me.hid=now()+3000;addFx('txt',me.x,me.y-95,0,0,1400,{s:'ผ้าคลุมรุ้ง!',c:'#ff9ad8'});sfx('buff')}if(cr)")
rep("const D=der(me);me.potCd=now()+350;","const D=der(me);me.potCd=now()+350;if(id==='uegg'){uEgg(x);return}")
# 8 pets
rep("hu:cl(+s.pet.hu||0,0,100)}","hu:cl(+s.pet.hu||0,0,100),rb:s.pet.rb?1:0}")
rep("pt:me.pet?[me.pet.d,clip(me.pet.n,12)]:null","pt:me.pet?[me.pet.d,clip(me.pet.n,12),me.pet.rb?1:0]:null")
rep("function drawPet(x,y,d,f,nm,t,mv,emo){const ti=petMT(d);if(ti<0)return;const b=mv?Math.abs(Math.sin(t/140))*4:0;g.save();g.translate(x,y-b);g.scale(.58,.58);","function drawPet(x,y,d,f,nm,t,mv,emo,rb){const ti=petMT(d);if(ti<0)return;const b=mv?Math.abs(Math.sin(t/140))*4:0;g.save();g.translate(x,y-b);g.scale(.58,.58);if(rb&&GFX>0)g.filter=`hue-rotate(${(t/6)%360}deg) saturate(1.5)`;")
rep("clip(String(p.pt[1]||''),12),t,o.petMv,null)","clip(String(p.pt[1]||''),12),t,o.petMv,null,p.pt[2]===1)")
rep("me.pet.n,t,me.petMv,me.petEmo)","me.pet.n,t,me.petMv,me.petEmo,!!me.pet.rb)")
# 9 save
rep("ws:me.ws||null,ts:tsNext(","ws:me.ws||null,uk:Array.isArray(me.uk)?me.uk.filter(Number.isInteger).slice(0,300):[],lud:typeof me.lud==='string'?me.lud.slice(0,12):'',ts:tsNext(")
# 10 bound items
rep("function doSell(u,q){const x=invFind(u);if(!x||isEq(x)||!dlgNpc)return;","function doSell(u,q){const x=invFind(u);if(!x||isEq(x)||!dlgNpc||IT[x.id].nt)return;")
rep("function cfSell(u,all){const x=invFind(u);if(!x||isEq(x))return;","function cfSell(u,all){const x=invFind(u);if(!x||isEq(x))return;if(IT[x.id]&&IT[x.id].nt){toast('ไอเทมผูกกับตัวละคร ขายไม่ได้');return}")
rep("const L=me.inv.filter(x=>!isEq(x)&&IT[x.id]&&IT[x.id].k!=='quest');","const L=me.inv.filter(x=>!isEq(x)&&IT[x.id]&&IT[x.id].k!=='quest'&&!IT[x.id].nt);")
rep("me.inv.filter(x=>!isEq(x)&&!TR.offer.find(o=>o.u===x.u))","me.inv.filter(x=>!isEq(x)&&!(IT[x.id]&&IT[x.id].nt)&&!TR.offer.find(o=>o.u===x.u))")
rep("const x=invFind(d.tradd);if(x&&!isEq(x)){","const x=invFind(d.tradd);if(x&&!isEq(x)&&!IT[x.id].nt){")
rep("const x=invFind(u);if(!x||isEq(x))return'';","const x=invFind(u);if(!x||isEq(x))return'';if(IT[x.id]&&IT[x.id].nt)return'ไอเทมผูกกับตัวละคร เก็บคลังร่วมไม่ได้';")
# 11 crafting: prism tab
i=s.index("const CRR=[");d=0;j=i+len("const CRR=")
while True:
    ch=s[j]
    if ch=='[':d+=1
    elif ch==']':
        d-=1
        if d==0:break
    j+=1
j=s.index(';\n',j)+1
add="\nCRR.push(['wseraph',1,[['pshard',300]],30000,'prism','field'],['wdragon',1,[['pshard',300]],30000,'prism','field'],['wluna',1,[['pshard',300]],30000,'prism','field'],['wastral',1,[['pshard',400]],50000,'prism','field'],['wphoenix',1,[['pshard',600]],80000,'prism','field'],['wprism',1,[['pshard',800]],150000,'prism','field']);for(const i in UQT){const pc=MT[UQT[i][0]].pc;if(pc)CRR.push([pc,1,[['pshard',500]],50000,'prism','uk:'+i])}"
s=s[:j]+add+s[j:]
rep("function crOpen(r){return r[5]==='field'||","function crOpen(r){if(String(r[5]).startsWith('uk:'))return Array.isArray(me.uk)&&me.uk.includes(+String(r[5]).slice(3));return r[5]==='field'||")
rep("['cos','ของแต่ง'],['mat','วัสดุ']]","['cos','ของแต่ง'],['mat','วัสดุ'],['prism','🌈 ปริซึม']]")
rep("L=CRR.map((r,i)=>[r,i]).filter(([r])=>crTab==='all'||(crTab==='can'?crCan(r):r[4]===crTab));","L=CRR.map((r,i)=>[r,i]).filter(([r])=>(!String(r[5]).startsWith('uk:')||crOpen(r))&&(crTab==='all'||(crTab==='can'?crCan(r):r[4]===crTab)));")
# 12 version + news
rep("const VER='0.8.17',NEWSD='3 ธ.ค.',NEWSN=4;","const VER='0.8.18',NEWSD='4 ธ.ค.',NEWSN=4;")
NEWS=["🪽 ปีก 6 แบบ (ช่องตา): เซราฟ · มังกรตะวันตก · ผีเสื้อมอร์โฟ · ผลึกดารา · ฟีนิกซ์ · ปริซึม — ใส่แล้วตัวลอย ร่อนไปมา ออร่าเรืองรอบปีก",
 "🌈 มอนยูนีกสายรุ้ง: มอนทั่วไปทุกแมพมีโอกาสเกิดเป็นยูนีกระดับมินิบอสเอนเกม พร้อมบริวาร 4 ตัว (บริวารยังอยู่ = บอสมีโล่) · ไม่โจมตีก่อน · สุ่มความสามารถพิเศษ",
 "ยูนีกไม่ดรอปของธรรมดา: เศษปริซึมให้ทุกคนที่ตีโดน · การ์ดปริซึม 3% · ไอเทมยูนีก 1% (ปริซึมหักเหแสง · ผ้าคลุมรุ้งพราย · แว่นตาปริซึม · ไข่สายรุ้ง)",
 "ช่างประดิษฐ์มีแท็บใหม่ 🌈 ปริซึม: แลกเศษเป็นปีก และการ์ดปริซึมของมอนยูนีกที่เคยล้ม"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('applied')
