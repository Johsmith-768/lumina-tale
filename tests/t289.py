# v0.9.926 bug fix: a used-up item can be taken off the hotbar — long-press a slot and drop it outside the bar; dropping on another slot still swaps.
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=0;bad=0
def chk(n,c):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print(('PASS ' if c else 'FAIL ')+n)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('ช่องลัด','sw',30,'main',[],100))
    E=lambda e:A.evaluate("e=>__g['('+e+')']",e)
    await A.wait_for_timeout(1500)
    chk('VER 0.9.926+',await E("VER>='0.9.926'"))
    k=await E("(()=>{me.inv=me.inv.filter(x=>x.id!=='orange');me.hot=hotNorm(me.hot);const k=(me.hpg|0)*9+3;me.hot[k]='i:orange';renderBar();return k})()")
    await A.wait_for_timeout(300)
    sel=f'#bar [data-slot="{k}"]'
    chk('used-up item sits on the bar',await A.locator(sel).count()==1)
    await A.locator(sel).click();await A.wait_for_timeout(300)
    t=await A.evaluate("[...document.querySelectorAll('#toast,.toast,#toasts div')].map(x=>x.innerText).join('|')");print('toast',t)
    chk('tap explains how to remove','ลากออก' in t)
    bb=await A.locator(sel).bounding_box();x,y=bb['x']+bb['width']/2,bb['y']+bb['height']/2
    await A.mouse.move(x,y);await A.mouse.down();await A.wait_for_timeout(600);await A.mouse.move(x,y-150,steps=8);await A.mouse.move(200,300,steps=8);await A.mouse.up();await A.wait_for_timeout(400)
    chk('dragging it off the bar removes it',await E(f"me.hot[{k}]")=='')
    # swap still works
    await E(f"(me.hot[{k}]='i:red',me.hot[{k}+1]='',renderBar(),0)");await A.wait_for_timeout(200)
    a=await A.locator(sel).bounding_box();c=await A.locator(f'#bar [data-slot="{k+1}"]').bounding_box()
    await A.mouse.move(a['x']+a['width']/2,a['y']+a['height']/2);await A.mouse.down();await A.wait_for_timeout(600);await A.mouse.move(c['x']+c['width']/2,c['y']+c['height']/2,steps=8);await A.mouse.up();await A.wait_for_timeout(300)
    chk('dropping on another slot still moves it',await E(f"me.hot[{k}+1]")=='i:red' and await E(f"me.hot[{k}]")=='')
    await E(f"(me.hot[{k}+1]='i:red',renderBar(),0)");s1=await A.locator(f'#bar [data-slot="{k+1}"]').bounding_box()
    await A.mouse.move(s1['x']+s1['width']/2,s1['y']+s1['height']/2);await A.mouse.down();await A.wait_for_timeout(600);await A.mouse.move(s1['x']+s1['width']/2+3,s1['y']+s1['height']/2+2,steps=3);await A.mouse.up();await A.wait_for_timeout(300)
    chk('long-press and release in place keeps the slot',await E(f"me.hot[{k}+1]")=='i:red')
    chk('no page errors '+str(errs[:2]),not errs)
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
