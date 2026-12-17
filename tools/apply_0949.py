import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
X="""/* v0.9.49 base-stat 99 bonuses (base points only, gear/buffs don't count) */
const S99=[['str','💪','ATK +5% · ตีปกติ 10% ทุบเกราะ (มอนรับดาเมจ +20% จากทุกคน 5 วิ)'],['agi','🍃','FLEE +10 · เดินเร็วขึ้น 5%'],['vit','🛡️','MaxHP +5% · ต้านมึนและพิษ +20%'],['int','🔮','MATK +5% · SP ฟื้นเร็วขึ้น 20%'],['dex','🎯','HIT +20 · ร่ายเร็วขึ้นอีก 10%'],['luk','🍀','CRIT +5 · คริติคอลแรงขึ้น (x1.4 → x1.5)']];
const x99=p=>{const t=p&&p.st||{};return{str:t.str>=99,agi:t.agi>=99,vit:t.vit>=99,int:t.int>=99,dex:t.dex>=99,luk:t.luk>=99}};
function st99Info(){const X=x99(me);return`<b>⭐ โบนัสขีดสุด (ค่าพื้นฐาน 99):</b><br>${S99.map(([k,ic,d])=>`<span style="${X[k]?'color:#b07800;font-weight:700':'opacity:.6'}">${X[k]?'⭐':'☆'} ${k.toUpperCase()} ${ic} ${d}</span>`).join('<br>')}`}
"""
rep("function der(p){",X+"function der(p){")
rep("function der(p){const eb=p._eb||(p._eb=eqBonus(p)),","function der(p){const X9=x99(p),eb=p._eb||(p._eb=eqBonus(p)),")
rep("(1+((eb.hpP||0)+L(p,'kmast')*2+L(p,'rkm')*2+L(p,'mcm')*2+L(p,'lum')*2)/100)","(1+((eb.hpP||0)+L(p,'kmast')*2+L(p,'rkm')*2+L(p,'mcm')*2+L(p,'lum')*2+(X9.vit?5:0))/100)")
rep("*(1+((eb.atkP||0)+act(p,'pwt'))/100)),matk:","*(1+((eb.atkP||0)+act(p,'pwt')+(X9.str?5:0))/100)),matk:")
rep("(1+((eb.matkP||0)+L(p,'wlm')*3+L(p,'abm')*3)/100)","(1+((eb.matkP||0)+L(p,'wlm')*3+L(p,'abm')*3+(X9.int?5:0))/100)")
rep("hit:lv+s.dex+(s.luk/3|0)+","hit:lv+s.dex+(s.luk/3|0)+(X9.dex?20:0)+")
rep("flee:lv+s.agi+(s.luk/5|0)+","flee:lv+s.agi+(s.luk/5|0)+(X9.agi?10:0)+")
rep("crit:(1+s.luk*.3+(eb.crit||0)+L(p,'gxm'))","crit:(1+s.luk*.3+(eb.crit||0)+L(p,'gxm')+(X9.luk?5:0))")
rep(",maxw:2000+s.str*30+L(p,'enw')*200}}",",maxw:2000+s.str*30+L(p,'enw')*200,x9:X9}}")
rep("const castK=D=>Math.max(0,1-D.s.dex/150)*(1-(D.eb&&D.eb.cst||0)/100);","const castK=D=>Math.max(0,1-D.s.dex/150)*(1-(D.eb&&D.eb.cst||0)/100)*(D.x9&&D.x9.dex?.9:1);")
rep("165*dt*(1+((me._eb||{}).mvs||0)/100)","165*dt*(1+(((me._eb||{}).mvs||0)+(me.st&&me.st.agi>=99?5:0))/100)")
rep("me.sp=Math.min(D.msp,me.sp+(D.msp*.006+D.s.int*.04+L(me,'spr')*.35)*rf*dt)","me.sp=Math.min(D.msp,me.sp+(D.msp*.006+D.s.int*.04+L(me,'spr')*.35)*rf*dt*(D.x9.int?1.2:1))")
rep("(1-Math.min(100,D.eb['res_'+a[0]]||0)/100)","(1-Math.min(100,(D.eb['res_'+a[0]]||0)+(D.x9.vit&&a[0]!=='frz'?20:0))/100)")
# LUK 99: stronger crits on basic attacks
rep("(Math.max(1,Math.round(D.atk*(.9+R()*.2)*(cr?1.4:1)*provK(m)","(Math.max(1,Math.round(D.atk*(.9+R()*.2)*(cr?(D.x9.luk?1.5:1.4):1)*provK(m)")
# STR 99: armor break proc on basic hits, synced to everyone through the fx channel
rep("const provK=m=>m.provU>now()?1+m.provP/100:1;","const provK=m=>(m.provU>now()?1+m.provP/100:1)*(m.brkU>now()?1.2:1);")
rep("if(dmg>0){if(cr)m.crT=now();","if(dmg>0){if(D.x9.str&&!m.pv&&R()<.1&&!(m.brkU>now()))pushFx('brk',m.rx,m.ry-T.r,0,0,m.id);if(cr)m.crT=now();")
rep("function playFx(e,o){let[,k,x1,y1,x2,y2,dmg,c]=e;","function playFx(e,o){let[,k,x1,y1,x2,y2,dmg,c]=e;if(k==='brk'){const m=mobs.get(dmg);if(m){m.brkU=now()+5000;addFx('txt',x1,y1-26,0,0,1300,{s:'💥 ทุบเกราะ!',c:'#ffb070'})}return}")
# armor-broken marker on the mob
rep("if(m.provU>t){g.fillStyle='#ff4a4a';","if(m.brkU>t){g.font='13px sans-serif';g.textAlign='center';g.fillText('💥',m.rx-T.r,m.ry-T.r*2-4)}if(m.provU>t){g.fillStyle='#ff4a4a';")
# stat window: star + bonus list
rep("return`<div class=\"r\"><span class=\"k\">${k.toUpperCase()}<small>ใช้ ${c}</small></span><span class=\"v\">${v}","return`<div class=\"r\"><span class=\"k\">${k.toUpperCase()}${v>=99?' ⭐':''}<small>ใช้ ${c}</small></span><span class=\"v\">${v}")
rep("return`<p class=\"note\" style=\"margin:6px 0 0\">${statUI_jb()}<br>","return`<p class=\"note\" style=\"margin:6px 0 0\">${statUI_jb()}<br>${st99Info()}<br>")
# titles
rep("ACH.push(['iron',","for(const[k,n]of[['str','ขีดสุดแห่งพลัง'],['agi','ขีดสุดแห่งความเร็ว'],['vit','ขีดสุดแห่งความอึด'],['int','ขีดสุดแห่งปัญญา'],['dex','ขีดสุดแห่งความแม่นยำ'],['luk','ขีดสุดแห่งโชคชะตา']])ACH.push(['s99'+k,n,`อัป ${k.toUpperCase()} พื้นฐานถึง 99`,p=>[p.st&&p.st[k]>=99?1:0,1]]);ACH.push(['iron',")
rep("const VER='0.9.48',NEWSD='12 ธ.ค.',NEWSN=34;","const VER='0.9.49',NEWSD='12 ธ.ค.',NEWSN=35;")
rep("และหน้าสมุดการ์ดของแมพ'];","และหน้าสมุดการ์ดของแมพ','⭐ โบนัสขีดสุด: ค่าสถานะพื้นฐานถึง 99 ได้โบนัสพิเศษและฉายา (STR ทุบเกราะ · AGI เร็ว · VIT อึด · INT SP ฟื้นไว · DEX แม่นและร่ายไว · LUK คริแรง) ดูได้ที่หน้าสถานะ'];")
open(P,'w').write(s);print('ok')
