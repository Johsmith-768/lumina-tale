# v0.9.943 story guide arrow only after the chapter was accepted (sq.s>0 = talked to Lumi). Before that: "!" over Lumi (? when it is time to report back).
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.942',NEWSD='23 ธ.ค.',NEWSN=97;","const VER='0.9.943',NEWSD='23 ธ.ค.',NEWSN=98;")
rep("รถเข็นถล่มเห็นรถเข็นจริง'];","รถเข็นถล่มเห็นรถเข็นจริง','🧭 ลูกศรนำทางเนื้อเรื่องจะขึ้นหลังรับบทจากลูมิแล้วเท่านั้น · มีบทใหม่ให้รับจะเห็น ! บนหัวลูมิ · ถึงเวลากลับไปรายงานจะเห็น ?'];")
rep("if(!q.nv||me.dead)return;const T=sqTarget()","if(!q.nv||!q.s||me.dead)return;const T=sqTarget()")
rep("function drawSqArrow(t){","/* mark over Lumi: '!' = a chapter waits to be accepted, '?' = come back and report, '' = nothing */\nfunction sqMark(){if(!me||(me.tut&&me.tut<=5))return'';const S=sqSt();return S&&S.k==='talk'?(sqS().s?'?':'!'):''}\nfunction drawSqArrow(t){")
rep("emote('!',n.x+18,n.y-76,1);drawNpcBub(n,t)}])}","emote('!',n.x+18,n.y-76,1);if(n.k==='stor'||n.k==='kout'){const k=sqMark();if(k)emote(k,n.x+20,n.y-80+Math.sin(t/260)*2,1)}drawNpcBub(n,t)}])}")
done()
