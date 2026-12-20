# v0.9.924 ambience: src/js/22e_ambience.js (pollen, leaves, fireflies, cloud shadows, oasis twinkles, view mode) + settings (ambience on/off, screen shake on/off), faster log fade.
import os,sys,shutil
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
o=open(R+'/src/order.txt').read()
if 'js/22e_ambience.js' not in o:
    assert 'js/22d_oasis.js\n' in o
    open(R+'/src/order.txt','w').write(o.replace('js/22d_oasis.js\n','js/22d_oasis.js\njs/22e_ambience.js\n'))
shutil.copy('/tmp/v89/22e_ambience.js',R+'/src/js/22e_ambience.js')
sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("pfm(2);tpOver(t,vis);","pfm(2);tpOver(t,vis);ambOver(t);")
rep("const shx=shake>.3?(R()-.5)*shake:0,","if(!AMB.shk)shake=0;const shx=shake>.3?(R()-.5)*shake:0,")
rep('<p style="margin:12px 0 6px"><b>ตัวเลขดาเมจ</b></p>','<p style="margin:12px 0 6px"><b>บรรยากาศ</b></p><div class="ia" style="gap:6px"><button data-amb="1" class="${AMB.on?\'sel\':\'\'}" style="flex:1">🌿 ละออง หิ่งห้อย เงาเมฆ: เปิด</button><button data-amb="0" class="${AMB.on?\'\':\'sel\'}" style="flex:1">ปิด</button></div><div class="ia" style="gap:6px;margin-top:6px"><button data-shk="1" class="${AMB.shk?\'sel\':\'\'}" style="flex:1">จอสั่นตอนโดนแรงๆ: เปิด</button><button data-shk="0" class="${AMB.shk?\'\':\'sel\'}" style="flex:1">ปิด</button></div><p class="note" style="margin:4px 0 0">บรรยากาศใช้เครื่องน้อยมาก และปิดเองเมื่อตั้งกราฟิกต่ำสุด</p><p style="margin:12px 0 6px"><b>ตัวเลขดาเมจ</b></p>')
rep("  else if(d.ngt){setNight(d.ngt);soundUI()}","  else if(d.ngt){setNight(d.ngt);soundUI()}\n  else if(d.amb!=null){AMB.on=d.amb==='1';ambSave();soundUI()}\n  else if(d.shk!=null){AMB.shk=d.shk==='1';ambSave();soundUI()}")
rep('<button data-act="jr">📖 บันทึกการเดินทาง</button>','<button data-act="jr">📖 บันทึกการเดินทาง</button><button data-act="view">🌿 โหมดชมวิว</button>')
rep("else if(a==='jr')jrUI();","else if(a==='jr')jrUI();else if(a==='view')viewMode(1);")
rep("${t-x.t>5000?'old':''}","${t-x.t>3500?'old':''}")
rep("const VER='0.9.923',NEWSD='20 ธ.ค.',NEWSN=78;","const VER='0.9.924',NEWSD='20 ธ.ค.',NEWSN=79;")
rep("และของที่ระลึกตอนครบวัน'];","และของที่ระลึกตอนครบวัน','บรรยากาศใหม่: ละอองเกสร ใบไม้ปลิว หิ่งห้อยตอนกลางคืน เงาเมฆ และน้ำวิบวับที่โอเอซิส · โหมดชมวิว (เมนู ☰) · ปิดจอสั่นได้ในตั้งค่า'];")
done()
