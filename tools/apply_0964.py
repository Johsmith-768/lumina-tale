# v0.9.64: title screen redesign — compact glass news card in the sky under the logo (newest 3 lines, newest first, tap for history),
# hero art left clear, glowing "tap to start" pill near the bottom, smaller top chips, account pill centred and short
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("$('#sxNewsL').innerHTML=NEWS.slice(-NEWSN).map(x=>`✦ ${esc(x)}`).join('<br>');",
    "$('#sxNewsL').innerHTML=NEWS.slice(-3).reverse().map(x=>`<p>${esc(x)}</p>`).join('');{const nb=document.querySelector('#sxTitle .sxNews');if(nb&&!nb.dataset.k){nb.dataset.k=1;nb.onclick=e=>{e.stopPropagation();newsAll()}}}")
rep("insertAdjacentHTML('beforebegin','<a href=\"#\" id=\"sxNewsAll\" class=\"sxAll\">ประวัติอัปเดตทั้งหมด ›</a>')","insertAdjacentHTML('beforebegin','<a href=\"#\" id=\"sxNewsAll\" class=\"sxAll\">ทั้งหมด ›</a>')")
rep("x.textContent=isFS()?'⛶ ออกจากเต็มจอ':'⛶ เต็มจอ'","x.textContent=isFS()?'⛶ ย่อจอ':'⛶ เต็มจอ'")
rep("<div class=\"sxTap\">— แตะเพื่อเริ่ม —</div>","<div class=\"sxTap\"><span>▶ แตะเพื่อเริ่ม</span></div>")
rep("<div class=\"sxNews\"><b>อัปเดตล่าสุด</b><i>ใหม่</i>","<div class=\"sxNews\"><b>✨ อัปเดตล่าสุด</b><i>ใหม่</i>")
rep("<style>#fqT{","<style>/* v0.9.64 title screen */\n"
 "#start:not(.noart) #sxTitle{padding-bottom:calc(58px + env(safe-area-inset-bottom))}\n"
 "#sxTitle .sxTop{width:100%;max-width:520px}#sxTitle .sxChip{font-size:12px;padding:4px 10px;background:rgba(10,16,38,.55);border-color:rgba(255,255,255,.16);backdrop-filter:blur(4px)}\n"
 "#start:not(.noart) #sxTitle .sxLogo{height:calc(22vh - 34px);min-height:70px}\n"
 "#sxTitle .sxNews{order:2;width:min(100%,440px);box-sizing:border-box;margin:4px 0 0;max-height:none;overflow:hidden;padding:9px 12px 8px;font-size:12px;line-height:1.5;border-radius:14px;background:linear-gradient(rgba(16,24,56,.62),rgba(10,16,38,.5));border:1px solid rgba(255,220,140,.28);box-shadow:0 6px 20px rgba(0,0,0,.35);backdrop-filter:blur(6px);cursor:pointer}\n"
 "#sxTitle .sxNews>b{color:#ffd77a;font-size:13px}#sxTitle .sxNews>i{font-style:normal;font-size:10px;background:#ff5a5a;border-radius:8px;padding:0 6px;margin-left:5px;vertical-align:1px}\n"
 "#sxTitle .sxAll{font-size:11.5px;margin-top:1px}#sxTitle .sxVer{display:none}\n"
 "#sxNewsL{margin-top:5px;display:grid;gap:4px}#sxNewsL p{margin:0;padding-left:13px;position:relative;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;color:#e6ecff}#sxNewsL p:before{content:'✦';position:absolute;left:0;color:#ffd77a;font-size:10px;top:1px}\n"
 "#sxTitle .sxTap{order:3;margin:auto 0 6px;animation:none}\n"
 "#sxTitle .sxTap span{display:inline-block;padding:11px 30px;border-radius:999px;font:600 18px Mitr,sans-serif;color:#fff8e0;letter-spacing:.5px;background:linear-gradient(rgba(255,214,110,.32),rgba(200,130,30,.32));border:1.5px solid rgba(255,220,140,.75);box-shadow:0 0 18px rgba(255,200,90,.45),inset 0 0 12px rgba(255,230,160,.25);text-shadow:0 1px 6px rgba(0,0,0,.7);backdrop-filter:blur(3px);animation:sxGlow 2s ease-in-out infinite}\n"
 "@keyframes sxGlow{50%{box-shadow:0 0 30px rgba(255,200,90,.75),inset 0 0 16px rgba(255,230,160,.4);transform:scale(1.03)}}\n"
 "@media (prefers-reduced-motion:reduce){#sxTitle .sxTap span{animation:none}}\n"
 "@media (max-height:600px){#sxNewsL p:nth-child(3){display:none}#sxTitle .sxTap span{padding:8px 24px;font-size:16px}}\n"
 "</style>\n<style>#fqT{")
done()
# (version bump + news line were applied in the same step)
