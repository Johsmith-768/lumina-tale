import sys,base64;sys.path.insert(0,'/tmp')
import h
from h import *
P='/home/claude/src/proj/';d=open(P+'handoff/drafts/icon3_draft.js').read();s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/icon3.html','w').write(s[:k]+"{"+d+"}\n"+s[k:])
T=lambda p:'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();A=await b.new_page(viewport={'width':360,'height':748});await A.goto('http://localhost:8765/icon3.html');await A.wait_for_timeout(1500)
    for k in(0,1,2):open(f'/tmp/o/ic{k+1}.png','wb').write(base64.b64decode((await A.evaluate("k=>__ic(k)",k)).split(',')[1]))
    print(await A.evaluate("()=>window.__re"))
    L=[('ปัจจุบัน',P+'online/icons/maskable-512.png')]+[(f'แบบ {c}',f'/tmp/o/ic{k}.png') for c,k in(('ก',1),('ข',2),('ค',3))]
    im=lambda u,z,q='':f"<img src='{T(u)}' style='width:{z}px;height:{z}px;border-radius:{z*.23}px;display:block;{q}'>"
    H="<meta charset=utf8><body style='margin:0'><div style='width:1080px;background:#f6f1e4;color:#2f2a44;padding:26px 36px 36px;box-sizing:border-box'><div style='text-align:center;font:600 42px Mitr;padding-bottom:20px'>ไอคอนเกม หมาป่าสามตัว (ร่าง)</div><div style='display:grid;grid-template-columns:1fr 1fr;gap:26px'>"+''.join(f"<div style='text-align:center;font:600 30px Mitr'>{im(u,470,'margin:0 auto 10px;box-shadow:0 8px 24px rgba(40,30,60,.3)')}{n}</div>" for n,u in L)+"</div><div style='font:600 30px Mitr;margin:26px 0 12px'>ขนาดจริงบนหน้าจอมือถือ</div><div style='background:linear-gradient(120deg,#35607a,#7a5a8a);border-radius:28px;padding:30px 20px;display:flex;justify-content:space-around'>"+''.join(f"<div style='color:#fff;font:400 24px Mitr;text-align:center'>{im(u,150,'margin:0 auto 8px')}Lumina Tale</div>" for n,u in L)+"</div><div style='font:600 30px Mitr;margin:26px 0 12px'>เล็กสุด (แท็บเบราว์เซอร์และแจ้งเตือน)</div><div style='background:#fff;border-radius:28px;padding:22px 20px;display:flex;justify-content:space-around'>"+''.join(im(u,56) for n,u in L)+"</div></div>"
    Q=await b.new_page(viewport={'width':1080,'height':900},device_scale_factor=1.3);open('/tmp/o/c.html','w').write(H);await Q.goto('file:///tmp/o/c.html');await Q.wait_for_timeout(600);await Q.screenshot(path=P+'private/mock/icon-wolves.png',full_page=True);await b.close()
asyncio.run(main())
