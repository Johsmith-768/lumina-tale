import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
D=sys.path[0] if 0 else '/home/claude/src/proj/handoff/drafts/'
s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/mk2.html','w').write(s[:k]+open(D+'market2_draft.js').read()+"\n"+s[k:]);h.U='http://localhost:8765/mk2.html'
K=[('buy','1. เลือกซื้อ'),('det','2. ดูก่อนซื้อ'),('sell','3. ฝากขาย'),('mine','4. ของฉันและกระเป๋าตลาด')]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('มะลิ','rk',120,'main',[],3000000));await A.wait_for_timeout(1500);E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(()=>{const n=NPC.find(n=>n.k==='mkt');me.x=me.tx=n.x;me.y=me.ty=n.y+45;return 0})()");await A.wait_for_timeout(900)
    for k,_ in K:
      print(k,await E("(()=>{try{MKT.%s();$('#dlg').scrollTop=0;const d=$('#dB');return[d.scrollHeight,d.clientHeight,$('#dlg').scrollWidth-$('#dlg').clientWidth]}catch(e){return e.stack}})()"%k));await A.wait_for_timeout(500);await A.evaluate("()=>{for(const i of['toast','ncTb'])document.getElementById(i)&&(document.getElementById(i).style.visibility='hidden')}");await A.screenshot(path='/tmp/o/m2_%s.png'%k)
    print(e[:3]);await b.close()
asyncio.run(m())
ft=ImageFont.truetype('/usr/share/fonts/opentype/tlwg/Loma-Bold.otf',36);W,H=720,1520;o=Image.new('RGB',(W*2+60,(H+66)*2+20),'#f3f4fa');d=ImageDraw.Draw(o)
for i,(k,t) in enumerate(K):
  x=20+(i%2)*(W+20);y=10+(i//2)*(H+66);d.text((x+4,y+2),t,font=ft,fill='#8a1f3d');o.paste(Image.open('/tmp/o/m2_%s.png'%k).convert('RGB'),(x,y+54))
o.save('/home/claude/mock/market/market2.png');o.resize((750,o.height//2)).save('/tmp/m2s.png')
