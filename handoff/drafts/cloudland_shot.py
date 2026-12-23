import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();j=s.index("/* ---------- window ---------- */")
open('/tmp/srv/cl.html','w').write(s[:j]+open('/home/claude/mock/cloudland_draft.js').read()+"\n"+s[j:])
h.U='http://localhost:8765/cl.html'
T="const tag=(x,s,X,Y,z,c)=>{x.font=`600 ${z}px Mitr`;x.textAlign='left';const w=x.measureText(s).width+z*1.2;x.fillStyle=c||'rgba(14,18,48,.88)';x.beginPath();x.roundRect(X,Y,w,z*1.7,z*.6);x.fill();x.fillStyle='#fff';x.textBaseline='middle';x.fillText(s,X+z*.6,Y+z*.88)};"
SC="()=>{"+T+"const c=document.createElement('canvas');c.width=1080;c.height=1880;const x=c.getContext('2d');__z.scene(x,420,731,1080/420,2300,455,{L:760,w:33});tag(x,'☁️ ทะเลเมฆไร้ขอบ',26,26,34);tag(x,'เงายักษ์กำลังพาดผ่าน…',26,1800,26);return c.toDataURL()}"
MO="()=>{"+T+"""const c=document.createElement('canvas');c.width=1500;c.height=1120;const x=c.getContext('2d');const L=[['zPuff','1 ปุยเมฆงอแง','ตีแล้วแตกเป็นตัวเล็ก',5.4,370],['zRay','2 กระเบนลม','บินเป็นฝูง โฉบแล้วผลัก',4.7,370],['zKite','3 ว่าวหลงทาง','ลอยตามลม ดรอปจดหมายเก่า',4.4,350],['zCrane','4 กระเรียนแก้ว','สะท้อนเวท',4.3,370],['zJelly','5 แมงกะพรุนพายุ (มินิบอส)','ปล่อยสายฟ้าลงเป็นวง',3.2,410],['zPup','6 งูน้อยใต้เงา (หายาก)','ออกมาเฉพาะตอนเงาผ่าน',5.6,370]];L.forEach(([k,n,d,s,b],i)=>{const X=i%3*500,Y=(i/3|0)*560;x.save();x.beginPath();x.rect(X,Y,497,557);x.clip();const q=x.createLinearGradient(0,Y,0,Y+560),nt=i===5;q.addColorStop(0,nt?'#26305e':'#6fb0ee');q.addColorStop(1,nt?'#5a69a8':'#d8eefb');x.fillStyle=q;x.fillRect(X,Y,500,560);__z.cloud(x,X+250,Y+490,240,74,i+3);if(nt){x.fillStyle='rgba(20,28,80,.42)';x.fillRect(X,Y,500,560)}x.save();x.translate(X+250,Y+b+50);x.scale(s,s);__z.mon(x,k,1500);x.restore();tag(x,n,X+14,Y+14,25);tag(x,d,X+14,Y+500,20,'rgba(40,60,120,.8)');x.restore()});return c.toDataURL()}"""
SE="()=>{"+T+"""const c=document.createElement('canvas');c.width=1600;c.height=1500;const x=c.getContext('2d');let q=x.createLinearGradient(0,0,0,880);q.addColorStop(0,'#dbe9fb');q.addColorStop(1,'#a9c8ee');x.fillStyle=q;x.fillRect(0,0,1600,880);const P=s=>[40+s*.86,560+150*Math.sin(s/250+.4)];__z.serp(x,P,1560,1540,64,1800,'art');tag(x,'ตัวจริง (ผู้เล่นยังไม่เห็น)',20,18,32);
 x.save();x.beginPath();x.rect(0,884,1600,616);x.clip();q=x.createLinearGradient(0,884,0,1500);q.addColorStop(0,'#8cc6f4');q.addColorStop(1,'#cfeaf8');x.fillStyle=q;x.fillRect(0,884,1600,616);for(const[a,b,w,h,s]of[[300,1130,330,130,2],[1050,1050,380,130,4],[760,1390,420,110,6],[1450,1370,260,120,9]])__z.cloud(x,a,b,w,h,s);const P2=s=>[60+s*.88,300+92*Math.sin(s/210+.4)],h=__z.shadow(1600,616,1,P2,1530,1500,46,1800);x.globalAlpha=.6;x.drawImage(h,0,884);x.globalAlpha=1;for(const[a,b,k]of[[820,1330,'ws'],[900,1360,'6f']]){x.save();x.translate(a,b);__z.pl(x,{x:0,y:0,f:1,wk:0,mv:false,atkA:-1e9,hair:'#c86b2a',hs:6,ey:k,name:' ',wt:'sword',c:'kn'},2000);x.restore()}tag(x,'เงาที่ผู้เล่นเห็น · เทียบกับขนาดตัวละคร',20,900,32);x.restore();return c.toDataURL()}"""
GF="n=>{const c=document.createElement('canvas');c.width=440;c.height=766;const x=c.getContext('2d'),N=54,p=n/N,k=Math.min(1,Math.max(0,Math.min((p-.04)/.14,(1-p)/.14)));__z.scene(x,420,731,440/420,1000+n*95,-120+p*1900,{k,L:800,w:35});return c.toDataURL('image/png')}"
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=1);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(1000);await A.evaluate("document.fonts.load('600 20px Mitr','ก')")
    for k,j in(('scene',SC),('monsters',MO),('serpent',SE)):open(f'/home/claude/mock/cloudland_{k}.png','wb').write(base64.b64decode((await A.evaluate(j)).split(',')[1]))
    if len(sys.argv)>1:
      for i in range(54):open(f'/tmp/cl{i:02d}.png','wb').write(base64.b64decode((await A.evaluate(GF,i)).split(',')[1]))
    print(errs[:3]);await b.close()
asyncio.run(m())

if len(sys.argv)>1:
  from PIL import Image
  F=[Image.open(f'/tmp/cl{i:02d}.png').convert('RGB') for i in range(54)];P=F[24].quantize(250);Q=[f.quantize(palette=P,dither=0) for f in F]
  Q[0].save('/home/claude/mock/cloudland_shadow.gif',save_all=True,append_images=Q[1:],duration=110,loop=0,optimize=False)
  o=Image.new('RGB',(440*4,766))
  for k,i in enumerate((8,18,28,42)):o.paste(F[i],(k*440,0))
  o.save('/tmp/clchk.png')
