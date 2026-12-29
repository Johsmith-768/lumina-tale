# v0.99622: skill forks, round 1 = the smith line. The system is in src/js/31c_forks.js (new, right after 31b in order.txt); this script puts in the hooks, the look, the news and the version
import json,os,glob
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def ed(f,L):
    p=D+'src/'+f;s=open(p,encoding='utf8',newline='').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a);s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s)
ed('js/10_combat.js',[
 ("if(m)me.f=m.rx<me.x?-1:1;\n switch(id){","if(m)me.f=m.rx<me.x?-1:1;{const W=fkW(id);if(W){W.x(m,l);return}}\n switch(id){"),
 ("me.acd=t+Math.round((s.acd||500)*(1-.01*skmN(id)))","me.acd=t+Math.round(fkAcd(id)*(1-.01*skmN(id)))"),
 ("const ct=Math.round(SV(s.cast,l)*castK(der(me)));","const ct=Math.round(fkCast(id,l)*castK(der(me)));"),
])
ed('js/11_host_tower.js',[("else if(st==2)m.rt=u}","else if(st==2)m.rt=u;else if(st==4)fkPush(m,by,sd)}")])
ed('js/09_player_drops_fx.js',[("if(FXN[k0]&&who)who.shout={s:FXN[k0],t};","if(FXN[k0]&&who)who.shout={s:fkShout(k0,c)||FXN[k0],t};")])
ed('js/05_state_maps_save.js',[("skm:me.skm||{},hot:","skm:me.skm||{},fk:me.fk||{},fkr:me.fkr|0,hot:"),("saneSave(s);fixPts(s);","saneSave(s);fixPts(s);fkSan(s);")])
ed('js/31_dialogs_quests_trade.js',[
 ("me.skr=(me.skr|0)+1;me.skm={};","me.skr=(me.skr|0)+1;me.skm={};me.fk={};"),
 (" else if(trClick(d))return;"," else if(trClick(d))return;\n else if(fkClick(d,b))return;"),
 ("ca=SV(s.cast,lv);","ca=fkCast(id,lv);"),
 ("(s.acd*(1-.01*skmN(id))/1000)","(fkAcd(id)*(1-.01*skmN(id))/1000)"),
 ("${ro||l?esc(s.d(lv)):","${ro||l?esc((fkW(id)||s).d(lv)):"),
 ("'<span class=\"hk mn\">เวทหลัก</span>':''}<div class=\"pl\">","'<span class=\"hk mn\">เวทหลัก</span>':''}${fkChip(id)}<div class=\"pl\">"),
 ("for(const k of['atk','buf','pas'])if(gr[k].length)b+=","b+=fkBan();for(const k of['atk','buf','pas'])if(gr[k].length)b+="),
 ("renderBar();save();skillUI();if(id==='basic')tutEv('skill')","if(FK[id]&&l+1>=s.max&&!fkOf(id))toast(`⑂ ${s.n} เต็มแล้ว เลือกทางแยกได้ที่แถบบนสุดของหน้าสกิล`);renderBar();save();skillUI();if(id==='basic')tutEv('skill')"),
])
ed('js/38zc_windows2.js',[("function resetRow(){rsArm=0;skArm=0;","function resetRow(){rsArm=0;skArm=0;fkArm=0;"),(">รีเซ็ตสกิล</button></div>`)}",">รีเซ็ตสกิล</button></div>${fkRow()}`)}")])
CSS=""".kaf button.fkban{display:flex;align-items:center;gap:10px;width:100%;text-align:left;border:1px solid #dfe5f3;border-radius:14px;background:#fff;color:#1e2a48;padding:8px 12px;min-height:48px}.fkban i{font:700 20px/34px Mitr,sans-serif;width:34px;height:34px;text-align:center;border-radius:10px;background:#8a1f3d;color:#fff;flex:none}.fkban span{flex:1;min-width:0;line-height:1.35}.fkban b{display:block;font-size:14px}.fkban small{display:block;font-size:12px;color:#5f6b87}.fkban em{font-style:normal;font-size:22px;color:#8a1f3d}.kaf button.fkban.new{background:#fff6dc;border-color:#f0d58a}.fkban.new small{color:#6a4a05}
.skw .hk.fkc{color:#8a1f3d;background:#fdeaf0}
.kaf button.fkb{background:#fff;border:1px solid #d8a9b8;color:#8a1f3d;border-radius:20px;font-size:12.5px;min-height:32px;padding:2px 13px}
.fkset{display:grid;gap:7px}.fkset .nwt{margin:0}.fkset>div{display:grid;grid-template-columns:1fr 1fr;gap:8px}.kaf .fkset button{display:grid;grid-template-columns:auto 1fr;column-gap:8px;align-items:center;text-align:left;background:#fff;border:1px solid #dfe5f3;border-radius:12px;padding:7px 10px;min-height:48px;color:#1e2a48;line-height:1.3}.fkset i{grid-row:1/3;font-style:normal;font-size:21px}.fkset b{font-size:13.5px}.fkset small{font-size:11.5px;color:#5f6b87;font-weight:400}.kaf .fkset button.on{border-color:#d83a6a;box-shadow:0 0 0 2px rgba(216,58,106,.22)}
.fks{background:#fff;border:1px solid #dfe5f3;border-radius:16px;padding:10px;display:grid;gap:9px}.fkh{display:flex;align-items:center;gap:9px}.fkh .sktl{width:36px;height:36px;flex:none;display:grid;place-items:center}.fkh .ski{width:78%;height:78%}.fkh div{flex:1;min-width:0;line-height:1.3}.fkh b{font-size:14.5px}.fkh small{display:block;font-size:12px;color:#5f6b87}.fkh em{font:500 12px Mitr,sans-serif;color:#5f6b87;white-space:nowrap}.fkh em.y{color:#1f7a30}.fkh em.g{color:#8a5a00;background:#fff6dc;border-radius:10px;padding:2px 9px}
.fk2{display:grid;grid-template-columns:1fr 1fr;gap:8px}.kaf .fk2 button{display:flex;flex-direction:column;text-align:left;background:#f7f9fd;border:2px solid #e3e8f4;border-radius:13px;padding:0 0 9px;overflow:hidden;color:#1e2a48;min-width:0;min-height:0;line-height:1.35;position:relative}.fk2 .im{position:relative;display:block;width:100%;aspect-ratio:330/190;background:#78ab60}.fk2 img{width:100%;height:100%;display:block}.fk2 u{position:absolute;left:6px;top:6px;text-decoration:none;font:500 11px/18px Mitr,sans-serif;color:#fff;border-radius:9px;padding:0 8px;background:#2f68c8}.fk2 u.s,.fk2 u.d{background:#b3262c}.fk2 b{font-size:14.5px;padding:7px 9px 1px}.fk2 small{font-size:12px;color:#4a5674;padding:0 9px;font-weight:400;white-space:normal}
.kaf .fk2 button.sel{border-color:#d83a6a;background:#fff4f7;box-shadow:0 0 0 2px rgba(216,58,106,.2)}.kaf .fk2 button.on{border-color:#2fae4e;background:#f0fbf2}.kaf .fk2 button.off{opacity:.5}.fks.lock .im{filter:grayscale(.75)}.fk2 button.on:after,.fk2 button.sel:after{content:'✓';position:absolute;right:6px;top:6px;width:22px;height:22px;border-radius:50%;background:#2fae4e;color:#fff;font:700 14px/22px Mitr,sans-serif;text-align:center}.fk2 button.sel:after{background:#d83a6a}
.fkf{display:flex;align-items:center;gap:10px}.fkf span{flex:1;min-width:0;font-size:12.5px;line-height:1.45;color:#41507a}.fkf b{color:#8a1f3d}.kaf .fkf .kgo{flex:none;padding:0 20px}.fkn{font-size:12px;color:#5f6b87;text-align:center}
"""
ed('page/styles.html',[(".nwck{display:grid;gap:5px;font-size:12.5px;",CSS+".nwck{display:grid;gap:5px;font-size:12.5px;")])
NEW=[('⑂ ทางแยกสกิลสายช่างมาแล้ว! เหวี่ยงรถเข็น ค้อนสะเทือนพื้น และปืนใหญ่แขน อัปเต็มแล้วเลือกได้คนละ 2 ทาง','⑂ Skill paths for the Merchant line! Max out Cart Swing, Ground Hammer or Arm Cannon, then pick one of 2 paths for each'),
 ('🔧 ดูและเลือกทางได้ที่แถบบนสุดของหน้าสกิล เปลี่ยนใจได้ที่ครูฝึกอาชีพ ฟรีครั้งแรก','🔧 See and pick paths from the top of the Skills window. Change your mind at the Job Master, free the first time')]
p=D+'src/js/39_start_news.js';s=open(p,encoding='utf8').read();i=s.find('const NEWS=[');j=s.find("'];",i);open(p,'w',encoding='utf8').write(s[:j]+''.join("','"+n for n,_ in NEW)+s[j:])
v=c=0
for f in glob.glob(D+'src/**/*.*',recursive=True):
    if not f.endswith(('.js','.html','.json')):continue
    s=open(f,encoding='utf8',newline='').read();t=s.replace("VER='0.99621'","VER='0.99622'").replace('NEWSN=268','NEWSN=270')
    if t!=s:v+=s.count("VER='0.99621'");c+=s.count('NEWSN=268');open(f,'w',encoding='utf8',newline='').write(t)
print('ver',v,'news',c)
