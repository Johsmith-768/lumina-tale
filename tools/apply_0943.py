import sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
rep("\nfunction renderBar(){","\n"+open('tools/v0943.js').read()+"function renderBar(){")
# bar render
rep("function renderBar(){if(!me)return;me.hot=hotNorm(me.hot).map(h=>hotOk(h)&&(h.startsWith('i:')||L(me,h))?h:'');","function renderBar(){if(!me)return;hotMig();me.hot=hotNorm(me.hot).map(h=>isBA(h)||hotOk(h)&&(h.startsWith('i:')||L(me,h))?h:'');lfBarOn=!!me.lfk;")
rep("const slot=k=>{const h=me.hot[k],key=`<em class=\"key\">${k%9+1}</em>`;","const slot=k=>{const h=me.hot[k],key=`<em class=\"key\">${k%9+1}</em>`;if(isBA(h)){const a=h.slice(2),B=BAC[a];return`<button class=\"sq ba${a==='lf'?' lf':''}\" data-slot=\"${k}\" data-ba=\"${a}\" aria-label=\"${esc(B.n)}\">${key}<span class=\"bai\">${B.ic}</span><small>${esc(B.n)}</small>${a==='lf'?'<i class=\"lfc\"></i>':''}</button>`}")
rep("return`<button class=\"sq skl${h===mainSpell()?' main':''}\" data-slot=\"${k}\" data-sk=\"${h}\"","return`<button class=\"sq skl c-${skCat(h)}${h===mainSpell()?' main':''}\" data-slot=\"${k}\" data-sk=\"${h}\"")
rep("<i class=\"cd\"></i></button>`};\n let sl='';for(let k=pg*9;k<pg*9+9;k++)sl+=slot(k);",
    "<i class=\"cd\"></i><u class=\"cm\">${SKCM[skCat(h)]}</u></button>`};\n let sl='';const MK=me.lfk&&LFD[me.lfk.k];for(let i=0;i<8;i++){if(MK&&i<3){const S=MK.sk[i];sl+=`<button class=\"sq lfs\" data-lfs=\"${i}\" aria-label=\"${esc(S.n)}\"><em class=\"key\">${i+1}</em><span class=\"bai\">${S.ic}</span><small>${esc(S.n)}</small><b class=\"lcd\"></b></button>`}else if(MK&&i===7)sl+=`<button class=\"sq lfx\" data-lfx=\"1\" aria-label=\"ลงจากจักรกล\"><em class=\"key\">8</em><span class=\"bai\">🚪</span><small>ลง</small></button>`;else sl+=slot(pg*9+i)}")
