# v0.9.88 new Lumina statue (src/js/35b_statue.js): marble goddess with gold halo, leaf crown, feather in an open hand,
# carved pedestal + offerings; moved out of town to a flower garden NW of the rest stop (SQS 1265,1265); ground flower bed baked.
import os,sys,shutil
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
o=open(R+'/src/order.txt').read()
if 'js/35b_statue.js' not in o:open(R+'/src/order.txt','w').write(o.replace('js/35_templar.js\n','js/35_templar.js\njs/35b_statue.js\n'))
shutil.copy('/tmp/35b_statue.js',R+'/src/js/35b_statue.js')
sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const SQS={x:1688,y:1646},","const SQS={x:1265,y:1265},")
rep("เธอเคยสังเกตรูปปั้นข้างกองไฟไหมคะ?","เธอเคยสังเกตรูปปั้นในสวนดอกไม้นอกด่านพักไหมคะ?")
rep("ไปดูรูปปั้นเทพธิดาข้างกองไฟ","ไปดูรูปปั้นเทพธิดาในสวนดอกไม้นอกด่านพัก")
rep("รูปปั้นข้างกองไฟนั่น… ไม่มีใครจำหน้านางได้เลยนะคะ","รูปปั้นในสวนดอกไม้นั่น… ไม่มีใครจำหน้านางได้เลยนะคะ")
rep("ที่รูปปั้นลูมินาข้างกองไฟในทุ่ง (ต้องจบเควสลูมินาบท 2)","ที่รูปปั้นลูมินาในสวนดอกไม้นอกด่านพัก มุมซ้ายบน (ต้องจบเควสลูมินาบท 2)")
rep("function drawStatue(t){const{x,y}=SQS,","function drawStatue0(t){const{x,y}=SQS,")
rep("if(MAP.id==='mushwood')mwProps(t);if(MAP.garden)bfgProps(t);","if(MAP.id==='mushwood')mwProps(t);if(MAP.garden)bfgProps(t);if(MAP.id==='field'&&typeof stgProps==='function')stgProps(t);")
rep("||(M.garden&&Math.hypot(x-M.garden.x,(y-M.garden.y)/.82)<M.garden.r+30)","||(M.garden&&Math.hypot(x-M.garden.x,(y-M.garden.y)/.82)<M.garden.r+30)||(M.stg&&Math.hypot(x-SQS.x,(y-SQS.y-20)/.5)<125)")
rep("const VER='0.9.87',NEWSD='19 ธ.ค.',NEWSN=71;","const VER='0.9.88',NEWSD='19 ธ.ค.',NEWSN=72;")
rep("ยังไม่มีใครรู้ว่าได้มาจากไหน'];","ยังไม่มีใครรู้ว่าได้มาจากไหน','รูปปั้นเทพธิดาลูมินาแบบใหม่ ผู้คนตั้งใจปั้นถวายนาง ย้ายไปตั้งในสวนดอกไม้นอกด่านพัก (มุมซ้ายบน)'];")
done()
