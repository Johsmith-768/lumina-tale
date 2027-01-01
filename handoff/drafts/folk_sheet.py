import base64,asyncio
from PIL import Image
from playwright.async_api import async_playwright
C=(-500,-440,450,460);T=lambda p:'data:image/'+('png' if p.endswith('png') else 'jpeg')+';base64,'+base64.b64encode(open(p,'rb').read()).decode()
def cut(n,b,o):Image.open(f'/tmp/o/{n}.png').convert('RGB').crop((int((780+b[0])*2),int((790+b[1])*2),int((780+b[2])*2),int((790+b[3])*2))).save(f'/tmp/o/{o}.jpg',quality=92)
cut('f1',C,'m1');cut('f2',C,'m2');cut('f1',(-300,240,-50,420),'z1');cut('f2',(-430,-350,-180,-170),'z2')
W='background:#f6f1e4;color:#2f2a44;width:1080px;padding:22px 34px 36px;box-sizing:border-box';H=lambda t:f"<div style='text-align:center;font:600 42px Mitr;padding-bottom:18px'>{t}</div>"
P=[('F','ลุงชาวนา','ใจดี พูดช้า รักไร่ของตัวเอง'),('B','เด็กชายดาบไม้','อยากเป็นนักผจญภัย'),('L','เด็กหญิงกับกระต่าย','ช่างถาม เห็นอะไรก่อนใคร'),('G','ยายขายดอกไม้','จำเรื่องเก่าของเมืองได้ทุกเรื่อง'),('M','หนุ่มส่งจดหมาย','รีบตลอด รู้จักทุกบ้าน'),('S','นักดนตรีพเนจร','เดินทางมาไกล ชอบเล่าเรื่อง')]
A=f"<div style='{W}'>"+H('ชาวเมือง 6 คน (ร่าง)')+"<div style='display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px'>"+''.join(f"<div style='background:#fffaf0;border-radius:24px;text-align:center;padding:0 8px 20px'><img src='{T(f'/tmp/o/fk{k}.png')}' style='width:318px;margin:-4px -4px -8px'><div style='font:600 29px Mitr'>{i+1}. {n}</div><div style='font:400 23px/1.45 Mitr;margin-top:4px'>{d}</div></div>" for i,(k,n,d) in enumerate(P))+"</div></div>"
S=1012/950
def mp(im,t,pins,z,zt,say):
    b=''.join(f"<div style='position:absolute;left:{(x-C[0])*S-21:.0f}px;top:{(y-C[1])*S-42:.0f}px;width:42px;height:42px;border-radius:50%;background:#d8404a;border:4px solid #fff;box-sizing:border-box;color:#fff;font:600 24px/34px Mitr;text-align:center;box-shadow:0 3px 8px rgba(0,0,0,.4)'>{n}</div>" for n,x,y in pins)
    bb=''.join(f"<div style='position:absolute;left:{x}px;top:{y}px;background:#fff;border-radius:16px;padding:8px 16px;font:500 25px/1.35 Mitr;white-space:nowrap;box-shadow:0 4px 12px rgba(0,0,0,.3)'>{q}<div style='position:absolute;left:{tx}px;bottom:-9px;width:20px;height:20px;background:#fff;transform:rotate(45deg)'></div></div>" for x,y,q,tx in say)
    return f"<div style='{W}'>"+H(t)+f"<div style='position:relative'><img src='{T(f'/tmp/o/{im}.jpg')}' style='width:1012px;border-radius:24px;display:block'>{b}</div><div style='font:600 30px Mitr;margin:24px 0 10px 6px'>{zt}</div><div style='position:relative'><img src='{T(f'/tmp/o/{z}.jpg')}' style='width:1012px;border-radius:24px;display:block'>{bb}</div></div>"
D=mp('m1','กลางวัน ใครอยู่ตรงไหน',[(1,-470,262),(2,-232,338),(3,-176,346),(4,-126,2),(5,192,-52),(6,-206,234)],'z1','มุมบ่อน้ำ',[(190,410,'อัศวินอย่างข้าไม่กลัวไก่!',90)][:1])
N=mp('m2','กลางคืน แวะมาที่โรงเตี๊ยม',[(1,-392,-294),(6,-322,-274),(5,-236,-268),(4,-98,132)],'z2','หน้าโรงเตี๊ยม',[(40,196,'วันนี้ข้าวออกรวงแล้วนะ',150)][:1])
async def sh():
  async with async_playwright() as p:
    b=await p.chromium.launch();Q=await b.new_page(viewport={'width':1080,'height':900},device_scale_factor=1.4)
    for n,h in(('folk',A),('folk-day',D),('folk-night',N)):
      open('/tmp/o/c.html','w').write("<meta charset=utf8><body style='margin:0'>"+h);await Q.goto('file:///tmp/o/c.html');await Q.wait_for_timeout(600);await Q.screenshot(path=f'/home/claude/src/proj/private/mock/{n}.png',full_page=True)
    await b.close()
asyncio.run(sh())
