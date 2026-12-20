# v0.9.921 pets drawn with an outer black outline only (src/js/32c_petol.js: polRender + drawPet override). Mockups pet_outline_v1.jpg, rarepetgrid.js.
import os,sys,shutil
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
o=open(R+'/src/order.txt').read()
if 'js/32c_petol.js' not in o:open(R+'/src/order.txt','w').write(o.replace('js/32b_petpen.js\n','js/32b_petpen.js\njs/32c_petol.js\n'))
shutil.copy('/tmp/v89/32c_petol.js',R+'/src/js/32c_petol.js')
sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.92',NEWSD='20 ธ.ค.',NEWSN=75;","const VER='0.9.921',NEWSD='20 ธ.ค.',NEWSN=76;")
rep("\"ดาบขนนกอรุณ\"'];","\"ดาบขนนกอรุณ\"','สัตว์เลี้ยงทุกตัวมีขอบดำรอบตัวด้านนอก ดูชัดและแยกจากมอนได้ง่ายขึ้น'];")
done()
