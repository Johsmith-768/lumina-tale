# v0.9.87 mysterious mech wings (src/js/25j_mech_wings.js, items group 'mech_wings'):
#   mjwing ปีกไอพ่นสีชาด (WNG.mxjet, ev mj): STR+3 AGI+3 DEX+2 CRIT+4, move +10%, 5% auto Fire Bolt.
#   musun  ปีกสุริยะจักรกล (WNG.mxsun, ev mu): VIT+3 INT+3 LUK+2 MaxHP+5%, fire dmg +8%, 2% auto Meteor.
# Unique, eye slot, no source yet (GM only). No new skills (owner: no boost / dawn for now).
import os,sys,shutil,json
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
o=open(R+'/src/order.txt').read()
if 'js/25j_mech_wings.js' not in o:open(R+'/src/order.txt','w').write(o.replace('js/25i_credit.js\n','js/25i_credit.js\njs/25j_mech_wings.js\n'))
shutil.copy('/tmp/25j_mech_wings.js',R+'/src/js/25j_mech_wings.js')
sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.86',NEWSD='19 ธ.ค.',NEWSN=70;","const VER='0.9.87',NEWSD='19 ธ.ค.',NEWSN=71;")
rep("ขายของหายากราคาสูง'];","ขายของหายากราคาสูง','ปีกลึกลับ 2 แบบปรากฏขึ้นในโลกลูมินา: ปีกไอพ่นสีชาด และปีกสุริยะจักรกล… ยังไม่มีใครรู้ว่าได้มาจากไหน'];")
done()
p=R+'/src/data/items.json';t=open(p).read()
if '"mech_wings"' not in t:
    it={'mjwing':{'n':'ปีกไอพ่นสีชาด','k':'eq','sl':'eye','ic':'pwing','ev':'mj','c':'#d42e36','str':3,'agi':3,'dex':2,'crit':4,'mvs':10,'acF':5,'cs':0,'w':20,'s':1,'uq':1,'d':'ชิ้นส่วนจากยานที่ตกลงมาจากฟ้า… ไม่มีใครรู้ว่าใครสร้าง · ใส่แล้วตัวลอย'},
        'musun':{'n':'ปีกสุริยะจักรกล','k':'eq','sl':'eye','ic':'pwing','ev':'mu','c':'#e0a838','vit':3,'int':3,'luk':2,'hpP':5,'aef':8,'acM':2,'cs':0,'w':20,'s':1,'uq':1,'d':'เครื่องจักรที่กักแสงอาทิตย์ดวงหนึ่งไว้ข้างใน · ใส่แล้วตัวลอย'}}
    b=t.rstrip();b=b[:b.rfind('}')].rstrip()
    body=',\n'.join('  "%s":%s'%(k,json.dumps(v,ensure_ascii=False,separators=(',',':'))) for k,v in it.items())
    open(p,'w').write(b+',\n "mech_wings":{\n'+body+'}\n}\n')
os.system(f'cd {R} && python3 tools/build.py >/dev/null')
