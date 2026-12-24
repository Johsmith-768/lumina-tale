import asyncio,sys,base64,re
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
s=open('/tmp/srv/dbg.html').read();j=s.index("function drawStall(n)")
# insert before the news part so that every helper exists
k=s.index("const NEWS=[");k=s.rfind('\n',0,k)+1
s=s[:k]+open('/home/claude/src/proj/mockups/market_npc.js').read()+"\n"+s[k:]
a="for(const n of NPCS)if(vis(n.x,n.y)){if((n.k===";assert s.count(a)==1
s=s.replace(a,"if(window.__mk!=null&&MAP.id==='field')Ls.push([MKN.y,()=>{g.save();g.translate(MKN.x,MKN.y);mkAll(window.__mk,t);g.restore();npcTag({n:MKN.n,k:'mktx',x:MKN.x,y:MKN.y+8})}]);"+a)
a="for(const d of deco)if(vis(d.x,d.y))";assert s.count(a)==1
s=s.replace(a,"if(window.__mk!=null&&MAP.id==='field'){g.save();g.translate(MKN.x,MKN.y+2);g.fillStyle='rgba(60,90,40,.35)';el(-4,3,98,36);g.fillStyle='#d9b27a';el(-4,0,94,33);g.fillStyle='#e6c48e';el(-10,-3,72,22);g.restore()}for(const d of deco)if(!(window.__mk!=null&&Math.abs(d.x-MKN.x)<105&&d.y>MKN.y-70&&d.y<MKN.y+75)&&vis(d.x,d.y))")
open('/tmp/srv/mkn.html','w').write(s);h.U='http://localhost:8765/mkn.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-hint-menu','1')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','rk',120,'main',[],3000000));await A.wait_for_timeout(1500)
    for v in(0,1,2,3):
      u=await A.evaluate("""v=>__g['((()=>{GFX=2;const c=document.createElement("canvas");c.width=700;c.height=720;const og=g;g=c.getContext("2d");const G=g.createRadialGradient(350,380,60,350,380,480);G.addColorStop(0,"#fff6e4");G.addColorStop(1,"#e4d6ee");g.fillStyle=G;g.fillRect(0,0,700,720);try{if('+v+'<3){g.translate(350,650);g.scale(5,5);mkAll('+v+',4200)}else{g.translate(350,640);g.scale(8.6,8.6);g.fillStyle="rgba(30,20,40,.2)";el(0,0,13,3);mkChar(4200)}}catch(e){window.__e=String(e.stack)}g=og;return c.toDataURL()})())']""",v)
      print(v,await A.evaluate("()=>window.__e"));open('/tmp/o/mkn%d.png'%v,'wb').write(base64.b64decode(u.split(',')[1]))
    await A.set_viewport_size({'width':360,'height':648})
    import json
    for v,(x,y,px,py) in enumerate(json.loads(sys.argv[1]) if len(sys.argv)>1 else [[1746,1640,1700,1650]]*3):
      await A.evaluate("([v,x,y,px,py])=>{window.__mk=v;__g['(MKN.x='+x+',MKN.y='+y+',me.x=me.tx='+px+',me.y=me.ty='+py+',me.tut=0,0)']}",[v,x,y,px,py]);await A.wait_for_timeout(1300);await A.evaluate("()=>{for(const i of['toast'])document.getElementById(i).style.visibility='hidden'}");await A.screenshot(path='/tmp/o/mkt%d.png'%v)
    print(errs[:3]);await b.close()
asyncio.run(m())
F=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/tlwg/Loma-Bold.otf',n)
o=Image.new('RGB',(1460,1560),'#f6f2fa');d=ImageDraw.Draw(o)
for i,(k,t) in enumerate([(3,'ตัว NPC'),(0,'ก. แผงผ้าใบ'),(1,'ข. เกวียนพ่อค้า'),(2,'ค. ซุ้มหลังคาโคมไฟ')]):
  x=20+(i%2)*720;y=10+(i//2)*775;d.text((x+4,y),t,font=F(36),fill='#8a1f3d');o.paste(Image.open('/tmp/o/mkn%d.png'%k).convert('RGB'),(x,y+50))
o.save('/home/claude/mock/market_npc.png')
o=Image.new('RGB',(3*660+20,1160),'#f6f2fa');d=ImageDraw.Draw(o)
for i,t in enumerate(('ก','ข','ค')):
  im=Image.open('/tmp/o/mkt%d.png'%i).convert('RGB').crop((0,420,1080,1944)).resize((640,903));o.paste(im,(10+i*660,60));d.text((20+i*660,8),t+'. ในเมืองจริง',font=F(36),fill='#8a1f3d')
o=o.crop((0,0,o.width,975));o.save('/home/claude/mock/market_npc_town.png')
