# v0.9.67 step 4: batched glow matches the old brightness (the old per-part shadows stacked up): two extra
# shadow-only passes (image pushed off-canvas with shadowOffsetX) before the normal one = 3 blur passes total
# instead of 13-20. GM probe gets a row "เงาเรืองแบบเดิม" (GBOFF=1) so the phone shows old vs new directly.
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("g=s.prev;if(s.skip)return;g.save();g.setTransform(1,0,0,1,0,0);g.shadowColor=s.col;g.shadowBlur=s.bl;g.shadowOffsetX=0;g.shadowOffsetY=0;g.drawImage(GB.c,s.x0,s.y0,s.w,s.h,s.x0,s.y0,s.w,s.h);g.restore()}",
    "g=s.prev;if(s.skip)return;g.save();g.setTransform(1,0,0,1,0,0);g.shadowColor=s.col;g.shadowBlur=s.bl;g.shadowOffsetY=0;\n g.shadowOffsetX=1e4;for(let i=0;i<GBX;i++)g.drawImage(GB.c,s.x0,s.y0,s.w,s.h,s.x0-1e4,s.y0,s.w,s.h);\n g.shadowOffsetX=0;g.drawImage(GB.c,s.x0,s.y0,s.w,s.h,s.x0,s.y0,s.w,s.h);g.restore()}")
rep("let GBOFF=0;","let GBOFF=0,GBX=2;")
rep("const GPC=[['ปกติ',{}],","const GPC=[['ปกติ',{}],['เงาเรืองแบบเดิม',{og:1}],")
rep(" document.body.classList.toggle('gpNoHud',!!c.nh);"," GBOFF=c.og?1:0;document.body.classList.toggle('gpNoHud',!!c.nh);")
rep("(~40 วินาที)","(~45 วินาที)")
rep("🧪 ทดสอบการ์ดจอ (~40 วินาที, อยู่นิ่งๆ)","🧪 ทดสอบการ์ดจอ (~45 วินาที, อยู่นิ่งๆ)")
done()
