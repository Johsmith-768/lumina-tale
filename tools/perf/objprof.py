exec(open('/home/claude/src/proj/tools/perf/perf.py').read().split('\nasync def main')[0])
INV=[{'u':'w1','id':'wprism','q':1,'r':0,'c':[]},{'u':'w2','id':'rod','q':1,'r':10,'c':[]},{'u':'w3','id':'mantle','q':1,'r':10,'c':[]}]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--disable-gpu-vsync']);errs=[]
    for wing in (1,0):
      globals()['U']='http://localhost:8765/dbgprof.html'
      ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=3,is_mobile=True,has_touch=True)
      await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script("try{localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-lang','th')}catch(e){}")
      A=await page2(ctx,errs,'A',sv('Johstar','wz',99,'roomOP'+str(wing),INV if wing else INV[1:],1000,jlv=50))
      await A.evaluate("()=>{const me=__g.me;me.gm=1;me.god=1;for(const x of me.inv.filter(x=>/^w[123]$/.test(x.u)))__g.equip(x);window.__duskT=0;me.x=1600;me.y=1800}")
      await A.wait_for_timeout(3000);await A.evaluate("()=>{window.__LT={};window.__F0=performance.now();window.__FN=0;const f=()=>{window.__FN++;requestAnimationFrame(f)};requestAnimationFrame(f)}")
      await A.wait_for_timeout(5000)
      r=await A.evaluate("()=>{const n=window.__FN,L=Object.entries(window.__LT).map(([k,v])=>[v/n,k]).sort((a,b)=>b[0]-a[0]);return [n,L.slice(0,10).map(([v,k])=>[+v.toFixed(3),k])]}")
      print('wing',wing,'frames',r[0]);[print('  ',x) for x in r[1]]
      await ctx.close()
    print(errs[:2]);await b.close()
asyncio.run(main())
