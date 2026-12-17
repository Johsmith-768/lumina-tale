exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.8.15: every remaining map's monsters drawn through the sprite path in game (+ minis, minions, bosses)
MAPS=[('dungeon',[11,12,13,14,37]),('cathedral',[41,42,43,44,45,46,47,48,55]),('icecastle',[15,16,17,18,19,20,38]),('volcano',[21,22,23,24,25,26,39,40]),('starfall',[28,29,30,31,32,33,57]),('abyss',[49,50,51,52,53,54,56])]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script("try{localStorage.setItem('lumina-gfx','2')}catch(e){}");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','kn',99,'roomX',[],1000,jlv=50))
    await A.evaluate("()=>{__g.me.gm=1;__g.me.god=1}")
    for mp,ids in MAPS:
      await A.evaluate("m=>__g.warp(m,1200,1200)",mp);await A.wait_for_timeout(2500)
      ok=await A.evaluate("()=>__g.MAP.id")
      await A.evaluate("""ids=>{const m=__g.me;m.x=1200;m.y=1330;m.tx=m.x;m.ty=m.y;for(const k of[...__g.mobs.keys()])__g.mobs.delete(k);
        ids.forEach((t,i)=>{const o=__g.spawnMob(t,1080+(i%4)*80,1120+Math.floor(i/4)*110,-2);o.wt=1e12;o.ag=0})}""",ids)
      await A.wait_for_timeout(1700);await A.screenshot(path=f'/tmp/vx/g_{mp}.png')
      await A.evaluate("()=>{for(const m of __g.mobs.values()){__g.basic(m);break}}");await A.wait_for_timeout(600)
      print(mp,ok,'mobs',len(await A.evaluate("()=>[...__g.mobs.keys()]")),'errs so far',len(errs))
    print('ERR',errs[:5]);assert not errs;await b.close()
asyncio.run(main())
