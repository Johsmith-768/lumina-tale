import asyncio,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Johstar','lu',120,'roomDR',[],1000,jlv=50))
    await A.wait_for_timeout(1500);E=A.evaluate
    await E("()=>{const me=__g.me;me.tut=0;me.gm=1;me.god=1}")
    r=await E("()=>__g.lfPos().length");ck(r>=4,f'banners in the outpost ({r})')
    await E("()=>{const me=__g.me;me.x=me.tx=1600;me.y=me.ty=1440}");await A.wait_for_timeout(900);await A.screenshot(path='/tmp/dr_flags1.png')
    await E("()=>{const me=__g.me;me.x=me.tx=1450;me.y=me.ty=1700}");await A.wait_for_timeout(900);await A.screenshot(path='/tmp/dr_flags2.png')
    await E("()=>__g.warp('forest',300,1300)");await A.wait_for_timeout(2500)
    r=await E("()=>[__g.MAP.id,__g.lfPos()]");print(r);ck(len(r[1])>=1,'banner beside the rest-stop Lumi')
    if r[1]:
      f=r[1][0];await E(f"()=>{{const me=__g.me;me.x=me.tx={f['x']+40};me.y=me.ty={f['y']+30}}}");await A.wait_for_timeout(900);await A.screenshot(path='/tmp/dr_flags3.png')
    await E("()=>__g.warp('field',1600,2400)");await A.wait_for_timeout(2500)
    await E("()=>{const o=Date.now.bind(Date),n=o(),m=(n%3600000)/60000,off=((35-m+60)%60)*60000;Date.now=()=>o()+off}")
    await E("()=>{const me=__g.me;me.x=me.tx=1600;me.y=me.ty=2500;const m=__g.spawnMob(__g.WBT,1600,2380,-1);m.hp=Math.floor(m.hp*.25);window.__wb=m;__g.bev.length=0}")
    seen=set();shots=0
    for i in range(30):
      await A.wait_for_timeout(1000)
      ks=await E("()=>{const r=__g.bev.map(x=>x.e[1]);__g.bev.length=0;return r}")
      for k in ks:seen.add(k)
      if ('fly' in ks or 'meteor' in ks or 'fcone' in ks) and shots<4:
        await A.wait_for_timeout(700);await A.screenshot(path=f'/tmp/dr_atk{shots}.png');shots+=1
    print(sorted(seen))
    ck('fly' in seen and 'slam' in seen,'skyfall slam in rage')
    ck('lava' in seen,'lava ring after landing')
    ck('meteor' in seen,'meteor attacks')
    ck('fcone' in seen,'breath')
    r=await E("()=>__g.bPh(window.__wb)");ck(r==3,'phase 3 at 25% HP')
    r=await E("()=>JSON.stringify(__g.ERRL)");ck(r=='[]',f'no draw errors {r[:200]}')
    ck(not errs,f'no page errors {errs[:2]}')
    await b.close()
  print(f'\n{len(ok)} pass, {len(bad)} fail');print('ERR',bad)
asyncio.run(main())
