# v0.9.69 step 3: the 30-lock note was already in the perf bar but at the end of a long line (cut off on phones):
# show it right after the FPS number; halo shadows of seraph/แสงอรุณ also obey auto glow-off.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("${NOGLW?' · เงาเรืองปิด':''}${FPSC?' · ล็อก30'+(FPM==='auto'?' อัตโนมัติ':''):''}${FPSC?' · ล็อก30':''}","${NOGLW?' · เงาเรืองปิด':''}")
rep("-55,-40)}\">FPS ${fps.toFixed(0)}<","-55,-40)}\">FPS ${fps.toFixed(0)}${FPSC?' (ล็อก30'+(FPM==='auto'?' อัตโนมัติ':'')+')':''}<")
done()
