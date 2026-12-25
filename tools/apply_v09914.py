import sys,re,json
sys.path.insert(0,'tools')
o=open('src/order.txt').read()
for a,b in(('js/25s_first_jobs_look.js','js/25t_gear_art.js'),('js/31_dialogs_quests_trade.js','js/31b_smith.js')):
    assert a in o
    if b not in o:o=o.replace(a+'\n',a+'\n'+b+'\n')
open('src/order.txt','w').write(o)
p='src/js/31_dialogs_quests_trade.js';t=open(p).read()
i=t.index("function slotHTML(x){");j=t.index("/* ---------- daily quests from",i);t=t[:i]+t[j:]
i=t.index(",RFT=[['+1 ~ +4'");j=t.index("];",t.index("แตกเป็น +0']",i));t=t[:i]+";"+t[j+2:]
i=t.index("function rfHits(){");j=t.index("const rfEmb=",i);t=t[:i]+t[j:]
i=t.index("function refineUI(n,msg){");j=t.index("function rfNeedle(){",i);t=t[:i]+t[j:]
open(p,'w').write(t)
s=open('src/data/items.json').read();a='ใช้เจาะช่องการ์ดเพิ่ม 1 ช่องที่ NPC ตีบวก · ดรอปจากมินิบอสและบอส';assert s.count(a)==1
open('src/data/items.json','w').write(s.replace(a,'ใช้ที่ช่างตีบวก: กันขั้นลดหรือแตกตอนตีพลาด หรือเจาะช่องการ์ดเพิ่ม 1 ช่อง · ดรอปจากมินิบอสและบอส'))
from srcpatch import rep,done
rep("const RFX=['acc','eye','mouth','wing']","const RFX=['acc','eye','mouth','wing','skin']")
rep("function rfStart(fast){const x=invFind(refSel);if(!x||!dlgNpc)return;if((x.r|0)>=10)return;const c=rfCost(x);if(me.z<c){RF.ph='prep';refineUI(dlgNpc,'เงินไม่พอ ไปล่ามอนก่อนนะ');return}","function rfStart(fast){const x=invFind(refSel);if(!x||!dlgNpc||now()<(RF.lk||0))return;if((x.r|0)>=10)return;const c=rfCost(x);RF.cf=RF.sl=null;if(me.z<c){RF.ph='prep';refineUI(dlgNpc);return}")
rep(" if(!RF.lockH)RF.lockH=$('#dlg').getBoundingClientRect().height;RF.hits=[];"," RF.hits=[];")
rep("RF.hits.push(h[1]);sfx(","RF.hits.push(h[1]);RF.sk=now();sfx(")
rep("if(me.z<c){RF.ph='prep';refineUI(dlgNpc,'เงินไม่พอ ไปล่ามอนก่อนนะ');return}\n const rate","if(me.z<c){RF.ph='prep';refineUI(dlgNpc);return}\n const rate")
rep("RF.ph='res';const I=IT[R0.id];","RF.ph='res';RF.lk=now()+500;RF.cf=null;RF.sk=now();const I=IT[R0.id];")
rep("else if(d.rsel){refSel=d.rsel;RF.ph='prep';RF.res=null;refineUI(dlgNpc)}","else if(d.rsel){refSel=d.rsel;RF.ph='prep';RF.res=RF.cf=RF.sl=null;refineUI(dlgNpc)}\n else if(d.rftab){RF.tab=d.rftab;RF.ph='prep';RF.res=RF.cf=RF.sl=null;refineUI(dlgNpc)}\n else if(d.rfcf){if(now()<(RF.lk||0))return;RF.cf=refSel;RF.lk=now()+250;refineUI(dlgNpc)}")
rep("else if(d.rfprot){RF.prot=RF.prot?0:1;","else if(d.rfprot){RF.prot=RF.prot?0:1;RF.cf=null;")
rep("else if(d.rfback){RF.ph='prep';RF.res=null;refineUI(dlgNpc)}\n ","")
rep("if(me.z<SLZ){refineUI(dlgNpc,'เงินไม่พอค่าเจาะ');return}","if(me.z<SLZ||now()<(RF.lk||0))return;")
rep("if(!cr){refineUI(dlgNpc,'ต้องมีผลึกช่างตี 1 ชิ้น');return}","if(!cr)return;RF.ph='prep';RF.lk=now()+500;RF.sk=now();")
rep("refineUI(dlgNpc,`สำเร็จ! ${I.n} มี ${csOf(x)} ช่องแล้ว`);","RF.sl=1;refineUI(dlgNpc);")
rep("refineUI(dlgNpc,'เจาะไม่ติด… เสียผลึกไป 1 ชิ้น')}","RF.sl=0;refineUI(dlgNpc)}")
rep("$('#dlg').hidden=false;dlgNpc=n||null;dlgKind=kind||'';","$('#dlg').classList.toggle('rfxd',html.startsWith('<div class=\"kaf rfk rfx'));$('#dlg').hidden=false;dlgNpc=n||null;dlgKind=kind||'';")
# stats
rep("adef=eqItems(p).reduce((a,x)=>a+(IT[x.id].sl!=='weapon'?(x.r|0):0),0);","adef=eqItems(p).reduce((a,x)=>a+(IT[x.id].sl!=='weapon'&&IT[x.id].sl!=='skin'?(x.r|0):0),0);")
rep("(s.int*3+(s.int*s.int/10|0)+lv)*(1+((eb.matkP||0)+","(s.int*3+(s.int*s.int/10|0)+lv)*(1+((eb.matkP||0)+(W&&rfMg(W.id)?W.r|0:0)+")
rep("if(I.matkP)a.push(`MATK +${I.matkP}%`);","if(I.matkP||x.r&&rfMg(x.id))a.push(`MATK +${I.matkP||0}%${x.r&&rfMg(x.id)?` (+${x.r}%)`:''}`);")
rep("{const U=new Set();for(const x of s.inv){if(U.has(x.u))x.u=uid();U.add(x.u)}}","{const U=new Set();for(const x of s.inv){if(U.has(x.u))x.u=uid();U.add(x.u)}}{const z=rfSkins(s.inv);if(z){s.z=Math.max(0,+s.z||0)+z;s.rfb=z}}")
# icons
rep("function drawIcon(I,id){const c=document.createElement('canvas');c.width=c.height=96;const old=g;g=c.getContext('2d');g.scale(2,2);","const GA={};/* own art of armour pieces: 25t */\nfunction drawIcon(I,id,S){S=S||2;const c=document.createElement('canvas');c.width=c.height=48*S;const old=g;g=c.getContext('2d');g.scale(S,S);")
rep("iconSig(I,id);throw 0}switch(I.ic){","iconSig(I,id);throw 0}if(GA[id]){g.scale(1.08,1.08);GA[id](0);throw 0}switch(I.ic){")
rep("if(e!==0){g.setTransform(2,0,0,2,48,48);","if(e!==0){g.setTransform(S,0,0,S,24*S,24*S);")
rep(" g.setTransform(2,0,0,2,0,0);g.lineCap='round';\n if(I.k==='eq')"," g.setTransform(S,0,0,S,0,0);g.lineCap='round';\n if(I.k==='eq')")
rep("VER='0.9.9913',NEWSD='25 ธ.ค.',NEWSN=171;","VER='0.9.9914',NEWSD='25 ธ.ค.',NEWSN=175;")
rep("โจร พ่อค้า'];","โจร พ่อค้า','🧥 ภาพใหม่ของเกราะ ผ้าคลุม รองเท้า 6 ชิ้น: เซ็ตดารา และเซ็ตมังกร ชิ้นอื่นจะทยอยตามมา','👘 ชุดพิเศษตีบวกไม่ได้แล้ว ถ้าเคยตีไว้ ได้ค่าตีคืนเป็นเงินตอนเข้าเกม','🔮 ไม้เท้าและคทาตีบวกแล้วพลังเวทเพิ่มขั้นละ 1% ของที่ตีไว้แล้วได้ทันที','🔨 หน้าตีบวกใหม่: ปุ่มอยู่ที่เดิมทุกจังหวะ เห็นของจริงบนทั่ง และถามก่อนตีเมื่อเสี่ยงแตก'];")
done()
