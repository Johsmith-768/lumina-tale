import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
# the new mini bosses are wider than their hit circle: a wider sprite box
rep("mini=!!T.mini,W=Math.ceil((T.r*1.7+24)*sc)","mini=!!T.mini,W=Math.ceil((T.r*1.7+24+(mini&&GHK.has(T.dv)?18:0))*sc)")
done()
