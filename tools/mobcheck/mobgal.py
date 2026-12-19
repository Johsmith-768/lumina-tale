import asyncio,json,base64,os
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Gal','kn',99,'roomGL',[],1000,jlv=50));await A.wait_for_timeout(1500)
    info=await A.evaluate("()=>__g.MT.map((T,i)=>[i,T.n,T.lv,T.r||0,!!T.boss,!!T.wb])")
    os.makedirs('/tmp/mg',exist_ok=True)
    for i,n,lv,r,bo,wb in info:
      u=await A.evaluate(f"()=>__g.mobArt({i},{260 if (bo or wb) else 160})")
      if u and u.startswith('data:image/png'):open(f'/tmp/mg/{i:03d}.png','wb').write(base64.b64decode(u.split(',')[1]))
    json.dump(info,open('/tmp/mg/info.json','w'),ensure_ascii=False)
    print(len(info),errs[:2]);await b.close()
asyncio.run(main())
