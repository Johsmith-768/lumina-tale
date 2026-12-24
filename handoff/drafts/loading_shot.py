import asyncio,base64,io
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
import glob
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=3,locale='th-TH');A=await c.new_page();e=[];A.on('pageerror',lambda x:e.append(str(x)));await A.add_init_script("localStorage.setItem('lumina-lang','th')");await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(2500)
    r=await A.evaluate("s=>__g[s]",open('/home/claude/src/proj/mockups/loading.js').read().split('\n',1)[1]);print('silhouette kB',r['sil']*3/4/1024,e)
    I=[Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB') for u in r['a']+[r['b']]]
    for i,x in enumerate(I):x.save('/tmp/o/ld%d.png'%i)
    lab=['ก · เริ่มโหลด','ก · ระหว่างโหลด','ก · โหลดเสร็จ','ก · จางเข้าหน้าเกม','','ข · แบบเรียบ']
    html="<body style='margin:0;background:#17132e;font:600 34px Mitr;color:#ffe9b0;display:flex;gap:24px;padding:24px;width:max-content'>"+''.join(f"<div style='text-align:center'><img src='{u}' style='width:540px;display:block;border-radius:26px;margin-bottom:14px'>{l}</div>" for u,l in zip(r['a']+[r['b']],lab) if l)+"</body>"
    await A.evaluate("()=>document.fonts.load('600 34px Mitr','ก')")
    await A.evaluate("h=>{document.body.innerHTML=h;document.body.style.cssText='margin:0;background:#17132e;overflow:visible;position:static;width:2892px;height:1090px';document.documentElement.style.overflow='visible'}","<div style=\"background:#17132e;font:600 34px Mitr;color:#ffe9b0;display:flex;gap:24px;padding:24px;width:2844px\">"+html.split('>',1)[1].replace('</body>','</div>'))
    await A.set_viewport_size({'width':2892,'height':1090});await A.wait_for_timeout(600);await A.screenshot(path='/tmp/o/ldall.png');Image.open('/tmp/o/ldall.png').resize((2892,1090),Image.LANCZOS).save('/home/claude/lumina_loading.png')
    await b.close()
asyncio.run(m())
