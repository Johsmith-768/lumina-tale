import asyncio,sys,base64,re
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
s=open('/tmp/srv/dbg.html').read();j=s.index("function drawStall(n)")
# insert before the news part so that every helper exists
k=s.index("const NEWS=[");k=s.rfind('\n',0,k)+1
s=s[:k]+open('/home/claude/src/proj/mockups/market_npc.js').read()+open('/home/claude/src/proj/mockups/shop_stalls.js').read()+open('/home/claude/src/proj/mockups/vault_clinic.js').read()+"\n"+s[k:]
open('/tmp/srv/vc.html','w').write(s);h.U='http://localhost:8765/vc.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-hint-menu','1')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','rk',120,'main',[],3000000));await A.wait_for_timeout(1500)
    for k in('vaultA','vaultB','clinicA','clinicB'):
      u=await A.evaluate("""k=>__g['((()=>{GFX=2;const c=document.createElement("canvas");c.width=700;c.height=760;const og=g;g=c.getContext("2d");const G=g.createRadialGradient(350,380,60,350,380,480);G.addColorStop(0,"#fff6e4");G.addColorStop(1,"#e4d6ee");g.fillStyle=G;g.fillRect(0,0,700,760);window.__e=0;try{g.translate(350,650);g.scale(4.35,4.35);vcAll('+JSON.stringify(k)+',4200)}catch(e){window.__e=String(e.stack)}g=og;SHM=0;return c.toDataURL()})())']""",k)
      print(k,await A.evaluate("()=>window.__e"));open('/tmp/o/vc_%s.png'%k,'wb').write(base64.b64decode(u.split(',')[1]))
    await b.close()
asyncio.run(m())
F=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/tlwg/Loma-Bold.otf',n)
o=Image.new('RGB',(2*720+20,1640),'#f6f2fa');d=ImageDraw.Draw(o)
for i,(k,t) in enumerate([('vaultA','คลัง 1. โดมจันทรา'),('vaultB','คลัง 2. หีบสมบัติยักษ์'),('clinicA','พยาบาล 1. บ้านหัวใจ'),('clinicB','พยาบาล 2. ศาลาน้ำพุรักษา')]):
  x=20+(i%2)*720;y=10+(i//2)*815;d.text((x+4,y),t,font=F(36),fill='#8a1f3d');o.paste(Image.open('/tmp/o/vc_%s.png'%k).convert('RGB'),(x,y+50))
o.save('/home/claude/mock/vault_clinic.png')
