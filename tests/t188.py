exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.8.28: frame survives draw errors; dark-map hole with NaN position; wings off -> character drawn
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':700});await ctx.add_init_script(path='/tmp/fake3.js')
    inv=[{'u':'w1','id':'wprism','q':1,'r':0,'c':[]}]
    A=await page2(ctx,errs,'A',sv('Alice','as',99,'roomT8',inv,1000,jlv=50))
    B=await page2(ctx,errs,'B',sv('Bob','kn',99,'roomT8',[],1000,jlv=50),slot=1)
    await A.wait_for_timeout(1500)
    # warp both into the dark map without coordinates (positions NaN for a moment) — used to throw in darkness()
    await B.evaluate("()=>__g.warp('dungeon')");await A.evaluate("()=>__g.warp('dungeon',1200,2000)");await A.wait_for_timeout(3000)
    await B.evaluate("()=>{__g.me.x=1260;__g.me.y=2000}");await A.wait_for_timeout(1500)
    sig=lambda P:P.evaluate("()=>{const c=document.querySelector('canvas');return c.toDataURL().length}")
    a1=await sig(A);await A.wait_for_timeout(700);a2=await sig(A);print('A frame changes',a1!=a2);assert a1!=a2
    el=await A.evaluate("()=>localStorage.getItem('lumina-errlog')");print('errlog',(el or '')[:200])
    # forced object error: corrupt an other player's data so its draw throws, the rest must still draw
    await A.evaluate("()=>{for(const o of __g.others.values()){const P=o.p;o.p=new Proxy(P,{get(t,k){if(k==='c')throw new Error('boom-test');return t[k]}})}}")
    await A.wait_for_timeout(800);b1=await sig(A);await A.wait_for_timeout(700);b2=await sig(A);print('A still animating after forced error',b1!=b2);assert b1!=b2
    el=await A.evaluate("()=>localStorage.getItem('lumina-errlog')");print('errlog',(el or '')[:240]);assert 'boom-test' in (el or '')
    print('page errors',[e for e in errs if 'boom-test' not in e][:3]);assert not [e for e in errs if 'boom-test' not in e]
    await A.screenshot(path='/tmp/vx/t188.png')
    await b.close();print('PASS t188')
asyncio.run(main())
