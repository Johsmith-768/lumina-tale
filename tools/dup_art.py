import asyncio,json
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await c.add_init_script(path='/tmp/fake3.js');A=await page(c,[],'A',sv('มะลิ','kn',60,'gh',[],100))
    r=await A.evaluate("s=>__g['(('+s+'))']","(()=>{const M={};MT.forEach(T=>{if(T.un||T.umn||T.bmin&&!T.core||T.d==='pvp')return;const a=T.dv||T.d;(M[a]=M[a]||[]).push(T.n+(T.mini?'★':T.boss?'◆':''))});return Object.entries(M).filter(e=>e[1].length>1)})()")
    for x in r:print(x)
    await b.close()
asyncio.run(m())
