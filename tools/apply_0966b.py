# v0.9.66 step 2: GM click keys for the device-test buttons
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("const GMCK=['gmxm','gmperf',","const GMCK=['gmxm','gmperf','gmgpu','gmcvop',")
done()
