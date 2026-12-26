import sys
sys.path.insert(0,'tools')
p='src/order.txt';o=open(p).read()
if '38zu_feel.js' not in o:open(p,'w').write(o.replace('js/38zt_light_objects.js','js/38zt_light_objects.js\njs/38zu_feel.js'))
from srcpatch import rep,done
rep("if(crit&&dmg>dAvg*2.5)shake=Math.max(shake,3);comboAdd(","if(crit&&dmg>dAvg*2.5)shake=Math.max(shake,3);feelHit(dmg,crit,delay);comboAdd(")
rep("comboAdd(x2,y2,dmg,dl);if(c&1)shake=Math.max(shake,3)}","comboAdd(x2,y2,dmg,dl);feelHit(dmg,c&1,dl);if(c&1)shake=Math.max(shake,3)}")
rep("if(T.boss){shake=10;if(mvp)sfx('mvp');bDeath(dp,T)}","if(T.boss){shake=10;if(me&&dist(me.x,me.y,dp.x,dp.y)<700){feelStop(110,0);feelBuzz([25,50,45],1)}if(mvp)sfx('mvp');bDeath(dp,T)}")
rep("if(T.boss||d>D.mhp*.12)shake=Math.max(shake,T.boss?9:5);if(me.hp<=0","if(T.boss||d>D.mhp*.12){shake=Math.max(shake,T.boss?9:5);feelBuzz(30)}if(me.hp<=0")
rep("{draw0();scnLeaves()}}catch(e){drawErr(e,'frame')","{if(feelHold(pt0))logic();else{draw0();scnLeaves()}}}catch(e){drawErr(e,'frame')")
# window placement works in the window's own (scaled) pixels
rep("const tp=Math.max(8,Math.round(r.top));","const tp=Math.max(8,Math.round(r.top/UZ));")
rep("d.style.maxHeight=`min(84vh,calc(100% - ${tp+8}px))`","d.style.maxHeight=`min(${84/UZ}vh,calc(100% - ${tp+8}px))`")
rep("d.style.minHeight=Math.min(DLS.h,innerHeight*.84)+'px'","d.style.minHeight=Math.min(DLS.h,innerHeight*.84)/UZ+'px'")
rep("""P('play',`<span class="nwt">ระบบช่วยเล่น</span>""","""P('play',`${wOp('uiz',[[0,'เล็ก'],[1,'ปกติ'],[2,'ใหญ่']],FEEL.uz,'ขนาดปุ่มและตัวหนังสือ','')}<span class="nwt">ระบบช่วยเล่น</span>""")
rep("""${wTg('qbuy','1',QBUY,'ซื้อยาไม่ต้องยืนยัน','ที่ร้าน NPC')}`)+""","""${wTg('qbuy','1',QBUY,'ซื้อยาไม่ต้องยืนยัน','ที่ร้าน NPC')}<span class="nwt">สัมผัสและหน้าจอ</span>${wTg('feel','hs',FEEL.hs,'หยุดภาพแวบเดียวตอนตีแรง','ตีคริติคอลแรง ๆ หรือล้มบอส · หยุดแค่ภาพบนจอเรา')}${navigator.vibrate?wTg('feel','vb',FEEL.vb,'มือถือสั่น','ตอนตีแรง โดนแรง และล้มบอส'):''}${wkCan()?wTg('feel','wk',FEEL.wk,'จอไม่ดับระหว่างเล่น','ถ้าไม่แตะจอ 10 นาที จอจะดับได้ตามปกติ'):''}`)+""")
rep("VER='0.9.9943',NEWSD='26 ธ.ค.',NEWSN=210;","VER='0.9.9944',NEWSD='26 ธ.ค.',NEWSN=213;")
rep("และเกมจำระดับกราฟิกที่เหมาะกับเครื่องให้'];","และเกมจำระดับกราฟิกที่เหมาะกับเครื่องให้','💥 ตีแรงแล้วรู้สึกได้: ภาพหยุดแวบเดียวและมือถือสั่นเบา ๆ ปิดได้ในตั้งค่า','🔆 จอไม่ดับเองระหว่างเล่น','🔎 เลือกขนาดปุ่มและตัวหนังสือได้ 3 ขนาด ที่ ☰ → ตั้งค่า'];")
p='src/page/styles.html';t=open(p).read()
if 'v0.9.9944 size' not in t:
    k=t.rindex('</style>');open(p,'w').write(t[:k]+'/* v0.9.9944 size of buttons and texts (38zu_feel.js): --uz .88 / 1 / 1.15; widths and heights taken from the screen are divided by it */\n.uzz #info,.uzz #buffs,.uzz #side,.uzz #bar,.uzz #log,.uzz #chatbox,.uzz #dlg{zoom:var(--uz)}\n.uzz #dlg{width:min(390px,calc(94vw/var(--uz)));max-height:calc(84vh/var(--uz))}.uzz #dlg.kafd{width:min(460px,calc(100vw/var(--uz)));max-height:calc(84vh/var(--uz))}.uzz #dlg.kafd.fixh{height:calc(84vh/var(--uz))}.uzz #dlg.rfxd{height:min(calc(84vh/var(--uz)),548px)}.uzz #dlg.popd{width:min(390px,calc(94vw/var(--uz)))}.uzz #dlg.kafd.fixh .kdet{max-height:calc(50vh/var(--uz))}\n.uzz #log{width:min(400px,calc(64vw/var(--uz)))}.uzz.uzz body.nq #buffs{width:calc(100vw/var(--uz) - 108px)}\n.uzz #menupop:not([hidden]){box-sizing:border-box;max-width:calc(100vw/var(--uz) - 16px);max-height:calc(100dvh/var(--uz) - var(--ih,150px) - 16px)}\n.uzz #toast{font-size:calc(14px*var(--uz))}.uzb #menupop button{font-size:11.2px;gap:2px;padding:0 2px!important}.uzb .skw .skr .tx>small{white-space:normal;line-height:1.35}\n</style>'+t[k+8:])
import srcpatch
srcpatch.F['page/styles.html']=open(p,newline='').read()
done()
