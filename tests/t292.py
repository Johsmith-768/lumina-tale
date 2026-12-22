# v0.9.931 solo/online messages: OFFH title + details reason by host, lbOff text, help line
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('x','sw',30,'main',[],100))
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    o=await A.evaluate("__g['(OFFH)']")
    chk(('โหมดเล่นคนเดียว' in o or 'Solo mode' in o) and '<details' in o,'OFFH title + details')
    chk(('เฉพาะเจ้าของลิงก์' in o or 'only the link owner' in o) and 'johsmith-768.github.io/lumina-tale' in o,'non-GitHub host -> Claude reason + public link')
    chk(await A.evaluate("__g['(ISPUB)']")==False,'ISPUB false on localhost')
    t=await A.evaluate("document.getElementById('lbOff').textContent")
    chk(('โหมดเล่นคนเดียว' in t or 'Solo mode' in t) and 'tap for details' in t,'lbOff text '+t)
    h=await A.evaluate("document.getElementById('sxHelp').textContent")
    chk('Claude' not in h and 'johsmith-768.github.io/lumina-tale' in h,'help line updated')
    chk(len(errs)==0,'no page errors %s'%errs[:2])
    print(f'{ok}/{n}');await b.close()
asyncio.run(m())
