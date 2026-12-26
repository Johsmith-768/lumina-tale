"""Step sizes while the peak pictures are made, 4x slower processor: python3 tools/bench_peak.py PAGE"""
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%sys.argv[1];e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=1,draw0=()=>{},0)");await A.wait_for_timeout(3000)
    c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':4})
    r=await E("(()=>{const o=[];const A=MAPS.peak.arrive;let ph='';for(let i=0;i<20000;i++){const p=!PKM.PV?'PV':!PKM.O?'O':'T'+PKM.T.size;const t=performance.now(),d=PKM.work(0,A.x,A.y);o.push([p,performance.now()-t]);if(d)break}const g={};for(const[p,t]of o)(g[p]=g[p]||[]).push(t);return Object.entries(g).map(([k,v])=>[k,v.length,Math.round(v.reduce((a,b)=>a+b,0)),Math.round(Math.max(...v)),v.map((x,i)=>[Math.round(x),i]).sort((a,b)=>b[0]-a[0]).slice(0,6).join(' | ')])})()")
    [print(*x) for x in r];print('total',sum(x[2] for x in r),'max',max(x[3] for x in r));await b.close()
asyncio.run(m())