rep("`<div id=\"hotrow\"><button class=\"mb\" data-act=\"tgt\" aria-label=\"เปลี่ยนเป้า\"><span style=\"font-size:18px;line-height:1\">◎</span><small>เป้า</small></button>${isCaster()?'<button class=\"mb atk\" data-act=\"melee\" aria-label=\"ตีปกติ\"><span>ตี</span><small>F</small></button>':''}<div id=\"slotrow\">","`<div id=\"hotrow\"><div id=\"slotrow\">")
# clicks
rep("if(b.dataset.sk)useSk(b.dataset.sk);else if(b.dataset.it)useItem(b.dataset.it);","if(b.dataset.sk)useSk(b.dataset.sk);else if(b.dataset.it)useItem(b.dataset.it);else if(b.dataset.ba)baDo(b.dataset.ba);else if(b.dataset.lfs!=null)lfSk(+b.dataset.lfs);else if(b.dataset.lfx){if(me.lfk)lfEnd('out')}")
rep("$('#bar').addEventListener('pointerdown',e=>{const b=e.target.closest('.sq');if(!b||!me)return;","$('#bar').addEventListener('pointerdown',e=>{const b=e.target.closest('.sq');if(!b||!me||b.dataset.slot==null)return;")
rep("tip.innerHTML=h?(h.startsWith('i:')?","tip.innerHTML=isBA(h)?`<b>${BAC[h.slice(2)].ic} ${esc(BAC[h.slice(2)].n)}</b><br><small>${esc(BAC[h.slice(2)].d)}</small><br><small>ลากไปวางช่องอื่นเพื่อย้าย</small>`:h?(h.startsWith('i:')?")
rep("toast(`ย้ายไปหน้า ${op+1} แล้ว`);endLp();renderBar();return}}}\n  endLp()});","toast(`ย้ายไปหน้า ${op+1} แล้ว`);endLp();renderBar();return}}if((!o||o===lp.el)&&isBA(me.hot[k])){const a=me.hot[k].slice(2);endLp();baDo(a,true);return}}\n  endLp()});")
rep("const op=(me.hpg|0)?0:1,j=me.hot.findIndex((x,i)=>!x&&Math.floor(i/9)===op);","const op=(me.hpg|0)?0:1,j=me.hot.findIndex((x,i)=>!x&&Math.floor(i/9)===op&&i%9<8);")
rep("let i=me.hot.findIndex((x,k)=>!x&&Math.floor(k/9)===(me.hpg|0));if(i<0)i=me.hot.indexOf('');","let i=me.hot.findIndex((x,k)=>!x&&Math.floor(k/9)===(me.hpg|0)&&k%9<8);if(i<0)i=me.hot.findIndex((x,k)=>!x&&k%9<8);")
# keyboard
rep("if(me.lfk&&/^[1-3]$/.test(k)){lfSk(+k-1);e.preventDefault();return}","if(me.lfk&&/^[1-3]$/.test(k)){lfSk(+k-1);e.preventDefault();return}if(me.lfk&&k==='8'){lfEnd('out');e.preventDefault();return}")
rep("if(h)h.startsWith('i:')?useItem(h.slice(2)):useSk(h);","if(h)isBA(h)?baDo(h.slice(2)):h.startsWith('i:')?useItem(h.slice(2)):useSk(h);")
# skill window: basic actions group, 8 slots, colours
rep("if(skSel&&!ids.includes(skSel))skSel='';","if(skSel&&!ids.includes(skSel)&&!isBA(skSel))skSel='';")
rep(" for(const k of['atk','buf','pas'])if(gr[k].length)b+=`<div class=\"skg\"><h5>${GN[k]}</h5>${gr[k].map(row).join('')}</div>`;\n if(me.c==='nv')",
    " for(const k of['atk','buf','pas'])if(gr[k].length)b+=`<div class=\"skg\"><h5>${GN[k]}</h5>${gr[k].map(row).join('')}</div>`;\n b+=`<div class=\"skg\"><h5>🧩 ปุ่มพื้นฐาน</h5>${Object.keys(BAC).map(a=>{const B=BAC[a],h='a:'+a,k=hot.indexOf(h);return`<div class=\"skr${skSel===h?' sel':''}\" data-sksel=\"${h}\"><span class=\"sktl ba\">${B.ic}</span><div class=\"tx\"><b>${esc(B.n)}</b>${k>=0?`<span class=\"hk\">ช่อง ${k%9+1}${k>=9?' · หน้า 2':''}</span>`:''}<small>${esc(B.d)}</small></div></div>`}).join('')}</div>`;\n if(me.c==='nv')")
rep("const sS=skSel&&SKL[skSel],selOk=sS&&!sS.pas&&L(me,skSel);","const sB=isBA(skSel),sS=skSel&&(SKL[skSel]||(sB?{n:BAC[skSel.slice(2)].n}:null)),selOk=sB||!!(sS&&!sS.pas&&L(me,skSel));")
rep("let sl='';for(let k=skPg*9;k<skPg*9+9;k++){const h=hot[k],em=`<em>${k%9+1}</em>`;","let sl='';for(let k=skPg*9;k<skPg*9+8;k++){const h=hot[k],em=`<em>${k%9+1}</em>`;if(isBA(h)){sl+=`<button class=\"hs ba${h===skSel?' cur':''}\" data-hs=\"${k}\" aria-label=\"${esc(BAC[h.slice(2)].n)}\">${em}${BAC[h.slice(2)].ic}</button>`;continue}")
rep("else sl+=`<button class=\"hs ${SKL[h]?skTyp(SKL[h]):''}${h===skSel?' cur':''}\"","else sl+=`<button class=\"hs ${SKL[h]?skTyp(SKL[h])+' c-'+skCat(h):''}${h===skSel?' cur':''}\"")
rep("const h=me.hot[k],sS=skSel&&SKL[skSel];\n  if(sS&&!sS.pas&&L(me,skSel)){","const h=me.hot[k],sS=skSel&&(SKL[skSel]||(isBA(skSel)?{ba:1}:null));\n  if(sS&&(sS.ba||!sS.pas&&L(me,skSel))){")
rep("else if(h&&SKL[h]){skSel=h;skillUI()}else toast('เลือกสกิลก่อน แล้วแตะช่องเพื่อวาง')}","else if(h&&(SKL[h]||isBA(h))){skSel=h;skillUI()}else toast('เลือกสกิลก่อน แล้วแตะช่องเพื่อวาง')}")
# lunar frame panel: skills now live on the bar; floating 🌙 hides when a:lf is on the bar
rep("<div style=\"display:flex;gap:6px;pointer-events:auto\">${[0,1,2].map(","<div style=\"display:none;gap:6px;pointer-events:auto\">${[0,1,2].map(")
rep("const vis=!!(me&&MAP&&!MAP.arena&&me.lv>=30);const M=me&&me.lfk;B.hidden=!vis||!!M;P.hidden=!M;if(!me)return;",
    "const vis=!!(me&&MAP&&!MAP.arena&&me.lv>=30);const M=me&&me.lfk;B.hidden=!vis||!!M||!!(me&&hotNorm(me.hot).includes('a:lf'));P.hidden=!M;if(!me)return;if(lfBarOn!==null&&lfBarOn!==!!M)renderBar();\n {const LB=document.querySelector('#bar [data-ba=\"lf\"]');if(LB){const S=lfS(),ok=!M&&!lfWhy()&&Object.values(S.own).some(Boolean);LB.classList.toggle('rdy',ok);LB.classList.toggle('no',!ok);const c=LB.querySelector('.lfc');if(c)c.textContent=(S.c%1?S.c.toFixed(1):S.c)}}\n if(M){const t=now();document.querySelectorAll('#bar [data-lfs]').forEach(b=>{const w=M.cd[+b.dataset.lfs]-t,o=b.querySelector('.lcd');if(o){o.style.display=w>0?'flex':'none';o.textContent=w>0?Math.ceil(w/1000):''}})}")
