import asyncio,sys,base64,io
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image
D='/home/claude/mock/asani/'
s=open('/tmp/srv/dbg.html').read()
a="const NEWS=[";assert s.count(a)==1;s=s.replace(a,open(D+'beast2.js').read()+open(D+'fx.js').read()+"\nconst NEWS=[")
open('/tmp/srv/sc6.html','w').write(s);h.U='http://localhost:8765/sc6.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    async def pic(js,w,h_,out=None):
      u=await EA("(()=>{const c=document.createElement('canvas');c.width=%d;c.height=%d;const q=c.getContext('2d'),og=g;g=q;const bg=q.createLinearGradient(0,0,0,%d);bg.addColorStop(0,'#2e3858');bg.addColorStop(1,'#5a6a88');q.fillStyle=bg;q.fillRect(0,0,%d,%d);try{%s}catch(e){window.__err=e.stack}finally{g=og}return c.toDataURL('image/jpeg',.95)})()"%(w,h_,h_,w,h_,js));im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB')
      if out:im.save(D+out)
      return im
    if 'sheet' in sys.argv:
      await pic("const L=[['stalk','เดินล่า'],['roar','คำราม'],['crouch','ย่อตัว'],['leap','กระโจน'],['snap','งับ + งูฉก'],['down','ล้มลง']];L.forEach(([k,n],i)=>{const X=(i%%2)*800,Y=(i>>1)*620;q.setTransform(1,0,0,1,0,0);q.fillStyle=(i%%2)^((i>>1)%%2)?'rgba(255,255,255,.05)':'rgba(0,0,0,.07)';q.fillRect(X,Y,800,620);q.save();q.beginPath();q.rect(X,Y,800,620);q.clip();const z=k==='snap'||k==='down'?1.24:1.36;q.setTransform(z,0,0,z,X+({leap:452,snap:470,roar:432,down:372,stalk:420}[k]||410),Y+(k==='snap'?580:566));const po=k==='stalk'?ASP.walk(.12):ASP.mix(ASP.P[k],ASP.P[k],0);AFX(k,0,0);ASP.draw(po,1+i,3+i);AFX(k,1,.5);q.restore();q.font='600 30px Mitr,sans-serif';q.textAlign='left';q.lineWidth=6;q.strokeStyle='rgba(10,14,34,.8)';q.fillStyle='#fff';q.strokeText(n,X+22,Y+44);q.fillText(n,X+22,Y+44)})".replace('%%','%'),1600,1860,'poses.png')
    for nm in [x[4:] for x in sys.argv if x.startswith('gif:')]:
      n=await EA("ANI.%s.n"%nm);F=[]
      for i in range(n):F.append(await pic("q.setTransform(1.12,0,0,1.12,%d,492);ANI.%s.f(%d)"%(372 if nm!="fall" else 330,nm,i),760,530))
      F[0].save(D+'pose_%s.gif'%nm,save_all=True,append_images=F[1:],duration=await EA("ANI.%s.d"%nm),loop=0)
    print(await A.evaluate("window.__err||''")[:600] if False else (await A.evaluate("window.__err||''"))[:600],errs[:3]);await b.close()
asyncio.run(m())
