import asyncio,json,base64,os
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
FR=1000/30
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script(path='/tmp/clock.js')
    A=await page2(ctx,errs,'A',sv('Lumi','kn',62,'roomCN',[],1000,jlv=40));await A.wait_for_timeout(1500);E=A.evaluate
    await E("()=>{const me=__g.me;me.tut=0;me.god=1;__g.setMap('canyon');me.x=me.tx=1200;me.y=me.ty=1200}");await A.wait_for_timeout(1500)
    cn=await E("()=>{const me=__g.me;for(const m of [...__g.mobs.values()])__g.mobs.delete(m.id);const c=window.__cn.CN0;const P=[[c,-110,-120],[c+1,120,-150],[c+2,-130,90],[c+3,110,60],[c,40,180]];for(const[t,dx,dy]of P){const m=__g.spawnMob(t,me.x+dx,me.y+dy,-1);m.hp=1e9;m.atk=0;m.f=dx>0?-1:1;m.__p=[me.x+dx,me.y+dy]}return c}")
    await E("()=>__fakeOn()")
    for i in range(30):await E(f"()=>{{for(const m of __g.mobs.values()){{if(m.__p){{m.x=m.rx=m.__p[0];m.y=m.ry=m.__p[1]}}}};__g.pinRes();__g.setZ(1.25);__step({FR})}}")
    u=await E("()=>document.getElementById('cv').toDataURL('image/jpeg',.92)");open('/tmp/cn_map.jpg','wb').write(base64.b64decode(u.split(',')[1]))
    # lineup
    os.makedirs('/tmp/cnm',exist_ok=True)
    for k in range(4):
      u=await E(f"()=>__g.mobArt({cn+k},200)");open(f'/tmp/cnm/{k}.png','wb').write(base64.b64decode(u.split(',')[1]))
    print(errs[:3]);await b.close()
asyncio.run(main())
