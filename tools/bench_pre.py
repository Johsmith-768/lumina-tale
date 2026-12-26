import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3);await ctx.add_init_script(path='/tmp/fake3.js');A=await ctx.new_page();A.on('pageerror',lambda x:e.append(str(x)))
    await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(3000);E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    print(await E("[sxScr,!!CAMPF,!!ROADC,GRDN,MAP&&MAP.id]"));await E("(sxShow('sel'),0)");await A.wait_for_timeout(3600);print(await E("[sxScr,CAMPF&&CAMPF.width,ROADC&&ROADC.width,MAP&&MAP.id,CPRE,[...TSP.keys()].filter(k=>k.startsWith('lst')).length]"),e)
    d=await E("CAMPF.toDataURL()");import base64;open('/tmp/camp.png','wb').write(base64.b64decode(d.split(',')[1]));await b.close()
asyncio.run(m())
