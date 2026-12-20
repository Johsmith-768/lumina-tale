# v0.9.91 lucrown art refit: gold band curves over the head (high centre, sides wrap down), leaves + gem follow the curve (mockups/crown_fit_v3.jpg, crown_draft.js). Direct edit of src/js/35c_lumina_set.js HY.lucrown.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.90',NEWSD='20 ธ.ค.',NEWSN=74;","const VER='0.9.91',NEWSD='20 ธ.ค.',NEWSN=74;")
done()
