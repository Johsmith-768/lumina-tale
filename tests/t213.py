import asyncio,sys
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Johstar','kn',90,'roomGMS',[],1000,jlv=50))
    await A.wait_for_timeout(2000)
    await A.evaluate("()=>{__g.me.gm=1;__g.GX.lt='it';__g.GX.ic='skin';__g.GX.il=99;__g.gmUI()}");await A.wait_for_timeout(400)
    n=await A.evaluate("()=>document.querySelectorAll('[data-gxit^=sk_]').length");ck(n==19,'all skin spawn buttons in GM panel (incl. Dawnlight)')
    el=await A.query_selector('[data-gxit=sk_sol]');await el.scroll_into_view_if_needed();await A.wait_for_timeout(200)
    bb=await el.bounding_box();await A.screenshot(path='/tmp/skn/gm.png',clip={'x':0,'y':max(0,bb['y']-120),'width':390,'height':230})
    for k in ['sk_sol','sk_dragon','sk_seraph']:await A.click(f'[data-gxit={k}]');await A.click('[data-gma=it]');await A.wait_for_timeout(200)
    r=await A.evaluate("()=>['sk_sol','sk_dragon','sk_seraph'].map(id=>__g.invCount(id))");ck(r==[1,1,1],'spawned all three')
    r=await A.evaluate("()=>{__g.me.gm=0;__g.gmUI();return document.querySelectorAll('[data-gxit^=sk_]').length}")
    print('errs',errs[:3]);ck(not errs,'no errors');await b.close()
  print(f'{len(ok)} pass {len(bad)} fail');sys.exit(1 if bad else 0)
asyncio.run(main())
