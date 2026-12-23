import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
# the flat yellow disc hid the new cores: soft glow for GHK art
rep("g.fillStyle=`rgba(255,190,90,${a})`;el(m.rx,m.ry-h*.45,r*1.3,r*1.3);","if(GHK.has(T.dv))cGlow(m.rx,m.ry-h*.45,r*2.1,'255,190,90',a*.45);else{g.fillStyle=`rgba(255,190,90,${a})`;el(m.rx,m.ry-h*.45,r*1.3,r*1.3)}")
done()
