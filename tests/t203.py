exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.9.11 auto frame pacing: slow device → steady 30 fps cap; fast device stays uncapped; settings buttons
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--disable-gpu-vsync']);errs=[]
    res={}
    for thr in (1,6):
      ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1 if thr==1 else 3);await ctx.add_init_script(path='/tmp/fake3.js')
      await ctx.add_init_script("window.__fpaT=1;try{localStorage.setItem('lumina-gfx','2');localStorage.removeItem('lumina-fps')}catch(e){}")
      A=await page2(ctx,errs,'T'+str(thr),sv('Alice','rk',99,'roomFA'+str(thr),[],1000,jlv=50))
      cdp=await ctx.new_cdp_session(A);await cdp.send('Emulation.setCPUThrottlingRate',{'rate':thr})
      await A.wait_for_timeout(28000)
      r=await A.evaluate("()=>[__g.FPSC,__g.FPA.cap]");res[thr]=r;print('throttle',thr,'cap',r)
      if thr==6:
        # settings: force full → uncapped; then 30 → capped
        await A.evaluate("()=>{document.querySelector('[data-act=menu]').click();const b=document.querySelector('[data-act=sound]')||document.querySelector('[data-act=set]');if(b)b.click()}");await A.wait_for_timeout(500)
        btn=await A.evaluate("()=>[...document.querySelectorAll('[data-fpsc]')].map(e=>e.dataset.fpsc+(e.classList.contains('sel')?'*':''))");print('buttons',btn)
        await A.evaluate("()=>document.querySelector('[data-fpsc=\"60\"]').click()");await A.wait_for_timeout(300)
        r2=await A.evaluate("()=>[__g.FPSC,localStorage.getItem('lumina-fps')]");print('after full',r2)
        await A.evaluate("()=>document.querySelector('[data-fpsc=\"30\"]').click()");await A.wait_for_timeout(300)
        r3=await A.evaluate("()=>[__g.FPSC,localStorage.getItem('lumina-fps')]");print('after 30',r3)
        assert btn and btn[0]=='auto*' and r2==[0,'60'] and r3==[1,'30'], (btn,r2,r3)
      await ctx.close()
    print('errs',errs[:2]);assert not errs
    assert res[6][0]==1,'throttled device should cap';print('fast device cap (sandbox, informational):',res[1]);print('PASS t203')
    await b.close()
asyncio.run(main())
