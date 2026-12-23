# v0.9.946 three new slots under the doll: NPC card (coming), wings (moved out of the eye slot), helper item (lantern).
# look fields: ey = wings if worn, else glasses (same as before, old clients keep working); new gy = glasses worn together with wings.
import os,sys,re,json
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,R+'/tools')
P=R+'/src/data/items.json';s=open(P,newline='').read()
s2,n=re.subn(r'("k": ?"eq", ?"sl": ?)"eye"(, ?"ic": ?"pwing")',r'\1"wing"\2',s);assert n==16,n
open(P,'w',newline='').write(s2)
from srcpatch import rep,done
rep("const VER='0.9.945',NEWSD='23 ธ.ค.',NEWSN=100;","const VER='0.9.946',NEWSD='23 ธ.ค.',NEWSN=101;")
rep("ยังไม่มีใครรู้ว่ามาจากไหน'];","ยังไม่มีใครรู้ว่ามาจากไหน','🎒 ช่องใหม่ในหน้าไอเทม: ช่องปีกแยกจากช่องตาแล้ว ใส่ปีกพร้อมแว่นได้ · ช่องช่วยเหลือสำหรับตะเกียงดวงใจ · ช่องการ์ด NPC เร็ว ๆ นี้'];")
rep("'acc1','acc2','eye','mouth','skin'];\nconst SLN={","'acc1','acc2','eye','mouth','skin','wing'];\nconst SLN={wing:'ปีก',")
rep("const lookEv=p=>lookSl(p,'eye','ev'),","const lookEv=p=>lookSl(p,'wing','ev')||lookSl(p,'eye','ev'),lookGy=p=>lookSl(p,'wing','ev')?lookSl(p,'eye','ev'):'',")
rep("ใส่ได้ที่ช่องตา 🎆","ใส่ได้ที่ช่องปีก 🎆")
# old saves: wings worn in the eye slot move to the new slot
rep(" for(const k of SLOTS)if(s.eq[k]&&!s.inv.find(x=>x.u===s.eq[k]))s.eq[k]=null;"," for(const k of SLOTS)if(s.eq[k]&&!s.inv.find(x=>x.u===s.eq[k]))s.eq[k]=null;\n {const w=s.eq.eye&&s.inv.find(x=>x.u===s.eq.eye);if(w&&IT[w.id].sl==='wing'){if(!s.eq.wing)s.eq.wing=w.u;s.eq.eye=null}}")
rep("s.ln=lnSan(s.ln);","s.ln=lnSan(s.ln);s.hlp=s.hlp===''?'':'ln';")
# looks
from srcpatch import F,CH
def each(a,b,want):
    t=0
    for f in F:
        c=F[f].count(a)
        if c:F[f]=F[f].replace(a,b);CH.add(f);t+=c
    assert t==want,(a,t)
