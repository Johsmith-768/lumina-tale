import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("function hotMig(){if(!me||me.hotV)return;me.hotV=1;me.hot=hotNorm(me.hot);","function hotMig(){if(!me||(me.hotV|0)>=2)return;me.hot=hotNorm(me.hot);const put=h=>{if(me.hot.includes(h))return;const j=me.hot.findIndex((x,i)=>!x&&i%9<8);if(j>=0)me.hot[j]=h};if(!me.hotV){")
rep(" const put=h=>{if(me.hot.includes(h))return;const j=me.hot.findIndex((x,i)=>!x&&i%9<8);if(j>=0)me.hot[j]=h};if((me.lv|0)<=3){put('a:atk');put('a:pick')}else if(isCaster())put('a:atk');put('a:tgt')}",
    " if((me.lv|0)<=3){put('a:atk');put('a:pick')}else if(isCaster())put('a:atk');put('a:tgt')}me.hotV=2;if((me.lv|0)>=30)put('a:lf')}")
rep("B.hidden=!vis||!!M||!!(me&&hotNorm(me.hot).includes('a:lf'));","B.hidden=true;")
rep("<button data-act=\"sq\">🌙 ตามหาลูมินา</button>","<button data-act=\"sq\">🌙 ตามหาลูมินา</button><button data-act=\"lf\">🤖 จักรกลจันทรา</button>")
rep("else if(a==='gm')gmUI();","else if(a==='gm')gmUI();else if(a==='lf')lfUI();")
CSS="""<style>
#bar #slotrow{gap:4px!important;align-items:end}
#bar #slotrow .sq{border-radius:10px!important;width:auto!important;min-width:0!important;height:auto!important;min-height:0!important;aspect-ratio:1/1.08;padding:11px 1px 2px!important;display:flex;flex-direction:column;align-items:center;justify-content:center;overflow:hidden;box-shadow:inset 0 -3px 0 rgba(0,0,0,.14),0 2px 4px rgba(0,0,0,.25)}
#bar #slotrow .sq b{font-size:10.5px!important;line-height:1.05;white-space:normal;word-break:break-all;max-height:23px;overflow:hidden;display:block;text-align:center}
#bar #slotrow .sq small{font-size:8.5px!important;line-height:1;display:block;white-space:nowrap;margin-top:1px;opacity:.85}
#bar #slotrow .sq .key{position:absolute;top:1px;left:4px;font-size:8.5px!important;opacity:.7;font-style:normal}
#bar #slotrow .sq .cm{top:1px;right:3px}
#bar #slotrow .sq .bai{font-size:17px!important;line-height:1}
#bar #slotrow .sq img{width:22px!important;height:22px!important}
#bar #slotrow .sq.emp{box-shadow:none}
#bar #slotrow .sq .lcd{border-radius:10px}
#bar #hotrow .mb.pg{border-radius:10px!important;width:40px!important;min-width:40px!important;height:auto!important;align-self:stretch}
</style>
</head><body>"""
rep("</head><body>",CSS)
rep("const VER='0.9.43',NEWSD='11 ธ.ค.',NEWSN=30;","const VER='0.9.44',NEWSD='11 ธ.ค.',NEWSN=31;")
rep("ช่อง 8 คือลง'];","ช่อง 8 คือลง','🟦 แถบสกิลเป็นปุ่มสี่เหลี่ยม อ่านชื่อสกิลง่ายขึ้น · ปุ่ม 🌙 ลอยถูกย้ายมาอยู่ในแถบสกิล (เลเวล 30+ ใส่ให้อัตโนมัติ) และเปิดหน้าต่างจักรกลได้จากเมนู ☰'];")
open(P,'w').write(s);print('ok')
