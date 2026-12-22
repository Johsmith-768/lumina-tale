# v0.9.942 part 2 (found on the pictures): number of เงากระบี่ไร้รอย was drawn at the map corner; heal numbers were pushed up onto the name by the friend's heal number.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("pushFx('jmx',q.rx,q.ry-MT[q.t].r*.7,0,0,d,C|n<<3)","pushFx('jmx',q.rx,q.ry-MT[q.t].r*.7,q.rx,q.ry-MT[q.t].r,d,C|n<<3)")
rep("let k=0;if(!op.tot)for(const n of nums)if(!n.tot&&","let k=0;if(!op.tot&&!op.hl)for(const n of nums)if(!n.tot&&!n.hl&&")
rep("numLn=(numLn+1)%2;if(!op.tot)for(const n of nums)if(!n.tot&&","numLn=(numLn+1)%2;if(!op.tot&&!op.hl)for(const n of nums)if(!n.tot&&!n.hl&&")
rep("tot:op.tot||0,life:","tot:op.tot||0,hl:op.hl||0,life:")
rep("num(x,y-38,'+'+d,'#6dff8a',1.05)}","num(x,y-38,'+'+d,'#6dff8a',1.05,0,{hl:1})}")
rep("num(me.x,me.y-38,'+'+z.amt,'#6dff8a',.9)","num(me.x,me.y-38,'+'+z.amt,'#6dff8a',.9,0,{hl:1})")
done()
