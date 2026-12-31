# opening the game in the field on a slowed CPU: which drawing takes the time in the first 30 s
import sys,os;sys.path.insert(0,'/tmp')
import h
from h import *
CLS=os.environ.get('C','gx')
async def one(p,name,thr=3):
  h.U='http://localhost:8765/'+name
  b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,locale='th-TH')
  await ctx.add_init_script("Object.defineProperty(navigator,'deviceMemory',{get:()=>8})")
  A=await ctx.new_page();await A.add_init_script('Object.defineProperty(window,"__noent",{get:()=>0,set(){}})');A.on('pageerror',lambda x:e.append(str(x)[:200]))
  d=sv('t',CLS,120,'main',[],1000,50)
  await A.add_init_script("localStorage.setItem('lumina-online-v2',"+json.dumps(d)+");")
  await A.goto(h.U);await A.wait_for_timeout(1500);await A.click('#sxTitle');await A.click('#bEnter');await A.click('[data-sx=lcode]');await A.fill('#lbCode','main')
  await A.evaluate("()=>{window.__L=[];window.__D=0;window.__t0=performance.now()}")
  r=await A.evaluate("""s=>{__g[s];return window.__err}""","""((()=>{try{const W=[];const wrap=(n,f)=>function(...a){const t=performance.now();W.push(0);let r;try{r=f.apply(this,a)}finally{const d=performance.now()-t,c=W.pop();if(W.length)W[W.length-1]+=d;const s=d-c;if(s>5)window.__L.push([Math.round(t),n,String(a[0]&&(a[0].n||a[0].k)||a[0]).slice(0,16)+(typeof a[1]==='number'?a[1]:''),Math.round(s),ENT.on]);}return r};
   propSprite=wrap('prop',propSprite);mobSprite=wrap('mob',mobSprite);bigStep=wrap('step',bigStep);npcFrame=wrap('npc',npcFrame);tsBake=wrap('ts',tsBake);pcFrame=wrap('pc',pcFrame);propWarm=wrap('warm',propWarm);hRend=wrap('pose',hRend);cv2C=wrap('cv2C',cv2C);
   for(const n of ['emiPass','atmo','darkness','label','npcTag','drawNpc','drawDeco','drawMob','updHud','genWorld','setMap','bWarmTick','pahNow','glyWarm'])try{const f=eval(n);eval(n+'=wrap(n,f)')}catch(x){}
   const e0=entEnd;entEnd=function(){window.__E=[PW.q.length,BWQ.filter(j=>j[0]!=='b').map(j=>j[0]).join(''),ENT.need,PWQ.length,Math.round(performance.now()-ENT.t0)];return e0()};const d0=draw;draw=function(){const t=performance.now();W.push(0);try{return d0.apply(this,arguments)}finally{const c=W.pop(),d=performance.now()-t;if(d>60)window.__L.push([Math.round(t),'DRAW-rest','',Math.round(d-c),ENT.on]);}}}catch(e){window.__err=String(e.stack)}})())""")
  print(name,'instr',r)
  cdp=await ctx.new_cdp_session(A);await cdp.send('Emulation.setCPUThrottlingRate',{'rate':thr})
  await A.evaluate("()=>{window.__F=[];window.__L.length=0;window.__t1=0;let l=performance.now();const f=()=>{const n=performance.now();if(!window.__t1&&document.querySelector('#start').hidden)window.__t1=n;if(window.__t1)window.__F.push([Math.round(n-window.__t1),Math.round(n-l),__g['ENT.on']]);l=n;requestAnimationFrame(f)};requestAnimationFrame(f)}")
  await A.click('[data-sx=lcodego]');await A.wait_for_timeout(16000)
  L,F,t1=await A.evaluate("()=>[window.__L,window.__F,window.__t1]")
  vis=[x for x in F if not x[2]];print(' errs',e[:2],'cover frames',sum(1 for x in F if x[2]),'cover end',next((x[0] for x in F if not x[2] and x[0]>0),0))
  print(' worst visible',sorted(vis,key=lambda x:-x[1])[:10]);T={}
  for t,n,k,d,c in L:
    if c or t<t1:continue
    q=T.setdefault(n,[0,0,0]);q[0]+=1;q[1]+=d;q[2]=max(q[2],d)
  C={}
  for t,n,k,d,c in L:
    if c:q=C.setdefault(n,[0,0]);q[0]+=1;q[1]+=d
  print(' cover',C,'frames',[x[:2] for x in F if x[2]],'at end',await A.evaluate('()=>window.__E'))
  ce=next((x[0] for x in F if not x[2] and x[0]>0),0);G=[x[1] for x in F if not x[2] and ce<x[0]<ce+12000];print(' 12 s after cover: mean %.0f sum over 100ms %d n %d max %d'%(sum(G)/len(G),sum(g for g in G if g>100),sum(g>100 for g in G),max(G)))
  print(' visible by kind n,sum,max',dict(sorted(T.items(),key=lambda z:-z[1][1])));print(' top',[[round(t-t1),n,k,d,c] for t,n,k,d,c in sorted(L,key=lambda x:-x[3])[:22]]);await b.close()
async def m():
  async with async_playwright() as p:
    for n in sys.argv[1:]:await one(p,n)
asyncio.run(m())
