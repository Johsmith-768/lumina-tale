import sys,base64;sys.path.insert(0,'/tmp')
import h
from h import *
D='/home/claude/src/proj/handoff/drafts/'
s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/town4.html','w').write(s[:k]+"{"+open(D+"town4_draft.js").read()+"}\n"+s[k:]);page.__globals__['U']='http://localhost:8765/town4.html'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':900,'height':900},device_scale_factor=2,locale='th-TH');A=await page(ctx,e,'x',sv('คุณ','kn',60,'main',[],1000,50))
    await A.evaluate("()=>__g['((me.tut=9,me.x=me.tx=1600,me.y=me.ty=1700,0))']");await A.wait_for_timeout(5000)
    for n,N,K in(('k1',0,'B'),('k2',0,'AB'),('k3',1,'A')):
      u=await A.evaluate("a=>{window.__night=a[0];window.__kp=a[1];return a[0]?window.__town(2,1560,1580):window.__town(3,1000,860)}",[N,K]);open(f'/tmp/o/{n}.png','wb').write(base64.b64decode(u.split(',')[1]))
    for k in 'AB':open(f'/tmp/o/inn{k}.png','wb').write(base64.b64decode((await A.evaluate("k=>window.__inn(k,8,0)",k)).split(',')[1]))
    print(await A.evaluate("()=>[window.__te,window.__ie]"),e[:3]);await b.close()
asyncio.run(main())
from PIL import Image

for n in('k1','k2','k3'):
    I=Image.open(f'/tmp/o/{n}.png').convert('RGB');q=n=='k3';X=lambda x:int(((780+x)*2) if q else (500+x)*3);Y=lambda y:int(((790+y)*2) if q else (430+y)*3);I.crop((X(-452),Y(-364),X(-116),Y(-204))).save(f'/tmp/o/{n}.jpg',quality=93)
T=lambda p:'data:image/'+('png' if p.endswith('png') else 'jpeg')+';base64,'+base64.b64encode(open(p,'rb').read()).decode()
bub=lambda x,y,t,tail:f"<div style='position:absolute;{x};top:{y}px;background:#fff;border-radius:18px;padding:10px 18px;font:500 25px/1.4 Mitr;color:#2f2a44;box-shadow:0 4px 14px rgba(40,30,20,.3);white-space:nowrap'>{t}<div style='position:absolute;{tail};bottom:-11px;width:24px;height:24px;background:#fff;transform:rotate(45deg);border-radius:3px'></div></div>"
sc=lambda n,t,b:f"<div style='font:600 30px Mitr;margin:26px 0 10px 6px'>{t}</div><div style='position:relative'><img src='{T(f'/tmp/o/{n}.jpg')}' style='width:1012px;border-radius:24px;display:block'>{b}</div>"
H="<div style='width:1080px;background:#f6f1e4;color:#2f2a44;padding:22px 34px 36px;box-sizing:border-box'><div style='text-align:center;font:600 42px Mitr;padding-bottom:16px'>สามีภรรยาแห่งโรงเตี๊ยม (ร่าง)</div><div style='background:#fffaf0;border-radius:26px;display:flex;justify-content:center;padding:0 0 20px'>"+''.join(f"<div style='text-align:center;margin:0 -34px'><img src='{T(f'/tmp/o/inn{k}.png')}' style='width:520px;margin-top:-34px;{f}'><div style='font:600 32px Mitr;color:{c};margin-top:-16px'>{t}</div></div>" for k,f,t,c in(('B','','ภรรยา เวรกลางวัน','#33426f'),('A','transform:scaleX(-1)','สามี เวรกลางคืน','#8a3348')))+"</div>"
H+=sc('k1','กลางวัน',bub('left:470px',152,'ยินดีต้อนรับค่ะ วันนี้พักกี่คืนดีคะ','left:26px'))+sc('k2','ตอนเปลี่ยนเวร',bub('right:600px',148,'ผ้าพันคอล่ะ ข้างนอกหนาวนะ','right:16px')+bub('left:560px',148,'อยู่นี่แล้วจ้ะ','left:16px'))+sc('k3','กลางคืน',bub('left:470px',152,'ดึกแล้วนะครับ ห้องอุ่นไว้แล้ว','left:26px'))+"</div>"
open('/tmp/o/c.html','w').write("<meta charset=utf8><body style='margin:0'>"+H)
async def sh():
  async with async_playwright() as p:
    b=await p.chromium.launch();P=await b.new_page(viewport={'width':1080,'height':900},device_scale_factor=1.4);await P.goto('file:///tmp/o/c.html');await P.wait_for_timeout(700);await P.screenshot(path='/home/claude/src/proj/private/mock/inn-couple.png',full_page=True);await b.close()
asyncio.run(sh())
