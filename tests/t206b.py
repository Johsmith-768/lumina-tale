import asyncio,json,sys
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Hosty','rk',80,'roomQ2',[],1000,jlv=50))
    B=await page2(ctx,errs,'B',sv('Guest','rk',80,'roomQ2',[],1000,jlv=50),slot=1)
    await A.wait_for_timeout(2500)
    H,C=(A,B) if await A.evaluate("()=>__g.isHost()") else (B,A)
    for P in (H,C):await P.evaluate("()=>{const me=__g.me;me.x=me.tx=1200;me.y=me.ty=1000}")
    cid=await C.evaluate("()=>__g.my6()")
    await H.evaluate(f"()=>{{const i=__g.MT.findIndex(x=>x.bk==='corpse');const m=__g.spawnMob(i,1500,1000,-1);window.__b=m;__g.bossEvent('curse',1200,1000,170,2500,m.t,0,0,m.id,'{cid}')}}")
    got=None
    for i in range(20):
        await C.wait_for_timeout(200)
        got=await C.evaluate("()=>{for(const[k,S]of __g.BST)if(S.cu&&S.cu.length)return S.cu[0].p;return null}")
        if got:break
    print('client curse target',got,cid);assert got==cid
    h0=await C.evaluate("()=>{__g.me.hp=__g.der(__g.me).mhp;return __g.me.hp}");hh0=await H.evaluate("()=>{__g.me.hp=__g.der(__g.me).mhp;return __g.me.hp}")
    await C.wait_for_timeout(3000)
    h1=await C.evaluate("()=>__g.me.hp");hh1=await H.evaluate("()=>__g.me.hp");print('cursed',h0,h1,'host nearby',hh0,hh1)
    assert h1<h0 and hh1<hh0
    print('errs',errs[:3]);assert not errs;print('PASS t206b');await b.close()
asyncio.run(main())
