# v0.99623: limit powers on the stat page (src/js/31d_limit.js, new, after 31c in order.txt), pair powers, a little SP back from normal hits
import json,os,glob,re
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def ed(f,L):
    p=D+'src/'+f;s=open(p,encoding='utf8',newline='').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a);s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s)
o=open(D+'src/order.txt').read();assert '31d_' not in o;open(D+'src/order.txt','w').write(o.replace('js/31c_forks.js\n','js/31c_forks.js\njs/31d_limit.js\n',1))
p=D+'src/js/04_inventory.js';s=open(p,encoding='utf8',newline='').read()
i=s.index('/* v0.9.49 base-stat 99 bonuses');j=s.index('function der(p){const X9=x99(p)')
s=s[:i]+"/* bonuses of a stat at 99: which ones count is decided in 31d_limit.js */\nconst x99=p=>limX(p);\n"+s[j:];open(p,'w',encoding='utf8',newline='').write(s)
p=D+'src/js/31_dialogs_quests_trade.js';s=open(p,encoding='utf8',newline='').read()
i=s.index("function statUI(){const S=['str'");j=s.index('let stRep=null;',i);s=s[:i]+s[j:];open(p,'w',encoding='utf8',newline='').write(s)
ed('js/31_dialogs_quests_trade.js',[
 ("${statUI_jb()}<br>${st99Info()}<br>","${statUI_jb()}<br>"),
 (" else if(trClick(d))return;\n else if(fkClick(d,b))return;"," else if(trClick(d))return;\n else if(fkClick(d,b))return;\n else if(limClick(d))return;"),
 ("else if(d.stok){let n=0;","else if(d.stok){let n=0;const was={...me.st};"),
 ("STP={};if(n){save();renderBar();toast('อัปสเตตัสแล้ว');","STP={};if(n){renderBar();toast('อัปสเตตัสแล้ว');limAuto(was);save();"),
])
ed('js/05_state_maps_save.js',[("fkr:me.fkr|0,hot:","fkr:me.fkr|0,lim:Array.isArray(me.lim)?me.lim:[],hot:"),("fkSan(s);","fkSan(s);limFix(s);")])
ed('js/10_combat.js',[
 ("const provK=m=>(m.provU>now()?1+m.provP/100:1)*(m.brkU>now()?1.2:1);","const provK=m=>(m.provU>now()?1+m.provP/100:1)*(m.brkU>now()?1.2:1)*limEye(m);"),
 ("if(m.ah){ahHit(m,dmg);return}dmg=bHitMod","if(m.ah){ahHit(m,dmg);return}limHit(m);dmg=bHitMod"),
 ("S3=h3Step(m,D),K3=(S3<3?95:H3P[D.wt]||120)/100,","S3=h3Step(m,D),LB=limBlow(D,m.pv),K3=(S3<3?95:H3P[D.wt]||120)/100*LB[0],"),
 ("const d2=dmg>0&&D.wt==='dagger'&&R()*100<L(me,'dbl')*5?dmg*2:dmg,","const d2=dmg>0&&(LB[1]||D.wt==='dagger'&&R()*100<L(me,'dbl')*5)?dmg*2:dmg,"),
 ("if(dmg>0){jyHit();","if(dmg>0){if(!m.pv)limLanded(D);jyHit();"),
 ("me.hp=Math.min(D.mhp,me.hp+Math.round(cl(+v||0,0,9999)*(1+(D.eb.hrcv||0)/100)))}","const h=me.hp+Math.round(cl(+v||0,0,9999)*(1+(D.eb.hrcv||0)/100));me.hp=Math.min(D.mhp,h);limOver(D,h)}"),
 ("me.sp-=SV(s.sp,l);me.acd=t+Math.round(fkAcd(id)*(1-.01*skmN(id)))","me.sp-=SV(s.sp,l);const LF=limFlow(id);me.acd=t+Math.round(fkAcd(id)*LF[1]*(1-.01*skmN(id)))"),
 ("const ct=Math.round(fkCast(id,l)*castK(der(me)));","const ct=Math.round(fkCast(id,l)*castK(der(me))*LF[0]);"),
 ("num(me.x,me.y-50,'Lucky!','#ffe14a',.95);","limDodge();num(me.x,me.y-50,'Lucky!','#ffe14a',.95);"),
 ("if(R()*100>mobHitP(T,D)){","if(R()*100>mobHitP(T,D)){limDodge();"),
 ("if(rd)d=Math.max(1,Math.round(d*(1-rd/100)))}","if(rd)d=Math.max(1,Math.round(d*(1-rd/100)))}d=limGuard(D,d);if(!d){num(me.x,me.y-50,'Block','#ffc2dc',.9);sfx('equip',.6);return}"),
])
p=D+'src/page/styles.html';s=open(p,encoding='utf8',newline='').read()
L=s.split('\n');n0=len(L);L=[l for l in L if not l.startswith(('.stw .two{','.stw .cl ','.stw .sb{','.stw .stinfo .note'))];assert n0-len(L)==8,n0-len(L);s='\n'.join(L)
assert s.count('.stw0{margin:0 0 6px!important;font-size:12px}')==1
CSS=""".stw .stinfo .note{margin:0!important;font-size:12px}
.kaf button.yt{display:flex;align-items:center;gap:9px;width:100%;text-align:left;border-radius:14px;border:0;background:#8a1f3d;color:#fff;padding:8px 12px;min-height:52px;line-height:1.35}.yt em{font-style:normal;font-size:23px}.yt span{flex:1;min-width:0}.yt b{font-size:14.5px;display:block}.yt small{font-size:12px;display:block;font-weight:400}.yt i{font-style:normal;font-size:20px}.kaf button.yt.n{background:#fff6dc;border:1px solid #f0d58a;color:#1e2a48}.yt.n small{color:#6a4a05}
.yl{background:#fff;border:1px solid #dfe5f3;border-radius:14px;padding:2px 9px}.yr{display:grid;grid-template-columns:minmax(0,1fr) auto auto auto;gap:6px;align-items:center;padding:5px 0;border-bottom:1px solid #edf0f7}.yr.w{grid-template-columns:minmax(0,1fr) auto auto}.yr:last-child{border:0}.yr .m{min-width:0}.yr .t{display:flex;align-items:baseline;gap:5px;line-height:1.25;white-space:nowrap}.yr .t em{font-style:normal;font-size:15px;align-self:center}.yr .t b{font-size:13.5px;color:#1e2a48;width:31px}.yr .t strong{font:600 16px Mitr,sans-serif}.yr .t small{font-size:11.5px;color:#5f6b87}.yr .t u{text-decoration:none;color:#c25e00;font:600 13px Mitr,sans-serif}.yr .t s{text-decoration:none;color:#1f7a30;font-size:11.5px}
.yb{display:block;height:7px;border-radius:4px;background:#e3e8f4;margin:4px 0 3px;overflow:hidden}.yb i{float:left;display:block;height:100%}.stw .a{background:#3d6fd0}.yb .p{background:#ff9a3a}.stw i.j{background:#8a5ad0}.stw i.k{background:#e9a91c}.yr .f{display:block;font-size:11.5px;color:#5f6b87;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.yr.on .f{color:#8a5a00}
.stw .yr .c,.stw .yr .c0{width:52px;box-sizing:border-box}.stw .yr .c{min-height:36px;padding:0;border-radius:10px;font:600 12px/1.2 Mitr,sans-serif;border:1.5px solid #2fae4e;background:#fff;color:#1f7a30;display:grid;place-items:center}.stw .yr span.c{border-style:dashed}.stw .yr .c.on{background:#e9a91c;border-color:#e9a91c;color:#3a2600}.stw .yr .sb{width:36px;height:36px;min-height:0;padding:0;border-radius:10px;border:0;background:#2fae4e;color:#fff;font:600 19px/17px Mitr,sans-serif;touch-action:manipulation;user-select:none;-webkit-user-select:none}.stw .yr .sb small{display:block;font:500 11px/11px Mitr,sans-serif}.stw .yr .sb.m{background:#eef1f8;color:#41507a}.stw .yr .sb[disabled]{background:#f1f3f9;color:#8d97b0}
.yz{display:flex;gap:10px;font-size:11.5px;color:#5f6b87;padding:0 3px}.yz i{display:inline-block;width:9px;height:9px;border-radius:3px;margin-right:4px;vertical-align:-1px}.yg{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:#e3e8f4;border:1px solid #dfe5f3;border-radius:14px;overflow:hidden}.yg div{background:#fff;padding:6px 3px;text-align:center;line-height:1.25}.yg .w2{grid-column:span 2}.yg small{display:block;font-size:11.5px;color:#5f6b87}.yg b{font-size:14px;color:#1e2a48}.yg .up{background:#eefbf0}.yg .up b{color:#1f7a30}
.yp{display:grid;gap:6px;background:#fdf3f6;border:1px solid #e8c3cf;border-radius:14px;padding:8px}.kaf .yp button{display:flex;align-items:center;gap:9px;text-align:left;background:#fff;border:1px solid #dfe5f3;border-radius:11px;padding:6px 10px;min-height:46px;color:#1e2a48;line-height:1.3;font-weight:400}.yp em{font-style:normal;font-size:19px}.yp div{flex:1;min-width:0}.yp b{font-size:13px;font-weight:600}.yp small{display:block;font-size:11.5px;color:#5f6b87}.yp span{font-size:12px;font-weight:500;white-space:nowrap;color:#5f6b87}.yp .y span{color:#1f7a30}.kaf .yp .on{border:2px solid #8a1f3d}.yp .on span{color:#8a1f3d}
.stw .stbar.s{padding:9px 12px calc(9px + env(safe-area-inset-bottom))}.stw .stbar .plan.c{text-align:center}.stw .stbar .plan .g{color:#1f7a30;font-weight:500}"""
s=s.replace('.stw0{margin:0 0 6px!important;font-size:12px}',CSS);open(p,'w',encoding='utf8',newline='').write(s)
NEW=[('⭐ พลังขีดสุด: โบนัส 99 นับแต้มอัป อาชีพ และของสวมใส่รวมกันแล้ว (อัปเองถึง 80) เลือกเปิดได้ 2 อย่างในหน้าสเตตัส','⭐ Limit Powers: the 99 bonus now counts your points, job and gear together (80 points of your own needed). Pick 2 on the Stats page'),
 ('🌬️ เลือกถูกคู่ได้พลังคู่ 6 แบบ เช่น หลบแล้วสวน มือไว ยืนหยัด','🌬️ The right two unlock one of 6 pair powers, such as Dodge & Strike, Quick Hands or Stand Firm'),
 ('💧 ตีปกติโดนมอน ได้ SP คืนเล็กน้อย','💧 Normal hits on monsters give back a little SP')]
p=D+'src/js/39_start_news.js';s=open(p,encoding='utf8').read();i=s.find('const NEWS=[');j=s.find("'];",i);open(p,'w',encoding='utf8').write(s[:j]+''.join("','"+n for n,_ in NEW)+s[j:])
v=c=0
for f in glob.glob(D+'src/**/*.*',recursive=True):
    if not f.endswith(('.js','.html','.json')):continue
    s=open(f,encoding='utf8',newline='').read();t=s.replace("VER='0.99622'","VER='0.99623'").replace('NEWSN=270','NEWSN=273')
    if t!=s:v+=s.count("VER='0.99622'");c+=s.count('NEWSN=270');open(f,'w',encoding='utf8',newline='').write(t)
print('ver',v,'news',c)
