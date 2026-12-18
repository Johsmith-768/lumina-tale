# v0.9.67 step 5: the off-canvas shadow-only trick (shadowOffsetX 1e4) was very slow in Chrome's software path;
# draw the batched layer 3 times with the shadow instead (same look as the old stacked glow, 3 blur passes).
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep(" g.shadowOffsetX=1e4;for(let i=0;i<GBX;i++)g.drawImage(GB.c,s.x0,s.y0,s.w,s.h,s.x0-1e4,s.y0,s.w,s.h);\n g.shadowOffsetX=0;g.drawImage(GB.c,s.x0,s.y0,s.w,s.h,s.x0,s.y0,s.w,s.h);g.restore()}",
    " g.shadowOffsetX=0;for(let i=0;i<=GBX;i++)g.drawImage(GB.c,s.x0,s.y0,s.w,s.h,s.x0,s.y0,s.w,s.h);g.restore()}")
done()
