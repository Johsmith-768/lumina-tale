import re,sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
SK=open('tools/v0920_skins.js').read()
# --- drawing
rep("function drawChar0(c,o,t){const J=CJ[c]||CJ.nv,P=J,",SK+"const sknOf=p=>{if(!p||p.skh||!p.eq||!Array.isArray(p.inv))return'';const u=p.eq.skin,x=u&&p.inv.find(y=>y&&y.u===u),I=x&&IT[x.id];return I&&I.skn&&SKN[I.skn]?I.skn:''},sknIn=k=>typeof k==='string'&&SKN[k]?k:'';\nfunction drawChar0(c,o,t){const SK=o.skn&&SKN[o.skn]||null,J=SK?Object.assign({},CJ[c]||CJ.nv,SK.p):(CJ[c]||CJ.nv),P=J,")
rep(" g.scale(o.f,1);if(PZ&&!o.dead){"," g.scale(o.f,1);if(SK&&SK.under&&!o.dead&&GFX>0){g.save();SK.under(t);g.restore()}if(PZ&&!o.dead){")
rep(" if(o.hv&&!o.dead&&o.hrf>=10)hatHalo(o.hrf|0,t);"," if(!SK&&o.hv&&!o.dead&&o.hrf>=10)hatHalo(o.hrf|0,t);")
rep(" cBack(c,o,t);\n cHair(o,true);"," if(SK)SK.back(t);else cBack(c,o,t);\n if(!(SK&&SK.full))cHair(o,true);")
rep(" cTorso(c,o,t,J);if(LC[c]){"," if(SK)SK.torso(t,J);else cTorso(c,o,t,J);if(!SK&&LC[c]){")
rep(" if(c!=='as'&&c!=='gx'){cFace(c,o,t)}"," if(!(SK&&SK.full)&&c!=='as'&&c!=='gx'){cFace(c,o,t)}")
a=" const hood=c==='as'||c==='gx'||c==='rg'";i=s.find(a);assert s.count(a)==1;e="else cHat(c,o,t,J);";j=s.find(e,i)+len(e)
s=s[:i]+" if(SK){if(!SK.full)cHair(o,false);SK.head(t)}else{"+s[i:j]+"}"+s[j:]
rep(" if(o.ey||o.mo)cFaceAcc(o);\n cAccE(o,t);"," if(!(SK&&SK.full)){if(o.ey||o.mo)cFaceAcc(o);\n cAccE(o,t)}")
rep(" if(!o.dead)cExtra(c,o,t);"," if(!o.dead&&!SK)cExtra(c,o,t);if(SK&&SK.fx&&!o.dead&&GFX>0){g.save();SK.fx(t);g.restore()}")
rep("function drawPlayer(o,x,y,t,mine){if(WEV[o.ey]","function drawPlayer(o,x,y,t,mine){if(o.skn&&SKN[o.skn]&&SKN[o.skn].wg&&WEV[o.ey])o.ey='';if(WEV[o.ey]")
# --- look fields everywhere a look is built
s,n=re.subn(r"ax:axOf\((\w+)\)",r"ax:axOf(\1),skn:sknOf(\1)",s);assert n==6,n
rep("ax:axIn(p.ax)","ax:axIn(p.ax),skn:sknIn(p.skn)")
rep("ax:lk.ax","ax:lk.ax,skn:lk.skn",2)
rep("const SLOTS=['weapon','shield','head','armor','garment','shoes','acc1','acc2','eye','mouth'];","const SLOTS=['weapon','shield','head','armor','garment','shoes','acc1','acc2','eye','mouth','skin'];")
# --- save
rep("nyc:me.nyc||null,xpbU:+me.xpbU||0,","nyc:me.nyc||null,xpbU:+me.xpbU||0,skh:me.skh?1:0,")
rep("s.xpbU=Math.min(+s.xpbU||0,Date.now()+864e5);","s.xpbU=Math.min(+s.xpbU||0,Date.now()+864e5);s.skh=s.skh?1:0;")
# --- slot + UI
rep("acc:'เครื่องประดับ',eye:'ตา',mouth:'ปาก'};","acc:'เครื่องประดับ',eye:'ตา',mouth:'ปาก',skin:'สกิน'};")
rep("""<div class="pch"><canvas id="ivPor" width="300" height="600"></canvas></div>""","""<div class="pch">${(()=>{const x=me.eq.skin&&invFind(me.eq.skin);return`<button class="skh${me.skh?' off':''}" data-skh="1" title="ซ่อน/แสดงสกิน">${me.skh?'🙈':'👁'}</button><canvas id="ivPor" width="300" height="600"></canvas><button class="eqs skc${x&&invSel===x.u?' on':''}" data-isel="${x?x.u:''}" ${x?'':'disabled'}>${x?ico(x,'sm'):'<span class="pe">👘</span>'}<small>${x?esc(inm(x)):'สกิน'}</small></button>`})()}</div>""")
rep(".pch{background:radial-gradient(ellipse at 50% 80%,#dfe8ff,#f7f9ff 70%);border-radius:14px;border:1px solid #d5ddef;display:grid;place-items:center}.pch canvas{width:92px;height:184px}",
".pch{background:radial-gradient(ellipse at 50% 80%,#dfe8ff,#f7f9ff 70%);border-radius:14px;border:1px solid #d5ddef;display:flex;flex-direction:column;align-items:center;justify-content:space-between;position:relative;padding-bottom:4px;min-width:0}.pch canvas{width:92px;height:184px;flex:1 1 auto;min-height:0;object-fit:contain}.pch .skh{position:absolute;top:3px;right:3px;min-height:0;width:26px;height:26px;padding:0;border-radius:50%;font-size:13px;line-height:1;background:rgba(255,255,255,.85);border:1px solid #d5ddef;z-index:1}.pch .skh.off{opacity:.75}#dB .pch .skc{display:flex;flex-direction:column;align-items:center;gap:1px;width:84px;min-height:0;padding:3px 2px;border-radius:10px;background:#fff;border:1px dashed #d7a933}#dB .pch .skc:not([disabled]){border-style:solid;background:#fff8e2}#dB .pch .skc small{font-size:10px;line-height:1.1;max-width:80px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:#8a6a10;font-weight:700}#dB .pch .skc .pe{font-size:20px;opacity:.55}")
rep("if(d.isort){invSort=d.isort;invUI();return}","if(d.isort){invSort=d.isort;invUI();return}if(d.skh){me.skh=me.skh?0:1;sfx('equip');save();invUI();toast(me.skh?'ซ่อนสกินแล้ว (คนอื่นเห็นชุดปกติ)':'แสดงสกินแล้ว');return}")
# --- icon
rep(" case'armor':iconArmor(I,V,col);break;"," case'armor':iconArmor(I,V,col);break;\n case'skin':{g.save();g.translate(0,19);g.scale(.5,.5);try{drawChar0('sw',{skn:I.skn,f:1,wk:0,mv:0,sit:0,dead:0,hair:HAIR[0],hs:0,wt:'none',ax:[]},1500)}catch(e){}g.restore();break}")
# --- items + drops
rep("IT.wbox={n:'หีบบอสโลก',","""Object.assign(IT,{
 sk_sol:{n:'สกินราชันสุริยะ',k:'eq',sl:'skin',ic:'skin',skn:'sol',c:'#ffc840',cs:0,w:10,s:30000,uq:1,d:'สกินเกราะทอง (เปลี่ยนหน้าตาอย่างเดียว ไม่มีสเตตัส) · หมวกมงกุฎรัศมี ผ้าคลุมแดง วงรัศมีหมุนด้านหลัง · ดรอปจากราชามังกรอัคนี'},
 sk_dragon:{n:'สกินมังกรทองคำ',k:'eq',sl:'skin',ic:'skin',skn:'dragon',c:'#ff9a3a',cs:0,w:10,s:30000,uq:1,d:'สกินเกราะทอง (เปลี่ยนหน้าตาอย่างเดียว ไม่มีสเตตัส) · หมวกหัวมังกร ปีกมังกร ไฟลุกรอบเท้า · ดรอปจากบอสโลกมังกรโบราณ'},
 sk_seraph:{n:'สกินเทวทูตทองคำ',k:'eq',sl:'skin',ic:'skin',skn:'seraph',c:'#fff0b0',cs:0,w:10,s:30000,uq:1,d:'สกินเกราะทอง (เปลี่ยนหน้าตาอย่างเดียว ไม่มีสเตตัส) · ปีกดาบทอง 6 เล่ม วงแหวนแสง · ดรอปจากมังกรดาราอนันต์'}});
IT.wbox={n:'หีบบอสโลก',""")
rep("Object.assign(IT,{\n c_sspirit:","""for(const[f,id,a,b]of[[T=>T.wb,'sk_dragon',.01,.05],[T=>T.d==='fdragon'&&T.lv===115,'sk_sol',.01,.04],[T=>T.d==='fdragon'&&T.lv===125,'sk_seraph',.008,.03]]){const T=MT.find(f);if(T){T.dr=(T.dr||[]).concat([[id,a]]);T.mvp=(T.mvp||[]).concat([[id,b]])}}
Object.assign(IT,{\n c_sspirit:""")
# --- boss bar under dialogs
rep("width:min(300px,60vw);z-index:6;pointer-events:none;","width:min(300px,60vw);z-index:5;pointer-events:none;")
rep("bHudEl.style.display='block'","bHudEl.style.display=$('#dlg').hidden?'block':'none'")
# --- version
rep("const VER='0.9.19',NEWSD='10 ธ.ค.',NEWSN=8;","const VER='0.9.20',NEWSD='10 ธ.ค.',NEWSN=9;")
rep("สำรองเซฟอัตโนมัติทุก 10 นาที (ตัวละครละ 3 จุด) กู้ได้ที่หน้าสำรอง/กู้เซฟ'];","สำรองเซฟอัตโนมัติทุก 10 นาที (ตัวละครละ 3 จุด) กู้ได้ที่หน้าสำรอง/กู้เซฟ','👘 ช่องสกินใหม่ใต้ตัวละครในหน้าไอเทม (เปลี่ยนหน้าตาอย่างเดียว กด 👁 ซ่อนได้) · สกินเกราะทอง 3 ชุด: ราชันสุริยะ · มังกรทองคำ · เทวทูตทองคำ ดรอปจากบอสใหญ่ · แถบเลือดบอสไม่ทับหน้าต่างแล้ว'];")
open(P,'w').write(s);print('ok')
