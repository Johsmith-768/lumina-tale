import asyncio,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=swiftshader'])
    errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Johstar','kn',99,'roomPB',[],100,jlv=50))
    await A.wait_for_timeout(1500);E=A.evaluate
    for off in [1,0,1,0]:
      r=await E(f"""()=>{{__g.PCOFF={off};const C=['sw','kn','wz','ht','pr','as','bs','rk','wl','gx'];return __g.benchChar(C,{off})}}""")
      print('PCOFF',off,r)
    print(errs[:2]);await b.close()
asyncio.run(main())
