"""v0.9.0 Christmas event. Run on a v0.8.37 index.html: python3 tools/apply_090.py [path]"""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'..','index.html')
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
js=open(os.path.join(D,'v090.js')).read()
rep("function drawHeadNew(h,t){",js+"\nfunction drawHeadNew(h,t){")
# --- scene: ground snow, falling snow, tree instead of campfire, night lights, snowy trees
rep("if(TOWN)drawTown(t);","if(TOWN)drawTown(t);xmGround(t);")
rep("function ambient(t,x0,x1,y0,y1){const th=MAP.theme,","function ambient(t,x0,x1,y0,y1){const th=xmSnowOn()?'ice':MAP.theme,")
rep("Ls.push([TOWN.y+2,()=>{tpDraw({k:'fireBase'","Ls.push([XMA?TOWN.y-96:TOWN.y+2,()=>{if(XMA){xmTree(TOWN.x,TOWN.y,t,duskK());return}tpDraw({k:'fireBase'")
rep("{k:'seat',a:0,x:1600,y:1644});","{k:'seat',a:0,x:1600,y:1644});if(XMA)TP=TP.filter(p=>!(p.k==='seat'&&p.y<1600));")
rep("g.drawImage(TPG,a-fr,b-fr,fr*2,fr*2)}","g.drawImage(TPG,a-fr,b-fr,fr*2,fr*2)}xmTreeNight(t,dk);")
rep("const key=k+(k==='rock'&&MAP&&MAP.theme==='sand'?'_s':'');","const key=k+(k==='rock'&&MAP&&MAP.theme==='sand'?'_s':'')+((k==='tree'||k==='bush')&&xmSnowOn()?'_x':'');")
rep("g.fillStyle='#62b85a';el(-6,-70,12,8);el(10,-66,9,6)}","g.fillStyle='#62b85a';el(-6,-70,12,8);el(10,-66,9,6);xmDecoSnow('tree')}")
rep("g.fillStyle='#ff6f8a';el(-3,-14,2,2);el(6,-10,2,2)}","g.fillStyle='#ff6f8a';el(-3,-14,2,2);el(6,-10,2,2);xmDecoSnow('bush')}")
# --- santa hats on monsters (baked into the cached sprites; MSPR cleared when the event toggles)
rep("if(NMOB[T.dv||T.d]){NLIVE=t>0;NMOB[T.dv||T.d](t||ph*200,ph,s,T);NLIVE=1}","if(NMOB[T.dv||T.d]){NLIVE=t>0;NMOB[T.dv||T.d](t||ph*200,ph,s,T);NLIVE=1;if(XMA&&!T.boss)xmMobHat(T,t||ph*200)}")
# --- Santa NPC look, sack, beard / nose
rep("drawChar(n.c,{f:1,wk:0,mv:false,hair:n.hair,hs:n.hs|0,atkA:-1e9,x:0}","drawChar(n.c,{f:1,wk:0,mv:false,hair:n.hair,hs:n.hs|0,atkA:-1e9,x:0,hv:n.hv,mo:n.mo}")
rep("function cBack(c,o,t){if(LC[c])","function cBack(c,o,t){if(c==='santa')xmSack(t);if(LC[c])")
rep("function cFaceAcc(o){const e=o.ey,m=o.mo;g.save();g.lineCap='round';g.lineJoin='round';","function cFaceAcc(o){const e=o.ey,m=o.mo;g.save();g.lineCap='round';g.lineJoin='round';if(m==='sb'||m==='rn')xmFace(m,now());")
rep("function openNpc(n){if(n.k==='arena'){arenaUI(n);return}","function openNpc(n){if(n.k==='santa'){santaUI(n);return}if(n.k==='arena'){arenaUI(n);return}")
rep("else if(d.crm){craftDo(+d.crm)}","else if(d.crm){craftDo(+d.crm)}else if(d.xmr!=null&&d.xmr!==''){santaDo(+d.xmr)}")
# --- items
rep("else if(id==='gbox')openGift();","else if(id==='gbox')openGift();\n else if(id==='xcane'){const h=Math.round(D.mhp*.15),p=Math.round(D.msp*.15);me.hp=Math.min(D.mhp,me.hp+h);me.sp=Math.min(D.msp,me.sp+p);num(me.x,me.y-60,'+'+h,'#6dff8a')}\n else if(id==='xgift_r'||id==='xgift_b'||id==='xgift_g')xmOpen(id);")
rep("try{if(isSig(id)){iconSig(I,id);throw 0}switch(I.ic){","try{if(isSig(id)){iconSig(I,id);throw 0}switch(I.ic){\n case'xm':{g.translate(-24,-24);xmIcon(I.xi,0);break}")
# --- drops + boss
rep("if(T.un)uLoot(T,x,y);else rollDrops(T,x,y,ex);","if(T.un)uLoot(T,x,y);else rollDrops(T,x,y,ex);xmKill(T,x,y);")
rep("let mvp='';if(T.boss&&m.dm){","if(T.xm){XBA=now()+XBRE;if(m.dm){const hit=new Set(Object.keys(m.dm));for(let i=ps.length-1;i>=0;i--)if(!hit.has(ps[i]))ps.splice(i,1)}}\n let mvp='';if(T.boss&&m.dm){")
rep("if(T.boss&&!T.wb&&!m.sm)bossAt=","if(T.boss&&!T.wb&&!T.xm&&!m.sm)bossAt=")
rep("smnTick(now());wbHost();const t=now(),NB=BANDS.length,cnt=BANDS.map(()=>0);let boss=false;for(const m of mobs.values()){const T0=MT[m.t];if(T0.wb)continue;",
    "smnTick(now());wbHost();xmHost();const t=now(),NB=BANDS.length,cnt=BANDS.map(()=>0);let boss=false;for(const m of mobs.values()){const T0=MT[m.t];if(T0.wb||T0.xm)continue;")
