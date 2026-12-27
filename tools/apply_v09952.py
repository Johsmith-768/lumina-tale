"""v0.9.9952 round map top right, design ข (38zy_round_map.js)."""
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w').write(s)
s=open('src/order.txt').read();assert 'zy_round' not in s;open('src/order.txt','w').write(s.replace('js/38zx_status_bar.js','js/38zx_status_bar.js\njs/38zy_round_map.js'))
ed('src/page/body.html',[('<canvas id="mm" width="240" height="240"></canvas><div id="net"></div>','<div id="mmw"><canvas id="mm" width="270" height="270"></canvas><svg id="mmo" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="47" fill="none" stroke="#fff" stroke-width="5.600"/><circle cx="50" cy="50" r="47" fill="none" stroke="#26304c" stroke-width="3.500"/><circle id="mmr" cx="50" cy="50" r="47" fill="none" stroke="#b27cf5" stroke-width="3.500" stroke-dasharray="295.300" stroke-dashoffset="295.300" transform="rotate(-90 50 50)"/></svg><div id="mmt" hidden><span id="mmk"></span><b id="mmtx"></b></div><div id="net"></div><div id="mmb"></div></div>')])
p='src/js/30_hotkey_exp.js';s=open(p).read()
i=s.index("setH($('#bossI'),(bm?`บอสใหญ่ปรากฏ!");j=s.index("+mi)}else if(MINI[MAP.id])",i);s=s[:i]+"setH($('#bossI'),mi"+s[j+3:]
s=s.replace("mi='<br>★ มินิบอสอยู่!'","mi='★ มินิบอสอยู่!'");a="let bm=null;for(const m of mobs.values())if(MT[m.t].boss&&!MT[m.t].wb)bm=m;const left=bossAt?Math.max(0,Math.ceil((bossAt-t)/1000)):0;let mi='';";assert s.count(a)==1;s=s.replace(a,"let mi='';")
i=s.index(" if(t>mmT){mmT=t+250;");j=s.index("q.fill();q.stroke()}}\nsetInterval(hud,100)",i);s=s[:i]+" mmBoss(t);if(t>mmT){mmT=t+200;mmDraw(t)}}"+s[j+len("q.fill();q.stroke()}}"):]
a="h+=`<div class=\"pb${p.dead?' dd':''}\"><span class=\"pn\"><i class=\"${near?'in':''}\"></i>${esc(clip(p.n,9))}</span><span class=\"ph\"><i style=\"width:${(hp*100).toFixed(0)}%;background:${hp<.3?'#ff5a5a':'#6ee07a'}\"></i></span></div>`";assert s.count(a)==1
s=s.replace(a,"h+=`<div class=\"pb${p.dead?' dd':near?'':' far'}${hp<.25?' lo':''}\"><span class=\"pn\">${esc(clip(p.n,11))}</span><span class=\"ph\"><i style=\"width:${(hp*100).toFixed(0)}%\"></i></span></div>`")
a="$('#party').hidden=!partyOpen;updNet()";assert s.count(a)==1;s=s.replace(a,"$('#party').hidden=!partyOpen;$('#side').classList.toggle('po',partyOpen);updNet()");open(p,'w').write(s)
ed('src/js/12_net.js',[("ml=`<b style=\"color:#ffe38a\">${esc(MAP.n)}</b>${sz?'<br><span class=\"szn\">🛡️ เขตปลอดภัย</span>':''}`;","ml=`${sz?'<span class=\"szn\" title=\"เขตปลอดภัย\">🛡️</span>':''}<b>${esc(MAP.n)}</b>`;$('#net').classList.toggle('lg',MAP.n.length>15);"),
("setH(pc,online||lob?`● ปาร์ตี้","pc.hidden=!!((online||lob)&&!lobOthers.size&&!partyOpen);setH(pc,online||lob?`👥 ปาร์ตี้"),
("const pc=$('#pchip');if(!lob&&!rm){","const pc=$('#pchip');if(!lob&&!rm){pc.hidden=false;")])
ed('src/js/26_mail_newyear.js',[
("if(!e){e=document.createElement('div');e.id='nyI';e.className='chip';e.onclick=ev=>{ev.stopPropagation();nyUI()};sd.insertBefore(e,document.getElementById('mlI')||sd.firstChild)}","e=mmBtn('nyI','gift','ev','กิจกรรมปีใหม่',nyUI);"),
("const can=nyCan(),h=`🎆 ปีใหม่ ${nySt().n}/14${can?' <b style=\"background:#ff4a5a;color:#fff;border-radius:9px;padding:0 6px;font-size:11px\">รับได้</b>':''}`;if(e.innerHTML!==h)e.innerHTML=h;","const can=nyCan();e.hidden=!can;e.lastChild.textContent='!';"),
("กดปุ่ม 🎆 ด้านข้าง","กดปุ่มกล่องของขวัญข้างแผนที่"),
("x.className='chip';sd.insertBefore(x,document.getElementById('mlI')||sd.firstChild)","x.className='chip';sd.insertBefore(x,document.getElementById('pchip'))"),
("if(!e){e=document.createElement('div');e.id='mlI';e.className='chip';e.onclick=ev=>{ev.stopPropagation();mlSel='';mailUI()};sd.insertBefore(e,document.getElementById('pchip'))}","if(!e)e=mmBtn('mlI','mail','ml','จดหมาย',()=>{mlSel='';mailUI()});"),
("if(n)setH(e,`📬 จดหมายใหม่ ${n}`);","if(n)e.lastChild.textContent=n>99?'99':n;"),
("กดที่ป้ายใต้แผนที่เพื่อเปิด","กดปุ่มซองจดหมายข้างแผนที่เพื่อเปิด")])
ed('src/js/38zy_round_map.js',[("const MMV={","$('#mmk').innerHTML=MMI.skull;const MMV={")])
p='src/page/styles.html';L=open(p).read().split('\n')
css="""/* v0.9.9952 round map top right (38zy_round_map.js) */
#side{width:auto!important;top:14px!important;gap:5px!important;justify-items:end;pointer-events:none}#side>*{pointer-events:auto}#mmw{position:relative;width:100px;height:100px;margin-bottom:9px;pointer-events:none!important}
#mm{position:absolute;left:5px;top:5px;width:90px!important;height:90px;border:0!important;border-radius:50%!important;box-shadow:0 2px 9px rgba(0,0,0,.5);transition:none;pointer-events:auto;cursor:pointer}#mmo{position:absolute;inset:0;width:100px;height:100px;pointer-events:none}#mmr{transition:stroke-dashoffset .3s}
#mm.big{position:fixed;left:auto;right:8px;top:12px;width:min(320px,calc(100vw - 16px))!important;height:auto;aspect-ratio:1;border:2px solid #fff!important;border-radius:16px!important;z-index:9}#mmw.big>:not(#mm){display:none}#mmw.big{margin-bottom:0}
#mmt{position:absolute;left:50%;top:-7px;transform:translateX(-50%);display:flex;align-items:center;gap:3px;background:linear-gradient(#8a5ad8,#5a2f9a);border:1px solid #fff;border-radius:9px;padding:0 7px 0 5px;color:#fff;font:600 11px/15px Mitr,sans-serif;white-space:nowrap;pointer-events:none;box-shadow:0 1px 3px rgba(0,0,0,.4)}#mmt[hidden]{display:none}#mmt b{font-weight:600}#mmk svg{display:block;width:13px;height:13px}#mmt.al{background:linear-gradient(#ff7a5a,#c42a20)}
#net{position:absolute;left:50%;bottom:-9px;transform:translateX(-50%);display:flex;gap:2px;align-items:center;font:600 11px/16px Mitr,sans-serif!important;background:rgba(14,20,44,.9)!important;border:1px solid rgba(255,255,255,.8);border-radius:9px!important;padding:0 8px!important;white-space:nowrap;pointer-events:none}#net b{color:#ffe38a;font-weight:600}#net .szn{font-size:10px}#net.lg{font-size:9.500px!important;padding:0 5px!important;left:auto;right:-5px;transform:none}
#mmb{position:absolute;right:101px;top:6px;display:grid;gap:9px;pointer-events:none}#mmb .rb{pointer-events:auto}
.rb{position:relative;width:34px;height:34px;min-height:0!important;padding:0!important;border-radius:50%;border:1.500px solid #fff;box-sizing:border-box;box-shadow:0 1px 4px rgba(0,0,0,.45);display:grid;place-items:center;cursor:pointer;touch-action:manipulation}.rb::before{content:'';position:absolute;inset:-5px}.rb[hidden]{display:none}.rb svg{display:block;width:24px;height:24px}.rb.ml{background:linear-gradient(#8ad8ff,#2f78c4)}.rb.ev{background:linear-gradient(#ff9ab0,#c93a5a)}
.rb em{position:absolute;right:-5px;top:-5px;background:#e0342f;color:#fff;border:1px solid #fff;font:600 10px/13px Mitr,sans-serif;min-width:15px;text-align:center;border-radius:8px;padding:0 2px;box-sizing:border-box}
#side .chip{font-size:10.500px!important;line-height:16px!important;padding:0 8px!important;background:rgba(14,20,44,.8);border-radius:9px!important}#side .chip.boss{background:linear-gradient(#8a5ad8,#5a2f9a);color:#fff;border:1px solid rgba(255,255,255,.7)}#side .chip[hidden]{display:none}
#pbars{gap:4px}.pb{width:100px;background:rgba(14,20,44,.72);border-radius:9px;padding:0 7px 5px;font:500 11px/16px Mitr,sans-serif}.pb.far{opacity:.6}.pb .pn{display:block;overflow:hidden;text-overflow:ellipsis}.pb .ph{height:7px;box-sizing:border-box;border:1px solid rgba(255,255,255,.8);border-radius:4px;background:rgba(12,18,36,.65)}.pb .ph i{background:linear-gradient(#a4f58c,#35b043)}.pb.lo .ph i{background:linear-gradient(#ff9a7a,#e0341f)}.pb.lo .ph{border-color:#ff8a78}
#side.po #pbars{display:none}#party{position:static!important;width:158px!important;gap:4px}#party[hidden]{display:none}#party .pm{background:rgba(14,20,44,.82);color:#fff;border-radius:9px;padding:1px 8px 6px;font:500 11px/16px Mitr,sans-serif}#party .pm span[style*="7a5a00"]{color:#ffd86a!important}#party .pm .bar{height:7px;box-sizing:border-box;border:1px solid rgba(255,255,255,.8);border-radius:4px;background:rgba(12,18,36,.65);margin:2px 0 0;overflow:hidden}#party .pm .bar i{background:linear-gradient(#a4f58c,#35b043)}
body.nq #mmt{display:none!important}
/* large texts or a very narrow screen: the two buttons go under the map, away from the HP bar */
.uzb #mmb{position:absolute;right:0;top:113px;display:flex;flex-direction:row-reverse;gap:9px}.uzb #mmw:has(.rb:not([hidden])){margin-bottom:52px}@media (max-width:345px){#mmb{right:0;top:113px;display:flex;flex-direction:row-reverse}#mmw:has(.rb:not([hidden])){margin-bottom:52px}}"""
k=next(i for i,l in enumerate(L) if l.startswith('/* v0.9.9951 status bar'));L.insert(k,css);open(p,'w').write('\n'.join(L))
