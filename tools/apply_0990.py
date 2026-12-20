# v0.9.90 เซ็ตพรแห่งลูมินา (mysterious unique set, GM only): src/js/35c_lumina_set.js + items.json group lumina_set.
import os,sys,shutil
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
o=open(R+'/src/order.txt').read()
if 'js/35c_lumina_set.js' not in o:open(R+'/src/order.txt','w').write(o.replace('js/35b_statue.js\n','js/35b_statue.js\njs/35c_lumina_set.js\n'))
shutil.copy('/tmp/v89/35c_lumina_set.js',R+'/src/js/35c_lumina_set.js')
sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const rd=Math.min(80,(D.eb['dr_'+T.rc]||0)+(D.eb['de_'+T.el]||0));","const rd=Math.min(80,(D.eb['dr_'+T.rc]||0)+(D.eb['de_'+T.el]||0)+(D.eb.ludr||0));")
rep("me.hp-=d;me.sit=false;msGuard(D);","me.hp-=d;me.sit=false;msGuard(D);if(me.hp>0&&D.eb.lubl&&me.hp<D.mhp*.25&&!(me.luT>now()))luBless(D);")
rep("hv:lookHv(me),hrf:hrfOf(me),ey:lookEv(me)","hv:lookHv(me),lus:luFull(me)?1:0,hrf:hrfOf(me),ey:lookEv(me)")
rep("ar:cl(p.ar|0,0,10),","ar:cl(p.ar|0,0,10),lus:p.lus?1:0,")
rep("const VER='0.9.89',NEWSD='20 ธ.ค.',NEWSN=73;","const VER='0.9.90',NEWSD='20 ธ.ค.',NEWSN=74;")
rep("ดรอนนักล่า'];","ดรอนนักล่า','มีคนเล่าลือถึงเซ็ตไอเทมลึกลับ \"พรแห่งลูมินา\"… ยังไม่มีใครรู้ว่าจะหาได้จากที่ไหน'];")
done()
