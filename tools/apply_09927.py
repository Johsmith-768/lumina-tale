# v0.9.927 ยอดเขาสายลม (peak): new safe nature map, src/js/22f_peak.js (after 22e_ambience) + ground/over/clamp hooks.
import os,sys,shutil
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
o=open(R+'/src/order.txt').read()
if 'js/22f_peak.js' not in o:open(R+'/src/order.txt','w').write(o.replace('js/22e_ambience.js\n','js/22e_ambience.js\njs/22f_peak.js\n'))
shutil.copy('/tmp/v89/22f_peak.js',R+'/src/js/22f_peak.js')
sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("if(MAP.id==='mushwood')mwProps(t);if(MAP.garden)bfgProps(t);","if(MAP.peak)pkGround(t);if(MAP.id==='mushwood')mwProps(t);if(MAP.garden)bfgProps(t);")
rep("pfm(2);tpOver(t,vis);ambOver(t);","pfm(2);tpOver(t,vis);ambOver(t);if(MAP.peak)pkOver(t);")
rep("bfgRegen(D,dt);petSkTick(D);","bfgRegen(D,dt);petSkTick(D);if(MAP.peak)pkClamp();")
rep("const VER='0.9.926',NEWSD='20 ธ.ค.',NEWSN=81;","const VER='0.9.927',NEWSD='20 ธ.ค.',NEWSN=82;")
rep("ลากออกนอกแถบเพื่อเอาออกได้ทุกช่อง'];","ลากออกนอกแถบเพื่อเอาออกได้ทุกช่อง','⛰️ แมพใหม่ \"ยอดเขาสายลม\": ทุ่งดอกไม้บนยอดเขาเหนือทะเลเมฆ ไม่มีมอนสเตอร์ มาพักผ่อนได้ · ทางขึ้นอยู่ขอบล่างของทุ่งลูมินา หรือให้ลูมิพาไป'];")
done()
