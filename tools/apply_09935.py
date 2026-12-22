# v0.9.935 character look v2 (new src/js/25k_char_v2.js), eye shapes, Lumi's outfit. Hooks below.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
from srcpatch import rep,done
rep("const VER='0.9.934',NEWSD='22 ธ.ค.',NEWSN=87;","const VER='0.9.935',NEWSD='22 ธ.ค.',NEWSN=88;")
rep("เปิดอ่านในอีก 7, 30 หรือ 100 วัน (☰ → จดหมาย)'];","เปิดอ่านในอีก 7, 30 หรือ 100 วัน (☰ → จดหมาย)','🎨 ตัวละครสวยขึ้นทั้งเกม: เส้น เงา ผม และดวงตาใหม่ · เลือกทรงตาได้ 4 แบบที่ช่างทำผม (เปลี่ยนตาฟรีเสมอ) · ลูมิมีชุดของตัวเองแล้ว'];")
# hs = style + 5 × eye shape
rep("s.hs=cl(s.hs|0,0,4);","s.hs=cl(s.hs|0,0,19);")
rep("hs:cl(p.hs|0,0,4)","hs:cl(p.hs|0,0,19)")
rep("hs:cl(s.hs|0,0,4)","hs:cl(s.hs|0,0,19)")
rep("cl((sn.hs!=null?sn.hs:me.hs)|0,0,4)","cl((sn.hs!=null?sn.hs:me.hs)|0,0,19)")
rep("hs:R()*5|0","hs:R()*20|0")
# creation screen
rep('<div class="sxStyles" id="sxHs"></div>','<div class="sxStyles" id="sxHs"></div>\n   <label class="sxL">ทรงตา</label><div class="sxStyles" id="sxEs"></div>')
rep("""<button data-hs="${i}" class="${i===hsel?'on':''}">${n}</button>`).join('');""","""<button data-hs="${i}" class="${i===hsel%5?'on':''}">${n}</button>`).join('');$('#sxEs').innerHTML=EYN.map((n,i)=>`<button data-es="${i}" class="${i===(hsel/5|0)?'on':''}">${n}</button>`).join('');""")
rep("else if(b.dataset.hs!=null){hsel=+b.dataset.hs;renderNew()}","else if(b.dataset.hs!=null){hsel=+b.dataset.hs+5*(hsel/5|0);renderNew()}else if(b.dataset.es!=null){hsel=hsel%5+5*(+b.dataset.es);renderNew()}")
# salon: eyes are always free
rep("""class="${i===hairSel.hs?'on':''}" style="flex:1;min-height:32px;padding:0">${t}</button>`).join('')}</div>""","""class="${i===hairSel.hs%5?'on':''}" style="flex:1;min-height:32px;padding:0">${t}</button>`).join('')}</div>
  <p class="note" style="margin:8px 0 4px">ทรงตา · ฟรี</p><div class="sxStyles" style="display:flex;gap:6px">${EYN.map((t,i)=>`<button data-hes="${i}" class="${i===(hairSel.hs/5|0)?'on':''}" style="flex:1;min-height:32px;padding:0">${t}</button>`).join('')}</div>""")
rep("const free=!me.hairFree,cost=free?0:3000;\n openDlg(n.n","const free=!me.hairFree,eo=hairEyeOnly(),cost=free||eo?0:3000;\n openDlg(n.n")
rep("`เปลี่ยนทรงผม · ${cost.toLocaleString()} z`:'เปลี่ยนทรงผม (ฟรี)'","`เปลี่ยนทรงผม · ${cost.toLocaleString()} z`:eo?'เปลี่ยนทรงตา (ฟรี)':'เปลี่ยนทรงผม (ฟรี)'")
rep("function hairOk(){const free=!me.hairFree,cost=free?0:3000;","const hairEyeOnly=()=>hairSel.hr===me.hr&&hairSel.hs%5===(me.hs|0)%5&&hairSel.hs!==(me.hs|0);\nfunction hairOk(){const free=!me.hairFree,eo=hairEyeOnly(),cost=free||eo?0:3000;")
rep("me.hs=hairSel.hs;me.hairFree=1;","me.hs=hairSel.hs;if(!eo)me.hairFree=1;")
rep("else if(d.hhs!=null){hairSel.hs=+d.hhs;hairUI(dlgNpc)}","else if(d.hhs!=null){hairSel.hs=+d.hhs+5*(hairSel.hs/5|0);hairUI(dlgNpc)}\n else if(d.hes!=null){hairSel.hs=hairSel.hs%5+5*(+d.hes);hairUI(dlgNpc)}")
# NPC sprites carry the outfit and weapon; Lumi at the outposts and the storage portrait
rep("key=n.c+'|'+n.hair+'|'+(n.hs|0)+'|'+S.toFixed(3)","key=n.c+'|'+n.hair+'|'+(n.hs|0)+'|'+(n.skn||'')+'|'+(GFX>0)+'|'+S.toFixed(3)")
rep("hs:n.hs|0,atkA:-1e9,x:0,hv:n.hv,mo:n.mo}","hs:n.hs|0,skn:n.skn,wt:n.wt,atkA:-1e9,x:0,hv:n.hv,mo:n.mo}")
rep("KOUT[M.id]={n:'ลูมิ (จุดพัก)',k:'kout',","KOUT[M.id]={n:'ลูมิ (จุดพัก)',k:'kout',skn:'lumi',hs:11,wt:'none',")
rep("hair:'#7a2e3a',hs:0,wr:0,hv:''","hair:'#8e2f42',hs:11,skn:'lumi',wt:'none',wr:0,hv:''")
rep("hair:'#8e2f42',hs:11,skn:'lumi',wt:'none',wr:0,hv:'',we:'',atkA:0},0)","hair:'#8e2f42',hs:11,skn:'lumi',wt:'none',wr:0,hv:'',we:'',atkA:0},900)")
rep("y:M.kpos?M.kpos.y:G?G.y+62:side?A.y-95:A.y-15,c:'ac',hair:'#7a2e3a'}","y:M.kpos?M.kpos.y:G?G.y+62:side?A.y-95:A.y-15,c:'ac',hair:'#8e2f42'}")
done()
