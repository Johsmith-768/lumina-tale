exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.8.14: Suriya Desert mobs in game (+ candle ghost keeps old wisp art, mini sandworm uses new worm)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=3);await ctx.add_init_script("try{localStorage.setItem('lumina-gfx','2')}catch(e){}");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','ar',60,'roomD',[],1000,jlv=40))
    await A.evaluate("()=>__g.warp('desert',1200,1200)");await A.wait_for_timeout(3000)
    info=await A.evaluate("()=>{const M=__g.MT;return{ghost:M.findIndex(x=>x.d==='wisp'&&x.hue),mini:M.findIndex(x=>x.d==='worm'&&x.mini),w:M[10].d,dv:M[10].dv}}")
    print('map',await A.evaluate("()=>__g.MAP.id"),info)
    ids=[8,9,10,info['ghost']]+([info['mini']] if info['mini']>=0 else [])
    await A.evaluate("""ids=>{const m=__g.me;m.x=1200;m.y=1290;m.tx=m.x;m.ty=m.y;for(const k of[...__g.mobs.keys()])__g.mobs.delete(k);
      ids.forEach((t,i)=>{const o=__g.spawnMob(t,1070+i*62,i%2?1200:1170,-2);o.wt=1e12});const e=__g.spawnMob(8,1150,1360,-2);e.ex=1;e.wt=1e12}""",ids)
    await A.wait_for_timeout(3500);await A.screenshot(path='/tmp/vx/g_desert.png')
    print('mobs',await A.evaluate("()=>[...__g.mobs.values()].map(m=>m.t)"))
    for i in range(4):
      await A.evaluate("()=>{for(const m of __g.mobs.values()){__g.basic(m);break}}");await A.wait_for_timeout(500)
    assert info['w']=='wisp' and info['dv']=='swisp'
    print('ERR',errs);await b.close()
asyncio.run(main())
