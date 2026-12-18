# v0.9.67 step 2: close the แสงอรุณ wing glow batch
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("g.lineWidth=.6;g.stroke();g.restore()}\n  g.restore()},\n ribbon(t,side){","g.lineWidth=.6;g.stroke();g.restore()}gbEnd();\n  g.restore()},\n ribbon(t,side){")
done()
