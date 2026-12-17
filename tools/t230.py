import asyncio,json,base64
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
FPS="()=>new Promise(r=>{const ts=[];const f=t=>{ts.push(t);if(ts.length<150)requestAnimationFrame(f);else{const d=[];for(let i=1;i<ts.length;i++)d.push(ts[i]-ts[i-1]);d.sort((a,b)=>a-b);r({fps:Math.round(1000/(d.reduce((a,b)=>a+b,0)/d.length)),p95:Math.round(d[Math.floor(d.length*.95)])})}};requestAnimationFrame(f)})"
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=swiftshader'])
    errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Johstar','kn',99,'roomPC',[],10000000,jlv=50))
    await A.wait_for_timeout(1500);E=A.evaluate
    cdp=await ctx.new_cdp_session(A)
    await E("()=>{const me=__g.me;me.gm=1;me.god=1;me.tut=0}")
    await E("()=>__g.warp('forest',1300,1500)");await A.wait_for_timeout(2500)
    await E("()=>{__g.gmUI()}");await A.wait_for_timeout(300)
    for i in range(8):
        if await A.evaluate("()=>{const b=document.querySelector('[data-gmb=add]');return !b||b.disabled}"):break
        await A.click('[data-gmb=add]');await A.wait_for_timeout(200)
    await E("()=>{document.querySelector('#dlg').hidden=true}")
    n=await E("()=>__g.BOTS.length");print('bots',n)
    # me walks a circle so bots follow (walking) 
    await E("()=>{window.__wi=setInterval(()=>{const me=__g.me,a=performance.now()/1500;me.tx=1300+Math.cos(a)*160;me.ty=1500+Math.sin(a)*90},200)}")
    await A.wait_for_timeout(2500)
    await cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
    R={}
    for off in [1,0,1,0]:
      await E(f"()=>{{__g.PCOFF={off}}}");await A.wait_for_timeout(1500)
      r=await E(FPS);R.setdefault(off,[]).append(r['fps']);print('PCOFF',off,r)
    await cdp.send('Emulation.setCPUThrottlingRate',{'rate':1})
    print('cache MB',await E("()=>[__g.PC.size,Math.round(__g.PCBY/1048576*10)/10]"))
    ck(sum(R[0])>sum(R[1]),f'faster with cache {R}')
    # visual parity: still frame on vs off
    await E("()=>{clearInterval(window.__wi);const me=__g.me;me.tx=me.x;me.ty=me.y}");await A.wait_for_timeout(2500)
    await E("()=>{__g.PCOFF=0}");await A.wait_for_timeout(600);await A.screenshot(path='/tmp/pc_on.png')
    await E("()=>{__g.PCOFF=1}");await A.wait_for_timeout(600);await A.screenshot(path='/tmp/pc_off.png')
    await E("()=>{__g.PCOFF=0}")
    r=await E("()=>JSON.stringify(__g.ERRL)");ck(r=='[]',f'no draw errors {r[:200]}')
    ck(not errs,f'no page errors {errs[:2]}')
    await b.close()
  print(f'\n{len(ok)} pass, {len(bad)} fail');print('ERR',bad)
asyncio.run(main())
