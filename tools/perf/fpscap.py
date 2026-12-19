exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--disable-gpu-vsync']);errs=[]
    for v in ['60','30']:
      globals()['U']='http://localhost:8765/dbg.html'
      ctx=await b.new_context(viewport={'width':390,'height':700});await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script("try{localStorage.setItem('lumina-fps','"+v+"')}catch(e){}")
      P=await page2(ctx,errs,'A'+v,sv('Alice','rk',99,'roomFC'+v,[],1000,jlv=50))
      await P.wait_for_timeout(1500)
      n=await P.evaluate("()=>new Promise(r=>{let c=0;const C=document.querySelector('canvas'),g=C.getContext('2d'),o=g.setTransform.bind(g);let last=-1;const t0=performance.now();const f=()=>{const x=__g.lastRaf;if(x!==last){c++;last=x}if(performance.now()-t0<2000)setTimeout(f,2);else r(c/2)};f()})")
      print('lumina-fps',v,'draws/s ~',n);await ctx.close()
    print(errs[:2]);await b.close()
asyncio.run(main())
