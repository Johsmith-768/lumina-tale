import asyncio,sys
from playwright.async_api import async_playwright
CSS='''#sxSub{position:absolute;padding:1px 34px 2px;background:linear-gradient(90deg,transparent,rgba(26,20,78,.82) 24%,rgba(26,20,78,.82) 76%,transparent);left:50%;transform:translateX(-50%);white-space:nowrap;display:flex;align-items:center;gap:9px;font:500 17px/1.3 Mitr,sans-serif;letter-spacing:.3px;pointer-events:none;filter:drop-shadow(0 1px 1px rgba(20,14,60,.9)) drop-shadow(0 0 6px rgba(20,14,60,.65))}
#sxSub b{font-weight:500;background:linear-gradient(#fff6d2,#f6d27a 55%,#d99a3a);-webkit-background-clip:text;color:transparent}
#sxSub.c b{padding:3px 6px 0;font:700 22px/1.45 Charmonman,cursive}
#sxSub i{width:34px;height:1px;background:linear-gradient(90deg,transparent,#f0c868)}#sxSub i+b+i{transform:scaleX(-1)}'''
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for w,h in((360,648),(360,740),(1280,720)):
      c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=3 if w<500 else 1.5,locale='th-TH')
      await c.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')")
      P=await c.new_page();e=[];P.on('pageerror',lambda x:e.append(str(x)))
      await P.goto('http://localhost:8765/dbg.html');await P.wait_for_timeout(6000)
      r=await P.evaluate("()=>{const r=document.querySelector('#sxLogo').getBoundingClientRect();return [r.top,r.bottom,r.width,window.__g&&__g.sxScr]}");print(w,h,r,e[:2])
      await P.add_style_tag(content=CSS)
      for k,cl,t in(('0','',''),('a','','เรื่องราวที่สูญหาย'),('b','c','เรื่องราวที่สูญหาย'),('en','','The Stories We Lost')):
        await P.evaluate("([cl,t])=>{document.querySelector('#sxSub')?.remove();const L=document.querySelector('#sxLogo'),w=innerWidth,h=innerHeight;if(!t)return;if((h<700||w>500)&&!window.__m){window.__m=1;L.style.top=L.offsetTop-14+'px'}const d=document.createElement('div');d.id='sxSub';d.className=cl;d.innerHTML='<i></i><b>'+t+'</b><i></i>';L.after(d);d.style.top=L.offsetTop+L.offsetHeight+(h<700||w>500?-1:4)+'px'}",[cl,t]);await P.wait_for_timeout(500)
        await P.screenshot(path=f'/tmp/o/sub_{w}x{h}_{k}.png')
      await c.close()
    await b.close()
asyncio.run(m())
