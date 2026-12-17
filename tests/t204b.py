import asyncio,json,sys
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Hosty','rk',60,'roomQ',[],1000,jlv=50))
    B=await page2(ctx,errs,'B',sv('Guest','rk',60,'roomQ',[],1000,jlv=50),slot=1)
    await A.wait_for_timeout(2500)
    hs=[await A.evaluate("()=>__g.isHost()"),await B.evaluate("()=>__g.isHost()")];print('host',hs)
    H,C=(A,B) if hs[0] else (B,A)
    for P in (H,C):await P.evaluate("()=>{const me=__g.me;me.x=me.tx=1200;me.y=me.ty=1000;me.hp=99999}")
    await H.evaluate("()=>{const m=__g.spawnMob(__g.XBT,1350,1000,-1);m.tg=__g.my6();window.__sm=m}")
    got=None
    for i in range(40):
        await C.wait_for_timeout(200)
        got=await C.evaluate("()=>{const v=__g.lev.find(v=>v.k==='sball');return v?[v.L,v.mid,+v.a.toFixed(2)]:null}")
        if got:break
    print('client sees sball',got);assert got and got[0]==560
    await H.evaluate("()=>{const m=window.__sm;m.hp=__g.MT[m.t].hp*.55}")
    ph=None
    for i in range(30):
        await C.wait_for_timeout(200)
        ph=await C.evaluate("()=>{for(const [k,S] of __g.BST)return [S.ph,S.stag||0];return null}")
        if ph and ph[0]==2:break
    print('client phase',ph);assert ph and ph[0]==2
    hud=await C.evaluate("()=>__g.bHudEl&&__g.bHudEl.textContent");print('client hud',hud);assert hud and '%' in hud
    print('errs',errs[:3]);assert not errs;print('PASS t204b');await b.close()
asyncio.run(main())
