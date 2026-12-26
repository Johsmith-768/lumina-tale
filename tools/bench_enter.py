"""Slow single frames when entering maps, on a 5x slower processor: python3 tools/bench_enter.py PAGE [map:x:y ...]
Every frame's script time (draw + the timers between) after a warp; for frames over 45 ms the functions that took the time."""
import asyncio,sys,collections
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
SP=sys.argv[2:] or['forest','field:town','dungeon','field:arr','mushwood','volcano','field:arr','starfall','abyss','field:town']
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%sys.argv[1];e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2)
    await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js');A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(()=>{me.tut=9;me.god=1;window.__noent=0;window.F_=[];const d=draw0;draw0=function(){const t=performance.now();try{return d.apply(this,arguments)}finally{F_.push([+t.toFixed(1),+(performance.now()-t).toFixed(1),MAP.id,ENT.on?1:0])}};return 0})()")
    await A.wait_for_timeout(9000);c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':5});await c.send('Profiler.enable');await c.send('Profiler.setSamplingInterval',{'interval':500})
    for s in SP:
      mp,_,pos=s.partition(':');xy="MAPS['%s'].town.x,MAPS['%s'].town.y+150"%(mp,mp) if pos=='town' else "(MAPS['%s'].arrive||{x:1300}).x||1300,(MAPS['%s'].arrive||{y:1300}).y||1300"%(mp,mp)
      await E("(F_.length=0,0)");await c.send('Profiler.start');off=await A.evaluate("()=>performance.now()");await E("(warp('%s',%s),0)"%(mp,xy));await A.wait_for_timeout(6000);pr=(await c.send('Profiler.stop'))['profile'];F=await E("F_")
      F=[f for f in F if f[2]==mp];print(f"== {s}: frames {len(F)} worst under the cover {max([f[1] for f in F if f[3]] or [0])} | after it: worst {sorted([f[1] for f in F if not f[3]])[-6:]} over 50ms: {sum(f[1]>50 for f in F if not f[3])}")
      N={n['id']:n for n in pr['nodes']};par={x:n['id'] for n in pr['nodes'] for x in n.get('children',[])};T=pr['startTime'];tm=[];t=T
      for d in pr['timeDeltas']:t+=d;tm.append((t-T)/1000+off)
      for f in sorted([f for f in F if f[1]>45],key=lambda f:-f[1])[:4]:
        I=collections.Counter()
        for sid,tt in zip(pr['samples'],tm):
          if f[0]-4<=tt<=f[0]+f[1]+4:
            z=sid;fn=[]
            while z in N:fn.append(N[z]['callFrame']['functionName'] or '?');z=par.get(z)
            if 'draw' in fn or 'draw0' in fn:
              for x in set(fn):I[x]+=1
        print('    ',f[1],'ms',"(cover)" if f[3] else '',' '.join(f'{k}={v//2}' for k,v in I.most_common(20) if k not in('draw','draw0','(root)','?')))
    print(e[:2]);await b.close()
asyncio.run(m())
