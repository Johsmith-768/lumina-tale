import asyncio,sys,json,collections
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
SPOT=sys.argv[2] if len(sys.argv)>2 else 'TOWN.x,TOWN.y+30'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%sys.argv[1]
    e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','kn',99,'main',[],3000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    x,y=SPOT.split(',')
    await E(f"(me.tut=9,fpWarm=()=>true,setInterval(()=>mobs.clear(),30),me.x=me.tx={x},me.y=me.ty={y},0)");await A.wait_for_timeout(16000)
    # canvas calls by caller in the object phase + state changes
    r=await E("""(async()=>{const P=CanvasRenderingContext2D.prototype,T={},K={},O={};Error.stackTraceLimit=6;let on=0,f=0;const names=Object.getOwnPropertyNames(P).filter(k=>typeof Object.getOwnPropertyDescriptor(P,k).value==='function');for(const k of names){O[k]=P[k];P[k]=function(...a){if(on){K[k]=(K[k]||0)+1;const s=(new Error).stack.split('\\n').slice(2,5).map(x=>(x.match(/at (?:Object\\.)?([\\w$.<>]+)/)||[,'?'])[1]).join('<');const q=T[s]=T[s]||{};q[k]=(q[k]||0)+1}return O[k].apply(this,a)}}
     const pf=pfm;PERF=1;pfm=function(i){if(i===1)on=1;if(i===2){on=0;f++}return pf(i)};await new Promise(r=>setTimeout(r,2500));pfm=pf;PERF=0;for(const k of names)P[k]=O[k];return[f,Object.entries(K).map(([k,v])=>[k,+(v/f).toFixed(1)]).sort((a,b)=>b[1]-a[1]),Object.entries(T).map(([k,v])=>[Object.values(v).reduce((a,b)=>a+b,0)/f,k,Object.entries(v).map(([a,b])=>a+(b/f).toFixed(1)).join(' ')]).sort((a,b)=>b[0]-a[0]).slice(0,26)]})()""")
    print(r[0],r[1]);[print('  ',round(x[0],1),x[1],'|',x[2]) for x in r[2]]
    c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':4})
    r=await E("""(async()=>{PERF=1;const pf=pfm;let t=0,L=[[],[],[],[],[]];pfm=function(i){const n=performance.now();L[i].push(n-PF.p);return pf(i)};await new Promise(r=>setTimeout(r,8000));pfm=pf;PERF=0;return L.map(a=>{a.sort((x,y)=>x-y);return[a.length,+(a[a.length>>1]||0).toFixed(2)]})})()""");print('phases x4 (logic ground objects fx ui)',r)
    await c.send('Profiler.enable');await c.send('Profiler.setSamplingInterval',{'interval':200});await c.send('Profiler.start');await A.wait_for_timeout(8000);pr=(await c.send('Profiler.stop'))['profile']
    N={n['id']:n for n in pr['nodes']};par={}
    for n in pr['nodes']:
      for q in n.get('children',[]):par[q]=n['id']
    S=collections.Counter();I=collections.Counter();tot=0
    for sid in pr['samples']:
      fn=[];k=sid
      while k in N:fn.append(N[k]['callFrame']['functionName'] or '('+str(N[k]['callFrame']['columnNumber'])+')');k=par.get(k)
      if 'draw0' not in fn:continue
      tot+=1;S[fn[0]]+=1
      for x in set(fn):I[x]+=1
    print('self',[(k,round(v*100/tot,1)) for k,v in S.most_common(24)]);print('incl',[(k,round(v*100/tot,1)) for k,v in I.most_common(60)])
    print(e[:2]);await b.close()
asyncio.run(m())
