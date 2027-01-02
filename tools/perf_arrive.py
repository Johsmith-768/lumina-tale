# arriving in the town from another map: what the first 5 s after the cover are spent on (CPU profile, 4x slower)
import sys;sys.path.insert(0,'/tmp')
import h
from h import *
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for pg in sys.argv[2].split(','):
     for stay in [int(x) for x in sys.argv[1].split(',')]:
      h.U=f'http://localhost:8765/{pg}.html';e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=float(sys.argv[3]) if len(sys.argv)>3 else 3,locale='th-TH',has_touch=True,is_mobile=True);await ctx.add_init_script("window.__noent=0;localStorage.setItem('lumina-gfx','2')")
      A=await page(ctx,e,'A',sv('m','kn',99,'main',[],3000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':4})
      await E("(me.tut=9,me.god=1,me.cn={tw:1,tv:1},0)");await E("(MAP=MAP,warp('desert',1500,1950),0)");await A.wait_for_timeout(4000+stay*1000)
      made=await E("NPC.reduce((a,n)=>a+Object.keys((npcSprite(n).fr)||{}).length,0)")
      await c.send('Profiler.enable');await c.send('Profiler.setSamplingInterval',{'interval':500})
      await E("(window.AR={F:[],P:[],t:0},(()=>{let l=0;const f=t=>{const a=performance.now();if(AR.on){AR.F.push([Math.round(a-l),OWN[0]|0])}l=a;AR.i=requestAnimationFrame(f)};requestAnimationFrame(f);const e0=entEnd;entEnd=function(){e0();if(!AR.on&&MAP.id==='field'){AR.on=1;AR.t=performance.now()}}})(),0)")
      await E("(warp('field',1600,1830),0)");
      for _ in range(300):
        await A.wait_for_timeout(50)
        if await A.evaluate("()=>AR.on"):break
      R=[]
      for win in(0,1):
        if win:await A.wait_for_timeout(12000)
        await A.evaluate("()=>{AR.F.length=0}");await c.send('Profiler.start');await A.wait_for_timeout(5000);pr=(await c.send('Profiler.stop'))['profile'];F=await A.evaluate("()=>AR.F.slice()")
        N={n['id']:n for n in pr['nodes']};par={}
        for n in pr['nodes']:
          for ch in n.get('children',[]):par[ch]=n['id']
        T={}
        for s,d in zip(pr['samples'],pr['timeDeltas']):
          seen=set();i=s
          while i:
            f=N[i]['callFrame']['functionName'] or '?%d'%N[i]['callFrame']['columnNumber']
            if f not in seen:seen.add(f);T[f]=T.get(f,0)+d/1000
            i=par.get(i)
        R.append((T,len(F),sorted(x[1] for x in F)));print(f'== {pg} stay {stay}s window {win}: frames {len(F)} own work middle {R[-1][2][len(F)//2]} most {R[-1][2][-6:]} over 24ms {sum(x[1]>24 for x in F)}',e[:1])
      a,b2=R;D={k:v/a[1]-b2[0].get(k,0)/b2[1] for k,v in a[0].items()};print('   more per frame than later (ms):',', '.join(f'{k} {v:.2f}' for k,v in sorted(D.items(),key=lambda x:-x[1])[:44] if k not in('(root)','(program)')));await ctx.close()
    await b.close()
asyncio.run(main())
