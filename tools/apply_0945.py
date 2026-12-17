import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("\nfunction renderBar(){","\n"+open('tools/v0945.js').read()+"function renderBar(){")
rep("map(h=>isBA(h)||hotOk(h)","map(h=>isBA(h)||isCB(h)||hotOk(h)")
rep("function renderBar(){if(!me)return;hotMig();","function renderBar(){if(!me)return;hotMig();cbN();")
rep("if(isBA(h)){const a=h.slice(2),B=BAC[a];","if(isCB(h))return cbSlot(k,h,key);if(isBA(h)){const a=h.slice(2),B=BAC[a];")
rep("else if(b.dataset.ba)baDo(b.dataset.ba);","else if(b.dataset.ba)baDo(b.dataset.ba);else if(b.dataset.cb!=null)cbRun(+b.dataset.cb);")
rep("if(h)isBA(h)?baDo(h.slice(2)):","if(h)isCB(h)?cbRun(+h[2]):isBA(h)?baDo(h.slice(2)):")
rep("tip.innerHTML=isBA(h)?","tip.innerHTML=isCB(h)?cbTip(h):isBA(h)?")
rep("if(skSel&&!ids.includes(skSel)&&!isBA(skSel))skSel='';","cbN();if(skSel&&!ids.includes(skSel)&&!isBA(skSel)&&!isCB(skSel))skSel='';")
rep("}).join('')}</div>`;\n if(me.c==='nv')","}).join('')}</div>`;\n b+=cbGroup(hot);\n if(me.c==='nv')")
rep("const sB=isBA(skSel),sS=skSel&&(SKL[skSel]||(sB?{n:BAC[skSel.slice(2)].n}:null)),","const sB=isBA(skSel)||isCB(skSel),sS=skSel&&(SKL[skSel]||(sB?{n:isCB(skSel)?cbName(skSel):BAC[skSel.slice(2)].n}:null)),")
rep("if(isBA(h)){sl+=`<button class=\"hs ba","if(isCB(h)){sl+=`<button class=\"hs cbh${h===skSel?' cur':''}\" data-hs=\"${k}\" aria-label=\"${esc(cbName(h))}\">${em}${me.cmb[+h[2]].ic}</button>`;continue}if(isBA(h)){sl+=`<button class=\"hs ba")
rep("sS=skSel&&(SKL[skSel]||(isBA(skSel)?{ba:1}:null));","sS=skSel&&(SKL[skSel]||(isBA(skSel)||isCB(skSel)?{ba:1}:null));")
rep("else if(h&&(SKL[h]||isBA(h))){skSel=h;","else if(h&&(SKL[h]||isBA(h)||isCB(h))){skSel=h;")
rep("null,'skill');mePor();$('#dlg').scrollTop=sv}","null,'skill');mePor();$('#dlg').scrollTop=sv;cbBind()}")
rep("if(me){updMe(dt);lfTick(t)}","if(me){updMe(dt);lfTick(t);cbTick(t)}")
rep("hotV:me.hotV|0,","hotV:me.hotV|0,cmb:Array.isArray(me.cmb)?me.cmb:null,")
rep("if(me.lfk){toast('ขณะขับจักรกล ใช้ปุ่มสกิลจักรกลด้านล่าง');return}","if(me.lfk){toast('ขณะขับจักรกล ใช้ปุ่มสกิลจักรกลด้านล่าง');return}if(CMB&&!CMBin)cbStop('');")
CSS="""<style>
#bar #slotrow .sq.cb{background:linear-gradient(135deg,#ff9ad0,#9a6aff 55%,#5a3ad0)!important;border-color:#2a1a70!important;color:#fff}
#bar #slotrow .sq.cb.run{box-shadow:0 0 12px 3px rgba(255,200,255,.9),inset 0 -3px 0 rgba(0,0,0,.14)!important}
#bar .sq.cb .dots{display:flex;gap:2px;margin-top:1px}#bar .sq.cb .dots span{width:5px;height:5px;border-radius:50%;background:rgba(255,255,255,.4)}#bar .sq.cb .dots span.d{background:#fff}#bar .sq.cb .dots span.c{background:#ffe070;box-shadow:0 0 4px #ffe070}#bar .sq.cb .dots span.x{background:#ff8080}
#cbPop{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(env(safe-area-inset-bottom) + 70px);z-index:6;background:rgba(20,14,40,.9);border:1px solid rgba(220,190,255,.6);border-radius:14px;padding:6px 10px;color:#fff;font:600 12.5px Mitr,sans-serif;max-width:94vw;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;pointer-events:none}
#cbPop .s0{opacity:.85}#cbPop .s1{opacity:.45}#cbPop .s2{color:#ffe070;font-weight:800}#cbPop .sx{opacity:.4;text-decoration:line-through}
.skw .sktl.cbt,.skw .hs.cbh{background:linear-gradient(135deg,#ff9ad0,#9a6aff 55%,#5a3ad0)!important;color:#fff}
.cbw .cbtabs{display:grid;grid-template-columns:repeat(4,1fr);gap:5px;margin-bottom:8px}.cbtab{min-height:40px;font-size:11.5px;padding:2px;border-radius:10px;border:2px solid #ddd;background:#fff;color:#555}.cbtab.on{border-color:#7a52e0;background:#f1ebff;color:#3a2280;font-weight:700}
.cbed{background:#fff;border:1px solid #e0d8c8;border-radius:12px;padding:8px;margin-bottom:8px}.cbnm{display:flex;gap:6px;align-items:center}.cbnm input{flex:1;border:1px solid #ccc;border-radius:8px;padding:6px 8px;font-size:14px;min-width:0}.cbic{width:34px;height:34px;border-radius:9px;background:linear-gradient(#d6c6ff,#7050d8);display:flex;align-items:center;justify-content:center;font-size:18px;flex:none}
.cbicons{display:flex;gap:4px;margin:6px 0;flex-wrap:wrap}.cbicons button{min-height:30px;min-width:34px;padding:0;font-size:16px;border-radius:8px;background:#f4f0ff;border:1.5px solid #ddd}.cbicons button.on{border-color:#7a52e0;background:#e6dcff}
.cbseq{display:flex;align-items:center;gap:2px;flex-wrap:wrap;margin-top:8px}.cbq{position:relative;width:64px}.cbq>i{position:absolute;top:-6px;left:-5px;z-index:1;width:18px;height:18px;border-radius:50%;background:#3a2280;color:#fff;font:800 11px sans-serif;font-style:normal;display:flex;align-items:center;justify-content:center}.cbq.add{height:56px;border:2px dashed #b8a8e8;border-radius:10px;background:#faf8ff;color:#7a52e0;font-size:22px;display:flex;align-items:center;justify-content:center}.cbqb{display:flex;gap:2px;margin-top:2px}.cbqb button{flex:1;min-height:24px;padding:0;font-size:11px;border-radius:6px}.cbar{color:#9a8ac8}
.cbs{height:56px;border-radius:10px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border:2px solid rgba(0,0,0,.2);box-shadow:inset 0 -3px 0 rgba(0,0,0,.12);padding:2px;cursor:pointer}.cbs b{font-size:11px;line-height:1.1}.cbs small{font-size:9.5px;opacity:.8}
.cbs.c-atk{background:linear-gradient(#ffd0c6,#f0705a)}.cbs.c-sup{background:linear-gradient(#d4f6c8,#5cc464)}.cbs.c-def{background:linear-gradient(#d0e8ff,#5a9ef0)}
.cbsum{font-size:12px;color:#5a4a70;margin-top:6px}.cbh{margin:4px 0;font-size:12.5px;color:#6a5a40}.cbgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:5px}.cbnote{font-size:11px;color:#7a6a50;margin:8px 0}
.cbbtn{display:flex;gap:5px}.cbbtn button{flex:1;min-height:38px;font-size:12px;border-radius:10px}.cbbtn button.p{flex:1.6;background:linear-gradient(#b89aff,#7a52e0);color:#fff;border-color:#4a2aa0}
</style>
</head><body>"""
rep("</head><body>",CSS)
rep("const VER='0.9.44',NEWSD='11 ธ.ค.',NEWSN=31;","const VER='0.9.45',NEWSD='11 ธ.ค.',NEWSN=32;")
rep("และเปิดหน้าต่างจักรกลได้จากเมนู ☰'];","และเปิดหน้าต่างจักรกลได้จากเมนู ☰','⚡ ใหม่! คอมโบ: หน้าสกิล → ⚡ คอมโบ ตั้งได้ 4 ชุด ชุดละ 4 สกิล กดปุ่มเดียวร่ายต่อกันอัตโนมัติ (ตามคูลดาวน์และ SP จริง · ใช้ในลานประลองไม่ได้)'];")
rep("return/ลดดาเมจ|บล็อก|Block|อมตะ|DEF|โล่|สะท้อน|ป้องกัน|กันดาเมจ|หลบ|FLEE|ซ่อน|เกราะ/.test(d)?'def':'sup'}","if(/^(ฟื้น HP|ฮีล)/.test(d.replace(s.n+' ','')))return'sup';if(/(รอบตัว|ฟัน|ระเบิด|ทุบ|หมุน|ยิง|โผล่|รัศมี).{0,24}\\d+%/.test(d)&&!/ATK \\+|ตีเร็ว/.test(d))return'atk';return/ลดดาเมจ|ดาเมจลดลง|บล็อก|Block|อมตะ|DEF|โล่|สะท้อน|ป้องกัน|กันดาเมจ|หลบ|FLEE|ซ่อน|เกราะ/.test(d)?'def':'sup'}")
open(P,'w').write(s);print('ok')
