# v0.9.929 fix (owner screenshot): straight seams between peak meadow tiles. Tiles now bake with a 6 px overlap border and draw only the inner part (+0.6 px), so edge smoothing never shows the dark ground underneath. Direct edit of 22f_peak.js.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.928',NEWSD='20 ธ.ค.',NEWSN=83;","const VER='0.9.929',NEWSD='20 ธ.ค.',NEWSN=83;")
done()
