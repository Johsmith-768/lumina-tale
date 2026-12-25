exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.8.26: hat refine (hrf) synced + drawn; shield +9/+10 effects; no errors
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script("try{localStorage.setItem('lumina-gfx','2')}catch(e){}");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','kn',99,'roomH1',[{'u':'h1','id':'tiara','q':1,'r':10,'c':[]},{'u':'s1','id':'bshield','q':1,'r':10,'c':[]}],1000,jlv=50))
    B=await page2(ctx,errs,'B',sv('Bob','ab',99,'roomH1',[],1000,jlv=50),slot=1)
    await A.wait_for_timeout(2000)
    await A.evaluate("()=>{for(const id of ['tiara','bshield'])__g.equip(__g.me.inv.find(x=>x.id===id))}")
    r=await A.evaluate("()=>[(__g.me.inv.find(x=>x.u===__g.me.eq.head)||{}).r,shOf(__g.me)]");print('A hrf/sd',r);assert r==[10,'k10']
    await A.wait_for_timeout(1500)
    o=await B.evaluate("()=>{const o=[...__g.others.values()][0];return o&&[o.p.hrf,o.p.sd,o.p.hv]}");print('B sees',o);assert o[:2]==[10,'k10'] and str(o[2]).startswith('crown')
    # bogus value clamps
    c=await B.evaluate("()=>{const g=document.createElement('canvas').getContext('2d');return [typeof hatHalo,typeof hatSparks,typeof shSparks]}");print(c);assert c==['function']*3
    for k in range(6):
      await B.wait_for_timeout(300)
    await B.screenshot(path='/tmp/vx/t186_B.png');await A.screenshot(path='/tmp/vx/t186_A.png')
    # hat with no hv / unequipped -> 0
    await A.evaluate("()=>{__g.me.eq.head=null}");await A.wait_for_timeout(1500)
    z=await B.evaluate("()=>[...__g.others.values()][0].p.hrf");print('no hat',z);assert z==0
    print('errs',errs);assert not errs
    await b.close();print('PASS t186')
asyncio.run(main())
