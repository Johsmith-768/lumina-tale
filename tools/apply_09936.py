# v0.9.936 own outfits for the ten town NPCs (new src/js/25l_npc_outfits.js) + hearts instead of the red cross. Hooks below.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.935',NEWSD='22 ธ.ค.',NEWSN=88;","const VER='0.9.936',NEWSD='22 ธ.ค.',NEWSN=89;")
rep("(เปลี่ยนตาฟรีเสมอ) · ลูมิมีชุดของตัวเองแล้ว'];","(เปลี่ยนตาฟรีเสมอ) · ลูมิมีชุดของตัวเองแล้ว','👗 ชาวเมืองแต่งตัวใหม่ครบทุกคน: ช่างตีบวกเคราดก ครูฝึกผู้เฒ่า พ่อค้าหนวดโค้ง ผู้เฝ้าหอคอยถือตะเกียง และอีกหลายคน ลองเดินทักทายในเมืองดูนะ'];")
rep("cCross(0,-52.5,3.6,J.tr);break;","nHeart(0,-52.2,.3,'#ee6f8e');break;")
rep("case'ac':cCross(0,-22,6,J.tr);break;","case'ac':nHeart(0,-22,.5,'#ee6f8e');break;")
# the refiner is drawn by his own forge loop
rep("sfcGet('nref'+fr+n.c+n.hair,","sfcGet('nref'+fr+n.c+n.hair+(n.skn||'')+(GFX>0),")
rep("hair:n.hair,hs:n.hs|0,atkA:1400000}","hair:n.hair,hs:n.hs|0,skn:n.skn,wt:n.wt,anv:1,atkA:1400000}")
rep("hair:n.hair,hs:n.hs|0,atkA:Math.floor(t/1400)*1400}","hair:n.hair,hs:n.hs|0,skn:n.skn,wt:n.wt,anv:1,atkA:Math.floor(t/1400)*1400}")
# shop + refine portraits
rep("hair:n.hair,hs:n.hs|0,wr:0,hv:'',we:'',atkA:0},0)","hair:n.hair,hs:n.hs|0,skn:n.skn,wt:n.wt,wr:0,hv:'',we:'',atkA:0},900)",2)
# letter stamps show the same people
rep("smith:{n:'ช่างตีบวก',c:'sw',hair:'#3a3a3a',","smith:{n:'ช่างตีบวก',c:'sw',hair:'#5a3c2a',hs:5,skn:'n_refine',")
rep("nurse:{n:'ป้าพยาบาล',c:'ac',hair:'#6a3b2a',","nurse:{n:'ป้าพยาบาล',c:'ac',hair:'#7a4a34',hs:14,skn:'n_heal',")
rep("cl((sn.hs!=null?sn.hs:me.hs)|0,0,19):0,","cl((sn.hs!=null?sn.hs:me.hs)|0,0,19):D.hs|0,")
rep(":D.hair,hs,atkA:-1e9,x:0}",":D.hair,hs,skn:D.skn,wt:D.skn?'none':undefined,atkA:-1e9,x:0}")
done()
