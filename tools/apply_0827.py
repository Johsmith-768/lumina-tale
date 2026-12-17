P='/home/claude/work/proj/'
s=open(P+'index.html').read()
X={'sets': "", 'shv': "", 'crr': "", 'hvs': ""}
X.update(eval(open('/tmp/x0827.py').read()))
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("function cShield(sd,c,o,t){",open(P+'tools/v0827.js').read()+"\nfunction cShield(sd,c,o,t){")
rep("function drawHeadNew(h,t){g.save();g.lineJoin='round';g.lineCap='round';\n if(h==='ribbon')","function drawHeadNew(h,t){g.save();g.lineJoin='round';g.lineCap='round';\n if(HY[h])HY[h](t);else if(h==='ribbon')")
rep(" if(ty==='w'){g.beginPath();g.arc(0,0,8.5"," if(SHY[ty])SHY[ty](t);else if(ty==='w'){g.beginPath();g.arc(0,0,8.5")
rep("SDRE=/^[wkd]\\d{1,2}$/","SDRE=/^[wkdA-J]\\d{1,2}$/")
rep("SHV={guard:'w',bshield:'k',dshield:'d'}","SHV={guard:'w',bshield:'k',dshield:'d',"+X['shv']+"}")
rep("HVS=['ribbon','bandana','cap','crown','helm','skull','fcrown','qhat','cat','flower'];","HVS=['ribbon','bandana','cap','crown','helm','skull','fcrown','qhat','cat','flower',"+X['hvs']+"];")
rep("const SETS=[",open(P+'tools/v0827_data.js').read()+"const SETS=[")
rep("\nconst SETOF={};","\n"+X['sets']+"\nconst SETOF={};")
i=s.index("CRR.push(['pshard',10,");j=s.index('\n',i);s=s[:j]+"\n"+X['crr']+s[j:]
rep("['c_sdr',.1],['stham',0.03],['stamulet',0.03]],mvp:[['blue',1],['c_sdr',.1],['stcrown',.3],['stglass',.3],['stcape',.3]]}","['c_sdr',.1],['stham',0.03],['stamulet',0.03],['xh_bone',.08],['xs_bone',.08]],mvp:[['blue',1],['c_sdr',.1],['stcrown',.3],['stglass',.3],['stcape',.3],['xh_bone',.15],['xs_bone',.15]]}")
rep("const VER='0.8.26',NEWSD='4 ธ.ค.',NEWSN=2;","const VER='0.8.27',NEWSD='4 ธ.ค.',NEWSN=3;")
NEWS=["🪖 หมวก + โล่ชุดใหม่ 10 เซ็ต (Lv110~125): อเวจี · ไซเบอร์โอนิ · เซราฟ · แดนร้าง · ความว่าง · โครนอส · บีฮีมอธ · วาลคิรี · โรคระบาด · โชกุน","ใส่หมวก + โล่ชื่อเดียวกันครบ 2 ชิ้น ได้โบนัสเซ็ต","ได้จาก: แลกเหรียญหอคอย / แลกเหรียญนักผจญภัย (เดือนละครั้ง) · คราฟต์จากเศษปริซึม · ดรอปจากมังกรดาราอนันต์"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('applied')
