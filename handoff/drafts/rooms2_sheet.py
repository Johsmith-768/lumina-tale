import base64,asyncio
from playwright.async_api import async_playwright
T=lambda p:'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
M='/home/claude/src/proj/private/mock/'
def tag(x,y,a,b):return f"<div style='position:absolute;left:{x}%;top:{y}%;transform:translate(-50%,-50%);background:rgba(255,250,236,.96);border-radius:18px;padding:9px 20px;text-align:center;font:600 27px/1.3 Mitr;color:#3a2f5a;box-shadow:0 4px 14px rgba(20,10,30,.35);white-space:nowrap'>🔒 {a}<div style='font:500 24px Mitr;color:#9a6410'>{b}</div></div>"
S=[('ra','rooms-a','แบบ ก · บ้านผ่าครึ่ง ต่อห้องเพิ่มทีละห้อง',tag(50,24,'ห้องใต้หลังคา','1,200,000 z')+tag(70,59,'ห้องสะสมของ','400,000 z')),('rb','rooms-b','แบบ ข · ห้องมุมเฉียง',''),('rc','rooms-c','แบบ ค · บ้านสวนมีที่ดิน','')]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();Q=await b.new_page(viewport={'width':1080,'height':900},device_scale_factor=1.3)
    for f,o,t,x in S:
      open('/tmp/o/c.html','w').write(f"<meta charset=utf8><body style='margin:0'><div style='width:1080px;background:#f6f1e4;color:#2f2a44;padding:26px 40px 34px;box-sizing:border-box'><div style='text-align:center;font:600 40px Mitr;padding-bottom:16px'>{t}</div><div style='position:relative'><img src='{T(f'/tmp/o/{f}.png')}' style='width:1000px;display:block'>{x}</div></div>")
      await Q.goto('file:///tmp/o/c.html');await Q.wait_for_timeout(500);await Q.screenshot(path=M+o+'.png',full_page=True)
    await b.close()
asyncio.run(main())
