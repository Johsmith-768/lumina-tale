# v0.9.962 the last 10 monsters redrawn (src/js/38u_rest2.js): sunken city + Leviathan, factory + Astra.
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rest_lib import *
M=(('มนุษย์เงือกทหาร','rsmer',.82,76,4),('ปูยักษ์ปะการัง','rscrab',.8,50,4),('แมงกะพรุนวิญญาณ','rsjelly',.86,64,4),('ไซเรนแห่งซากเมือง','rssiren',.84,76,6),('ลีไวอาธานผู้หลับใหล','rslevi',.86,150,8),
 ('ดรอนนักล่า','rsdrone',.84,64,8),('เพชฌฆาตไขลาน','rssold',.84,88,10),('แมงมุมปิดล้อม','rsspid',.86,60,6),('ยักษ์เหล็กหลอมลาวา','rsgiant',.8,100,8),('จอมจักรกลอัสตรา','rsastra',.95,168,10))
write('38u_rest2.js','RS2','v0.9.962 the last ten old monsters redrawn: ซากเมืองใต้สมุทร + ลีไวอาธาน, โรงงานจักรกล + อัสตรา. T.dv rs…, set by name; drafts handoff/drafts/rest/ c d; helpers MK (38s_mob_kit.js).',('c','d'),M,dict(rsjelly='[0,-60,16,0]'),kit())
order('38t_rest1.js','38u_rest2.js')
from srcpatch import rep,done
rep("const VER='0.9.961',NEWSD='23 ธ.ค.',NEWSN=116;","const VER='0.9.962',NEWSD='23 ธ.ค.',NEWSN=117;")
rep("ผีดวงเทียน และลูกน้องของบอส'];","ผีดวงเทียน และลูกน้องของบอส','🌊 มอนชุดสุดท้ายวาดใหม่ครบทั้งเกม: ซากเมืองใต้สมุทรกับลีไวอาธาน และโรงงานจักรกลกับจอมจักรกลอัสตรา'];")
done()
