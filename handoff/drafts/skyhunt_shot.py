import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();j=s.index("/* ---------- window ---------- */");R=lambda f:open('/home/claude/mock/'+f).read()
open('/tmp/srv/cl.html','w').write(s[:j]+R('cloudland_draft.js')+"\n"+R('skysea_draft.js')+"\n"+R('skyhunt_draft.js')+"\n"+s[j:])
h.U='http://localhost:8765/cl.html'
T="const tag=(x,s,X,Y,z,c)=>{x.font=`600 ${z}px Mitr`;x.textAlign='left';const w=x.measureText(s).width+z*1.2;x.fillStyle=c||'rgba(10,28,72,.88)';x.beginPath();x.roundRect(X,Y,w,z*1.7,z*.6);x.fill();x.fillStyle='#fff';x.textBaseline='middle';x.fillText(s,X+z*.6,Y+z*.88)};"
SC="k=>{"+T+"const c=document.createElement('canvas');c.width=1080;c.height=1880;const x=c.getContext('2d');__z.sea(x,420,731,1080/420,2300,455,{L:760,w:33,k});tag(x,'🌊 ขอบฟ้ามหาสมุทร',26,26,34);if(k)tag(x,'เงายักษ์กำลังพาดผ่าน…',26,1800,26);return c.toDataURL()}"
MO="()=>{"+T+"""const c=document.createElement('canvas');c.width=1080;c.height=2760;const x=c.getContext('2d');const L=[['hHawk','1 เหยี่ยวล่าเมฆ','โฉบจากที่สูง กรงเล็บฉีก',3,335],['hShark','2 ฉลามคลื่นเมฆ','ได้กลิ่นเลือดแล้วคลั่ง',3.8,320],['hRay','3 กระเบนเงี่ยงพิษ','ล่าเป็นฝูง หางแทงพิษ',3.6,320],['hPuffer','4 ปักเป้าเขี้ยวหนาม','พองแล้วยิงหนามรอบตัว',4.5,320],['hStar','5 ดาวทะเลเพลิง','พุ่งลงเกาะแล้วกัด',5,325],['hHorse','6 ม้าน้ำมังกร','ว่องไว งับแล้วถอย',3.7,340],['hSquid','7 หมึกตะขอ','รัดไว้ พ่นหมึกบังตา',3.1,335],['hTurtle','8 เต่ากระดองหนาม','งับแรงมาก สะท้อนดาเมจ',3.7,315],['hAngler','9 ปลาโคมดาวลวง','ล่อด้วยแสง แล้วกลืน',3.9,335],['fPup','10 งูน้อยใต้เงา (หายาก)','ออกมาเฉพาะตอนเงาผ่าน',4.8,320],['fJelly','11 แมงกะพรุนพายุ (มินิบอส)','ปล่อยสายฟ้าเป็นวง',2.75,372],['hOrca','12 วาฬเพชฌฆาตฟ้า (บอสแมพ)','จ่าฝูงบนสุดของที่นี่',1.75,300]];L.forEach(([k,n,d,s,b],i)=>{const X=i%2*540,Y=(i/2|0)*460;x.save();x.beginPath();x.rect(X,Y,538,458);x.clip();const nt=i===9||i===8,q=x.createLinearGradient(0,Y,0,Y+460);q.addColorStop(0,nt?'#1c2f78':'#3f9cc8');q.addColorStop(1,nt?'#2f62ac':'#1f5e9e');x.fillStyle=q;x.fillRect(X,Y,540,460);x.globalAlpha=nt?.3:.6;x.drawImage(__z.caus(420,731,0,3000+i*900),0,60,168,143,X,Y,540,460);x.globalAlpha=1;__z.isle(x,X+270,Y+425,235,52,i+3);if(nt){x.fillStyle='rgba(16,26,90,.42)';x.fillRect(X,Y,540,460)}x.save();x.translate(X+270,Y+b+62);x.scale(s,s);__z.mon(x,k,1500);x.restore();tag(x,n,X+14,Y+14,27);tag(x,d,X+14,Y+408,22,'rgba(14,50,110,.86)');x.restore()});return c.toDataURL()}"""
GF="n=>{const c=document.createElement('canvas');c.width=440;c.height=766;const x=c.getContext('2d'),N=54,p=n/N,k=Math.min(1,Math.max(0,Math.min((p-.04)/.14,(1-p)/.14)));__z.sea(x,420,731,440/420,1000+n*95,-120+p*1900,{k,L:800,w:35});return c.toDataURL('image/png')}"
DG="()=>{"+T+"""const c=document.createElement('canvas');c.width=1080;c.height=1880;const x=c.getContext('2d');__z.sea(x,420,731,1080/420,5200,455,{L:760,w:33,k:0});
 x.save();x.globalCompositeOperation='multiply';x.fillStyle='rgba(150,120,170,.42)';x.fillRect(0,0,1080,1880);x.restore();
 let q=x.createRadialGradient(540,1000,430,540,1000,1150);q.addColorStop(0,'rgba(150,0,24,0)');q.addColorStop(.6,'rgba(140,0,24,.34)');q.addColorStop(1,'rgba(90,0,20,.86)');x.fillStyle=q;x.fillRect(0,0,1080,1880);
 const R=(X,Y,w,h,c,r)=>{x.fillStyle=c;x.beginPath();x.roundRect(X,Y,w,h,r||14);x.fill()};
 R(26,104,470,150,'rgba(10,12,34,.86)',22);x.font='600 27px Mitr';x.textBaseline='middle';x.textAlign='left';
 [['HP','1,480 / 8,160',.18,'#ff3a4a'],['ลมหายใจ','32%',.32,'#6ad8ff']].forEach(([n,v,k,co],i)=>{const Y=124+i*64;x.fillStyle='#fff';x.fillText(n,48,Y+20);R(176,Y+4,298,34,'rgba(255,255,255,.16)',17);R(176,Y+4,298*k,34,co,17);x.fillStyle='#fff';x.textAlign='right';x.font='600 23px Mitr';x.fillText(v,462,Y+22);x.textAlign='left';x.font='600 27px Mitr'});
 tag(x,'🩸 นักล่าได้กลิ่นเลือดของคุณ!',250,1660,36,'rgba(150,10,34,.94)');tag(x,'💨 ลมแรงกำลังมา · เกาะเมฆไว้',300,1746,30,'rgba(12,40,92,.9)');return c.toDataURL()}"""
