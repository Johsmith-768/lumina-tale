# v0.9.925 NPCs remember the player + talk to each other: src/js/38c_npc_talk.js (after 38b_journal).
import os,sys,shutil
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
o=open(R+'/src/order.txt').read()
if 'js/38c_npc_talk.js' not in o:open(R+'/src/order.txt','w').write(o.replace('js/38b_journal.js\n','js/38b_journal.js\njs/38c_npc_talk.js\n'))
shutil.copy('/tmp/v89/38c_npc_talk.js',R+'/src/js/38c_npc_talk.js')
sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.924',NEWSD='20 ธ.ค.',NEWSN=79;","const VER='0.9.925',NEWSD='20 ธ.ค.',NEWSN=80;")
rep("ปิดจอสั่นได้ในตั้งค่า'];","ปิดจอสั่นได้ในตั้งค่า','NPC จำเรื่องของเราได้แล้ว และบางทีก็คุยกันเองในเมือง ลองแอบฟังดูสิ'];")
done()
