import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("sxT0=ts||0;try{sxScene();sxLive(now())}catch(e){g=main}}","sxT0=ts||0;try{sxScene();sxLive(now())}catch(e){g=main}window.ldDone&&ldDone()}")
rep("VER='0.9.988',NEWSD='24 ธ.ค.',NEWSN=157;","VER='0.9.989',NEWSD='24 ธ.ค.',NEWSN=158;")
rep("เลือกตัว และล็อบบี้ โฉมใหม่ทั้งหมด'];","เลือกตัว และล็อบบี้ โฉมใหม่ทั้งหมด','🌕 หน้าโหลดเกมใหม่ พระจันทร์ค่อยๆ เต็มดวงระหว่างรอเข้าเกม'];")
done()
