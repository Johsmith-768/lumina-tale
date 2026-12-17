exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.8.16: new mage/knight skill effects — every skill on a bright and a dark map, high and low graphics, no errors
SK=['fb','cb','lb','nb','fball','ts','sg','ms','lov','jt','crk','sxp','bash','prov','mag','end','thq','pierce','bb','ib','hsp']
FXK={'mag':'mb','end':'b_end','thq':'b_thq'};SELF={'mb','b_end','b_thq','ib'};AOE={'bb','nb','ts','sg','ms','lov','crk','sxp'}
async def run(b,gfx,errs):
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(f"try{{localStorage.setItem('lumina-gfx','{gfx}')}}catch(e){{}}");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','rk',99,'roomV'+str(gfx),[],1000,jlv=50));await A.evaluate("()=>{__g.me.gm=1;__g.me.god=1}")
    dark=await A.evaluate("()=>Object.entries(__g.MAPS).filter(([k,m])=>m.dark).map(([k])=>k)")
    for mp in ['field',(dark or ['dungeon'])[0]]:
        await A.evaluate("m=>__g.warp(m,1200,1200)",mp);await A.wait_for_timeout(1800)
        mx=0
        for k in SK:
            k2=FXK.get(k,k)
            await A.evaluate("""([k,self,aoe])=>{const me=__g.me;if(self)__g.pushFx(k,me.x,me.y,0,0,0,10);else if(aoe)__g.pushFx(k,0,0,me.x+140,me.y-20,0,10);else __g.pushFx(k,me.x,me.y-28,me.x+140,me.y-20,120,10)}""",[k2,k2 in SELF,k2 in AOE])
            await A.wait_for_timeout(260);mx=max(mx,await A.evaluate("()=>__g.fxs.filter(e=>e.k==='vfx').length"))
        await A.wait_for_timeout(2600)
        left=await A.evaluate("()=>__g.fxs.filter(e=>e.k==='vfx').length")
        print('gfx',gfx,mp,'peak vfx',mx,'left',left,'errs',len(errs))
        assert mx>5
    await ctx.close()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for gfx in (2,0):await run(b,gfx,errs)
    print('ERR',errs[:5]);assert not errs;await b.close()
asyncio.run(main())
