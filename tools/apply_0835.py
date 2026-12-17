P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
# resolution changes are applied at the start of a frame (canvas resize clears it -> was shown blank for one frame), with long hysteresis so it can't ping-pong
rep("let W=0,H=0,DPR=1,Z=1,GFX=2,CROWD=0,NORIM=0,DRS=1;","let W=0,H=0,DPR=1,Z=1,GFX=2,CROWD=0,NORIM=0,DRS=1,DRSP=0;")
rep("function draw0(){lastRaf=now();","function draw0(){lastRaf=now();if(DRSP){DRSP=0;resize()}")
rep("""{let fs=0,fn=0,fl=0,t0=0,good=0;const st=[1,.85,.72,.6];let k=0;
 const tick=t=>{if(fl&&me&&!document.hidden){const d=t-fl;if(d<250){fs+=d;fn++}if(!t0)t0=t;if(t-t0>2000){const a=fn>20?fs/fn:0;
   if(a>21&&k<st.length-1){k++;good=0;DRS=st[k];resize()}else if(a&&a<14.5&&k>0){if(++good>=3){k--;good=0;DRS=st[k];resize()}}else good=0;fs=0;fn=0;t0=t}}fl=t;requestAnimationFrame(tick)};requestAnimationFrame(tick)}""",
"""{let fs=0,fn=0,fl=0,t0=0,good=0,bad=0,lockT=0;const st=[1,.85,.72,.6];let k=0;
 const tick=t=>{if(fl&&me&&!document.hidden){const d=t-fl;if(d<250){fs+=d;fn++}if(!t0)t0=t;if(t-t0>2000){const a=fn>20?fs/fn:0;
   if(a>24){if(++bad>=2&&k<st.length-1){k++;bad=0;good=0;lockT=t+60000;DRS=st[k];DRSP=1}}else bad=0;
   if(a&&a<12.5&&k>0&&t>lockT){if(++good>=5){k--;good=0;lockT=t+30000;DRS=st[k];DRSP=1}}else if(!(a&&a<12.5))good=0;fs=0;fn=0;t0=t}}fl=t;requestAnimationFrame(tick)};requestAnimationFrame(tick)}""")
rep("const VER='0.8.34',NEWSD='4 ธ.ค.',NEWSN=1;","const VER='0.8.35',NEWSD='4 ธ.ค.',NEWSN=1;")
NEWS=["🛠️ แก้จอกระพริบ (เกิดจากระบบปรับความละเอียดอัตโนมัติ) · ปรับให้เปลี่ยนนาน ๆ ครั้งและไม่กระพริบตอนเปลี่ยน"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('ok')
s=open(P+'index.html').read()
rep("GFX--;resize();","GFX--;DRSP=1;")
rep("function setGfx(v){GFX=v;try{localStorage.setItem('lumina-gfx',String(v))}catch(e){}resize();","function setGfx(v){GFX=v;try{localStorage.setItem('lumina-gfx',String(v))}catch(e){}DRSP=1;")
open(P+'index.html','w').write(s);print('ok2')
s=open(P+'index.html').read()
rep("if(!CROWD&&t-crowdHi>=1000){CROWD=1;resize()}","if(!CROWD&&t-crowdHi>=1000){CROWD=1;DRSP=1}")
rep("if(CROWD&&t-crowdLo>=3000){CROWD=0;resize()}","if(CROWD&&t-crowdLo>=3000){CROWD=0;DRSP=1}")
open(P+'index.html','w').write(s);print('ok3')
