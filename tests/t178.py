exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.8.13: Nilwan Forest mobs drawn through the sprite path in game
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=3);await ctx.add_init_script("try{localStorage.setItem('lumina-gfx','2')}catch(e){}");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','rg',60,'roomF',[],1000,jlv=40))
    await A.evaluate("()=>__g.warp('forest',1200,1200)");await A.wait_for_timeout(3000)
    print('map',await A.evaluate("()=>__g.MAP.id"))
    await A.evaluate("""()=>{const m=__g.me;m.x=1200;m.y=1250;m.tx=m.x;m.ty=m.y;for(const k of[...__g.mobs.keys()])__g.mobs.delete(k);
      [5,6,7].forEach((t,i)=>{const o=__g.spawnMob(t,1120+i*80,1170,-2);o.wt=1e12});const e=__g.spawnMob(7,1200,1330,-2);e.ex=1;e.wt=1e12}""")
    await A.wait_for_timeout(3500);await A.screenshot(path='/tmp/vx/g_forest.png')
    print('mobs',await A.evaluate("()=>[...__g.mobs.values()].map(m=>m.t)"))
    for i in range(4):
      await A.evaluate("()=>{for(const m of __g.mobs.values()){__g.basic(m);break}}");await A.wait_for_timeout(500)
    print('ERR',errs);await b.close()
asyncio.run(main())
