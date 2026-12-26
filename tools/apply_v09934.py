import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
# --- the second line of the title: the logo picture stays, a line of text sits between it and the moon
rep('  <span id="sxSaveT"></span>\n','  <div id="sxSub"><i></i><b>เรื่องราวที่สูญหาย</b><i></i></div>\n  <span id="sxSaveT"></span>\n')
rep("#sxGo{position:absolute;left:50%;width:244px;","""#sxSub{position:absolute;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:9px;height:26px;padding:0 34px;white-space:nowrap;font-weight:500;font-size:17px;line-height:26px;letter-spacing:.3px;pointer-events:none;background:linear-gradient(90deg,transparent,rgba(26,20,78,.82) 24%,rgba(26,20,78,.82) 76%,transparent)}#sxSub b{font-weight:500;background:linear-gradient(#fff6d2,#f6d27a 55%,#d99a3a);-webkit-background-clip:text;background-clip:text;color:transparent}#sxSub i{width:34px;height:1px;background:linear-gradient(90deg,transparent,#f0c868)}#sxSub b+i{transform:scaleX(-1)}
#sxGo{position:absolute;left:50%;width:244px;""")
# the logo is 137 px high; where the moon is close (short phones, PC) it moves up, never above 26
rep("hy:h-120-up*.06,logo:42+up*.2}}","hy:h-120-up*.06,logo:Math.max(26,Math.min(42+up*.2,y-292*s/1.06-167))}}")
rep("$('#sxLogo').style.top=L.logo+'px';","$('#sxLogo').style.top=L.logo+'px',$('#sxSub').style.top=L.logo+139+'px';")
rep("VER='0.9.9933',NEWSD='26 ธ.ค.',NEWSN=200;","VER='0.9.9934',NEWSD='26 ธ.ค.',NEWSN=201;")
rep("ม่านเปิดเมื่อภาพรอบตัวพร้อม'];","ม่านเปิดเมื่อภาพรอบตัวพร้อม','📖 หน้าแรกมีชื่อรองแล้ว: Lumina Tale เรื่องราวที่สูญหาย'];")
done()
