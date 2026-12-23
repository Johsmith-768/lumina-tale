import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("function ncUI(){if(!me)return;","/* list order: worn, owned, can be handed in, started, open, locked */\nconst ncRank=k=>{const N=ncS0();return ncOn(k)?0:N.h[k]?1:N.q[k]?(ncReady(k)?2:3):ncLock(k)?5:4},ncOrd=()=>NCK.map((k,i)=>[ncRank(k),i,k]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]).map(a=>a[2]);\nfunction ncUI(){if(!me)return;")
rep("${NCK.map(k=>{const D=NCD[k],own=N.h[k],q=N.q[k],on=ncOn(k);","${ncOrd().map(k=>{const D=NCD[k],own=N.h[k],q=N.q[k],on=ncOn(k);")
rep("NCD/NCQ","NCD/NCQ") if False else None
done()
