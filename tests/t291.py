# v0.9.930 peak: preview PKM.PV built on first frame, unbaked tiles drawn from it (no flat green), stamps cached
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2.75);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('x','sw',30,'main',[],100))
    await A.evaluate("__g.warp('peak',900,1300)")
    await A.evaluate("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    chk(await A.evaluate("__g['(!!PKM.PV&&PKM.PV.width>100)']"),'preview built')
    await A.screenshot(path='/tmp/t291_first.png')
    # count flat-green pixels in first frame
    g=await A.evaluate("""(()=>{const c=document.querySelector('canvas');const x=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let f=0,t=0;for(let i=0;i<x.length;i+=40){t++;if(x[i]==124&&x[i+1]==192&&x[i+2]==100)f++}return f/t})()""")
    chk(g<0.02,'flat green share %.3f'%g)
    t=await A.evaluate("__g['((()=>{const a=performance.now();PKM.T.clear();for(let i=0;i<4;i++)PKG(0);return (performance.now()-a)/4})())']")
    chk(t<60,'tile bake ms %.1f'%t)
    chk(len(errs)==0,'no page errors %s'%errs[:2])
    print(f'{ok}/{n}');await b.close()
asyncio.run(m())
