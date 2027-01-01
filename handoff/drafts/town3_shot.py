import sys,base64;sys.path.insert(0,'/tmp')
import h
from h import *
D='/home/claude/src/proj/handoff/drafts/'
s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/town3.html','w').write(s[:k]+"{"+open(D+"town3_draft.js").read()+"}\n"+s[k:]);page.__globals__['U']='http://localhost:8765/town3.html'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':900,'height':900},device_scale_factor=2,locale='th-TH');A=await page(ctx,e,'x',sv('คุณ','kn',60,'main',[],1000,50))
    await A.evaluate("()=>__g['((me.tut=9,me.x=me.tx=1600,me.y=me.ty=1700,0))']");await A.wait_for_timeout(5000)
    u=await A.evaluate("()=>window.__town(2,1560,1580)");open('/tmp/o/t3raw.png','wb').write(base64.b64decode(u.split(',')[1]));print(await A.evaluate("()=>[window.__te,JSON.stringify(window.__names)]"),await A.evaluate("()=>__g['der(me).spd||der(me).ms||JSON.stringify(der(me))']"),e[:3]);await b.close()
asyncio.run(main())
from PIL import Image
R=Image.open('/tmp/o/t3raw.png').convert('RGB');R.crop((0,20,3120,3140)).resize((1560,1560),Image.LANCZOS).save('/tmp/o/t3.jpg',quality=92)
def crop(cx,cy,n):R.crop((1560+cx*2-360,1580+cy*2-700,1560+cx*2+360,1580+cy*2+700)).save(f'/tmp/o/t3p{n}.jpg',quality=92)
crop(0,60,0);crop(330,330,1);crop(-470,-40,2)
T=lambda p:'data:image/jpeg;base64,'+base64.b64encode(open(p,'rb').read()).decode()
Q=[('ร้านยา',-225,-78,0),('พยาบาล',225,-76,0),('ช่างตีบวก',-225,232,0),('ลูมิ · คลัง',225,232,0),('หอกิลด์',-262,-352,1),('กระดานภารกิจ',180,-372,1),('หอคอยเวท',476,-350,1),('พ่อค้าอุปกรณ์',-462,-90,2),('ช่างประดิษฐ์',-470,218,2),('ลานฝึกอาชีพ',-330,500,2),('ลานประลอง',-492,-4,2),('ช่างทำผม',470,-90,3),('ลานเทศกาล',462,156,3),('โรงเตี๊ยม',457,532,3),('นายหน้าตลาด',190,412,3),('แผงผู้เล่น',190,522,3),('เบิร์ก',322,-716,1)]
C=['#c8452e','#3a56b0','#8a5a2a','#7a3f9a']
async def sheet():
  async with async_playwright() as p:
    x=await p.chromium.launch();c=await x.new_page(viewport={'width':1080,'height':1500},device_scale_factor=1.5);await c.goto('http://localhost:8765/town3.html');css=await c.evaluate("()=>[...document.querySelectorAll('style')].map(s=>s.textContent).filter(t=>t.includes('@font-face')).join('')")
    k=1080/1560;ZN=f"<div style='position:absolute;left:{540-604*k:.0f}px;top:{540-648*k:.0f}px;width:{1208*k:.0f}px;height:{1262*k:.0f}px;border:5px dashed #2f6bff;border-radius:14px;box-sizing:border-box;box-shadow:0 0 0 2px #ffffffb0,inset 0 0 0 2px #ffffffb0'></div><div style='position:absolute;left:{540-400*k:.0f}px;top:{540-390*k:.0f}px;width:{800*k:.0f}px;height:{800*k:.0f}px;border:4px dotted #ffffffd8;border-radius:50%;box-sizing:border-box'></div>";tag=lambda n,a,b,q:f"<div style='position:absolute;left:{540+a*k:.0f}px;top:{540+(b+10)*k:.0f}px;transform:translate(-50%,0);background:{C[q]};color:#fff;font:600 20px/1.25 Mitr;padding:2px 11px;border-radius:12px;white-space:nowrap;box-shadow:0 0 0 2px #fff'>{n}</div>"
    A="<div style='width:1080px;background:#f6f1e4;color:#2f2a44;padding-bottom:26px'><div style='text-align:center;font:600 42px Mitr;padding:22px 0 16px'>ผังเมืองสี่เหลี่ยม (ร่าง)</div>"+f"<div style='position:relative;width:1080px;height:1080px;overflow:hidden'><img src='{T('/tmp/o/t3.jpg')}' style='width:1080px;display:block'>"+ZN+''.join(tag(*q) for q in Q)+"</div><div style='display:grid;grid-template-columns:1fr 1fr;gap:12px 30px;padding:22px 34px 0;font:500 26px/1.35 Mitr'>"+''.join(f"<div><span style='display:inline-block;width:24px;height:24px;border-radius:8px;background:{C[i]};vertical-align:-4px;margin-right:12px'></span>{t}</div>" for i,t in enumerate(['รอบรูปปั้น: ร้านที่ใช้บ่อยสุด','ฝั่งเหนือ: กิลด์และภารกิจ','ฝั่งตะวันตก: งานช่างและการฝึก','ฝั่งตะวันออก: ตลาดและที่พัก']))+"<div><span style='display:inline-block;width:30px;border-top:5px dashed #2f6bff;vertical-align:7px;margin-right:10px'></span>เขตปลอดภัยใหม่</div><div><span style='display:inline-block;width:30px;border-top:5px dotted #a89a80;vertical-align:7px;margin-right:10px'></span>เขตปลอดภัยเดิม (วงกลม)</div>"+"</div></div>"
    B="<div style='width:1080px;background:#f6f1e4;color:#2f2a44;padding:22px 0 28px;text-align:center'><div style='font:600 40px Mitr;margin-bottom:18px'>มุมมองบนมือถือ</div><div style='display:flex;justify-content:center;gap:22px'>"+''.join(f"<div><img src='{T(f'/tmp/o/t3p{i}.jpg')}' style='width:330px;border-radius:26px;box-shadow:0 0 0 5px #2f2a44'><div style='font:500 26px Mitr;margin-top:14px'>{t}</div></div>" for i,t in enumerate(['1. จุดเกิดหน้ารูปปั้น','2. ตลาดและโรงเตี๊ยม','3. ในกำแพงปลอดภัย']))+"</div></div>"
    for n,H in(('town3',A),('town3-phone',B)):
      await c.evaluate("h=>{document.open();document.write(h);document.close()}",'<base href="http://localhost:8765/"><style>'+css+'body{margin:0}</style><div id=z style="width:1080px">'+H+'</div>');await c.wait_for_timeout(1500);await c.locator('#z').screenshot(path=f'/home/claude/src/proj/private/mock/{n}.png')
    await x.close()
asyncio.run(sheet())
