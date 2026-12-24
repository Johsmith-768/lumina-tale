import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
CSS="""#menupop{display:none!important}.m1{position:fixed;left:8px;right:8px;top:58px;z-index:9;background:rgba(18,28,52,.94);border-radius:16px;padding:8px;box-shadow:0 6px 20px rgba(0,0,0,.35);font-family:Mitr,sans-serif}
.m1 .g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px}.m1 .g+.g{margin-top:6px}.m1 b{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;height:58px;border-radius:12px;background:linear-gradient(#fff,#dfe8fb);border:1.5px solid #7f9bd6;color:#1b2740;font-weight:500;font-size:13px;line-height:1.1;text-align:center}.m1 b i{font-style:normal;font-size:21px;line-height:1.15}
.m1 .c b{background:linear-gradient(#33456f,#263559);border-color:#5b74ad;color:#fff}.m1 .c b.on{background:linear-gradient(#ffe48a,#f2b52a);border-color:#a8681a;color:#4a2a05}.m1 u{position:absolute;top:-5px;right:-4px;min-width:18px;height:18px;border-radius:9px;background:#ff4a5a;color:#fff;font-size:11px;line-height:18px;text-decoration:none;text-align:center;padding:0 3px;box-sizing:border-box}
.m1 .d{margin-top:6px;border-top:1px solid rgba(255,255,255,.18);padding-top:7px}.m1 .d b{height:52px;font-size:12.5px}.m1 .d b i{font-size:18px}
.m1 h6{margin:7px 2px 4px;color:#ffe38a;font:500 12px Mitr,sans-serif}.m1 h6:first-child{margin-top:0}.m1.three b{height:42px;font-size:12px;flex-direction:row;gap:4px;padding:0 3px}.m1.three b i{font-size:15px}.m1.three .g{grid-template-columns:repeat(4,minmax(0,1fr));gap:5px}"""
B=lambda ic,t,n='',c='':f'<b class="{c}"><i>{ic}</i>{t}{f"<u>{n}</u>" if n else ""}</b>'
top=[('🎒','ไอเทม'),('⚔️','สกิล'),('💪','สเตตัส'),('📬','จดหมาย','1')]
cat=[('🧍','ตัวละคร'),('🗺️','ผจญภัย','1'),('👥','สังคม'),('⚙️','ระบบ')]
G={'🧍 ตัวละคร':[('🐾','สัตว์เลี้ยง'),('⭐','ดาว'),('🤖','จักรกล'),('🃏','สมุดการ์ด'),('🏅','ความสำเร็จ')],'🗺️ ผจญภัย':[('🌙','ตามหาลูมินา'),('📖','บันทึก'),('🎆','ปฏิทิน','1'),('🌿','ชมวิว')],'👥 สังคม':[('💬','แชท'),('🤝','เพื่อน'),('🏰','กิลด์'),('🛒','เปิดร้าน')],'⚙️ ระบบ':[('🔧','ตั้งค่า'),('💾','สำรองเซฟ'),('⛶','เต็มจอ'),('📜','ประวัติ'),('🚪','ออกห้อง'),('🛠️','เจ้าของ')]}
g=lambda L,c='':f'<div class="g {c}">'+''.join(B(*x) for x in L)+'</div>'
def cats(on=None):return '<div class="g c">'+''.join(B(x[0],x[1],x[2] if len(x)>2 else '','on' if i==on else '') for i,x in enumerate(cat))+'</div>'
M1='<div class="m1">'+g(top)+cats()+'</div>'
M1b='<div class="m1">'+g(top)+cats(0)+'<div class="d">'+g(G['🧍 ตัวละคร'])+'</div></div>'
M3='<div class="m1 three"><h6>ใช้บ่อย</h6>'+g(top)+''.join(f'<h6>{k}</h6>'+g(v) for k,v in G.items())+'</div>'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=3,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,[],'A',sv('มะลิ','rk',120,'main',[],100));await A.set_viewport_size({'width':360,'height':648});EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await EA("(()=>{const d=drawPlayer;drawPlayer=function(o,x,y,t,mine){if(mine&&!o.__w)Object.assign(o,{ar:10,wr:10,ey:'wd'});return d(o,x,y,t,mine)};gUser=true;me.tut=0;setMap('desert');me.x=me.tx=1500;me.y=me.ty=1500;window.__duskT=0;const h=document.getElementById('mhint');if(h)h.remove();return 0})()");await A.wait_for_timeout(6000)
    await A.click('#iMenu');await A.wait_for_timeout(500);await A.screenshot(path='/tmp/sh/mm0.png');h=[await A.evaluate("()=>document.getElementById('menupop').getBoundingClientRect().height")];await A.add_style_tag(content=CSS)
    for i,H in enumerate((M1,M1b,M3)):
      await A.evaluate("h=>{document.querySelectorAll('.m1').forEach(e=>e.remove());document.body.insertAdjacentHTML('beforeend',h)}",H);await A.wait_for_timeout(400);h.append(await A.evaluate("()=>document.querySelector('.m1').getBoundingClientRect().height"));await A.screenshot(path='/tmp/sh/mm%d.png'%(i+1))
    print([round(x) for x in h]);await b.close()
asyncio.run(m())
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/opentype/tlwg/Loma-Bold.otf',34);w,h=540,972;T=['ตอนนี้','แบบ 1: เปิดเมนู','แบบ 1: แตะ ตัวละคร','แบบ 3: รวมหน้าเดียว']
o=Image.new('RGB',(2*(w+20)+20,2*(h+72)+20),'#f2f4fa');d=ImageDraw.Draw(o)
for i,t in enumerate(T):
  x=20+(i%2)*(w+20);y=12+(i//2)*(h+72);d.text((x+4,y+4),t,font=F,fill='#a33a2a' if i==0 else '#1f4f9a');o.paste(Image.open('/tmp/sh/mm%d.png'%i).convert('RGB').resize((w,h),Image.LANCZOS),(x,y+54))
o.save('/home/claude/mock/menu_v1.png')
