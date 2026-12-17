P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
# 1) frame never dies: draw0 + guarded draw loop with error log
rep("function draw(){lastRaf=now();","/* v0.8.28: a drawing error can no longer freeze the frame or leave the canvas in a bad state */\nconst ERRL=[];let errShown=0;\nfunction drawErr(e,w){const m=String(e&&e.message||e).slice(0,140),st=String(e&&e.stack||'').split('\\n').slice(1,3).join(' | ').replace(/https?:[^ )]*\\//g,'').slice(0,220);\n if(ERRL.length&&ERRL[ERRL.length-1].m===m){ERRL[ERRL.length-1].n++;return}ERRL.push({t:Date.now(),w,m,st,n:1,v:VER});if(ERRL.length>8)ERRL.shift();try{localStorage.setItem('lumina-errlog',JSON.stringify(ERRL))}catch(_){}\n if(!errShown&&typeof cloud!=='undefined'&&cloud.gm){errShown=1;toast('⚠️ เกิดข้อผิดพลาดตอนวาด ('+w+'): '+m)}}\nfunction draw(){try{draw0()}catch(e){drawErr(e,'frame');try{for(let i=0;i<64;i++)main.restore();main.globalAlpha=1;main.globalCompositeOperation='source-over';main.shadowBlur=0;main.filter='none'}catch(_){}}g=main;requestAnimationFrame(draw)}\nfunction draw0(){lastRaf=now();")
rep("g.fillRect(0,0,W,H);if(!MAP){requestAnimationFrame(draw);return}","g.fillRect(0,0,W,H);if(!MAP)return;")
i=s.index('function draw0(){');j=s.index(' requestAnimationFrame(draw)}\nrequestAnimationFrame(draw);',i)
s=s[:j]+'}\nrequestAnimationFrame(draw);'+s[j+len(' requestAnimationFrame(draw)}\nrequestAnimationFrame(draw);'):]
rep(" Ls.sort((a,b)=>a[0]-b[0]);for(const e of Ls)e[1]();tpOver(t,vis);"," Ls.sort((a,b)=>(a[0]||0)-(b[0]||0));for(const e of Ls){g.save();try{e[1]()}catch(err){drawErr(err,'obj')}finally{g.restore();g.globalAlpha=1;g.globalCompositeOperation='source-over';g.shadowBlur=0}}tpOver(t,vis);")
# 2) darkness hole with a not-yet-positioned player
rep("R=r*Z*DPR*DS;if(sx<-R","R=r*Z*DPR*DS;if(!isFinite(sx)||!isFinite(sy)||!(R>0))return;if(sx<-R")
rep("const VER='0.8.27',NEWSD='4 ธ.ค.',NEWSN=3;","const VER='0.8.28',NEWSD='4 ธ.ค.',NEWSN=2;")
NEWS=["🛠️ แก้บั๊กตัวละครหายไปทั้งตัว (เหลือแต่ออร่าที่พื้น) — ถ้ามีอะไรวาดพลาด เกมจะข้ามชิ้นนั้นแทนการหยุดวาดทั้งจอ","🛠️ แก้จอดำในแมพมืดตอนมีผู้เล่นเพิ่งวาร์ปเข้ามา"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('ok')
