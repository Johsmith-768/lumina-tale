import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();a="/* ===== v0.9.937 ตะเกียงดวงใจ";i=s.index(a);j=s.index("/* ---------- window ---------- */",i)
open('/tmp/srv/sf.html','w').write(s[:j]+open('/home/claude/mock/storm_feet_draft.js').read()+"\n"+open('/home/claude/mock/storm_burst_draft.js').read()+"\n"+s[j:])
h.U='http://localhost:8765/sf.html'
COM=r"""let NM;const CH=[['kn','#c86b2a',6],['nv','#3c5ac8',18],['sw','#e0b84a',7],['ac','#a8502a',11],['nv','#8e2f42',11]],NM0=['รองเท้าปีกสายฟ้า','รอยเท้าอสนี','พื้นแตกสายฟ้า','เมฆพายุรองเท้า','ดอกบัวสายฟ้า'];const B={f:1,wk:0,mv:false,atkA:-1e9,x:0,y:0};
 const tag=(x,s,X,Y,z)=>{x.font=`600 ${z}px Mitr`;const w=x.measureText(s).width+z*1.2;x.fillStyle='rgba(14,18,48,.92)';x.beginPath();x.roundRect(X,Y,w,z*1.7,z*.6);x.fill();x.fillStyle='#fff';x.textBaseline='middle';x.fillText(s,X+z*.6,Y+z*.88)};
 const bg=(x,X,Y,W,H,hz)=>{let q=x.createLinearGradient(0,Y,0,Y+H);q.addColorStop(0,'#222e5c');q.addColorStop(1,'#31486a');x.fillStyle=q;x.fillRect(X,Y,W,H);q=x.createLinearGradient(0,Y+hz,0,Y+H);q.addColorStop(0,'#3d5a5c');q.addColorStop(1,'#2c4450');x.fillStyle=q;x.fillRect(X,Y+hz,W,H-hz)};"""
SH="()=>{"+COM+r"""const c=document.createElement('canvas');c.width=1300;c.height=1920;const x=c.getContext('2d');NM=['เปลวอสนี','อสนีทองแตก','อสนีรัตติกาล'];for(let i=0;i<3;i++){const Y=i*640;x.save();x.beginPath();x.rect(0,Y,1300,636);x.clip();bg(x,0,Y,1300,636,480);const K=[0,1,2][i],o={...B,hair:CH[K][1],hs:CH[K][2]},t=[1100,1730,2085][i];__zb(x,i+1,CH[K][0],o,t,240,Y+572,4.0,0);__zb(x,i+1,CH[K][0],o,t+170,665,Y+572,4.0,.75);__zb(x,i+1,CH[K][0],{...o,mv:true,wk:40.75},t+400,1090,Y+572,4.0,0);tag(x,(i+1)+' · '+NM[i],20,Y+16,32);tag(x,'ระเบิดพลัง',590,Y+596,22);tag(x,'ยืน',215,Y+596,22);tag(x,'วิ่ง',1065,Y+596,22);x.restore()}return c.toDataURL()}"""
GF="()=>{"+COM+r"""const out=[];NM=['เปลวอสนี','อสนีทองแตก','อสนีรัตติกาล'];for(let n=0;n<44;n++){const c=document.createElement('canvas');c.width=1020;c.height=440;const x=c.getContext('2d'),t=2000+n*60;for(let i=0;i<3;i++){const X=i*340;x.save();x.beginPath();x.rect(X,0,337,440);x.clip();bg(x,X,0,340,440,335);const st=n<30,w=st?0:(n-30)*.78+1.6,pre=n<5,p=pre?0:Math.max(0,1-(n-5)/9);x.fillStyle='rgba(20,34,48,.35)';for(let k=0;k<6;k++){const s=(k*90-w*36+4000)%540-90;x.beginPath();x.ellipse(X+s,350+(k*37%70),12,3,0,0,7);x.fill()}__zb(x,pre?0:i+1,CH[i][0],{...B,hair:CH[i][1],hs:CH[i][2],mv:!st,wk:w},t,X+170,398,2.7,p);tag(x,(i+1)+' '+NM[i],X+8,8,18);if(n===5||n===6){x.fillStyle=`rgba(255,255,255,${n===5?.55:.2})`;x.fillRect(X,0,340,440)}x.restore()}out.push(c.toDataURL())}return out}"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2.5);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',72,'main',[],100));await A.wait_for_timeout(1500);await A.evaluate("document.fonts.load('600 20px Mitr','ก')");X="s=>__g['(('+s+'))']"
    u=await A.evaluate(SH);open('/home/claude/mock/storm_burst_v1.png','wb').write(base64.b64decode(u.split(',')[1]))
    for i,f in enumerate(await A.evaluate(GF)):open(f'/tmp/sff{i:02d}.png','wb').write(base64.b64decode(f.split(',')[1]))
    await A.add_style_tag(content='#toast,#mhint,#log,#side,#bar,#sqI,#wbI{display:none!important}');await A.evaluate(X,"(gUser=true,setInterval(()=>{for(const[i,m]of mobs)if(MT[m.t].wb)mobs.delete(i);BHI=null},8),window.__duskT=0,0)")
    for k in '123':
      await A.evaluate("k=>__zbOn(k)",k)
      await A.evaluate(X,"(me.x=me.tx=TOWN.x+760,me.y=me.ty=TOWN.y+15,0)");await A.wait_for_timeout(1300);await A.screenshot(path=f'/tmp/sfg{k}a.png',clip={'x':85,'y':262,'width':220,'height':180})
      await A.evaluate(X,"(me.tx=me.x+260,0)");await A.wait_for_timeout(520);await A.screenshot(path=f'/tmp/sfg{k}b.png',clip={'x':85,'y':262,'width':220,'height':180})
    print(errs[:3]);await b.close()
asyncio.run(m())
from PIL import Image
F=[Image.open(f'/tmp/sff{i:02d}.png').convert('RGB') for i in range(44)];P=F[22].quantize(220);Q=[f.quantize(palette=P,dither=0) for f in F]
Q[0].save('/home/claude/mock/storm_burst_v1.gif',save_all=True,append_images=Q[1:],duration=60,loop=0,optimize=False)
W=Image.new('RGB',(1110,1370),'white')
for i,k in enumerate('123'):
  for j,z in enumerate('ab'):W.paste(Image.open(f'/tmp/sfg{k}{z}.png').convert('RGB'),(j*560,i*460))
W.save('/home/claude/mock/storm_burst_v1_ingame.png')
G=Image.new('RGB',(1020,1320));G.paste(F[7],(0,0));G.paste(F[22],(0,440));G.paste(F[38],(0,880));G.save('/tmp/gs.png')
