import asyncio,sys,base64,re
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
s=open('/tmp/srv/dbg.html').read();j=s.index("function drawStall(n)")
# insert before the news part so that every helper exists
k=s.index("const NEWS=[");k=s.rfind('\n',0,k)+1
s=s[:k]+open('/home/claude/src/proj/mockups/market_npc.js').read()+open('/home/claude/src/proj/mockups/shop_stalls.js').read()+"\n"+s[k:]
open('/tmp/srv/sh.html','w').write(s);h.U='http://localhost:8765/sh.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-hint-menu','1')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','rk',120,'main',[],3000000));await A.wait_for_timeout(1500)
    for k in('shop','eqshop','craft','hair','refine'):
      u=await A.evaluate("""k=>__g['((()=>{GFX=2;const c=document.createElement("canvas");c.width=700;c.height=760;const og=g;g=c.getContext("2d");const G=g.createRadialGradient(350,380,60,350,380,480);G.addColorStop(0,"#fff6e4");G.addColorStop(1,"#e4d6ee");g.fillStyle=G;g.fillRect(0,0,700,760);window.__e=0;try{g.translate(350,'+(k==='refine'?635:680)+');g.scale(4.7,4.7);shAll('+JSON.stringify(k)+',4200)}catch(e){window.__e=String(e.stack)}g=og;SHM=0;return c.toDataURL()})())']""",k)
      print(k,await A.evaluate("()=>window.__e"));open('/tmp/o/sh_%s.png'%k,'wb').write(base64.b64decode(u.split(',')[1]))
    await b.close()
asyncio.run(m())
F=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/tlwg/Loma-Bold.otf',n)
o=Image.new('RGB',(3*720+20,1640),'#f6f2fa');d=ImageDraw.Draw(o)
for i,(k,t) in enumerate([('shop','ร้านยา'),('eqshop','พ่อค้าอุปกรณ์'),('craft','ช่างประดิษฐ์'),('refine','โรงตีเหล็ก (ช่างตีบวก)'),('hair','ร้านทำผม'),('m','นายหน้าตลาด (แบบ ก)')]):
  x=20+(i%3)*720;y=10+(i//3)*815;d.text((x+4,y),t,font=F(36),fill='#8a1f3d')
  im=Image.open('/tmp/o/mkn0.png' if k=='m' else '/tmp/o/sh_%s.png'%k).convert('RGB').resize((700,720 if k=='m' else 760));o.paste(im,(x,y+50))
o.save('/home/claude/mock/shop_stalls.png')
