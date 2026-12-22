# v0.9.944 part 2: the last story step is easy to miss on the bright ground: "?" over Lumi, and walking up to her is enough
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("return S&&S.k==='talk'?(sqS().s?'?':'!'):''}","return S&&(S.k==='talk'||S.k==='finale')?(sqS().s?'?':'!'):''}")
rep("if(dist(me.x,me.y,S.P[i][0],S.P[i][1])<48){ni=i;break}","if(dist(me.x,me.y,S.P[i][0],S.P[i][1])<(S.k==='finale'?80:48)){ni=i;break}")
done()
