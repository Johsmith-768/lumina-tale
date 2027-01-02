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
    A=await page2(ctx,errs,'A',sv('Johstar','kn',90,'roomGT',[],1000,jlv=50))
    await A.wait_for_timeout(1500);E=A.evaluate
    await E("()=>{__g.me.gm=1;__g.me.tut=0;window.__nyForce=0;localStorage.setItem('lumina-nyprev','0');__g.GX.lt='it';__g.GX.ic='skin';__g.GX.il=99;__g.gmUI()}");await A.wait_for_timeout(300)
    n=await E("()=>document.querySelectorAll('[data-gxit^=sk_]').length");ck(n==await E("()=>Object.keys(__g.IT).filter(i=>__g.IT[i].sl==='skin'&&/^sk_/.test(i)).length"),'all skins listed automatically')
    await E("()=>{__g.GX.lt='st';__g.gmUI()}");el=await A.query_selector('[data-gma=nyprev]');await el.scroll_into_view_if_needed();await A.wait_for_timeout(200)
    bb=await el.bounding_box();await A.screenshot(path='/tmp/skn/gm28.png',clip={'x':0,'y':max(0,bb['y']-150),'width':390,'height':300})
    await A.click('[data-gma=nyprev]');await A.wait_for_timeout(200)
    r=await E("()=>[window.__nyForce,localStorage.getItem('lumina-nyprev')]");ck(r==[1,'1'],'New Year preview on for this device')
    await A.click('[data-gma=gmi_nyfw]');await A.wait_for_timeout(150)
    r=await E("()=>__g.invCount('nyfw')");ck(r==20,'firecrackers x20')
    await A.click('[data-gma=sqj_5]');await A.wait_for_timeout(150)
    r=await E("()=>[__g.sqS().c,__g.sqS().s]");ck(r==[5,0],'jump to chapter 5')
    await A.click('[data-gma=nyprev]');await A.wait_for_timeout(150)
    r=await E("()=>[window.__nyForce,localStorage.getItem('lumina-nyprev')]");ck(r==[0,'0'],'preview off')
    r=await E("()=>__g.SQC.slice(1).map(c=>c.rw.exp)");print(r);ck(r==[600,4500,8000,20000,70000,600000,1250000,7000000],'story EXP rebalanced')
    print('errs',errs[:3]);ck(not errs,'no errors');await b.close()
  print(f'{len(ok)} pass {len(bad)} fail');sys.exit(1 if bad else 0)
asyncio.run(main())
