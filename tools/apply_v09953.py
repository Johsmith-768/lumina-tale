"""v0.9.9953 phone log of 9952 got worse: light round map (main-memory canvas, 4 times a second, only if something moved), and the on-phone A/B test measures each piece of the new screen."""
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('src/js/38zy_round_map.js',[
("$('#mmk').innerHTML=MMI.skull;","""$('#mmk').innerHTML=MMI.skull;
/* v0.9.9953 the disc is small and full of tiny round shapes: drawn in main memory and handed over as one picture. As a graphics-chip canvas every redraw interrupted the big game picture */
$('#mm').getContext('2d',{willReadFrequently:true});let MMSG='',MMOFF=0;
/* what the disc shows, to two units: nothing moved = nothing drawn */
function mmSig(){let h=(me.x>>3)*31+(me.y>>3),n=0;for(const m of mobs.values())if(!m.dead&&Math.abs(m.rx-me.x)<990&&Math.abs(m.ry-me.y)<990){h=(h*33+(m.rx>>4)*7+(m.ry>>4))|0;n++}for(const o of others.values())h=(h*33+(o.rx>>4)*7+(o.ry>>4))|0;return MAP.id+h+'|'+n+'|'+(mmBossOk()?1:0)}
"""),
("if(!me||!MAP)return;const big=c.classList.contains('big');","if(!me||!MAP||MMOFF)return;const big=c.classList.contains('big');if(t>=0&&!big&&c.width===270){const k=mmSig();if(k===MMSG&&MMV.id===MAP.id)return;MMSG=k}else MMSG='';")])
ed('src/js/30_hotkey_exp.js',[("mmT=t+200;mmDraw(t)","mmT=t+250;mmDraw(t)")])
ed('src/page/styles.html',[("#mmr{transition:stroke-dashoffset .3s}",""),
("body.gpNoHud>*:not(#cv)","body.gpNoR #side,body.gpNoL #info,body.gpNoL #buffs,body.gpNoB #bar,body.gpNoB #log,body.gpNoB #tx{display:none!important}\nbody.gpNoHud>*:not(#cv)")])
ed('src/js/27b_gpu_probe.js',[
(" document.body.classList.toggle('gpNoHud',!!c.nh);"," {const B=document.body.classList;B.toggle('gpNoHud',!!c.nh);B.toggle('gpNoR',!!c.nr);B.toggle('gpNoL',!!c.nL);B.toggle('gpNoB',!!c.nb)}MMOFF=c.mf||c.nr||c.nh?1:0;if(!GP.lb)GP.lb=[label,npcTag];label=c.nt?()=>40:GP.lb[0];npcTag=c.nt?()=>{}:GP.lb[1];"),
("const GPC=[['ไม่มีเงาเรือง',{ns:1}],['ไม่มีแสงบวก',{nl:1}],['ไม่มีบรรยากาศ',{na:1}],['ซ่อน HUD',{nh:1}],['ความละเอียด 1x',{lr:1}],['ปิดทั้งหมด',{ns:1,nl:1,na:1,nh:1,lr:1}]];",
 "/* v0.9.9953: each piece of the screen on its own, and long frames (over 40 ms) counted per minute */\nconst GPC=[['หยุดวาดแผนที่',{mf:1}],['ซ่อนมุมขวา',{nr:1}],['ซ่อนมุมซ้าย',{nL:1}],['ซ่อนแถวล่าง',{nb:1}],['ซ่อน HUD',{nh:1}],['ไม่มีป้ายชื่อ',{nt:1}],['ไม่มีแสงบวก',{nl:1}],['ไม่มีบรรยากาศ',{na:1}],['ความละเอียด 1x',{lr:1}],['ปิดทั้งหมด',{ns:1,nl:1,na:1,nh:1,nt:1,lr:1}]];\nconst gpText=()=>'LUMINA-AB v'+VER+' | '+innerWidth+'x'+innerHeight+'@'+devicePixelRatio+' | gfx'+GFX+' | '+(MAP?MAP.id:'')+' | '+smoGpu()+'\\nbase '+GP.base.map((b,i)=>b.toFixed(1)+'/'+(GP.bst[i]||0).toFixed(0)).join(' ')+'\\n'+GP.res.map(r=>[r[0],'fps '+r[1].toFixed(1)+' ('+r[2].toFixed(1)+')','long/min '+r[7].toFixed(0)+' ('+r[8].toFixed(0)+')','draw '+r[4].toFixed(1)].join(' | ')).join('\\n');"),
("GP.base=[];","GP.base=[];GP.bst=[];"),
("if(cur[0]<0)GP.base.push(fps);else{const b=GP.base[GP.base.length-1]||fps;GP.res.push([GPC[cur[0]][0],fps,b,fps-b,dr,ok,GP.lt/sec])}","const st=GP.st*60/sec;if(cur[0]<0){GP.base.push(fps);GP.bst.push(st)}else{const b=GP.base[GP.base.length-1]||fps;GP.res.push([GPC[cur[0]][0],fps,b,fps-b,dr,ok,GP.lt/sec,st,GP.bst[GP.bst.length-1]||0])}"),
("GP.fr=GP.ok=GP.dr=","GP.st=GP.fr=GP.ok=GP.dr="),
("if(phase){GP.fr++;if(d<20)GP.ok++}","if(phase){GP.fr++;if(d<20)GP.ok++;if(d>40)GP.st++}"),
("${r[4].toFixed(1).padStart(5)}  ${r[5].toFixed(0).padStart(3)}%`","${r[7].toFixed(0).padStart(4)} ${r[8].toFixed(0).padStart(4)}  ${r[4].toFixed(1).padStart(4)}`"),
("ชุดทดสอบ        FPS ปกติ  ต่าง   วาด ทันเวลา","ชุดทดสอบ       FPS ปกติ ต่าง  สะดุด/น. ปกติ  วาด"),
("'เสร็จแล้ว · แคปจอส่งให้ทีมได้เลย'","'เสร็จแล้ว · กดคัดลอกแล้ววางในแชทได้เลย'"),
("'\\n<button id=\"gpX\" style=\"margin-top:8px;width:100%\">ปิด</button>'","'\\n<span style=\"display:flex;gap:6px;margin-top:8px\"><button id=\"gpC\" style=\"flex:2;padding:9px\">คัดลอกผล</button><button id=\"gpX\" style=\"flex:1;padding:9px\">ปิด</button></span>'"),
("if(x)x.onclick=()=>{e.remove();GP.el=null}","if(x)x.onclick=()=>{e.remove();GP.el=null};const y=e.querySelector('#gpC');if(y)y.onclick=async()=>{try{await navigator.clipboard.writeText(gpText());toast('คัดลอกแล้ว วางในแชทได้เลย')}catch(er){toast('คัดลอกไม่ได้ ใช้ภาพหน้าจอแทน')}}")])
ed('src/js/21_tower_daily_gm.js',[("${PERF?`<button data-gmgpu=\"1\" style=\"width:100%;margin:0 0 6px\">🧪 ทดสอบการ์ดจอ (~1-2 นาที, อยู่นิ่งๆ)</button>`:''}","<button data-gmgpu=\"1\" style=\"width:100%;margin:0 0 6px\">🧪 หาตัวหนัก (~2 นาที, อยู่นิ่งๆ)</button>")])
