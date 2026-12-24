# v0.9.924 ambience: ambOver cost, settings toggles (ambience, screen shake), view mode on/off, night fireflies, screenshots.
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=0;bad=0
def chk(n,c):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print(('PASS ' if c else 'FAIL ')+n)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('ชมวิว','sw',60,'main',[],100))
    E=lambda e:A.evaluate("e=>__g['('+e+')']",e)
    chk('VER 0.9.924+',await E("VER>='0.9.924'"))
    await A.evaluate("()=>{window.__duskT=0;const m=__g.me;m.x=1500;m.y=1330;m.tx=m.x;m.ty=m.y}");await A.wait_for_timeout(1500)
    ms=await E("(()=>{const t0=performance.now();for(let i=0;i<100;i++)ambOver(t0+i*16);return (performance.now()-t0)/100})()");print('ambOver ms',ms)
    chk('ambience cost < 1 ms per frame',ms<1)
    await A.screenshot(path='/tmp/t287a.png')
    await A.evaluate("()=>{window.__duskT=1}");await A.wait_for_timeout(1200);await A.screenshot(path='/tmp/t287b.png')
    msn=await E("(()=>{const t0=performance.now();for(let i=0;i<100;i++)ambOver(t0+i*16);return (performance.now()-t0)/100})()");print('night ms',msn);chk('night (fireflies) cost < 1.5 ms',msn<1.5)
    await A.evaluate("()=>{window.__duskT=0}")
    await E("(wS='gfx',soundUI(),0)");await A.wait_for_timeout(300)
    await A.click('[data-amb="0"]');await A.wait_for_timeout(200);await A.click('[data-shk="0"]');await A.wait_for_timeout(200)
    st=await A.evaluate("localStorage.getItem('lumina-amb')");print(st)
    chk('settings save ambience off + shake off',await E("!AMB.on&&!AMB.shk") and '"on":false' in (st or ''))
    await E("(shake=10,0)");await A.wait_for_timeout(200);chk('no shake when off',await E("shake")==0)
    await A.click('[data-amb="1"]');await A.click('[data-shk="1"]');await E("(closeDlg(),0)")
    await A.evaluate("()=>{document.querySelector('[data-act=\"view\"]').click()}");await A.wait_for_timeout(700)
    chk('view mode hides the HUD',await A.evaluate("document.body.classList.contains('vmode')&&getComputedStyle(document.getElementById('hud')).visibility==='hidden'"))
    await A.screenshot(path='/tmp/t287c.png')
    await A.mouse.click(200,400);await A.wait_for_timeout(300)
    chk('tap returns',await A.evaluate("!document.body.classList.contains('vmode')"))
    await A.evaluate("()=>{window.__cvOn=true;__g.warp('desert',1200,1400)}");await A.wait_for_timeout(3000);await A.screenshot(path='/tmp/t287d.png')
    chk('no page errors '+str(errs[:2]),not errs)
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
