import asyncio,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--js-flags=--expose-gc']);errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Jk','kn',99,'roomJK',[],1000,jlv=50))
    await A.wait_for_timeout(3000)
    r=await A.evaluate("""()=>new Promise(res=>{const d=[];let l=performance.now();const m0=performance.memory?performance.memory.usedJSHeapSize:0;const f=()=>{const n=performance.now();d.push(n-l);l=n;if(d.length<400)requestAnimationFrame(f);else{const m1=performance.memory?performance.memory.usedJSHeapSize:0;d.sort((a,b)=>a-b);res({med:d[200],p95:d[380],max:d[399],over50:d.filter(x=>x>50).length,heapMB:[(m0/1e6).toFixed(1),(m1/1e6).toFixed(1)]})}};requestAnimationFrame(f)})""")
    print(r);await b.close()
asyncio.run(main())
