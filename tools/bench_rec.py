"""Does the smoothness log itself cost anything? Walking on the desert, log off / on in turn, slower processor. python3 tools/bench_rec.py PAGE"""
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/%s.html'%sys.argv[1];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,[],'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=1,warp('desert',1500,1650),0)");await A.wait_for_timeout(8000);await E("(()=>{let i=0;setInterval(()=>{i++;me.tx=1500+Math.cos(i/3)*200;me.ty=1650+Math.sin(i/3)*200},500);return 0})()")
    c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':4});await c.send('Performance.enable')
    async def M():return {x['name']:x['value'] for x in(await c.send('Performance.getMetrics'))['metrics']}
    for k in range(6):
      await E("(%s,0)"%('smoStart()' if k%2 else 'smoStop()'));await A.wait_for_timeout(1000);a=await M();await A.wait_for_timeout(6000);z=await M();print(sys.argv[1],'log','on ' if k%2 else 'off',' '.join(f"{n}={(z[n]-a[n])/6*1000:.0f}ms/s" for n in('ScriptDuration','LayoutDuration','RecalcStyleDuration','TaskDuration')))
    await b.close()
asyncio.run(m())
