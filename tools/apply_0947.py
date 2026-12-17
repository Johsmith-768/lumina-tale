import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("\nfunction renderBar(){","\n"+open('tools/v0947.js').read()+"function renderBar(){")
# cards
rep("dr:[['mpart',.45],['orange',.25],['blue',.04]]}","dr:[['mpart',.45],['orange',.25],['blue',.04],['c_rdrone',.004]]}")
rep("dr:[['mpart',.55],['orange',.3],['blue',.05]]}","dr:[['mpart',.55],['orange',.3],['blue',.05],['c_rsold',.004]]}")
rep("dr:[['mpart',.6],['orange',.3],['blue',.05]]}","dr:[['mpart',.6],['orange',.3],['blue',.05],['c_rspider',.004]]}")
rep("dr:[['mpart',.8],['mpart',.4],['orange',.35],['blue',.06],['lcore',.004]]}","dr:[['mpart',.8],['mpart',.4],['orange',.35],['blue',.06],['lcore',.004],['c_rgolem',.004]]}")
rep("['astcore',.25]],mvp:","['astcore',.25],['c_astra',.1]],mvp:")
rep(" mpart:{n:'ชิ้นส่วนจักรกล'"," c_rdrone:{n:'การ์ดดรอนนักล่า',k:'card',for:'shoes',ic:'card',c:'#8ce6ff',agi:2,flee:5,w:1,s:3000,d:'เสียบรองเท้า: AGI +2 · FLEE +5'},\n c_rsold:{n:'การ์ดเพชฌฆาตไขลาน',k:'card',for:'weapon',ic:'card',c:'#c8a040',str:2,atkP:4,w:1,s:3000,d:'เสียบอาวุธ: STR +2 · ATK +4%'},\n c_rspider:{n:'การ์ดแมงมุมปิดล้อม',k:'card',for:'garment',ic:'card',c:'#ff6a5a',dex:2,hit:5,w:1,s:3000,d:'เสียบผ้าคลุม: DEX +2 · HIT +5'},\n c_rgolem:{n:'การ์ดยักษ์เหล็กหลอมลาวา',k:'card',for:'armor',ic:'card',c:'#ff9a3a',vit:2,def:5,w:1,s:3000,d:'เสียบเสื้อ: VIT +2 · DEF +5'},\n c_rcmd:{n:'การ์ดดรอนผู้บัญชาการ',k:'card',for:'acc',ic:'card',c:'#ffd86a',dex:2,crit:3,atkP:3,w:1,s:5000,d:'เสียบเครื่องประดับ: DEX +2 · CRIT +3 · ATK +3%'},\n c_astra:{n:'การ์ดจอมจักรกลอัสตรา',k:'card',for:'shield',ic:'card',c:'#ffd25a',vit:3,hpP:8,def:4,w:1,s:20000,d:'เสียบโล่: VIT +3 · MaxHP +8% · DEF +4'},\n mpart:{n:'ชิ้นส่วนจักรกล'")
rep("mk2('starfall','อัศวินดารา','นักล่าดาวตก','c_shunt',115)}","mk2('starfall','อัศวินดารา','นักล่าดาวตก','c_shunt',115);mk2('mfactory','ดรอนนักล่า','ดรอนผู้บัญชาการ','c_rcmd',125)}")
rep("ACH.push(['lumina'","ACH.push(['iron','ผู้ปลุกหัวใจเหล็ก','จบบทพิเศษ หัวใจเหล็กใต้แสงจันทร์',p=>[(p.cn&&p.cn.fqd)|0,1]]);ACH.push(['lumina'")
rep("const ALBM=['field','forest','desert','dungeon','cathedral','icecastle','volcano','abyss','starfall'];","const ALBM=['field','forest','desert','dungeon','cathedral','icecastle','volcano','abyss','starfall','mfactory'];")
rep("starfall:[{matkP:2,atkP:2},'al_star','ผู้ไขดารา','ATK +2% · MATK +2%'],","starfall:[{matkP:2,atkP:2},'al_star','ผู้ไขดารา','ATK +2% · MATK +2%'],mfactory:[{atkP:1,def:3},'al_mfac','นักสะสมจักรกล','ATK +1% · DEF +3'],")
# NPC + quest hooks
rep("kOut(MAP).concat(MAP.id==='cathedral'?[CPQN]:[])","kOut(MAP).concat(MAP.id==='cathedral'?[CPQN]:[]).concat(MAP.id==='mfactory'?[FQN]:[])")
rep("function openNpc(n){","function openNpc(n){if(n.k==='fq'){fqUI(n);return}")
rep("questKill(t);sqKill(T);","questKill(t);sqKill(T);try{fqKill(t)}catch(e){}")
rep("if(me){updMe(dt);lfTick(t);cbTick(t)}","if(me){updMe(dt);lfTick(t);cbTick(t);fqTick(t);if(t-(fqTick.h||0)>400){fqTick.h=t;fqHud()}}")
rep("if(MAP.id==='mfactory')mfProps(t);","if(MAP.id==='mfactory'){mfProps(t);fqMarks(t)}")
# Pike follower: draw + network
rep("g.restore();deadWisp(o,x,y,t);","g.restore();deadWisp(o,x,y,t);if(o.pk&&!o.dead&&!o.lfk)pkDraw(o,x,y,t,mine);")
rep("skn:sknOf(me),...(()=>","skn:sknOf(me),pk:me.pike&&me.pkOn?1:0,...(()=>")
rep("skn:sknIn(p.skn),lfk:","skn:sknIn(p.skn),pk:p.pk?1:0,lfk:")
rep("skn:sknOf(me),lfk:me.lfk,","skn:sknOf(me),pk:me.pike&&me.pkOn?1:0,lfk:me.lfk,")
rep("lfm:me.lfm&&typeof me.lfm==='object'?me.lfm:null,","lfm:me.lfm&&typeof me.lfm==='object'?me.lfm:null,fq:me.fq||null,pike:me.pike|0,pkOn:me.pkOn|0,")
rep("</head><body>","<style>#fqT{position:fixed;left:8px;bottom:calc(env(safe-area-inset-bottom) + 70px);z-index:5;max-width:72vw;background:rgba(40,30,16,.85);border:1px solid rgba(255,210,120,.6);border-radius:10px;padding:4px 9px;color:#ffe9b8;font:600 11.5px Mitr,sans-serif;pointer-events:none}</style>\n</head><body>")
rep("const VER='0.9.46',NEWSD='12 ธ.ค.',NEWSN=33;","const VER='0.9.47',NEWSD='12 ธ.ค.',NEWSN=34;")
rep("ซึ่งขึ้นเองเมื่ออยู่ใกล้บอส'];","ซึ่งขึ้นเองเมื่ออยู่ใกล้บอส','⚙️ บทพิเศษใหม่ \"หัวใจเหล็กใต้แสงจันทร์\" (Lv 110+): คุยกับลุงเกียร์ที่ทางเข้าซากโรงงานจักรกลโบราณ · รางวัล: ผู้ติดตามไพค์ ฉายา และสไตรเดอร์หนัก · มินิบอสดรอนผู้บัญชาการ การ์ดหุ่นยนต์ 6 ใบ และหน้าสมุดการ์ดของแมพ'];")
open(P,'w').write(s);print('ok')
