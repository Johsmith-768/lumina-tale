# v0.9.933 GM buttons for อสนีกาฬ
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('x','sw',70,'main',[],100))
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    E=lambda s:A.evaluate("s=>__g['(('+s+'))']",s)
    await E("(me.gm=1,GX.lt='map',me.god=0,me.x=TOWN.x,me.y=TOWN.y+120,me.tx=me.x,me.ty=me.y,gmUI(),0)")
    chk(await A.locator('[data-gma=ahgo]').count()==1,'GM section shown')
    chk(await E("![...document.querySelectorAll('#gmMb option')].some(o=>+o.value===AHT)"),'hunter not in spawn list')
    await A.click('[data-gma=ahgo]');chk(await E("AH.s===0"),'blocked in town')
    await A.click('[data-gma=ahgf]');chk(await E("AH.gf===1"),'force guardian on')
    await E("(me.ah={cd:Date.now()+9e6,gd:new Date().toDateString()},0)");await A.click('[data-gma=ahrs]')
    chk(await E("me.ah.cd===0&&me.ah.gd===''"),'reset cooldown')
    await E("(closeDlg(),me.x=TOWN.x+700,me.y=TOWN.y,me.tx=me.x,me.ty=me.y,gmUI(),0)")
    await A.click('[data-gma=ahgo]');chk(await E("AH.s===1"),'warning started')
    await A.wait_for_timeout(3400);chk(await E("AH.s===2&&mobs.has(AHID)"),'hunt after 3 s')
    await E("gmUI()");await A.click('[data-gma=ahst]');chk(await E("AH.s===0&&!mobs.has(AHID)"),'stop hunt')
    chk(len(errs)==0,'no page errors %s'%errs[:2])
    print(f'{ok}/{n}');await b.close()
asyncio.run(m())
