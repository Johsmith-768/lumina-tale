# four new start screens (mock, game code): /home/claude/mock/start4_*.png
import asyncio,sys,json
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
P='/home/claude/src/proj/';M='/home/claude/mock/'
s=open('/tmp/srv/dbg.html').read();k=s.index("const NEWS=[");k=s.rfind('\n',0,k)+1
open('/tmp/srv/start4.html','w').write(s[:k]+'{'+open(P+'mockups/start4.js').read()+'}\n'+s[k:])
N=['title','titleB','new','sel','lobby']
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("window.__duskT=0;localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await ctx.new_page();e=[];A.on('pageerror',lambda x:e.append(str(x)));await A.goto('http://localhost:8765/start4.html');await A.wait_for_timeout(2500)
    for n in (sys.argv[1:] or N):
      await A.evaluate("n=>{window.STE='';return ST4(n)}",n);await A.wait_for_timeout(500);x=await A.evaluate("()=>window.STE");print(n,x[:300]);await A.screenshot(path=M+'start4_%s.png'%n)
    print(e[:3]);await b.close()
asyncio.run(m())
F=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/tlwg/Loma-Bold.otf',n)
L=[('title','1 หน้าเกม (แบบ ก)'),('titleB','1 หน้าเกม (แบบ ข)'),('new','2 สร้างตัว'),('sel','3 เลือกตัว'),('lobby','4 ล็อบบี้')]
o=Image.new('RGB',(5*560+20,1068+90),'#f6f2fa');d=ImageDraw.Draw(o)
for i,(n,x) in enumerate(L):o.paste(Image.open(M+'start4_%s.png'%n).convert('RGB').resize((540,972)),(20+i*560,96));d.text((24+i*560,24),x,font=F(42),fill='#8a1f3d')
o.save(M+'start4_all.png')