GT="()=>{"+T+"""const c=document.createElement('canvas');c.width=1080;c.height=1200;const x=c.getContext('2d');x.save();x.filter='blur(7px)';__z.sea(x,420,731,1080/420,2300,455,{L:760,w:33,k:0});x.restore();x.fillStyle='rgba(8,12,40,.5)';x.fillRect(0,0,1080,1200);
 const R=(X,Y,w,h,c,r)=>{x.fillStyle=c;x.beginPath();x.roundRect(X,Y,w,h,r||18);x.fill()},t=(s,X,Y,z,c,al)=>{x.font=`600 ${z}px Mitr`;x.fillStyle=c;x.textAlign=al||'left';x.textBaseline='middle';x.fillText(s,X,Y)};
 R(60,50,960,1100,'rgba(16,22,58,.96)',40);t('🌊 ขอบฟ้ามหาสมุทร',540,122,48,'#fff','center');t('สวยงาม… แต่ไม่มีใครมาช่วยคุณ',540,184,30,'#ffb0a0','center');
 [['🪽','ปีก','สวมอยู่',1],['🎖️','เลเวล 115 ขึ้นไป','ตอนนี้ 118',1],['🧪','ยาฟื้น HP อย่างน้อย 30','มี 12',0],['🌿','ยาถอนพิษ (กระเบนเงี่ยงพิษ)','ไม่มี',0],['🫧','ฟองอากาศ (เติมลมหายใจ)','มี 5',1]].forEach(([e,n,v,ok],i)=>{const Y=234+i*116;R(100,Y,880,98,ok?'rgba(70,200,150,.16)':'rgba(255,70,80,.2)');t(e,130,Y+50,44,'#fff');t(n,206,Y+50,32,'#fff');t((ok?'✔ ':'✖ ')+v,956,Y+50,30,ok?'#7af0b8':'#ff8a8a','right')});
 t('ความพร้อม 3/5 · อันตรายมาก ☠️☠️☠️',540,858,36,'#ffd060','center');R(100,914,880,96,'#3aa88a',28);t('กลับไปเตรียมตัวก่อน',540,963,36,'#fff','center');R(100,1028,880,86,'rgba(190,40,60,.92)',28);t('เข้าไปทั้งอย่างนี้',540,1072,33,'#fff','center');return c.toDataURL()}"""
O='/home/claude/mock/skyhunt_'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=1);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(1000);await A.evaluate("document.fonts.load('600 20px Mitr','ก')")
    for k,j,a in(('scene',SC,0),('shadow',SC,1),('monsters',MO,None),('danger',DG,None),('gate',GT,None)):open(f'{O}{k}.png','wb').write(base64.b64decode((await A.evaluate(j,a)).split(',')[1]))
    if len(sys.argv)>1:
      for i in range(54):open(f'/tmp/cl{i:02d}.png','wb').write(base64.b64decode((await A.evaluate(GF,i)).split(',')[1]))
    print(errs[:3]);await b.close()
asyncio.run(m())
if len(sys.argv)>1:
  from PIL import Image
  F=[Image.open(f'/tmp/cl{i:02d}.png').convert('RGB') for i in range(54)];P=F[24].quantize(250);Q=[f.quantize(palette=P,dither=0) for f in F]
  Q[0].save(O+'shadow.gif',save_all=True,append_images=Q[1:],duration=110,loop=0,optimize=False)
