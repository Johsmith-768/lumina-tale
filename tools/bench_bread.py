# bread menu at CPU 4x: longest pause when it opens cold and when its pictures were made ahead; English look
import sys;sys.path.insert(0,'/tmp')
from h import *
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for mode in('cold','ahead'):
      e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,locale='th-TH');A=await page(ctx,e,'x',sv('m','kn',60,'main',[],99000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      await E("(me.tut=9,setInterval(()=>mobs.clear(),30),me.x=me.tx=1600,me.y=me.ty=1720,0)");await A.wait_for_timeout(3000);c=await ctx.new_cdp_session(A);await c.send('Emulation.setCPUThrottlingRate',{'rate':4})
      P="()=>{window.__f=[];let l=performance.now();const t=()=>{const n=performance.now();__f.push(n-l);l=n;requestAnimationFrame(t)};requestAnimationFrame(t)}";await A.evaluate(P)
      if mode=='ahead':
        await E("(me.x=me.tx=1925,me.y=me.ty=1835,0)");await A.wait_for_timeout(12000);f=await A.evaluate("()=>__f.slice(5).sort((a,b)=>b-a).slice(0,6).map(Math.round)");print('making them ahead, longest frames',f)
      await A.evaluate("()=>{__f.length=0}");t=await E("(()=>{const a=performance.now();brdOpen();return performance.now()-a})()");await A.wait_for_timeout(6000);f=await A.evaluate("()=>__f.map(Math.round)");print(mode,'open call %.0f ms'%t,'longest',sorted(f)[-5:][::-1],'all there after',await E("Object.keys(BMU.C).length"))
      await A.evaluate("()=>{__f.length=0}");await A.click('.bz-i[data-k=brd_honey]');await A.wait_for_timeout(1200);print('  close look: longest',sorted(await A.evaluate("()=>__f.map(Math.round)"))[-3:][::-1],e[:1]);await ctx.close()
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='en-US');e=[];A=await page(ctx,e,'x',sv('m','kn',60,'main',[],99000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,0)");print('lang',await A.evaluate("()=>document.documentElement.lang"));await E("(me.x=me.tx=1925,me.y=me.ty=1835,brdOpen(),0)");await A.wait_for_timeout(2500);await A.screenshot(path='/tmp/o/be1.png');await A.click('.bz-i[data-k=brd_pet]');await A.wait_for_timeout(600);await A.screenshot(path='/tmp/o/be2.png');await b.close()
asyncio.run(main())
