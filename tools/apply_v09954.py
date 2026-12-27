"""v0.9.9954: the phone's A/B run of 9952 standing still = 60 fps, HUD on or off: the round map is not the cause. The test now walks in a circle by itself and compares walking with standing, the log on, names, glow, resolution. The log's extra hooks (9949) are gone again."""
import re
def ed(p,S):
    s=open(p).read()
    for a,b in S:
        assert s.count(a)==1,(p,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w').write(s)
p='src/js/27c_perf_rec.js';s=open(p).read()
i=s.index("/* v0.9.9949 what happened just before");j=s.index("/* where and when this frame belongs */");s=s[:i]+s[j:]
for a,b in(("function smoStart(){smoHooks();","function smoStart(){"),(" if(!(b.n&15)&&me)smoTags(dt,0);if(!(b.n&63)){"," if(!(b.n&63)){"),("  if(c===SMOGPU&&me)smoTags(dt,1);const H=","  const H="),("+smoTagTxt(D)",""),("setTimeout(()=>{smoHooks();smoDot()},0)","setTimeout(smoDot,0)"),("function smoSave(){if(!SMOD)return;","function smoSave(){if(!SMOD||GP.on)return;")):
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
s,n=re.subn(r"if\(SMOD\.g&&e\.duration>50\)for\(const\[a,z,H\]of SMOF\.rc\)if\(H\.c===SMOGPU&&!H\.L.*?SMOD\.g\.sty\+\+\}(?=let x=null;)","",s,count=1);assert n==1
assert 'SMTG' not in s and 'smoT(' not in s and 'SMOD.g' not in s;open(p,'w').write(s)
p='src/js/27b_gpu_probe.js';s=open(p).read()
i=s.index("const GPC=[[");j=s.index("\nconst gpText=",i)
s=s[:i]+"const GPC=[['ยืนนิ่ง',{st:1}],['เปิดตัวบันทึก',{rc:1}],['หยุดวาดแผนที่',{mf:1}],['ซ่อน HUD',{nh:1}],['ไม่มีป้ายชื่อ',{nt:1}],['ไม่มีแสงบวก',{nl:1}],['ไม่มีบรรยากาศ',{na:1}],['ความละเอียด 1x',{lr:1}],['ปิดทั้งหมด',{ns:1,nl:1,na:1,nh:1,nt:1,lr:1}]];\n/* v0.9.9954 the character walks round the spot by itself: a walk moves the whole picture, standing still hides that cost */\nfunction gpWalk(){if(!me||me.dead||!GP.p0)return;const[x,y]=GP.p0;if(GP.cfg&&GP.cfg.st){me.tx=me.x;me.ty=me.y;return}if(me.at)me.at=null;const a=Math.hypot(me.x-x,me.y-y)<60?0:Math.atan2(me.y-y,me.x-x)+.8;me.tx=cl(x+Math.cos(a)*230,80,WS-80);me.ty=cl(y+Math.sin(a)*230,80,WS-80)}"+s[j:]
for a,b in((" GP.lr=GPLR=c.lr?1:0;"," if(GP.on){if(c.rc){SMOD=smoNew();SMOON=1}else SMOON=0;SMOF.l=0;smoDot()}GP.lr=GPLR=c.lr?1:0;"),
("function gpuProbe(){if(GP.on)return;GP.on=1;","function gpuProbe(){if(GP.on||!me)return;smoSave();GP.sm=[SMOD,SMOON];GP.p0=[me.x,me.y];GP.on=1;"),
("document.createElement=CE;gpSet({});","document.createElement=CE;gpSet({});[SMOD,SMOON]=GP.sm;SMOF.l=0;smoDot();if(me){me.tx=GP.p0[0];me.ty=GP.p0[1]}"),
("const tick=ts=>{if(!GP.on)return;FPSC=0;","const tick=ts=>{if(!GP.on)return;FPSC=0;if(ts-(GP.wt||0)>150){GP.wt=ts;gpWalk()}"),
("กำลังทดสอบ… อยู่นิ่งๆ ไม่ต้องแตะจอ (~1-2 นาที)","กำลังทดสอบ… ตัวละครจะเดินวนเอง ไม่ต้องแตะจอ (~2 นาที)")):
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
open(p,'w').write(s)
ed('src/js/21_tower_daily_gm.js',[("🧪 หาตัวหนัก (~2 นาที, อยู่นิ่งๆ)","🧪 หาตัวหนัก (~2 นาที, เดินวนเอง)")])
s=open('src/js/39_start_news.js').read();open('src/js/39_start_news.js','w').write(s.replace("VER='0.9.9953'","VER='0.9.9954'"))
