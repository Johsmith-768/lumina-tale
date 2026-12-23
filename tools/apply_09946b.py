import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep(" if(d.hlp){lnUI();return}\n","")
rep(" if(b.classList.contains('eqs')){invSel="," if(d.hlp){lnUI();return}\n if(b.classList.contains('eqs')&&!d.itab){invSel=")
rep("ln:lnSan(me.ln),","ln:lnSan(me.ln),hlp:me.hlp===''?'':'ln',")
rep("on?'ตะเกียงดวงใจ':'ว่าง',!on)","on?'ตะเกียง':'ว่าง',!on)")
done()
