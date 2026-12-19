exec(open('/home/claude/work/perf/perf.py').read().split('async def main()')[0])
from PIL import Image
async def shot(b,url,out,gfx=2):
  errs=[];globals()['U']='http://localhost:8765/'+url
  ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=3,is_mobile=True,has_touch=True)
  await ctx.add_init_script(HOOK);await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script(f"try{{localStorage.setItem('lumina-gfx','{gfx}')}}catch(e){{}}")
  A=await page2(ctx,errs,'A',sv('Alice','rg',100,'roomZ',[],1000,jlv=50))
  await A.evaluate('window.__crowd=1');await A.evaluate(CROWD,[spec('gear',8),False]);await A.wait_for_timeout(2500)
  await A.screenshot(path=out);await ctx.close();print(out,errs)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    await shot(b,'dbg.html','/tmp/vx/c_now.png');await shot(b,'v_both.html','/tmp/vx/c_new.png')
    await b.close()
asyncio.run(main())