rep("lud:typeof me.lud==='string'?me.lud.slice(0,12):'',","lud:typeof me.lud==='string'?me.lud.slice(0,12):'',hotV:me.hotV|0,")
# CSS
CSS="""<style>
#hotrow{justify-content:center}#slotrow{display:grid!important;grid-template-columns:repeat(8,minmax(0,1fr));gap:4px!important;overflow:visible!important;-webkit-mask-image:none!important;mask-image:none!important;padding-right:0!important;flex:1 1 auto;max-width:560px}
#bar .sq{width:auto!important;min-width:0!important;position:relative}
#bar .sq .bai{font-size:19px;line-height:1.05;display:block}#bar .sq.ba small,#bar .sq.lfs small,#bar .sq.lfx small{font-size:8.5px;white-space:nowrap;overflow:hidden;max-width:100%;display:block}
#bar .sq.skl.c-atk{background:linear-gradient(#ffd0c6,#f0705a)!important;border-color:#a8321e!important}
#bar .sq.skl.c-sup{background:linear-gradient(#d4f6c8,#5cc464)!important;border-color:#237a2e!important}
#bar .sq.skl.c-def{background:linear-gradient(#d0e8ff,#5a9ef0)!important;border-color:#1e528e!important}
#bar .sq .cm{position:absolute;top:0;right:3px;font-size:8px;text-decoration:none;opacity:.85}
#bar .sq.ba{background:linear-gradient(#fff3cc,#efc85a)!important;border-color:#9a7010!important}
#bar .sq.ba.lf{background:linear-gradient(#d6c6ff,#7050d8)!important;border-color:#3a2a80!important;color:#fff}#bar .sq.ba.lf.rdy{box-shadow:0 0 10px 2px rgba(255,220,120,.9)!important;animation:lfPulse 1s infinite alternate}
@keyframes lfPulse{to{box-shadow:0 0 16px 4px rgba(255,220,120,1)}}
#bar .sq .lfc{position:absolute;top:-4px;right:-3px;background:#ffd25a;color:#3a2a00;border-radius:9px;font:800 10px sans-serif;padding:0 4px;font-style:normal;line-height:15px}
#bar .sq.lfs{background:linear-gradient(#3a3470,#14122a)!important;border-color:#ffd870!important;color:#fff}#bar .sq.lfx{background:linear-gradient(#5a2434,#20101a)!important;border-color:#ff9a8a!important;color:#fff}
#bar .sq .lcd{position:absolute;inset:0;display:none;align-items:center;justify-content:center;background:rgba(0,0,0,.6);border-radius:inherit;font:800 15px sans-serif;color:#fff}
.skw .hs.c-atk{background:linear-gradient(#ffd0c6,#f0705a)!important}.skw .hs.c-sup{background:linear-gradient(#d4f6c8,#5cc464)!important}.skw .hs.c-def{background:linear-gradient(#d0e8ff,#5a9ef0)!important}.skw .hs.ba,.skw .sktl.ba{background:linear-gradient(#fff3cc,#efc85a)!important}
</style>
</head><body>"""
rep("</head><body>",CSS)
rep("const VER='0.9.42',NEWSD='11 ธ.ค.',NEWSN=29;","const VER='0.9.43',NEWSD='11 ธ.ค.',NEWSN=30;")
rep("ยืนนิ่งมีไอน้ำพ่น'];","ยืนนิ่งมีไอน้ำพ่น','🧩 ปุ่มพื้นฐานวางในแถบสกิลได้แล้ว (หน้าสกิล → ปุ่มพื้นฐาน): โจมตี เก็บของ เป้า นั่ง เรียกหุ่น · แถบสกิลเต็มจอ 8 ช่อง · สกิลมีสีตามประเภท แดง=โจมตี เขียว=สนับสนุน ฟ้า=ป้องกัน · ตอนขับหุ่น ช่อง 1–3 เป็นสกิลหุ่น ช่อง 8 คือลง'];")
open(P,'w').write(s);print('ok')
