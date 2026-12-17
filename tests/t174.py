exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','kn',90,'roomT',[{'u':'a1','id':'tsword85','q':1,'r':5,'c':[]}],1000,jlv=50))
    B=await page2(ctx,errs,'B',sv('Bob','wz',85,'roomT',[],1000,jlv=50),slot=1)
    await A.wait_for_timeout(2000)
    await A.evaluate("()=>{__g.equip(__g.me.inv.find(x=>x.u==='a1'))}")
    for P in(A,B):await P.evaluate("()=>__g.warp('arena',250,1000)")
    await A.wait_for_timeout(4000)
    print('maps',await A.evaluate("()=>[__g.MAP.id,__g.others.size]"),await B.evaluate("()=>[__g.MAP.id,__g.others.size]"))
    # B stands in safe camp; A in zone: no proxies
    await A.evaluate("()=>{const m=__g.me;m.x=900;m.y=1000;m.tx=m.x;m.ty=m.y}");await B.evaluate("()=>{const m=__g.me;m.x=1750;m.y=1000;m.tx=m.x;m.ty=m.y}")
    await A.wait_for_timeout(2500)
    print('proxies while B safe',await A.evaluate("()=>[...__g.mobs.values()].filter(m=>m.pv).length"))
    await B.evaluate("()=>{const m=__g.me;m.x=960;m.y=1000;m.tx=m.x;m.ty=m.y}");await A.wait_for_timeout(2500)
    px=await A.evaluate("()=>{const m=[...__g.mobs.values()].find(m=>m.pv);return m?[m.id,m.nm,m.hp,m.mhp,m.def,m.mdef,m.flee]:null}");print('proxy',px)
    hp0=await B.evaluate("__g.me.hp")
    for i in range(6):
      await A.evaluate("id=>{const m=__g.mobs.get(id);if(m)__g.basic(m)}",px[0]);await A.wait_for_timeout(250)
    await A.wait_for_timeout(2500)
    hp1=await B.evaluate("__g.me.hp");print('B hp',hp0,'->',hp1)
    # 6 hits can already kill B (B respawns at camp with full HP) - count that as damage too
    assert hp1<hp0 or await B.evaluate("__g.me.pvd|0")>0, (hp0,hp1)
    # kill B
    for i in range(40):
      if await B.evaluate("__g.me.pvd|0"):break
      await A.evaluate("()=>{const m=[...__g.mobs.values()].find(m=>m.pv);if(m)__g.basic(m)}");await A.wait_for_timeout(300)
    await A.wait_for_timeout(3000)
    print('B pvd',await B.evaluate("[__g.me.pvd,__g.me.hp,Math.round(__g.me.x),__g.me.exp]"),'A pvk',await A.evaluate("__g.me.pvk"))
    # B attacks A with magic from safe zone -> no damage
    a0=await A.evaluate("__g.me.hp");print('A hp',a0)
    print('ERR',errs);await b.close()
asyncio.run(main())
