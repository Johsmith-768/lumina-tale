"""v0.9.9957 no slot numbers in the fan; the skill window chooses places in the fan's shape."""
import re,json
def ed(p,S):
    s=open(p).read()
    for a,b,*n in S:
        assert s.count(a)==(n[0] if n else 1),(p,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w').write(s)
HK="<span class=\"hk\">ช่อง ${k%9+1}${k>=9?' · หน้า 2':''}</span>"
ed('src/js/28_hotbar_hud.js',[(HK,'<span class="hk">${fanHk(k)}</span>')])
ed('src/js/31_dialogs_quests_trade.js',[(HK,'<span class="hk">${fanHk(k)}</span>',2),
("let sl='';for(let k=skPg*9;k<skPg*9+8;k++){const h=hot[k],em=","let sl='';const FP=FAN.on?fanPos(skPg,1):null;for(let k=skPg*9;k<skPg*9+8;k++){const h=hot[k],fp=FP?' '+FP[k%9]:'',em="),
('<button class="hs cbh${h===skSel','<button class="hs cbh${fp}${h===skSel'),
('<button class="hs ba${h===skSel',"<button class=\"hs ba${h==='a:lf'?' lf':''}${fp}${h===skSel"),
('<button class="hs emp${selOk','<button class="hs emp${fp}${selOk'),
('<button class="hs it" data-hs','<button class="hs it${fp}" data-hs'),
("""<button class="hs ${SKL[h]?skTyp(SKL[h])+' c-'+skCat(h):''}${h===skSel""","""<button class="hs ${SKL[h]?skTyp(SKL[h])+' c-'+skCat(h):''}${fp}${h===skSel"""),
('b+=`<div class="skbar"><div class="hint">','b+=`<div class="skbar${FP?\' nf\':\'\'}"><div class="hint">'),
("const k=+d.hs|0;me.hot=hotNorm(me.hot);const h=me.hot[k]","const k=+d.hs|0;me.hot=hotNorm(me.hot);fanKeep(skPg);const h=me.hot[k]"),
])
ed('src/js/38zza_fan.js',[
("function fanAuto(pg){const K=[];for","function fanAuto(pg,nm){const K=[],lfk=nm?null:me.lfk;for"),
("K.push(me.lfk&&i<3?(i?'a':'A'):me.lfk&&i===7","K.push(lfk&&i<3?(i?'a':'A'):lfk&&i===7"),
("function fanP(pg){const o=!me.lfk&&","/* nm = the places without the machine's buttons (skill window) */\nfunction fanP(pg,nm){const o=(nm||!me.lfk)&&"),
(":fanAuto(pg)}",":fanAuto(pg,nm)}"),
("const fanPos=pg=>fanP(pg).map(","const fanPos=(pg,nm)=>fanP(pg,nm).map("),
("function fanKeep(){if(!FAN.on||me.lfk)return;const pg=me.hpg|0,s=fanP(pg)","const fanHk=k=>FAN.on?`บนปุ่ม · หน้า ${k>=9?2:1}`:`ช่อง ${k%9+1}${k>=9?' · หน้า 2':''}`;\nfunction fanKeep(p){if(!FAN.on||me.lfk&&p==null)return;const pg=p==null?me.hpg|0:p,s=fanP(pg,1)"),
])
p='src/page/styles.html';s=open(p).read();i=s.rindex('</style>');s=s[:i]+"""/* v0.9.9957 no numbers in the fan; the slots of the skill window lie as in the fan (.82 of its size) */
.fan #bar .key{display:none!important}
.skw .skbar.nf{display:block;height:142px;padding:0}.skw .nf .hint{position:absolute;left:14px;top:10px;width:168px;font-size:12.5px;line-height:1.5;white-space:normal;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical}.fanL .skw .nf .hint{left:auto;right:14px}
.skw .nf .hs{position:absolute;box-sizing:border-box;width:var(--s);height:var(--s);bottom:calc(var(--y) + env(safe-area-inset-bottom));aspect-ratio:auto;border-radius:50%;border:1.5px solid #fff;box-shadow:0 1px 4px rgba(20,30,70,.45)}.skw .nf .hs em{display:none}.skw .nf .hs .ski{width:76%;height:76%;max-width:none}.skw .nf .hs.it img{width:62%;height:62%}.skw .nf .hs.cbh{font-size:17px}
.skw .nf .fr{right:calc(var(--x) + 8px)}.skw .nf .fl,.skw .nf .hs.pg{left:calc(var(--x) + 6px)}.fanL .skw .nf .fr{right:auto;left:calc(var(--x) + 8px)}.fanL .skw .nf .fl,.fanL .skw .nf .hs.pg{left:auto;right:calc(var(--x) + 6px)}
.skw .nf .fp0{--x:24px;--y:14px;--s:51px}.skw .nf .fp1{--x:91px;--y:21px;--s:38px}.skw .nf .fp2{--x:77px;--y:59px;--s:38px}.skw .nf .fp3{--x:43px;--y:81px;--s:38px}.skw .nf .fp4{--x:3px;--y:75px;--s:38px}.skw .nf .fp5{--x:8px;--y:14px;--s:35px}.skw .nf .fp6{--x:48px;--y:14px;--s:35px}.skw .nf .fp7{--x:88px;--y:14px;--s:35px}
.skw .nf .hs.c-atk{background:linear-gradient(#ff9a7a,#d0402e)!important}.skw .nf .hs.c-sup{background:linear-gradient(#7fe08a,#2a9440)!important}.skw .nf .hs.c-def{background:linear-gradient(#8ac0ff,#2f68c8)!important}.skw .nf .hs.ba{background:linear-gradient(#ffe08a,#dd9a2c)!important}.skw .nf .hs.ba.lf{background:linear-gradient(#b8a0ff,#5f40c8)!important}
.skw .nf .hs.emp{border:2px dashed #aab8da;background:#f5f7fd;box-shadow:none}.skw .nf .hs.emp.tgt{border-color:#d83a6a;background:#fff0f4}.skw .nf .hs.emp.tgt b{color:#d83a6a;font-size:19px}.skw .nf .hs.cur{box-shadow:0 0 0 2px #fff,0 0 0 4.5px #d83a6a}
.skw .nf .hs.pg{--x:128px;--y:17px;--s:29px;border:1.5px solid #c3cde6;font-size:11px}.skw .nf .hs.pg small{display:none}
@media(max-width:350px){.uzb .skw .nf .hs.pg{--x:9px;--y:54px}}
"""+s[i:];open(p,'w').write(s)
p='src/js/39_start_news.js';s=open(p).read();s=s.replace("VER='0.9.9956'","VER='0.9.9957'").replace("NEWSN=230","NEWSN=231")
a="หรือแถวเดียวได้ในหน้าตั้งค่า'";assert s.count(a)==1;n='ปุ่มสกิลบนมือถือไม่มีเลขรบกวนแล้ว · หน้าสกิลเลือกที่วางปุ่มตามตำแหน่งจริงได้เลย'
s=s.replace(a,a+",'✨ "+n+"'");open(p,'w').write(s)
p='i18n/en.json';d=json.load(open(p));e='No more numbers on the skill buttons on phones · in the skill window you now place a skill right where its button will be'
d[n]=e;d['✨ '+n]='✨ '+e;d['บนปุ่ม · หน้า']='on a button · page';d['บนปุ่ม · หน้า ']='on a button · page ';json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
