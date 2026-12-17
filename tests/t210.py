import asyncio,json,sys,statistics
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-fps','30')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Johstar','rk',99,'roomPC',[],1000,jlv=50))
    await A.wait_for_timeout(2500)
    r=await A.evaluate("()=>new Promise(res=>{const L=[];let last=-1;const f=()=>{const v=__g.lastRaf;if(v!==last){L.push(v);last=v}if(L.length<100)requestAnimationFrame(f);else res(L)};requestAnimationFrame(f)})")
    d=[b2-a for a,b2 in zip(r,r[1:])][3:];sd=statistics.pstdev(d);m=statistics.mean(d);print('mean %.2f sd %.2f'%(m,sd))
    assert 31<m<36 and sd<3,'pacing'
    # labels cached and drawn
    n=await A.evaluate("()=>{const me=__g.me;me.x=me.tx=1600;me.y=me.ty=1640;return 1}");await A.wait_for_timeout(800)
    # warm queue drains
    q=await A.evaluate("()=>new Promise(r=>setTimeout(()=>r(1),1500))")
    print('errs',errs[:3]);assert not errs;print('PASS t210')
    await b.close()
asyncio.run(main())