for v,n in(('me',4),('b',1),('s',1)):each("ey:lookEv(%s),"%v,"ey:lookEv(%s),gy:lookGy(%s),"%(v,v),n)
each("ey:lk.ey,","ey:lk.ey,gy:lk.gy,",2)
rep("ey:b.ey,","ey:b.ey,gy:b.gy,")
rep("ey:EVS.includes(p.ey)?p.ey:'',","ey:EVS.includes(p.ey)?p.ey:'',gy:EVS.includes(p.gy)&&!WEV[p.gy]?p.gy:'',")
rep("sit:!!e[19]})","sit:!!e[19],gy:EVS.includes(e[20])&&!WEV[e[20]]?e[20]:''})")
rep("Math.min(9999,now()-b.atkA|0),b.sit?1:0])","Math.min(9999,now()-b.atkA|0),b.sit?1:0,lookGy(b)])")
rep("+'|'+(o.ey||'')+'|'","+'|'+(o.ey||'')+'|'+(o.gy||'')+'|'")
rep("function cFaceAcc(o){const e=o.ey,","function cFaceAcc(o){const e=WEV[o.ey]?o.gy:o.ey,")
rep("SKN[o.skn].wg&&WEV[o.ey])o.ey='';","SKN[o.skn].wg&&WEV[o.ey])o.ey=o.gy||'';")
rep("const RFX=['acc','eye','mouth'],","const RFX=['acc','eye','mouth','wing'],")
# the row
rep("</div><div class=\"pst\">${[['ATK',D.atk]","</div>${xslRow()}<div class=\"pst\">${[['ATK',D.atk]")
rep("function invUI(msg){","""/* three small cells under the doll: NPC card (not open yet) · wings · helper item (me.hlp: 'ln' = the lantern, '' = taken out) */
function xslRow(){const w=me.eq.wing&&invFind(me.eq.wing),s=lnS(),on=s&&hlpOn('ln'),c=(cls,at,ic,h,n,em)=>`<button class="eqs pc ${cls}" ${at}>${ic}<span class="pt"><small>${h}</small><b class="${em?'emp':''}">${n}</b></span></button>`;
 return`<div class="xsl">${c('xn','disabled','<span class="pe">💌</span>','การ์ด NPC','เร็ว ๆ นี้',1)}${c('xw'+(w&&invSel===w.u?' on':''),w?`data-isel="${w.u}"`:'data-itab="eq"',w?ico(w,'sm'):'<span class="pe">🪽</span>','ปีก',w?esc(inm(w)):'ว่าง',!w)}${c('xh','data-hlp="1"',on?`<img class="xi" src="${lnIcon(s)}" alt="">`:'<span class="pe">🏮</span>','ช่วยเหลือ',on?'ตะเกียงดวงใจ':'ว่าง',!on)}</div>`}
function invUI(msg){""")
rep(" if(d.itab){invTab=d.itab;invSel='';invUI()}"," if(d.hlp){lnUI();return}\n if(d.itab){invTab=d.itab;invSel='';invUI()}")
rep("\n.pcol{display:flex;","""
.xsl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px;margin-bottom:6px}
#dB .xsl .xn{border-color:#eaa9bb;background:linear-gradient(90deg,#fff0f3,#fff)}#dB .xsl .xw{border-color:#86aee8;background:linear-gradient(90deg,#eaf2ff,#fff)}#dB .xsl .xh{border-color:#e2b659;background:linear-gradient(90deg,#fff6e0,#fff)}
#dB .xsl .xw.on{border-color:#d83a6a}.xsl .xn small{color:#c8506f}.xsl .xw small{color:#3a72c8}.xsl .xh small{color:#a8740f}
.xsl .xw .ico{background:radial-gradient(circle,#5a73b8,#22305c)}.xsl .xi{width:32px!important;height:32px!important;flex:none;border-radius:8px;border:1.5px solid #e2b659;background:radial-gradient(circle,#4a5492,#1c2450);object-fit:contain}
.pcol{display:flex;""")
# lantern = the first helper item
rep("const lnOut=()=>","const hlpOn=k=>!!me&&(me.hlp==null||me.hlp===k),LNIC={};\nfunction lnIcon(s){if(LNIC[s])return LNIC[s];const c=document.createElement('canvas');c.width=c.height=96;const q=c.getContext('2d'),og=g;q.translate(48,54);q.scale(2.05,2.05);g=q;try{lnDraw(s,700)}catch(e){}finally{g=og}return LNIC[s]=c.toDataURL()}\nconst lnOut=()=>")
rep("function lnSave(D){const L=me.ln;if(!L||L.s<5||","function lnSave(D){const L=me.ln;if(!L||L.s<5||!hlpOn('ln')||")
rep("me.ln={s:1,t:Date.now(),n:clip(me.n,14),cd:0,off:0,u:0};","me.ln={s:1,t:Date.now(),n:clip(me.n,14),cd:0,off:0,u:0};me.hlp='ln';")
rep("""· ${left?`พร้อมในอีก""","""· ${!hlpOn('ln')?'<b style="color:#c0392b">ต้องใส่ในช่องช่วยเหลือก่อน</b>':left?`พร้อมในอีก""")
rep("""<div class="ia"><button data-lnoff="1" style="flex:1">""","""<div class="ia"><button data-lneq="1" style="flex:1">${hlpOn('ln')?'ถอดออกจากช่องช่วยเหลือ':'🏮 ใส่ช่องช่วยเหลือ'}</button><button data-lnoff="1" style="flex:1">""")
rep(" cancelAnimationFrame(LNRAF);const loop"," const b2=document.querySelector('#dB [data-lneq]');if(b2)b2.onclick=()=>{me.hlp=hlpOn('ln')?'':'ln';sfx('equip');save(true);toast(me.hlp?'ใส่ตะเกียงในช่องช่วยเหลือแล้ว':s>=5?'ถอดแล้ว · HP และความเร็วยังได้ แต่แสงจะไม่ช่วยชีวิต':'ถอดแล้ว · พลังของตะเกียงยังได้เหมือนเดิม');lnUI()};\n cancelAnimationFrame(LNRAF);const loop")
done()
