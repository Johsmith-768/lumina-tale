import asyncio,sys,base64,re
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
P='/home/claude/src/proj/handoff/drafts/'
s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/g3.html','w').write(s[:k]+open(P+'guard3_draft.js').read()+"\n"+s[k:]);h.U='http://localhost:8765/g3.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(1200)
    U={}
    for n,q in(('a',"[['a',72,150,1]],150,162,6"),('b',"[['b',82,146,.97]],162,162,6"),('c',"[['c',68,150,1]],150,162,6"),('g',"[['kn',30,96,1],['a',110,96,.66],['b',215,96,.66],['c',312,96,.66]],372,108,4"),('ha',"[['a',50,186,1.6]],100,80,6"),('hb',"[['b',44,182,1.6]],100,80,6"),('hc',"[['c',50,190,1.6]],100,80,6")):
      U[n]=await A.evaluate("()=>__gd3.pic("+q+")");open('/tmp/o/g3_%s.png'%n,'wb').write(base64.b64decode(U[n].split(',')[1]))
    css=await A.evaluate("()=>[...document.querySelectorAll('style')].map(s=>s.textContent).filter(t=>t.includes('@font-face')).join('')");css=re.sub(r'url\(["\']?fonts/','url(http://localhost:8765/fonts/',css)
    card=lambda k,n,c,r,d,bg:f"<div style='display:flex;align-items:center;background:{bg};border-radius:30px;margin-bottom:20px;overflow:hidden'><img src='{U[k]}' style='width:560px;display:block;flex:none'><div style='padding:20px 30px 20px 6px;text-align:left'><div style='font:600 48px/1.2 Mitr;color:{c}'>{n}</div><div style='font:500 32px/1.35 Mitr;margin:8px 0 16px'>{r}</div><div style='font:400 27px/1.5 Mitr;color:#e6def6'>{d}</div></div></div>"
    H=f"""<div id=o style='width:1080px;box-sizing:border-box;background:#1a1536;padding:32px 26px 34px;font-family:Mitr;color:#fff;text-align:center'>
<div style='font:600 54px/1.25 Mitr;color:#ffe49a'>ผู้พิทักษ์ทองคำทั้งสาม</div><div style='font:400 29px Mitr;color:#d5ccee;margin:4px 0 24px'>เกราะสามชุด ส่งต่อกันมาหลายรุ่น</div>
{card('a','ป้อมสุริยัน','#ffd266','นิ่งที่สุด กันได้นานที่สุด','โล่ใหญ่ตั้งติดพื้น<br>หงอนรัศมีดวงอาทิตย์<br>ผ้าคลุมขาว','linear-gradient(120deg,#6a3a3e,#3a2350)')}
{card('b','อัศวินปีกทอง','#fff0b0','มาถึงก่อนใคร','โน้มตัววิ่ง โล่นำหน้า<br>ผ้าคลุมเป็นขนนกยาว<br>ช่องตาแสงสีฟ้า','linear-gradient(120deg,#33609a,#2c2a66)')}
{card('c','ผู้พิทักษ์ดาวรุ่ง','#ffdcb8','ชี้ทางไปที่ปลอดภัย','หอกปลายดาวส่องทาง<br>เกราะเหลี่ยมเหมือนอัญมณี<br>ผ้าคลุมกลางคืน ชายสีรุ่งเช้า','linear-gradient(120deg,#6b4a86,#26235c)')}
<div style='background:#86ab78;border-radius:30px;padding:10px 0 16px;color:#22331f'><img src='{U['g']}' style='width:1000px;display:block;margin:auto'><div style='font:500 30px Mitr'>เทียบขนาดกับผู้เล่น</div></div>
<div style='font:400 29px/1.5 Mitr;color:#ffe9b8;margin-top:22px'>ปมผ้าที่เข็มขัด หนึ่งปมคือหนึ่งคนที่เคยใส่ชุดนี้</div></div>"""
    q=await ctx.new_page();await q.set_viewport_size({'width':1080,'height':900});await q.goto('http://localhost:8765/fonts/');await q.set_content('<style>'+css+'body{margin:0}</style>'+H);await q.wait_for_timeout(1500);await (await q.query_selector('#o')).screenshot(path='/tmp/o/guardians.png',scale='css')
    print(e[:3]);await b.close()
asyncio.run(m())
