import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image
D='/home/claude/mock/asani/'
s=open('/tmp/srv/dbg.html').read()
a="const NEWS=[";assert s.count(a)==1;s=s.replace(a,open(D+'beast.js').read()+"\nconst NEWS=[")
a="function ahDraw(m,t){";assert s.count(a)==1;s=s.replace(a,"function ahDraw(m,t){if(window.__k){const k=window.__k,W=.5,fi=((t/110)|0)%8,key='AH'+k+fi;let c=DCACHE[key];if(!c){const cv=rcv(1300,860),og=g;g=cv.getContext('2d');g.setTransform(2,0,0,2,680,740);try{ASB(k,fi*.7854,fi+3)}finally{g=og}c=DCACHE[key]={c:cv}}const f=me.x>m.rx?1:-1;g.save();g.translate(m.rx,m.ry);if(f>0)g.scale(-1,1);g.drawImage(c.c,-340*W+10,-370*W,650*W,430*W);g.restore();return}")
s=s.replace('xmSnowOn=()=>XMA===1&&','xmSnowOn=()=>!window.__ns&&XMA===1&&')
open('/tmp/srv/sc5.html','w').write(s);h.U='http://localhost:8765/sc5.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await EA("(gUser=true,me.tut=9,window.__duskT=0,window.__ns=1,me.gm=1,me.god=1,0)")
    u=await EA("""(()=>{const c=document.createElement('canvas');c.width=1500;c.height=1000;const q=c.getContext('2d'),og=g;g=q;const bg=q.createLinearGradient(0,0,0,1000);bg.addColorStop(0,'#2e3858');bg.addColorStop(1,'#5a6a88');q.fillStyle=bg;q.fillRect(0,0,1500,1000);q.setTransform(2.4,0,0,2.4,745,920);try{ASB('D',1,4)}catch(e){window.__err=e.stack}g=og;return c.toDataURL()})()""");open(D+'d.png','wb').write(base64.b64decode(u.split(',')[1]));print(await A.evaluate("window.__err||''"))
    if 'gif' in sys.argv:
      F=[]
      for i in range(12):
        u=await EA("""(()=>{const c=document.createElement('canvas');c.width=900;c.height=600;const q=c.getContext('2d'),og=g;g=q;const bg=q.createLinearGradient(0,0,0,600);bg.addColorStop(0,'#2e3858');bg.addColorStop(1,'#5a6a88');q.fillStyle=bg;q.fillRect(0,0,900,600);q.setTransform(1.44,0,0,1.44,447,552);try{ASB('D',%f,%d)}finally{g=og}return c.toDataURL()})()"""%(i*6.2832/12,3+i));open('/tmp/f.png','wb').write(base64.b64decode(u.split(',')[1]));F.append(Image.open('/tmp/f.png').convert('RGB'))
      F[0].save(D+'asani_moving.gif',save_all=True,append_images=F[1:],duration=95,loop=0)
    if 'map' in sys.argv:
      T=Image.new('RGB',(2380,1100),(255,255,255))
      await A.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden!important}');await EA("(setMap('canyon'),me.x=me.tx=1130,me.y=me.ty=1480,0)");await A.wait_for_timeout(1500);await EA("(AH.s=2,AH.hp=AH.mhp=100000,AH.end=now()+170000,ahSpawn(),0)")
      for i,k in enumerate(('C','D')):
        await A.evaluate("v=>{window.__k=v}",k);await EA("(me.x=me.tx=1130,me.y=me.ty=1480,AH.m.x=AH.m.rx=1130+70,AH.m.y=AH.m.ry=1480-70,AH.m.fz=now()+9e5,AH.m.pz=0,mobs.forEach((m,k)=>{if(k!==AHID)mobs.delete(k)}),0)");await A.wait_for_timeout(1100);await A.screenshot(path='/tmp/s.png');T.paste(Image.open('/tmp/s.png').convert('RGB').crop((0,230,780,1330)).resize((585,825)),(i*598,0))
      T.crop((0,0,1190,825)).save(D+'map2.png')
    print(errs[:3]);await b.close()
asyncio.run(m())