rep("bossAt=0;spawnT=BANDS.map(()=>0);","bossAt=0;XBA=0;spawnT=BANDS.map(()=>0);")
# --- owner switch (gm/state.xm = 'on' | 'off' | absent = by date)
rep("if(typeof v.ou==='string')o.ou=v.ou.slice(0,80);","if(typeof v.ou==='string')o.ou=v.ou.slice(0,80);if(v.xm==='on'||v.xm==='off')o.xm=v.xm;")
rep("function gmApply(){if(!me)return;","function gmApply(){xmApply();if(!me)return;")
rep("""H('เรียกมอนในแมพที่ยืนอยู่')+`<div class="ia" style="gap:6px;flex-wrap:wrap"><button data-gmspawn="u">🌈 เรียกมอนยูนีก</button>""",
    """H('🎄 อีเวนต์คริสต์มาส')+`<p class="${XMA?'gold':'note'}">ตอนนี้: ${XMA?'เปิดอยู่':'ปิดอยู่'} · ${GMS.xm==='on'?'บังคับเปิด':GMS.xm==='off'?'บังคับปิด':'อัตโนมัติ (11 ธ.ค. – 7 ม.ค.)'}</p><div class="ia" style="gap:6px;flex-wrap:wrap"><button data-gmxm="auto" class="${!GMS.xm?'sel':''}">อัตโนมัติตามวันที่</button><button data-gmxm="on" class="${GMS.xm==='on'?'sel':''}">เปิดเลย</button><button data-gmxm="off" class="${GMS.xm==='off'?'sel':''} warn">ปิด</button></div><p class="note">มีผลกับผู้เล่นทุกคน · มนุษย์หิมะยักษ์เกิดที่ทุ่งลูมินาทุก ~40 นาที</p>`+
  H('เรียกมอนในแมพที่ยืนอยู่')+`<div class="ia" style="gap:6px;flex-wrap:wrap"><button data-gmspawn="u">🌈 เรียกมอนยูนีก</button>${XMA&&MAP&&MAP.id==='field'?'<button data-gmspawn="x">☃️ มนุษย์หิมะยักษ์</button>':''}""")
rep("if(d.gmspawn==='b'){if(BOSS){bossAt=now()-1;gmUI2('บอสจะเกิดในไม่กี่วินาที')}return true}",
    "if(d.gmspawn==='b'){if(BOSS){bossAt=now()-1;gmUI2('บอสจะเกิดในไม่กี่วินาที')}return true}\n  if(d.gmspawn==='x'){if(MAP.id==='field'&&XMA){XBA=now()-1;gmUI2('มนุษย์หิมะยักษ์จะเกิดในไม่กี่วินาที (ถ้ายังไม่มีตัวอยู่)')}return true}")
rep("if(d.gmtab){gmTab=d.gmtab;gmUI2();return true}","if(d.gmtab){gmTab=d.gmtab;gmUI2();return true}\n if(d.gmxm){const v=d.gmxm==='auto'?null:d.gmxm;const p={xm:v};if(v==='on')p.notice=GMS.notice.concat([{id:uid(),s:'🎄 อีเวนต์คริสต์มาสเริ่มแล้ว! เก็บถุงเท้าไปแลกของกับซานต้าที่ด่านพักลูมินา',at:t,ttl:12000}]).slice(-12);if(await gmPut(p)){if(!v)delete GMS.xm;xmApply.done=0;xmApply();gmUI2(v==='on'?'เปิดอีเวนต์คริสต์มาสแล้ว':v==='off'?'ปิดอีเวนต์แล้ว':'ตั้งเป็นอัตโนมัติแล้ว')}return true}")
rep("const GMCK=['gmperf',","const GMCK=['gmxm','gmperf',")
# --- version + news
rep("const VER='0.8.37',NEWSD='4 ธ.ค.',NEWSN=1;","const VER='0.9.0',NEWSD='4 ธ.ค.',NEWSN=5;")
NEWS=["🎄 อีเวนต์คริสต์มาส 11 ธ.ค. – 7 ม.ค.: หิมะตกที่ทุ่งลูมินา ต้นคริสต์มาสกลางด่านพัก (กลางคืนไฟประดับเรืองแสง)",
 "🧦 มอนทุกตัวใส่หมวกซานต้าและดรอปถุงเท้าคริสต์มาส เอาไปแลกของกับซานต้าลูมินาที่ด่านพัก",
 "🎅 ชุดคริสต์มาส: หมวกซานต้า เคราซานต้า ที่คาดเขากวาง จมูกรูดอล์ฟ หมวกเอลฟ์ และปีกเกล็ดหิมะ",
 "☃️ บอสอีเวนต์มนุษย์หิมะยักษ์ โผล่ที่ทุ่งลูมินาเป็นระยะ ไม่ตีก่อน ทุกคนที่ช่วยตีได้กระดิ่งทองคำ",
 "🎁 กล่องของขวัญแดง ฟ้า ทอง · ลูกกวาดไม้เท้าฟื้น HP/SP 15%"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P,'w').write(s);print('ok')
