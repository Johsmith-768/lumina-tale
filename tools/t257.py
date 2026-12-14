import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':360,'height':780},device_scale_factor=2,locale='th-TH')
    await ctx.add_init_script(path='/tmp/fake3.js')
    A=await ctx.new_page();errs=[];A.on('pageerror',lambda e:errs.append(str(e)))
    await A.goto('http://localhost:8765/start.html');await A.wait_for_timeout(3000)
    await A.click('#sxTitle .sxNews');await A.wait_for_timeout(400)
    r=await A.evaluate("()=>[!!document.getElementById('newsAll'),!document.getElementById('sxTitle').hidden,document.querySelectorAll('#newsAll li').length,document.querySelector('#newsAll li').textContent.slice(0,30)]")
    print('news tap -> history, still on title:',r)
    await A.evaluate("()=>document.getElementById('newsAll').remove()")
    await A.click('#sxTitle .sxTap span',force=True);await A.wait_for_timeout(800)
    print('tap start -> title hidden:',await A.evaluate("()=>document.getElementById('sxTitle').hidden"))
    print(errs[:3]);await b.close()
asyncio.run(main())
