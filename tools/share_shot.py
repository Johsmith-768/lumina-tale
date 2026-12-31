# picture shown when the link of the game is shared: the title screen without its buttons -> online/icons/share-1.jpg (a new picture = a new number, also in online/build.py)
import asyncio,io
from PIL import Image
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':1000,'height':580},device_scale_factor=2.4,locale='th-TH');A=await c.new_page();await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(6000)
    await A.evaluate("()=>{const T=document.getElementById('sxTitle');for(const e of T.querySelectorAll('button,#sxNewsAll,#sxNewsL,#sxVer,.xgo,[data-sx]'))e.style.visibility='hidden';const w=document.createTreeWalker(T,4);while(w.nextNode())if(/แตะเพื่อเริ่ม|JohSmith|ใหม่/.test(w.currentNode.data)){let e=w.currentNode.parentElement;while(e.parentElement!==T&&e.parentElement.getBoundingClientRect().height<70)e=e.parentElement;e.style.visibility='hidden'}}")
    await A.wait_for_timeout(300);s=await A.screenshot(clip={'x':0,'y':0,'width':1000,'height':525});Image.open(io.BytesIO(s)).convert('RGB').resize((1200,630),Image.LANCZOS).save('online/icons/share-1.jpg',quality=86,optimize=True);await b.close()
asyncio.run(m())
