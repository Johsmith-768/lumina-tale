import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image
O='/home/claude/src/proj/mockups/peak3/'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,[],'A',sv('ลูน่า','rk',120,'main',[],9,42));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,AUTORT=false,0)")
    await E("(warping=false,warp('peak',900,1290),0)");await A.wait_for_timeout(4000);await E("(closeDlg(),0)")
    XY=[(880,1200),(880,560),(600,1160),(1180,1330)]
    async def cost():return await E("(()=>{const c=[];for(let i=0;i<40;i++){const t=performance.now();draw(now());g.getImageData(0,0,1,1);c.push(performance.now()-t)}c.sort((a,b)=>a-b);return +c[20].toFixed(1)})()")
    for k,(x,y) in enumerate(XY):
      await E(f"(me.x=me.tx={x},me.y=me.ty={y},cam.x=me.x,cam.y=me.y,0)");await A.wait_for_timeout(2500);print('old ms',await cost());await A.screenshot(path=O+f"old{k}.png")
    print(await A.evaluate("s=>__g[s]",open('/home/claude/src/proj/handoff/drafts/peak3_draft.js').read().split('*/',1)[1].strip()))
    for n in(0,1):
      await E(f"setNight('{'on' if n else 'off'}')")
      print(await E("""(()=>{const n=%d,t0=performance.now(),O=P3_.out(n),t1=performance.now(),G=P3_.gnd(n),T=P3_.tree(n);window.OV_=[O,G,T];
       PKG=t=>{g.drawImage(O,-300,-700,2400,3200);g.drawImage(G.cv,G.X,G.Y,G.w,G.h);g.drawImage(T,P3_.TX-260,P3_.TY-430,520,470)};
       PKV=t=>{for(let i=0;i<(n?26:12);i++){const a=i*2.39,x=900+Math.cos(a+t/(9000+i*700))*560*(.3+(i%%5)*.15),y=880+Math.sin(a*1.3+t/(11000+i*500))*430*(.3+(i%%4)*.2);if(n){g.save();g.globalCompositeOperation='lighter';cGlow(x,y,15,'225,255,130',.75);g.restore();g.fillStyle='#fbffd0';el(x,y,2.1,2.1)}else{const f=Math.abs(Math.sin(t/110+i)),cc=['#ffd66e','#ff96be','#96d2ff','#ffffff'][i%%4];for(const d of[-1,1]){g.fillStyle='#1b2233';el(x+d*4.4*f,y,4.6*f+1.2,6.2);g.fillStyle=cc;el(x+d*4.4*f,y,4*f+.6,5.4)}g.fillStyle='#3a2a2a';g.fillRect(x-.8,y-4,1.6,9)}}};
       return[t1-t0,performance.now()-t1]})()"""%n))
      for k,(x,y) in enumerate([(880,1200),(880,560),(600,1160),(1180,1330)]):
        await E(f"(me.x=me.tx={x},me.y=me.ty={y},cam.x=me.x,cam.y=me.y,0)");await A.wait_for_timeout(1500);print('new ms',await cost());await A.screenshot(path=O+f"v{n}{k}.png")
      u=await A.evaluate("()=>{const[O,G,T]=OV_,c=document.createElement('canvas');c.width=1500;c.height=1500;const x=c.getContext('2d');x.scale(.75,.75);x.translate(100,300);x.drawImage(O,-300,-700,2400,3200);x.drawImage(G.cv,G.X,G.Y,G.w,G.h);x.drawImage(T,P3_.TX-260,P3_.TY-430,520,470);return c.toDataURL('image/jpeg',.92)}")
      import base64;open(O+f'all{n}.jpg','wb').write(base64.b64decode(u.split(',')[1]))
    L=lambda f,t:f'<figure><img src="file://{O}{f}"><figcaption>{t}</figcaption></figure>'
    css="<style>body{margin:0;background:#1a2040;font:600 30px 'Noto Sans Thai',sans-serif;color:#fff}.g{display:grid;gap:14px;padding:14px;width:max-content}figure{margin:0}img{display:block;border-radius:14px}figcaption{padding:8px 4px;text-align:center}</style>"
    for name,h in[('peak3_all',css+'<div class=g style="grid-template-columns:1fr">'+L('all0.jpg','กลางวัน')+L('all1.jpg','กลางคืน')+'</div>'),('peak3_phone',css+'<style>img{width:540px}</style><div class=g style="grid-template-columns:1fr 1fr 1fr">'+''.join(L(f'old{k}.png','ตอนนี้')+L(f'v0{k}.png','ใหม่ กลางวัน')+L(f'v1{k}.png','ใหม่ กลางคืน') for k in(0,1,2))+'</div>')]:
      open(O+name+'.html','w').write('<meta charset=utf-8>'+h);Q=await b.new_page(viewport={'width':1700,'height':1000});await Q.goto('file://'+O+name+'.html');await Q.wait_for_timeout(500);await (await Q.query_selector('.g')).screenshot(path=O+name+'.jpg',type='jpeg',quality=90);await Q.close()
    await b.close()
asyncio.run(m())
