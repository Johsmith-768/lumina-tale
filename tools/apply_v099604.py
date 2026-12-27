"""v0.99604 fair boss rules (src/js/11b_boss_rules.js): take part, no limit of 8, reward while lying there, kept boss times, world boss once an hour."""
import json
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:100]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/order.txt',[("js/11_host_tower.js\n","js/11_host_tower.js\njs/11b_boss_rules.js\n")])
ed('src/js/11_host_tower.js',[
("if(MT[m.t].boss){m.dm=m.dm||{};","if(bigB(MT[m.t]))bPart(m,by,0);if(MT[m.t].boss){m.dm=m.dm||{};"),
("const T=MT[m.t],ps=[];\n if(me&&!me.dead&&dist(me.x,me.y,m.x,m.y)<900)ps.push(my6());","const T=MT[m.t],ps=[],BB=bigB(T)&&!!m.pt;/* a boss: only those who took part, the fallen too */\n if(me&&(BB?bTook(m,my6(),me.dead):!me.dead)&&dist(me.x,me.y,m.x,m.y)<900)ps.push(my6());"),
("if(!p.dead&&dist(+p.x,+p.y,m.x,m.y)<900)ps.push(k.slice(0,6))","if((BB?bTook(m,k.slice(0,6),p.dead):!p.dead)&&dist(+p.x,+p.y,m.x,m.y)<900)ps.push(k.slice(0,6))"),
("if(!b.dead&&dist(b.x,b.y,m.x,m.y)<900)ps.push(b.id)","if((BB?bTook(m,b.id,b.dead):!b.dead)&&dist(b.x,b.y,m.x,m.y)<900)ps.push(b.id)"),
(" if(T.xm){XBA=now()+XBRE;if(m.dm){const hit=new Set(Object.keys(m.dm));for(let i=ps.length-1;i>=0;i--)if(!hit.has(ps[i]))ps.splice(i,1)}}\n"," if(T.xm)XBA=now()+XBRE;\n"),
("ps.slice(0,8),mvp","ps.slice(0,BB?40:8),mvp"),
("&&!m.sm)bossAt=now()+(BOSS?BOSS.re:180000);else","&&!m.sm){bossAt=now()+(BOSS?BOSS.re:180000);bTKeep()}else"),
("smnTick(now());wbHost();","smnTick(now());bSupMine();wbHost();"),
("if(!bossAt)bossAt=t+BOSS.first;","if(!bossAt)bossAt=t+bT0();"),
("  let gx,gy,sp;\n","  if(tg&&m.pt&&m.pt[tg.p]&&T.boss&&dist(tg.x,tg.y,m.x,m.y)<T.r+90)m.pt[tg.p][0]=t;/* holds it for the others */\n  let gx,gy,sp;\n"),
("m.hp=Math.min(mxh(m),m.hp+T.hp*.02*dt)}","{m.hp=Math.min(mxh(m),m.hp+T.hp*.02*dt);if(m.pt&&m.hp>=mxh(m)){m.pt=null;m.dm=null}}}"),
])
ed('src/js/36_ach_album_worldboss.js',[
("let wbHourDone=-1;",""),
("&&wbHourDone!==P.h){spawnMob(WBT,WBX,WBY,9);wbHourDone=P.h;","&&!wbDone(P.h)){spawnMob(WBT,WBX,WBY,9);"),
("(wbHourDone===P.h?","(wbDone(P.h)?"),
])
ed('src/js/09_player_drops_fx.js',[
("if(T.wb)wbHourDone=wbPhase().h;","if(T.wb)wbMark(wbPhase().h);if(bigB(T)&&me&&Array.isArray(ps)&&!ps.includes(my6())&&dist(me.x,me.y,x,y)<900)toast('ไม่ได้รางวัลบอส เพราะไม่ได้ช่วยตี ฮีล หรือบัฟเพื่อน');"),
("addItem('wbox',1);logAdd('<span class=\"j\">ได้หีบบอสโลก!</span>')","wbChest()"),
("function dropItem(id,x,y){const I=IT[id];if(!I)return;","function dropItem(id,x,y){const I=IT[id];if(!I)return;if(me&&me.dead){addItem(id,1);logAdd(`<span class=\"j\">ได้ ${esc(I.n)} (ของบอสเข้ากระเป๋าให้เลย)</span>`);return}"),
(" $('#dead').hidden=false;"," if(bHope())$('#deadTxt').textContent+=' · ถ้าเพื่อนล้มบอสได้ใน 3 นาที คุณยังได้รางวัล อย่าเพิ่งกลับเมือง';\n $('#dead').hidden=false;"),
('for(const[id2,ch]of T.mvp||[])if(R()<ch){', "for(const[id2,ch]of T.mvp||[])if(R()<ch&&!(T.wb&&me._wbr&&id2==='wbox')){"),
("save(true)}}}\nfunction die()","save(true)}if(me.dead)me.hp=0}}\nfunction die()"),
])
ed('src/js/10_combat.js',[("dmg=bHitMod(m,uHitMod(m,dmg));if(isHost())","dmg=bHitMod(m,uHitMod(m,dmg));if(bigB(MT[m.t]))bMyT=now();if(isHost())")])
ed('src/js/12_net.js',[
("for(const h of pr.su)if(Array.isArray(h)&&h[0]>l&&h[1]===my6())applySup(String(h[2]),h[3],h[4]);","for(const h of pr.su)if(Array.isArray(h)&&h[0]>l){if(h[1]===my6())applySup(String(h[2]),h[3],h[4]);if(isHost())bSup(p6,String(h[1]))}"),
("cl(pr.ba,0,600)*1000:0;","cl(pr.ba,0,3600)*1000:0;if(MAP.id==='field'&&pr.wd>0&&pr.wd===wbPhase().h)wbMark(pr.wd);"),
("o.tw=MAP.tower?[TW.r,","{const h=wbPhase().h;o.wd=MAP.id==='field'&&wbDone(h)?h:null}o.tw=MAP.tower?[TW.r,"),
("o.ba=null;","o.ba=null;o.wd=null;"),
])
ed('src/js/05_state_maps_save.js',[
("function setMap(id){mapT0=now();","function setMap(id){bTKeep();mapT0=now();"),
("twT:me.twT||0,ms:","twT:me.twT||0,wbh:me.wbh|0,ms:"),
])
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.99603'","VER='0.99604'").replace("NEWSN=237","NEWSN=241")
a="'👑 บอสและมินิบอสโผล่มาแล้วเกมไม่สะดุด'";assert s.count(a)==1
N=[('🎁','รางวัลบอสได้ทุกคนที่ช่วยตี ฮีล หรือบัฟเพื่อน ไม่จำกัด 8 คน','Everyone who hits the boss, heals or buffs a friend gets the boss reward, no limit of 8'),
('💫','หมดสติตอนสู้บอส นอนรอเพื่อนล้มบอสได้ใน 3 นาที ก็ยังได้รางวัล','Fell in a boss fight? Stay there, and if friends beat it within 3 minutes you still get the reward'),
('⏳','เวลาเกิดบอสนับต่อเนื่อง ออกจากแมปแล้วกลับมาไม่เริ่มใหม่','The time to the next boss keeps counting when you leave the map and come back'),
('🐉','บอสโลกล้มได้ชั่วโมงละครั้งต่อห้อง หีบบอสโลกได้ชั่วโมงละครั้ง','The world boss can be beaten once an hour in each room, its chest once an hour')]
s=s.replace(a,a+''.join(",'%s %s'"%(i,t) for i,t,_ in N));open(p,'w').write(s)
p='i18n/en.json';d=json.load(open(p))
for i,t,e in N:d[t]=e;d[i+' '+t]=i+' '+e
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
p='i18n/en.json';d=json.load(open(p))
d.update({'ของบอสเข้ากระเป๋าให้เลย':'boss loot goes straight into the bag','ไม่ได้รางวัลบอส เพราะไม่ได้ช่วยตี ฮีล หรือบัฟเพื่อน':'No boss reward: you did not hit it, heal or buff a friend','ถ้าเพื่อนล้มบอสได้ใน 3 นาที คุณยังได้รางวัล อย่าเพิ่งกลับเมือง':'If friends beat the boss within 3 minutes you still get the reward, do not go back to town yet','หีบบอสโลกได้ชั่วโมงละครั้ง รอบนี้คุณได้แล้ว':'The world boss chest comes once an hour, you already have it'})
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
