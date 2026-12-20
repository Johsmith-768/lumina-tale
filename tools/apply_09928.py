# v0.9.928 ยอดเขาสายลม polish (owner): jagged natural ridge (pkF/pkEdge/pkPath, rock outcrops), butterfly-garden style meadow in lazy 1.5× tiles, new stream + pond, more glowing butterflies. src/js/22f_peak.js edited in place.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.927',NEWSD='20 ธ.ค.',NEWSN=82;","const VER='0.9.928',NEWSD='20 ธ.ค.',NEWSN=83;")
rep("หรือให้ลูมิพาไป'];","หรือให้ลูมิพาไป','ยอดเขาสายลมสวยขึ้น: ดอกไม้แบบสวนผีเสื้อ ลำธารมีตลิ่งและกรวด สระบัว ขอบเขาเป็นหินธรรมชาติ และผีเสื้อเรืองแสงมากขึ้น'];")
done()
