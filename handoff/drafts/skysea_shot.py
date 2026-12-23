import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();j=s.index("/* ---------- window ---------- */");R=lambda f:open('/home/claude/mock/'+f).read()
open('/tmp/srv/cl.html','w').write(s[:j]+R('cloudland_draft.js')+"\n"+R('skysea_draft.js')+"\n"+s[j:])
h.U='http://localhost:8765/cl.html'
T="const tag=(x,s,X,Y,z,c)=>{x.font=`600 ${z}px Mitr`;x.textAlign='left';const w=x.measureText(s).width+z*1.2;x.fillStyle=c||'rgba(10,28,72,.88)';x.beginPath();x.roundRect(X,Y,w,z*1.7,z*.6);x.fill();x.fillStyle='#fff';x.textBaseline='middle';x.fillText(s,X+z*.6,Y+z*.88)};"
SC="k=>{"+T+"const c=document.createElement('canvas');c.width=1080;c.height=1880;const x=c.getContext('2d');__z.sea(x,420,731,1080/420,2300,455,{L:760,w:33,k});tag(x,'🌊 ขอบฟ้ามหาสมุทร',26,26,34);if(k)tag(x,'เงายักษ์กำลังพาดผ่าน…',26,1800,26);return c.toDataURL()}"
MO="()=>{"+T+"""const c=document.createElement('canvas');c.width=1080;c.height=2300;const x=c.getContext('2d');const L=[['sPuffer','1 ปักเป้าก้อนเมฆ','โดนตีแล้วพองตัว ดันคนออก',5,300],['sStar','2 ดาวทะเลดาวตก','พุ่งลงมาเป็นดาวตก',5.2,310],['sHorse','3 ม้าน้ำสายลม','ว่องไว ยิงลมใส่จากไกล',3.9,345],['zRay','4 กระเบนฟ้า','มาเป็นฝูง โฉบแล้วผลัก',4.3,320],['sSquid','5 หมึกหมอก','พ่นหมึกเป็นหมอกบังตา',3.5,335],['sTurtle','6 เต่าแบกเกาะ','เกราะหนา เดินช้า',4.2,320],['sShark','7 ฉลามคลื่นเมฆ','โผล่แค่ครีบ แล้วกระโจนกัด',4.1,315],['sAngler','8 ปลาโคมดาว','ใช้แสงดาวล่อเข้าไปใกล้',4.3,335],['zJelly','9 แมงกะพรุนพายุ (มินิบอส)','ปล่อยสายฟ้าเป็นวง',2.75,372],['zPup','10 งูน้อยใต้เงา (หายาก)','ออกมาเฉพาะตอนเงาผ่าน',4.8,320]];L.forEach(([k,n,d,s,b],i)=>{const X=i%2*540,Y=(i/2|0)*460;x.save();x.beginPath();x.rect(X,Y,538,458);x.clip();const nt=i===9||i===7,q=x.createLinearGradient(0,Y,0,Y+460);q.addColorStop(0,nt?'#1c2f78':'#48b6e4');q.addColorStop(1,nt?'#2f62ac':'#2a86cc');x.fillStyle=q;x.fillRect(X,Y,540,460);x.globalAlpha=nt?.3:.6;x.drawImage(__z.caus(420,731,0,3000+i*900),0,60,168,143,X,Y,540,460);x.globalAlpha=1;__z.isle(x,X+270,Y+425,235,52,i+3);if(nt){x.fillStyle='rgba(16,26,90,.42)';x.fillRect(X,Y,540,460)}x.save();x.translate(X+270,Y+b+62);x.scale(s,s);__z.mon(x,k,1500);x.restore();tag(x,n,X+14,Y+14,27);tag(x,d,X+14,Y+408,22,'rgba(14,50,110,.86)');x.restore()});return c.toDataURL()}"""
GF="n=>{const c=document.createElement('canvas');c.width=440;c.height=766;const x=c.getContext('2d'),N=54,p=n/N,k=Math.min(1,Math.max(0,Math.min((p-.04)/.14,(1-p)/.14)));__z.sea(x,420,731,440/420,1000+n*95,-120+p*1900,{k,L:800,w:35});return c.toDataURL('image/png')}"
O='/home/claude/mock/skysea_'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=1);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(1000);await A.evaluate("document.fonts.load('600 20px Mitr','ก')")
    for k,j,a in(('scene',SC,0),('shadow',SC,1),('monsters',MO,None)):open(f'{O}{k}.png','wb').write(base64.b64decode((await A.evaluate(j,a)).split(',')[1]))
    if len(sys.argv)>1:
      for i in range(54):open(f'/tmp/cl{i:02d}.png','wb').write(base64.b64decode((await A.evaluate(GF,i)).split(',')[1]))
    print(errs[:3]);await b.close()
asyncio.run(m())
if len(sys.argv)>1:
  from PIL import Image
  F=[Image.open(f'/tmp/cl{i:02d}.png').convert('RGB') for i in range(54)];P=F[24].quantize(250);Q=[f.quantize(palette=P,dither=0) for f in F]
  Q[0].save(O+'shadow.gif',save_all=True,append_images=Q[1:],duration=110,loop=0,optimize=False)
