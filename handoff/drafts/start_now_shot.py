# today's start screens: /home/claude/mock/start_now.png
import asyncio,sys,json
sys.path.insert(0,'/tmp')
import h
from h import sv
from playwright.async_api import async_playwright
from PIL import Image
def slots():
    L=[json.loads(sv(n,c,l,'main',[],50000))['slots'][0] for n,c,l in(('ฉันคือเรด','rk',120),('มะลิ','wz',62),('น้องฟ้า','hu',41))]
    return json.dumps({'sel':0,'slots':L+[None]*3})
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("window.__duskT=0;localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-online-v2',"+json.dumps(slots())+")");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await ctx.new_page();e=[];A.on('pageerror',lambda x:e.append(str(x)));await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(2500);await A.screenshot(path='/tmp/o/st0.png')
    await A.click('#sxTitle');await A.wait_for_timeout(1500);await A.screenshot(path='/tmp/o/st1.png')
    await A.evaluate("()=>__g['((sxSetV(\"stage\"),renderSlots(),0))']");await A.wait_for_timeout(1200);await A.screenshot(path='/tmp/o/st2.png')
    await A.evaluate("()=>__g['((sxShow(\"new\"),0))']");await A.wait_for_timeout(1200);await A.screenshot(path='/tmp/o/st3.png')
    await A.evaluate("()=>__g['((sxShow(\"lobby\"),0))']");await A.wait_for_timeout(1800);await A.screenshot(path='/tmp/o/st4.png');print(e[:2]);await b.close()
asyncio.run(m())
o=Image.new('RGB',(5*480,864))
for i in range(5):o.paste(Image.open('/tmp/o/st%d.png'%i).convert('RGB').resize((470,846)),(i*480+5,9))
o.save('/home/claude/mock/start_now.png')
