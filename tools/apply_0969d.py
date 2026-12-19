# v0.9.69 step 4: halo shadows obey auto glow-off
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("lineWidth=2.2;g.shadowColor='#ffe07a';g.shadowBlur=8;","lineWidth=2.2;g.shadowColor='#ffe07a';g.shadowBlur=NOGLW?0:8;")
rep("lineWidth=1.6;g.shadowColor='#fff3c0';g.shadowBlur=10;","lineWidth=1.6;g.shadowColor='#fff3c0';g.shadowBlur=NOGLW?0:10;")
done()
