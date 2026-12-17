import asyncio,sys
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Johstar','rk',120,'roomANC',[],1000,jlv=60))
    await A.wait_for_timeout(1500);E=A.evaluate
    await E("()=>{__g.me.god=1;__g.me.gm=1;__g.me.tut=0}")
    await E("()=>__g.warp('volcano',1300,1400)");await A.wait_for_timeout(2500)
    r=await E("()=>{const T=__g.MT[__g.WBT];return [T.dv,T.wb]}");ck(r==['ancient',1],'world boss uses the new drawing')
    await E("()=>{for(const m of [...__g.mobs.values()])__g.mobs.delete(m.id);const m=__g.spawnMob(__g.WBT,1300,1250);m.f=-1;window.__wb=m.id;const me=__g.me;me.x=me.tx=1300;me.y=me.ty=1560;me.at=0;me.auto=0;me.hid=performance.now()+1e7;setInterval(()=>{me.at=0;me.pend='';me.hid=performance.now()+1e7;const b=__g.mobs.get(window.__wb);if(b){b.x=b.rx=b.dx=b.tx=1300;b.y=b.ry=b.dy=b.ty=1440;b.f=1;if(window.__rg)b.hp=Math.min(b.hp,Math.floor(__g.MT[b.t].hp*.15))}},30)}")
    await A.wait_for_timeout(6000)
    await E("()=>{const me=__g.me;me.at=0;me.pend=''}");await A.wait_for_timeout(600)
    await A.screenshot(path='/tmp/skn/wb_normal.png',clip={'x':0,'y':150,'width':390,'height':520})
    fps=await E("()=>new Promise(r=>{let n=0;const t0=performance.now();const f=()=>{n++;if(performance.now()-t0<2000)requestAnimationFrame(f);else r(n/2)};requestAnimationFrame(f)})");print('fps',fps)
    await E("()=>{const m=__g.mobs.get(window.__wb);m.hp=Math.floor(m.hp*.2);window.__rg=1}");await A.wait_for_timeout(5000);await E("()=>{const me=__g.me;me.at=0;me.pend=''}");await A.wait_for_timeout(500)
    await A.screenshot(path='/tmp/skn/wb_rage.png',clip={'x':0,'y':150,'width':390,'height':520})
    r=await E("()=>{const m=__g.mobs.get(window.__wb);return !!m}");ck(r,'boss still alive on screen')
    print('errs',errs[:3]);ck(not errs,'no errors');await b.close()
  print(f'{len(ok)} pass {len(bad)} fail');sys.exit(1 if bad else 0)
asyncio.run(main())
