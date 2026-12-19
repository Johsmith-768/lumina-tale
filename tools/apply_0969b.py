# v0.9.69 step 2: resize() runs at load, before 27b declares GP (TDZ error) -> use GPLR declared in 00_core
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("if(typeof GP!=='undefined'&&GP.lr)DPR=1;","if(GPLR)DPR=1;")
rep("function resize(){DPR=","let GPLR=0;\nfunction resize(){DPR=")
done()
