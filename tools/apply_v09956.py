"""v0.9.9956 round skill buttons with signs, thumb fan or one row (28c_skill_signs.js, 38zza_fan.js)."""
import re
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w').write(s)
# ---- the signs: the approved drawings, packed so that no short name leaks
J=open('mockups/skill_icons/icons.js').read()
i=J.index("const SKP=");J=J[i:]
a=J.index("const skDefs=");b=J.index("const T=(x,y,r,s)");J=J[:a]+J[b:]
c=J.index("const skSvg=");J=J[:c]
J=J.replace("// the two fixed buttons","// the basic buttons").replace(" 'a:tgt':"," 'a:atk':[[...at(P.sword(),T(9.500,11.500,-45,.92)),...at(P.sword(),T(14.500,11.500,45,.92))]],\n 'a:pick':[[...at(P.bag(),T(12,14.500,0,.84)),...at(P.up('m'),T(12,5.500,180,.8))]],\n 'a:sit':[[['M6 3h2.600v9H18v9h-2.600v-5.500H8.600V21H6z','b'],['M8 10.500h10.500v3.200H8z','r']]],\n 'a:tgt':")
open('src/js/28c_skill_signs.js','w').write("""/* ===== v0.9.9956 signs of the 76 skills and the basic buttons =====
   A sign = parts [path, colour set, place]; all outlines lie under all fills, so there is one black outer line. Three tones, light from the upper left.
   skImg(k) gives an <img>: the browser keeps the picture, so a button that changes does not draw the paths again. */
const SKSG=(()=>{"""+J+"""const M=new Map(),a=([d,,t])=>`d="${d}"${t?` transform="${t}"`:''}`;
const svg=k=>{const[L,x]=SKI[k],U=[...new Set(L.map(p=>p[1]))];return`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="96" height="96"><defs>${U.map(q=>{const c=SKP[q];return`<linearGradient id="${q}" x1=".1" y1="0" x2=".9" y2="1"><stop offset=".4" stop-color="${c[0]}"/><stop offset=".4" stop-color="${c[1]}"/><stop offset=".72" stop-color="${c[1]}"/><stop offset=".72" stop-color="${c[2]}"/></linearGradient>`}).join('')}</defs>${L.map(p=>`<path ${a(p)} fill="#1b1730" stroke="#1b1730" stroke-width="2" stroke-linejoin="round" fill-rule="evenodd"/>`).join('')}${L.map(p=>`<path ${a(p)} fill="url(#${p[1]})" fill-rule="evenodd"/>`).join('')}${x||''}</svg>`};
return{has:k=>!!SKI[k],keys:Object.keys(SKI),url(k){let u=M.get(k);if(!u)M.set(k,u='data:image/svg+xml,'+encodeURIComponent(svg(k)));return u}}})();
const skImg=(k,c)=>SKSG.has(k)?`<img class="ski${c?' '+c:''}" src="${SKSG.url(k)}" alt="" draggable="false">`:'';
""")
s=open('src/order.txt').read();assert 'skill_signs' not in s
open('src/order.txt','w').write(s.replace('js/28_hotbar_hud.js\n','js/28_hotbar_hud.js\njs/28c_skill_signs.js\n').replace('js/38zz_prewarm.js\n','js/38zz_prewarm.js\njs/38zza_fan.js\n'))
# ---- the buttons
p='src/js/29_side_chapter.js'
ed(p,[
("lfBarOn=!!me.lfk;const pg=me.hpg|0,sk=s=>s;","lfBarOn=!!me.lfk;const pg=me.hpg|0,FP=fanPos(pg);"),
("const slot=k=>{const h=me.hot[k],key=","const slot=k=>{const h=me.hot[k],fp=FP[k%9],key="),
("return cbSlot(k,h,key);","return cbSlot(k,h,key,fp);"),
("""return`<button class="sq ba${a==='lf'?' lf':''}" data-slot""","""return`<button class="sq ba ${fp}${a==='lf'?' lf':''}" data-slot"""),
("""<span class="bai">${B.ic}</span><small>${esc(B.n)}</small>${a==='lf'""","""${skImg(h)}${a==='lf'"""),
("""return`<button class="sq emp" data-slot""","""return`<button class="sq emp ${fp}" data-slot"""),
("""return`<button class="sq itb" data-slot""","""return`<button class="sq itb ${fp}" data-slot"""),
("""return`<button class="sq skl c-${skCat(h)}""","""return`<button class="sq skl ${fp} c-${skCat(h)}"""),
("""${key}<b class="sn">${esc(SKL[h].n)}</b><small>${SV(SKL[h].sp,L(me,h))} SP</small><i class="cd"></i><u class="cm">${SKCM[skCat(h)]}</u></button>`""","""${key}${skImg(h)||`<b class="sn">${esc(skAb(h))}</b>`}<small>${SV(SKL[h].sp,L(me,h))}</small><i class="cd"></i></button>`"""),
("""sl+=`<button class="sq lfs" data-lfs""","""sl+=`<button class="sq lfs ${FP[i]}" data-lfs"""),
("""<span class="bai">${S.ic}</span><small>${esc(S.n)}</small><b class="lcd">""","""<span class="bai">${S.ic}</span><b class="lcd">"""),
("""sl+=`<button class="sq lfx" data-lfx""","""sl+=`<button class="sq lfx ${FP[7]}" data-lfx"""),
("""<span class="bai">🚪</span><small>ลง</small></button>`""","""<span class="bai">🚪</span></button>`"""),
(" $('#bar').innerHTML=menuHTML()+\n `<div id=\"hotrow\">"," const hr=`<div id=\"hotrow\">"),
("<b>${pg+1}/2</b><small>หน้า</small></button></div>`;\n","<b>${pg+1}/2</b></button></div>`,BR=$('#bar'),mp=$('#menupop');\n /* the buttons are made anew only when they really change (the menu always, its state belongs to the moment) */\n if(mp&&$('#hotrow')&&BR._h===hr)mp.outerHTML=menuHTML();else{BR.innerHTML=menuHTML()+hr;BR._h=hr}\n"),
])
ed('src/js/28_hotbar_hud.js',[
("function cbSlot(k,h,key){","function cbSlot(k,h,key,fp){"),
("""return`<button class="sq cb${CMB""","""return`<button class="sq cb ${fp||''}${CMB"""),
("""<span class="bai">${C.ic}</span><small>${esc(C.n.slice(0,6))}</small><span class="dots">""","""<span class="bai">${C.ic}</span><span class="dots">"""),
])
s=open('src/js/30_hotkey_exp.js').read()
a=s.index(" for(const b of document.querySelectorAll('#bar .sq[data-sk]')){const id=b.dataset.sk");b=s.index("\n",a);s=s[:a]+" skHud(t);"+s[b:]
open('src/js/30_hotkey_exp.js','w').write(s)
ed('src/js/30_hotkey_exp.js',[
("if(h&&GAOE[h]&&L(me,h)&&e.clientY-lp.y<-12&&Math.abs(e.clientX-lp.x)<60){clearTimeout(lp.tm);AIM={id:h};","if(h&&GAOE[h]&&L(me,h)&&(FAN.on?Math.hypot(e.clientX-lp.x,e.clientY-lp.y)>14:e.clientY-lp.y<-12&&Math.abs(e.clientX-lp.x)<60)){clearTimeout(lp.tm);AIM={id:h,ox:lp.x,oy:lp.y};"),
("if(lp.sc||Math.abs(dx)>8){","if(FAN.on){if(Math.hypot(dx,e.clientY-lp.y)>20){clearTimeout(lp.tm);lp=null}}else if(lp.sc||Math.abs(dx)>8){"),
("const j=+o.dataset.slot,a=me.hot[k];me.hot[k]=","const j=+o.dataset.slot,a=me.hot[k];fanKeep();me.hot[k]="),
("if(!o&&me.hot[k]&&!(t&&t.closest('#bar'))){","if(!o&&me.hot[k]&&!(t&&t.closest('#bar'))&&!fanNear(e.clientX,e.clientY)){"),
])
ed('src/js/10_combat.js',[("AIM.cancel=e.clientY>bar.top-6;","AIM.cancel=FAN.on?Math.hypot(e.clientX-AIM.ox,e.clientY-AIM.oy)<30:e.clientY>bar.top-6;")])
# ---- skill window
p='src/js/31_dialogs_quests_trade.js'
ed(p,[
("""<span class="sktl ${t}${ro||l?'':' lock'}">${esc(skAb(id))}</span>""","""<span class="sktl ${t}${SKSG.has(id)?' si c-'+skCat(id):''}${ro||l?'':' lock'}">${skImg(id)||esc(skAb(id))}</span>"""),
("""<span class="sktl ba">${B.ic}</span>""","""<span class="sktl ba si">${skImg(h)||B.ic}</span>"""),
("""${em}${BAC[h.slice(2)].ic}</button>`;continue}""","""${em}${skImg(h)||BAC[h.slice(2)].ic}</button>`;continue}"""),
("""${em}${SKL[h]?esc(skAb(h)):''}</button>`}""","""${em}${SKL[h]?skImg(h)||esc(skAb(h)):''}</button>`}"""),
])
# ---- settings
ed('src/js/38zc_windows2.js',[("FEEL.uz,'ขนาดปุ่มและตัวหนังสือ','')}","FEEL.uz,'ขนาดปุ่มและตัวหนังสือ','')}${wOp('barm',[['r','พัดขวา'],['l','พัดซ้าย'],['row','แถวเดียว']],FAN.on?FAN.left?'l':'r':'row','แบบปุ่มสกิล','พัด: ปุ่มใหญ่ใต้นิ้วโป้ง · แตะแบบเดิมซ้ำเพื่อจัดที่ปุ่มใหม่ให้เอง')}")])
ed('src/js/38zu_feel.js',[("if([0,1,2].includes(v.uz))FEEL.uz=v.uz}","if([0,1,2].includes(v.uz))FEEL.uz=v.uz;if(['r','l','row'].includes(v.bm))FEEL.bm=v.bm}")])
import shutil
shutil.copy('/tmp/38zza_fan.js','src/js/38zza_fan.js')
p='src/page/styles.html';s=open(p).read().rstrip('\n');assert 'fan.js' not in s;open(p,'w').write(s+'\n'+open('/tmp/fan.css').read())
