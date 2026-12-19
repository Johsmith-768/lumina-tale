# v0.9.72: Glowcap Wood NPC ยายเห็ดหอม (src/js/29b_mushwood_quest.js): 3-step story (mwcap 20 → dust+slime 15 → mini + fur 10 → acc mwamul),
# daily 40 kills (+mwbloom), exchange MWX; spore bloom window 4 min every 30 min or bottle mwbloom (me.mwb, 3 min): EXP/drop ×1.3 for T.mw mobs.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("concat(MAP.id==='mfactory'?[FQN]:[])","concat(MAP.id==='mfactory'?[FQN]:[]).concat(MAP.id==='mushwood'?[MWN]:[])")
rep("if(n.k==='fq'){fqUI(n);return}","if(n.k==='fq'){fqUI(n);return}if(n.k==='mwq'){mwqUI(n);return}")
rep("try{fqKill(t)}catch(e){}","try{fqKill(t)}catch(e){}try{mwKill(t)}catch(e){}")
rep("*xpLvK(T);gainExp","*xpLvK(T)*mwBK(T);gainExp")
rep("R()<ch*gmDropK()*lk","R()<ch*gmDropK()*lk*mwBK(T)")
rep("else if(id==='wbox')openWBox();","else if(id==='wbox')openWBox();\n else if(id==='mwbloom'){if(!mwUseBloom())return}")
rep("fqTick(t);if(t-(fqTick.h||0)>400){fqTick.h=t;fqHud()}","fqTick(t);if(t-(fqTick.h||0)>400){fqTick.h=t;fqHud();mwHud()}")
rep("cq:me.cq||null,","cq:me.cq||null,mwq:me.mwq||null,mwb:me.mwb||0,")
rep("cl:s.cq.cl?1:0}:null;","cl:s.cq.cl?1:0}:null;s.mwq=s.mwq&&typeof s.mwq==='object'?{st:cl(Math.floor(+s.mwq.st)||0,0,3),day:typeof s.mwq.day==='string'?s.mwq.day.slice(0,12):'',k:cl(Math.floor(+s.mwq.k)||0,0,40),cl:s.mwq.cl?1:0,bk:s.mwq.bk?1:0}:null;s.mwb=Math.min(Math.max(0,+s.mwb||0),Date.now()+6e5);")
rep(" g.globalAlpha=1;g.restore()}"," g.globalAlpha=1;g.restore();mwBloomFx(t)}")
rep("<style>#fqT{","<style>#mwT{position:fixed;right:8px;bottom:calc(env(safe-area-inset-bottom) + 70px);z-index:5;max-width:40vw;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;background:rgba(26,20,44,.82);border:1px solid rgba(200,160,255,.55);border-radius:10px;padding:4px 9px;color:#e6d4ff;font:600 11.5px Mitr,sans-serif;pointer-events:none}#mwT.on{background:rgba(70,30,110,.9);border-color:#e0b0ff;color:#fff;box-shadow:0 0 12px rgba(200,140,255,.6)}#fqT{")
rep("const VER='0.9.71',NEWSD='19 ธ.ค.',NEWSN=55;","const VER='0.9.72',NEWSD='19 ธ.ค.',NEWSN=56;")
rep("(ขอบขวา)'];","(ขอบขวา)','ป่าเห็ด: ยายเห็ดหอม (ใกล้จุดเกิด) มีเรื่องเล่า 3 ตอน ได้จี้เห็ดเรืองแสง + ภารกิจรายวัน + แลกของ · 🍄 สปอร์บาน ทุก 30 นาที (นาที :23 และ :53) หรือใช้ขวดสปอร์เบ่งบาน: มอนป่าเห็ดให้ EXP/ดรอป +30%'];")
done()
# (HUD chip moved bottom-right with short text mwHudTxt, edited directly in src after first test)
