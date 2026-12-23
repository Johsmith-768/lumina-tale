# v0.9.964 part 3: the held picture has the scale of the screen transform and sits on whole pixels while standing. (after 09964b)
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from srcpatch import rep,done
rep("(mine?14:8)):-1,S=DPR*Z,","(mine?14:8)):-1,M0=g.getTransform(),hs=Math.hypot(M0.a,M0.b)||1,P0=HLD.get(id),S=P0&&Math.abs(P0.S/hs-1)<(Math.abs(M0.a)===hs?.002:.05)?P0.S:hs,")
rep("g.save();if((o.f||1)<0)g.scale(-1,1);g.drawImage(H.cv,HBX,HBY,HBW,HBH);\n","""g.save();const fl=(o.f||1)<0?-1:1;if(!o.mv&&!M0.b&&!M0.c&&Math.abs(M0.a)===S&&M0.d===S){const m=fl*Math.sign(M0.a);g.setTransform(m,0,0,1,Math.round(M0.e+m*HBX*S),Math.round(M0.f+HBY*S));g.drawImage(H.cv,0,0);g.setTransform(M0);if(fl<0)g.scale(-1,1)}else{if(fl<0)g.scale(-1,1);g.drawImage(H.cv,HBX,HBY,H.cv.width/S,H.cv.height/S)}
""")
done()
