# v0.9.9934 the second line of the title: below the logo, above the moon's gate, inside the screen, in both languages
import asyncio
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    for l,t in(('th','เรื่องราวที่สูญหาย'),('en','The Stories We Lost')):
      for w,h in((320,568),(360,600),(360,648),(360,740),(412,915),(740,360),(1280,720)):
        c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2);await c.add_init_script("localStorage.setItem('lumina-lang','%s')"%l)
        A=await c.new_page();A.on('pageerror',lambda x:e.append(str(x)));await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(2500)
        r=await A.evaluate("()=>{const q=s=>{const r=document.querySelector(s).getBoundingClientRect();return[r.left,r.top,r.right,r.bottom].map(Math.round)},b=document.querySelector('#sxSub b');return[b.textContent,q('#sxLogo'),q('#sxSub'),q('#sxFs'),q('#sxGo')]}")
        L,S=r[1],r[2];T(f'{l} {w}x{h}',r[0]==t and S[1]>=L[3]-1 and S[0]>=0 and S[2]<=w and S[3]<r[4][1] and L[1]>=0,r)
        await A.screenshot(path=f'/tmp/o/t376_{l}_{w}x{h}.png');await c.close()
    T('no errors',not e,e[:2]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
