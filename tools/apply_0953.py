# v0.9.53: character select fits one phone screen (no scrolling): stage shrinks to the space left, compact footer, GM + account share one row
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
CSS="""<style>/* v0.9.53 select screen fits the screen */
#sxSel .sxH{margin:6px 0 6px}
#sxSel .stgm{flex:1 1 0;min-height:0;gap:6px}
#sxSel .stg{flex:1 1 0;min-height:150px;max-height:520px}
#sxSel .stg canvas{height:min(300px,calc(100% - 92px));bottom:40px}
#sxSel .stg .ped{bottom:30px;width:min(200px,56%);height:28px;margin-left:0;transform:translateX(-50%)}
#sxSel .stg .bx{bottom:8px}
#sxSel .sxPg{margin:0}
#sxSel .sxFoot{padding-top:8px;gap:7px}
#sxSel .sxBig{height:46px}
#sxSel .sxLinks{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:6px}
#sxSel .sxLinks button{grid-column:span 2;padding:5px 6px;font-size:13px;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#sxSel .sxLinks:not(:has(#bDel)) > [data-sx]{grid-column:span 3}
#sxSel .sxLinks #bGM,#sxSel .sxLinks #fbAcc{grid-column:span 3;max-width:none;margin:0;width:auto}
#sxSel .sxLinks #bGM:last-child,#sxSel .sxLinks > :not(#bGM) + #fbAcc{grid-column:span 6}
#sxSel .sxLinks #fbAcc{background:#fff;color:#2a3654;border-color:#c9d4ee;font-size:12px}
@media (max-height:560px){#sxSel .sxH small{display:none}#sxSel .sxTop{min-height:0}}
</style>
"""
rep("<style>#fqT{position:fixed;",CSS+"<style>#fqT{position:fixed;")
# the online build's account chip (fbshim) is placed into the button row right after each render
rep("${cloud.gm?`<button id=\"bGM\" class=\"gm\">","${cloud.gm?`<button id=\"bGM\" class=\"gm\">")
rep(" if(ok&&s.code&&document.activeElement!==$('#code'))$('#code').value=s.code}"," try{window.__accPlace&&window.__accPlace()}catch(e){}\n if(ok&&s.code&&document.activeElement!==$('#code'))$('#code').value=s.code}")
rep("const VER='0.9.52',NEWSD='12 ธ.ค.',NEWSN=38;","const VER='0.9.53',NEWSD='12 ธ.ค.',NEWSN=39;")
rep("ครบ 4 สัปดาห์ได้ฉายา นักล่าค่าหัว'];","ครบ 4 สัปดาห์ได้ฉายา นักล่าค่าหัว','📱 หน้าเลือกตัวละครพอดีจอมือถือ ไม่ต้องเลื่อน'];")
done()
