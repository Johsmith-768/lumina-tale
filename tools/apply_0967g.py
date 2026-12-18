# v0.9.67 step 7: batched glow measured slower in Chrome's software path, so it is NOT the default yet (GBOFF=1:
# old per-part glow). The GM probe compares "ปกติ" vs "เงาแบบรวม" on the real phone. What surely helps (owner's
# phone: no glow = +11 fps): the auto quality step now turns the shadow glow off FIRST (NOGLW) before lowering
# the resolution. The probe freezes auto quality while it runs. Perf bar shows "เงาเรืองปิด".
import sys;sys.path.insert(0,'tools')
from srcpatch import rep,done
rep("let GBOFF=0,GBX=2;","let GBOFF=1,GBX=2,NOGLW=0;")
rep("function gbBegin(col,bl,box){if(GB.st.length)gbEnd();if(g!==main||!GFX||GBOFF){",
    "function gbBegin(col,bl,box){if(GB.st.length)gbEnd();if(NOGLW&&g===main){GB.st.push(null);return}if(g!==main||!GFX||GBOFF){")
rep("{let fs=0,fn=0,fl=0,t0=0,good=0,bad=0,lockT=0;const st=[1,.85,.72,.6];let k=0;\n const tick=t=>{if(fl&&me&&!document.hidden){",
    "{let fs=0,fn=0,fl=0,t0=0,good=0,bad=0,lockT=0;const st=[1,1,.85,.72,.6];let k=0;/* step 1 = shadow glow off, same resolution */\n const tick=t=>{if(fl&&me&&!document.hidden&&!(typeof GP!=='undefined'&&GP.on)){")
rep("if(a>24){if(++bad>=2&&k<st.length-1){k++;bad=0;good=0;lockT=t+60000;DRS=st[k];DRSP=1}}else bad=0;",
    "if(a>24){if(++bad>=2&&k<st.length-1){k++;bad=0;good=0;lockT=t+60000;NOGLW=k>=1?1:0;if(DRS!==st[k]){DRS=st[k];DRSP=1}}}else bad=0;")
rep("if(a&&a<12.5&&k>0&&t>lockT){if(++good>=5){k--;good=0;lockT=t+30000;DRS=st[k];DRSP=1}}",
    "if(a&&a<12.5&&k>0&&t>lockT){if(++good>=5){k--;good=0;lockT=t+30000;NOGLW=k>=1?1:0;if(DRS!==st[k]){DRS=st[k];DRSP=1}}}")
rep("const GPC=[['ปกติ',{}],['เงาเรืองแบบเดิม',{og:1}],","const GPC=[['ปกติ',{}],['เงาแบบรวม',{gb:1}],")
rep(" GBOFF=c.og?1:0;document.body.classList.toggle('gpNoHud',!!c.nh);"," GBOFF=c.gb?0:1;document.body.classList.toggle('gpNoHud',!!c.nh);")
rep("function gpuProbe(){if(GP.on)return;GP.on=1;","function gpuProbe(){if(GP.on)return;GP.on=1;GP.ng=NOGLW;NOGLW=0;")
rep("if(i>=GPC.length){gpSet({});GP.on=0;","if(i>=GPC.length){gpSet({});NOGLW=GP.ng||0;GP.on=0;")
rep("ภาพ ${Math.round(DRS*100)}% ${['ต่ำ','กลาง','สูง'][GFX]||''}","ภาพ ${Math.round(DRS*100)}% ${['ต่ำ','กลาง','สูง'][GFX]||''}${NOGLW?' · เงาเรืองปิด':''}")
rep("'ลื่นขึ้นบนมือถือ: แสงเรืองของอาวุธ/โล่/หมวกตีบวก +7 ขึ้นไป และปีกแสงอรุณ วาดเงาเรืองครั้งเดียวต่อชิ้น (เดิมทีละส่วน 13–20 ครั้ง)'",
    "'ลื่นขึ้นบนมือถือ: ถ้าเครื่องเริ่มกระตุก เกมจะปิดแสงเรืองของอาวุธ/โล่/หมวกตีบวก +7 ขึ้นไปก่อน แล้วค่อยลดความคมของภาพ'")
done()
