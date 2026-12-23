import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("""</small></div></div>${rows?`<div class="srs">${rows}</div>`:I.d?`<p class="note" style="margin:6px 0 0">${esc(I.d)}</p>`:''}${cmpN}""","""</small></div></div>${I.k==='card'?mcImg(x.id,'cdart sm'):rows?`<div class="srs">${rows}</div>`:I.d?`<p class="note" style="margin:6px 0 0">${esc(I.d)}</p>`:''}${cmpN}""")
rep("#dB .alCd .alMc{",".cdart.sm{height:min(270px,36vh)!important}\n#dB .alCd .alMc{")
done()
