# after fade3_shot.py: phone view (half coloured) and the before/after sheet
import numpy as np,cv2,asyncio,base64,sys
from PIL import Image
sys.path.insert(0,'/tmp')
I=lambda n:cv2.imread('/tmp/o/'+n)[:,:,:3]
def mix(a,b,C,seed=4): # C: circles of colour x,y,r (scene units)
    H,W=a.shape[:2];r=np.random.default_rng(seed);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)/3
    n=cv2.resize(r.random((19,18)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);n2=cv2.resize(r.random((120,114)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    f=np.full((H,W),-9,np.float32)
    for x,y,q in C:f=np.maximum(f,1-np.hypot(xx-x,(yy-y)*1.12)/q)
    f=f+(n-.5)*.4+(n2-.5)*.09;m=np.clip(f*9,0,1)[...,None];o=a*(1-m)+b*m
    e=np.exp(-((f-.03)/.04)**2)[...,None]*.6;return np.clip(o*(1-e)+np.array([255,214,226],np.float32)*e,0,255).astype(np.uint8)
ph=mix(I('f3_ph0.png'),I('f3_ph1.png'),[(318,372,150)])[:,480:1560];im=Image.fromarray(ph[:,:,::-1]).convert('RGBA');im.alpha_composite(Image.open('/tmp/o/fs_hud.png').convert('RGBA'));
full=mix(I('f3_map0.png'),I('f3_map1.png'),[(262,392,150),(60,700,190),(690,250,170)],9)
from PIL import ImageDraw
mm=Image.fromarray(full[:,:,::-1]).resize((226,226),Image.LANCZOS);k=Image.new('L',(904,904),0);ImageDraw.Draw(k).rounded_rectangle((0,0,903,903),64,fill=255);k=k.resize((226,226),Image.LANCZOS);im.paste(mm,(826,29),k);d=ImageDraw.Draw(im);d.ellipse((826+101,29+110,826+117,29+126),fill='#fff',outline='#1f1b46',width=3)
im.convert('RGB').save('/tmp/o/f3_phone.png')
from playwright.async_api import async_playwright
im=lambda k:'data:image/png;base64,'+base64.b64encode(open('/tmp/o/'+k,'rb').read()).decode()
P=[('well','บ่อคืนสี','โซ่หมึกขาด สีกลับมา'),('house','บ้านที่ถูกลบ','ครึ่งหลังหลุดเป็นเศษ'),('arch','ซุ้มป้ายชื่อ','ชื่อถูกขีดทิ้ง'),('tree','ต้นใบกระดาษ','หมึกหยดจากพุ่ม'),('quill','ต้นปากกาขนนก','ขนนกปักดินสูงเท่าต้นไม้'),('books','กองหนังสือยักษ์','เรียงเป็นบันไดหน้าผาด้วย'),('statue','รูปปั้นไร้หน้า','ใบหน้าถูกถูจนเลือน'),('frame','กรอบภาพความทรงจำ','เห็นบ้านเดิมเมื่อสีกลับ')]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':1240,'height':900});a=await c.new_page();await a.goto('http://localhost:8765/fade3.html');css=await a.evaluate("()=>[...document.querySelectorAll('style')].map(s=>s.textContent).filter(t=>t.includes('@font-face')).join('')")
    cap="font:600 34px Mitr;margin:22px 4px 10px";big=lambda k,t:f"<div style='{cap}'>{t}</div><img src='{im(k)}' style='width:1180px;height:1245px;border-radius:24px;display:block'>"
    H="<div style='width:1240px;background:#ece7f3;padding:14px 30px 34px;box-sizing:border-box;font-family:Mitr;color:#1f1b46'>"+big('f3_map0.png','ตอนเข้าไปครั้งแรก ทุ่งถูกลืม')+big('f3_map1.png','หลังคืนสีครบ 8 จุด')+f"<div style='{cap}'>ของในแผนที่ ก่อนและหลังคืนสี</div><div style='display:grid;grid-template-columns:1fr 1fr;gap:18px'>"+''.join(f"<div style='border-radius:22px;overflow:hidden;background:linear-gradient(90deg,#d9d2e6 50%,#8ecb62 50%);text-align:center'><div style='display:grid;grid-template-columns:1fr 1fr;padding:14px 0 6px'><img src='{im('f3_'+k+'0.png')}' style='height:250px;max-width:280px;object-fit:contain;margin:auto'><img src='{im('f3_'+k+'1.png')}' style='height:250px;max-width:280px;object-fit:contain;margin:auto'></div><div style='background:#fff;padding:8px 6px 12px'><div style='font:600 32px Mitr'>{n}</div><div style='font:400 25px Mitr'>{d}</div></div></div>" for k,n,d in P)+"</div></div>"
    q=await c.new_page();await q.set_content('<style>'+css+'body{margin:0}</style>'+H);await q.wait_for_timeout(900);await (await q.query_selector('body>div')).screenshot(path='/tmp/o/f3_sheet.png');await b.close()
asyncio.run(m())
