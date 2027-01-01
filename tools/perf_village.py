# village against the old outpost: same spots, CPU 4x slower, day and dusk; frame time and work per phase
import sys;sys.path.insert(0,'/tmp')
import h
from h import *
async def run(b,name,spots):
    h.U=f'http://localhost:8765/{name}.html'
    e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')")
    A=await page(ctx,e,'A',sv('m','kn',60,'main',[],3000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,fpWarm=()=>true,me.cn={tw:1,tv:1},setInterval(()=>mobs.clear(),30),0)");await A.wait_for_timeout(9000)
    c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':4});out={}
    for n,x,y in spots:
      for dk in (0,1):
        await A.evaluate(f"window.__duskT={dk}");await E(f"(me.x=me.tx={x},me.y=me.ty={y},me.npc=null,closeDlg(),0)");await A.wait_for_timeout(3500)
        r=await E("""(async()=>{PERF=1;const pf=pfm;let L=[[],[],[],[],[]],F=[],l=0;pfm=function(i){const n=performance.now();if(i===0){if(l)F.push(n-l);l=n}L[i].push(n-PF.p);return pf(i)};await new Promise(r=>setTimeout(r,5000));pfm=pf;PERF=0;const m=a=>{a=a.slice().sort((x,y)=>x-y);return +(a[a.length>>1]||0).toFixed(2)};return[m(F),...L.map(m)]})()""")
        out[n+('/ค่ำ' if dk else '')]=r
    for k,v in out.items():print(name,k,'frame',v[0],'phases',v[1:])
    print(e[:2]);await ctx.close()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    await run(b,sys.argv[1],[('ลานรูปปั้น',1600,1720),('เหนือ',1480,1420),('ตะวันออก',1900,1640),('นอกเมือง',2120,1760)]);await b.close()
asyncio.run(main())
