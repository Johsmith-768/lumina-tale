P='/home/claude/work/proj/'
s=open(P+'index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)

# --- owner-only performance bar ---
PERF_JS=r"""
/* ---------- owner-only performance bar (local only: nothing is sent online) ---------- */
let PERF=false;try{PERF=localStorage.getItem('lumina-perf')==='1'}catch(e){}
const PF={fr:0,ms:0,mx:0,lg:0,t0:0,ft:[],el:null,last:0};
function perfFrame(ms){if(!PERF)return;PF.fr++;PF.ms+=ms;if(ms>PF.mx)PF.mx=ms;const t=performance.now();if(PF.last&&t-PF.last>50)PF.lg++;PF.last=t}
function perfSync(){const on=PERF&&cloud.gm;let e=PF.el;if(!on){if(e)e.hidden=true;return}
 if(!e){e=PF.el=document.createElement('div');e.id='perf';e.style.cssText='position:fixed;left:50%;bottom:calc(96px + env(safe-area-inset-bottom));transform:translateX(-50%);z-index:59;pointer-events:none;padding:4px 9px;border-radius:9px;background:rgba(10,14,30,.8);color:#e8eeff;font:500 10.5px/1.4 ui-monospace,Menlo,Consolas,monospace;white-space:pre;max-width:96vw;overflow:hidden;text-align:left;box-shadow:0 2px 8px rgba(0,0,0,.35)';document.body.appendChild(e)}
 e.hidden=false}
function perfTick(){if(!(PERF&&cloud.gm)){if(PF.el)PF.el.hidden=true;PF.fr=PF.ms=PF.mx=PF.lg=0;PF.t0=performance.now();return}perfSync();
 const t=performance.now(),dt=(t-(PF.t0||t))/1000||1,fps=PF.fr/dt,avg=PF.fr?PF.ms/PF.fr:0,c=(v,a,b)=>v<=a?'#7dffa0':v<=b?'#ffd36a':'#ff7a7a';
 const rtt=typeof window.__netRtt==='number'?Math.round(window.__netRtt):null,mem=performance.memory?Math.round(performance.memory.usedJSHeapSize/1048576):null;
 let mn=0;for(const m of mobs.values())if(!m.dead)mn++;
 PF.el.innerHTML=`<span style="color:${c(-fps,-55,-40)}">FPS ${fps.toFixed(0)}</span> · <span style="color:${c(avg,8,16)}">วาด ${avg.toFixed(1)}ms</span> · <span style="color:${c(PF.mx,20,40)}">สูงสุด ${PF.mx.toFixed(0)}ms</span> · <span style="color:${c(PF.lg,0,2)}">สะดุด ${PF.lg}</span>\n`+
  `<span style="color:${rtt==null?'#9aa6c8':c(rtt,120,300)}">ping ${rtt==null?'—':rtt+'ms'}</span> · ผู้เล่น ${others.size+(me?1:0)} · มอน ${mn} · เอฟเฟกต์ ${fxs.length} · ภาพ ${Math.round(DRS*100)}% ${['ต่ำ','กลาง','สูง'][GFX]||''}${CROWD?' คนเยอะ':''}${mem!=null?` · ${mem}MB`:''}`;
 PF.fr=PF.ms=PF.mx=PF.lg=0;PF.t0=t}
setInterval(perfTick,1000);
"""
rep("function draw(){try{draw0()}catch(e){",PERF_JS+"function draw(){const pt0=PERF?performance.now():0;try{draw0()}catch(e){")
rep("main.filter='none'}catch(_){}}g=main;requestAnimationFrame(draw)}","main.filter='none'}catch(_){}}g=main;if(PERF)perfFrame(performance.now()-pt0);requestAnimationFrame(draw)}")
# toggle lives under the owner tool tabs
rep("""return`<div class="crTabs">${tabs.map(([k,t])=>`<button data-gmtab="${k}" class="${gmTab===k?'on':''}">${t}</button>`).join('')}</div>`}""",
    """return`<div class="crTabs">${tabs.map(([k,t])=>`<button data-gmtab="${k}" class="${gmTab===k?'on':''}">${t}</button>`).join('')}</div><button data-gmperf="1" style="width:100%;margin:2px 0 8px">📊 แถบวัดผล (เห็นเฉพาะคุณ): <b>${PERF?'เปิด':'ปิด'}</b></button>`}""")
rep("const GMCK=['gmtab',","const GMCK=['gmperf','gmtab',")
rep("if(d.gmtab){gmTab=d.gmtab;gmUI2();return true}","if(d.gmperf){PERF=!PERF;try{localStorage.setItem('lumina-perf',PERF?'1':'0')}catch(e){}perfTick();if(gmTab==='mod')modUI();else gmUI2();return true}\n if(d.gmtab){gmTab=d.gmtab;gmUI2();return true}")

rep("const VER='0.8.36',NEWSD='4 ธ.ค.',NEWSN=1;","const VER='0.8.37',NEWSD='4 ธ.ค.',NEWSN=1;")
NEWS=["📊 เจ้าของเกม: แถบวัดผล FPS · เวลาวาดต่อเฟรม · ping · จำนวนผู้เล่น/มอน/เอฟเฟกต์ (เปิดในเมนูเจ้าของเกม เห็นเฉพาะเจ้าของ)"]
i=s.index("NEWS=[");j=s.index("'];",i)
s=s[:j]+"','"+"','".join(NEWS)+s[j:]
open(P+'index.html','w').write(s);print('ok')
