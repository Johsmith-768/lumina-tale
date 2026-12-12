# v0.9.51: full 2-line skill names on hotbar slots · drag-reorder skills in combos · physical skills can miss (HIT) + "HIT ไม่พอ" hint · boss flight stays visible
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,add,done
# 7) full skill name, up to 2 lines (Thai has no spaces, the old 5-letter cut broke words)
rep("data-sk=\"${h}\" aria-label=\"${esc(SKL[h].n)}\">${key}<b>${esc(abbr(h))}</b>","data-sk=\"${h}\" aria-label=\"${esc(SKL[h].n)}\">${key}<b class=\"sn\">${esc(SKL[h].n)}</b>")
rep("#bar #slotrow .sq b{font-size:10.5px!important;line-height:1.05;white-space:normal;word-break:break-all;max-height:23px;overflow:hidden;display:block;text-align:center}","#bar #slotrow .sq b{font-size:10.5px!important;line-height:1.05;white-space:normal;word-break:break-all;max-height:23px;overflow:hidden;display:block;text-align:center}#bar #slotrow .sq b.sn{font-size:9px!important;line-height:1.05;letter-spacing:-.3px;word-break:normal;overflow-wrap:anywhere;max-height:none;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;padding:0 2px;margin-top:4px;flex:none;min-height:0}#bar #slotrow .sq.skl small{font-size:8px;line-height:1}")
from srcpatch import F
# 8) combo editor: drag a skill tile onto another position to reorder (◀ buttons stay)
rep("const seq=C.s.map((id,j)=>`<div class=\"cbq\"><i>","const seq=C.s.map((id,j)=>`<div class=\"cbq\" data-cbq=\"${j}\"><i>")
rep("q('[data-cbt]').forEach(b=>b.onclick=()=>{sv();cbUI(+b.dataset.cbt)});","""q('[data-cbq]').forEach(el=>{el.onpointerdown=e=>{if(e.button>0||e.target.closest('button'))return;const from=+el.dataset.cbq,x0=e.clientX,y0=e.clientY;let on=false,to=from,ov=null;try{el.setPointerCapture(e.pointerId)}catch(_){}
  const mv=ev=>{const dx=ev.clientX-x0,dy=ev.clientY-y0;if(!on&&Math.hypot(dx,dy)<7)return;on=true;el.classList.add('cbdrag');el.style.transform=`translate(${dx}px,${dy}px)`;el.style.visibility='hidden';const h=document.elementFromPoint(ev.clientX,ev.clientY);el.style.visibility='';const t2=h&&h.closest('[data-cbq]');if(ov&&ov!==t2)ov.classList.remove('cbov');ov=t2&&t2!==el?t2:null;if(ov)ov.classList.add('cbov');to=ov?+ov.dataset.cbq:from};
  const up=()=>{el.removeEventListener('pointermove',mv);el.removeEventListener('pointerup',up);el.removeEventListener('pointercancel',up);if(!on)return;sv();if(to!==from&&C.s[from]){const s=C.s.splice(from,1)[0];C.s.splice(to,0,s);sfx('equip',.5)}cbUI()};
  el.addEventListener('pointermove',mv);el.addEventListener('pointerup',up);el.addEventListener('pointercancel',up)}});
 q('[data-cbt]').forEach(b=>b.onclick=()=>{sv();cbUI(+b.dataset.cbt)});""")
rep("<h5 class=\"cbh\">แตะสกิลเพื่อเพิ่มต่อท้าย (สูงสุด 4)</h5>","<h5 class=\"cbh\">แตะสกิลเพื่อเพิ่มต่อท้าย (สูงสุด 4) · ลากสกิลด้านบนเพื่อสลับลำดับ</h5>")
rep(".cbq{position:relative;width:64px}",".cbq{position:relative;width:64px;touch-action:none;user-select:none;-webkit-user-select:none}.cbq.cbdrag{z-index:9;opacity:.9;filter:drop-shadow(0 6px 10px rgba(0,0,0,.35));transition:none}.cbq.cbov{outline:3px solid #6b3fa6;outline-offset:2px;border-radius:12px}")
# 9) physical skills can miss: chance = 98 + HIT - 1.6 x mob level, between 60% and 100% (basic attacks keep 78 + HIT - 1.6 x level, 8-98%)
rep("function pd(m,pct,el){if(m.pv)return pvPd(m,pct,el);const D=der(me),T=MT[m.t];","""const hitCh=(D,T)=>cl(78+D.hit-T.lv*1.6,8,98),skCh=(D,T)=>cl(98+D.hit-T.lv*1.6,60,100),HWN={};
function hitWarn(m,D,T){const p=Math.round(hitCh(D,T));if(p>=60)return;const t=now();if(HWN[m.t]>t)return;HWN[m.t]=t+120000;toast(`🎯 HIT ไม่พอกับ ${eName(m)} · ตีปกติโดน ~${p}% · สกิลกายภาพ ~${Math.round(skCh(D,T))}% · อัป DEX หรือใส่ของเพิ่ม HIT`)}
function pd(m,pct,el){if(m.pv)return pvPd(m,pct,el);const D=der(me),T=MT[m.t];if(R()*100>=skCh(D,T)){const t=now();if(!(m.msT>t-150))num(m.rx,m.ry-(T.h||40)*(T.sc||1)-4,'MISS','#d8dee8',.85);m.msT=t;hitWarn(m,D,T);return 0}""")
rep("function dealt(m,dmg,prov,st,sd){m.fl=now();","function dealt(m,dmg,prov,st,sd){if(!(dmg>0)&&!m.pv&&m.msT>now()-200)return;m.fl=now();")
# basic attack misses also point at the cause
rep("const d2=dmg>0&&D.wt==='dagger'&&R()*100<L(me,'dbl')*5?dmg*2:dmg,","if(dmg<0&&!m.pv)hitWarn(m,D,T);const d2=dmg>0&&D.wt==='dagger'&&R()*100<L(me,'dbl')*5?dmg*2:dmg,")
# boss / elite frame: show the hit chance when it is low
rep("${BI&&BI.tags.length?`<div class=\"tgw\">${esc(BI.tags.join('  '))}</div>`:''}`)}","${BI&&BI.tags.length?`<div class=\"tgw\">${esc(BI.tags.join('  '))}</div>`:''}${!m.pv&&hitCh(der(me),T)<60?`<div class=\"tgw\" style=\"color:#ffb0a0\">🎯 HIT ไม่พอ · ตีปกติโดน ~${Math.round(hitCh(der(me),T))}% · สกิล ~${Math.round(skCh(der(me),T))}%</div>`:''}`)}")
rep("const VER='0.9.50',NEWSD='12 ธ.ค.',NEWSN=36;","const VER='0.9.51',NEWSD='12 ธ.ค.',NEWSN=37;")
rep("แลกเหรียญหรือทำได้ที่ช่างประดิษฐ์'];","แลกเหรียญหรือทำได้ที่ช่างประดิษฐ์','🔤 ช่องสกิลแสดงชื่อเต็ม 2 บรรทัด · ⚡ ลากสลับลำดับสกิลในคอมโบได้ · 🎯 สกิลกายภาพพลาดได้ถ้า HIT ต่ำ (โดนอย่างน้อย 60%) พร้อมเตือน \"HIT ไม่พอ\"'];")
done()
