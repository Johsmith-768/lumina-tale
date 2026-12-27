"""Work of the graphics process (a software graphics chip stands in), per page and variant: python3 tools/bench_gpu.py PAGE[:JS to run first] ...
JS runs inside the game (closure names). Prints graphics-process ms per second, longest tasks, frames per second."""
import asyncio,sys,collections
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
async def one(p,spec):
  pg,_,js=spec.partition(':');b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-gpu-rasterization','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);h.U='http://localhost:8765/%s.html'%pg;e=[]
  ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=1);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
  P=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:P.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=1,warp('desert',1500,1650),0)");await P.wait_for_timeout(9000)
  if js:await E('(()=>{'+js+';return 0})()');await P.wait_for_timeout(500)
  await P.evaluate("()=>{window.FR_=0;const f=()=>{FR_++;requestAnimationFrame(f)};f()}")
  c=await b.new_browser_cdp_session();ev=[];done=asyncio.Event();c.on('Tracing.dataCollected',lambda d:ev.extend(d['value']));c.on('Tracing.tracingComplete',lambda d:done.set())
  await c.send('Tracing.start',{'transferMode':'ReportEvents','traceConfig':{'includedCategories':['gpu','toplevel','disabled-by-default-gpu.service','__metadata']}});f0=await P.evaluate("()=>FR_");await P.wait_for_timeout(8000);f1=await P.evaluate("()=>FR_");await c.send('Tracing.end');await done.wait()
  gp={x['pid'] for x in ev if x.get('name')=='process_name' and 'GPU' in x['args'].get('name','')};T=[x['dur']/1000 for x in ev if x.get('ph')=='X' and x['pid'] in gp and x.get('dur') and x['name'] in('GPUTask','Scheduler::RunNextTask','CommandBuffer::Flush','ThreadControllerImpl::RunTask')]
  N=collections.defaultdict(float)
  for x in ev:
    if x.get('ph')=='X' and x['pid'] in gp and x.get('dur'):N[x['name']]+=x['dur']/8000
  T.sort();print(f"{spec[:70]:70s} fps {(f1-f0)/8:5.1f} | "+' '.join(f'{k[:26]}={v:.0f}' for k,v in sorted(N.items(),key=lambda q:-q[1])[:5]),'| over 30ms',sum(t>30 for t in T),e[:1]);await b.close()
async def m():
  async with async_playwright() as p:
    for s in sys.argv[1:]:
      try:await one(p,s)
      except Exception as x:print(s,'ERR',str(x)[:200])
asyncio.run(m())
