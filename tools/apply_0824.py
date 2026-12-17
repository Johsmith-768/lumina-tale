P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
code=open(P+'tools/v0824.js').read()
# code after the v0.8.18 icon table (UIC exists)
rep("function uHitMod(m,dmg){",code+"\nfunction uHitMod(m,dmg){")
# items: coins
rep("const UQT={};let UREF=null;","Object.assign(IT,{acoin:{n:'เหรียญนักผจญภัย',k:'etc',ic:'acoin',c:'#f2c33a',w:0,s:0,nt:1,d:'ได้จากภารกิจท้าทาย (Lv 90+) · แลกของที่ช่างประดิษฐ์ แท็บแลกเหรียญ · ผูกกับตัวละคร'},tcoin:{n:'เหรียญหอคอย',k:'etc',ic:'tcoin',c:'#9a6ae8',w:0,s:0,nt:1,d:'ได้ทุก 5 ชั้นในหอคอยไร้ที่สิ้นสุด · แลกของที่ช่างประดิษฐ์ แท็บแลกเหรียญ · ผูกกับตัวละคร'}});\nconst UQT={};let UREF=null;")
rep(" case'pshard':case'uprism':case'ucloak':case'uglass':case'uegg':"," case'pshard':case'uprism':case'ucloak':case'uglass':case'uegg':case'acoin':case'tcoin':")
# map
rep("const PAT={};for(const k in MAPS)","MAPS.etower=Object.assign({},MAPS.tower,{id:'etower',n:'หอคอยไร้ที่สิ้นสุด',seed:93,bg:'#120f1a',mm:'#3d3650',endless:1,portals:[{x:700,y:1320,to:'field',ax:1600,ay:1710,n:'กลับเมือง'}]});\nconst PAT={};for(const k in MAPS)")
# host tick / sync
rep(" if(MAP.tower)towerTick(t);"," if(MAP.tower){if(MAP.endless){if(!livePos().length){if(!twEmpty)twEmpty=t;if(t-twEmpty>20000&&TW.s){mobs.clear();TW={r:'',f:0,s:0,t:0,m:[]}}}else{twEmpty=0;etTick(t)}}else towerTick(t)}")
rep("o.tw=MAP.tower?[TW.r,TW.f,TW.s,Math.max(0,TW.t-now())|0]:null","o.tw=MAP.tower?[TW.r,TW.f,TW.s,Math.max(0,TW.t-now())|0,Array.isArray(TW.m)?TW.m.join(','):'']:null")
rep("if(MAP.tower&&Array.isArray(pr.tw))TW={r:String(pr.tw[0]||'').slice(0,10),f:cl(pr.tw[1]|0,0,TWF.length),s:cl(pr.tw[2]|0,0,4),","if(MAP.tower&&Array.isArray(pr.tw))TW={m:String(pr.tw[4]||'').split(',').filter(k=>ETMN[k]).slice(0,3),r:String(pr.tw[0]||'').slice(0,10),f:cl(pr.tw[1]|0,0,MAP.endless?999:TWF.length),s:cl(pr.tw[2]|0,0,MAP.endless?5:4),")
rep("function twWatch(){if(!MAP||!MAP.tower||!me)return;","function twWatch(){if(!MAP||!MAP.tower||!me)return;if(MAP.endless){etWatch();return}")
# modifiers
rep("if(m.st===1||m.st===2)sp=0;","if(MAP.endless&&etHas('fast'))sp*=1.5;if(m.st===1||m.st===2)sp=0;")
rep("function darkness(){if(!MAP||!MAP.dark)return;","function darkness(){if(!MAP||!(MAP.dark||etHas('dark')))return;")
rep("function updMe(dt){","function updMe(dt){if(me&&!me.dead){if(etHas('half')&&me._lh!=null&&me.hp>me._lh)me.hp=me._lh+Math.ceil((me.hp-me._lh)/2);me._lh=me.hp}")
rep("\n if(T.un){if(m.dm){","\n if(MAP&&MAP.endless&&etHas('boom')&&!T.boss)bossEvent('lance',m.x|0,m.y|0,90,800,m.t);\n if(T.un){if(m.dm){")
# HUD chip
rep("else if(MAP.tower){const sec=Math.max(0,Math.ceil((TW.t-t)/1000)),F=TWF[TW.f-1];","else if(MAP.endless){const sec=Math.max(0,Math.ceil((TW.t-t)/1000)),mm=(TW.m||[]).map(k=>ETMN[k].split(' ')[0]).join('');setH($('#bossI'),'♾️ '+(TW.s===1?`เริ่มใน ${sec}s`:TW.s===2?`ชั้น ${TW.f} · เหลือ ${mobs.size}${etHas('time')?` · ⏱${sec}s`:''} ${mm}`:TW.s===3?`ผ่านชั้น ${TW.f}! ต่อไปใน ${sec}s`:TW.s===5?'หมดเวลา!':'รอผู้เล่น')+`<br>สถิติ ชั้น ${etBest(me)}`)}else if(MAP.tower){const sec=Math.max(0,Math.ceil((TW.t-t)/1000)),F=TWF[TW.f-1];")
# presence: start choice + best
rep("pt:me.pet?[","es:MAP&&MAP.endless?me.etSel|0:0,eb:etBest(me),pt:me.pet?[")
# NPC
rep("function towerUI(n){","function towerUI(n){n=n||NPC.find(x=>x.k==='tower');if(twMode==='e'&&me.lv>=90){etUI(n);return}")
rep("openDlg(n.n,`<p>\"หอคอยบททดสอบมี 5 ชั้น","openDlg(n.n,twTabs()+`<p>\"หอคอยบททดสอบมี 5 ชั้น")
rep(" else if(d.twgo){if(me.lv<30)return;closeDlg();warp('tower',700+R()*60-30,1180)}"," else if(d.twgo){if(me.lv<30)return;closeDlg();warp('tower',700+R()*60-30,1180)}\n else if(d.twm){twMode=d.twm;towerUI(dlgNpc)}\n else if(d.etgo){if(me.lv<90)return;me.etSel=cl(+d.etgo|0,1,etMaxStart());closeDlg();warp('etower',700+R()*60-30,1180)}")
# quests
rep("function questUI(n,msg){","function questUI(n,msg){n=n||NPC.find(x=>x.k==='quest');if(me.lv>=90&&qTab!=='d'){chUI(n,msg);return}")
rep("openDlg(n.n,`<p>\"งานประจำวันของนักผจญภัย รีเซ็ตทุกเที่ยงคืน\"","openDlg(n.n,qTabs()+`<p>\"งานประจำวันของนักผจญภัย รีเซ็ตทุกเที่ยงคืน\"")
rep(" else if(d.qdo!=null)questClaim(+d.qdo);"," else if(d.qdo!=null)questClaim(+d.qdo);\n else if(d.qtab){qTab=d.qtab;questUI(dlgNpc)}else if(d.chdo!=null)chClaim(+d.chdo);else if(d.wkdo)wkClaim();")
rep("questKill(t);","questKill(t);chKill(T,ex);")
rep("me.pvk=(me.pvk|0)+1;cnt('pvk');","me.pvk=(me.pvk|0)+1;cnt('pvk');chEv('pvp');")
# achievements (titles at floor 50 / 100)
rep("const ACH=[\n","const ACH=[\n ['et50','ผู้พิชิตหอคอย','หอคอยไร้ที่สิ้นสุด ชั้น 50',p=>[(p.cn&&p.cn.etb)|0,50]],['et100','ราชันหอคอยนิรันดร์','หอคอยไร้ที่สิ้นสุด ชั้น 100',p=>[(p.cn&&p.cn.etb)|0,100]],\n")
# coin shop
i=s.index("CRR.push(['wseraph',");j=s.index("\n",i)
s=s[:j]+"\nCRR.push(['pshard',10,[['acoin',60]],0,'coin','field'],['gbox',1,[['acoin',40]],0,'coin','field'],['smithc',1,[['acoin',120]],0,'coin','field'],['wseraph',1,[['acoin',900]],0,'coin','field','m'],['wdragon',1,[['acoin',900]],0,'coin','field','m'],['wluna',1,[['acoin',900]],0,'coin','field','m'],['wastral',1,[['acoin',900]],0,'coin','field','m'],['wphoenix',1,[['acoin',900]],0,'coin','field','m'],['pshard',10,[['tcoin',30]],0,'coin','field'],['gbox',2,[['tcoin',25]],0,'coin','field'],['uegg',1,[['tcoin',400]],0,'coin','field','m']);"+s[j:]
rep("function crCan(r){return crOpen(r)&&","function crCan(r){return crOpen(r)&&!crLimHit(r)&&")
rep("me.z-=z;addItem(id,q);","me.z-=z;addItem(id,q);crLimUse(r);")
rep("${!op?'ล็อก':ok?'สร้าง':","${!op?'ล็อก':crLimHit(r)?'เดือนนี้แลกแล้ว':ok?'สร้าง':")
rep("['prism','🌈 ปริซึม']]","['prism','🌈 ปริซึม'],['coin','🪙 แลกเหรียญ']]")
rep("<small>${op?`ค่าแรง ${z.toLocaleString()} z · โอกาสสำเร็จ 100%","<small>${op?`${r[6]?'จำกัด 1 ครั้งต่อเดือน · ':''}${z?`ค่าแรง ${z.toLocaleString()} z · `:''}โอกาสสำเร็จ 100%")
# save
rep("ws:me.ws||null,uk:","ws:me.ws||null,chd:me.chd||null,wk:me.wk||null,cm:me.cm||null,uk:")
rep("const VER='0.8.23',NEWSD='4 ธ.ค.',NEWSN=1;","const VER='0.8.24',NEWSD='4 ธ.ค.',NEWSN=3;")
NEWS=["♾️ หอคอยไร้ที่สิ้นสุด (Lv 90+): คุยกับผู้เฝ้าหอคอย → แท็บไร้ที่สิ้นสุด · มอนเก่งขึ้นทุกชั้น บอสทุก 5 ชั้น ยูนีกทุก 10 ชั้น · สุ่มเงื่อนไขพิเศษทุกชั้น · ชั้น 50/100 ได้ฉายา",
 "🔥 ภารกิจท้าทายรายวัน + ภารกิจประจำสัปดาห์ (Lv 90+) ที่กิลด์นักผจญภัย · รางวัลเหรียญนักผจญภัย",
 "🪙 ช่างประดิษฐ์ แท็บแลกเหรียญ: เศษปริซึม กล่องของขวัญ ผลึกช่างตี ปีก (เดือนละ 1) ไข่สายรุ้ง (เหรียญหอคอย)"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('applied')
