# v0.9.67 step 8: a plain bow glows one stroke only -> never batch it (batching would turn 1 blur into 3)
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("if(o.wr>=7&&GFX>0)glowOn(o.wr,t,11);g.stroke();glowOff()","if(o.wr>=7&&GFX>0)glowOn(o.wr,t,11,1);g.stroke();glowOff()")
rep("if(NOGLW&&g===main){GB.st.push(null);return}if(g!==main||!GFX||GBOFF){","if(NOGLW&&g===main){GB.st.push(null);return}if(g!==main||!GFX||GBOFF||box===1){")
done()
