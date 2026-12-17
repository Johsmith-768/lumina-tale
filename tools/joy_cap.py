import asyncio,os
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
FR=1000/30
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,locale='th-TH',has_touch=False);await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script(path='/tmp/clock.js')
    A=await page2(ctx,errs,'A',sv('Lumi','ar',60,'roomJY',[],1000,jlv=40));await A.wait_for_timeout(1500);E=A.evaluate
    await E("()=>{const me=__g.me;me.tut=0;me.god=1;__g.setMap('field');me.x=me.tx=760;me.y=me.ty=700}");await A.wait_for_timeout(1500)
    await A.add_script_tag(path='/home/claude/src/proj/tools/joy_draft.js')
    await E("""()=>{const me=__g.me;for(const m of [...__g.mobs.values()])__g.mobs.delete(m.id);let ti=__g.MT.findIndex(T=>T.n&&T.lv>=10&&T.lv<=20&&!T.boss&&!T.mini);const m=__g.spawnMob(ti,me.x+90,me.y-120,-1);m.hp=1e9;m.atk=0;m.spd=0;window.__m=m;
      const f=document.createElement('div');f.id='fing';f.style.cssText='position:fixed;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;background:rgba(255,120,80,.35);border:2px solid rgba(255,255,255,.9);z-index:40;pointer-events:none;display:none';document.body.appendChild(f);
      const c=document.createElement('div');c.id='cap';c.style.cssText='position:fixed;left:50%;top:120px;transform:translateX(-50%);z-index:41;background:rgba(14,18,40,.85);color:#fff;font:600 16px Mitr,sans-serif;padding:7px 16px;border-radius:999px;border:2px solid rgba(255,215,110,.8);white-space:nowrap;pointer-events:none';document.body.appendChild(c)}""")
    await E("()=>__fakeOn()")
    os.makedirs('/tmp/joy',exist_ok=True);n=[0]
    async def shot(k=1):
      for _ in range(k):
        await E(f"()=>{{__joyTick();const m=window.__m;__g.pinRes();__step({FR})}}")
        await A.screenshot(path=f'/tmp/joy/f{n[0]:03d}.jpg',type='jpeg',quality=88);n[0]+=1
    async def cap(s):await E(f"()=>{{document.getElementById('cap').textContent={s!r}}}")
    async def fing(x,y,show=True):await E(f"()=>{{const f=document.getElementById('fing');f.style.display={'\"block\"' if show else '\"none\"'};f.style.left='{x}px';f.style.top='{y}px'}}")
    # 1) tap a monster = target as before
    await cap('แตะสั้นๆ = เลือกเป้า (เหมือนเดิม)');await shot(8)
    mx,my=await E("()=>{const m=window.__m;const s=__g.toScreen(m.rx,m.ry-__g.MT[m.t].r);return s?[s.x,s.y]:[0,0]}")
    if not mx:
      mx,my=await E("()=>{const m=window.__m,me=__g.me;return [195+(m.rx-me.x)*1.0,380+(m.ry-me.y)*1.0]}")
    await fing(mx,my-14);await shot(3);await A.mouse.move(mx,my-14);await A.mouse.down();await shot(4);await A.mouse.up();await shot(3);await fing(0,0,False);await shot(12)
    await E("()=>{__g.me.at=0}")
    # 2) drag = joystick
    await cap('แตะแล้วลาก = อนาล็อก');sx,sy=110,560
    await fing(sx,sy);await A.mouse.move(sx,sy);await A.mouse.down();await shot(4)
    path=[(1,0)]*18+[(0,-1)]*14+[(-1,-0.3)]*16+[(0.3,1)]*12
    cx,cy=sx,sy;import math
    for i,(dx,dy) in enumerate(path):
      L=math.hypot(dx,dy);tx,ty=sx+dx/L*52,sy+dy/L*52;cx+= (tx-cx)*.5;cy+=(ty-cy)*.5
      await fing(cx,cy);await A.mouse.move(cx,cy);await shot(1)
    await cap('ปล่อยนิ้ว = หยุด');await A.mouse.up();await fing(0,0,False);await shot(16)
    print(n[0],errs[:3]);await b.close()
asyncio.run(main())
