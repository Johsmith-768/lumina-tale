# v0.99610 the new figure of the last scene: right place, both sides, all times, low settings, cost of a frame, gone after 30 s
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ok=n=0
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK  ' if c else 'FAIL',t,'' if c else x)
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('l','kn',120,'main',[],900,42));await A.wait_for_timeout(1200);E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,window.L=NPC.find(n=>n.k==='stor'),me.x=me.tx=window.L.x-70,me.y=me.ty=window.L.y+50,me.sq={c:8,s:SQC[8].steps.length-1,n:0,g:0,nv:0,nd:1},0)");await A.wait_for_timeout(500)
    await E("(sqFinaleGo(),0)");await A.wait_for_timeout(300);T('story window',await E("dlgKind")=='sqf');await A.wait_for_timeout(1500);await E("(closeDlg(),0)");T('she shows her true form',await E("sqGod()"));await A.wait_for_timeout(500)
    for k,dx in(('r',90),('l',-90)):
      await E(f"(me.x=me.tx=window.L.x+({dx}),0)");await A.wait_for_timeout(700);await A.screenshot(path=f'/tmp/o/t409_{k}.png')
    r=await E("(()=>{const c=document.createElement('canvas');c.width=1200;c.height=400;const og=g,x=c.getContext('2d'),q=SQF;x.fillStyle='#3a4a80';x.fillRect(0,0,1200,400);g=x;SQF=now()-5000;for(let i=0;i<6;i++){g.save();g.translate(100+i*200,350);g.scale(3,3);drawGoddessLumi({x:0,_f:i%2?1:-1},300+i*850);g.restore()}g=og;SQF=q;window.SHT=c.toDataURL();return 1})()")
    import base64;open('/tmp/o/t409_t.png','wb').write(base64.b64decode((await A.evaluate("SHT")).split(',')[1]))
    r=await E("(()=>{const q=SQF;SQF=now()-5000;const a=performance.now();for(let i=0;i<40;i++){g.save();g.translate(180,400);drawGoddessLumi({x:0},i*30);g.restore()}SQF=q;return (performance.now()-a)/40})()");T('one frame of her is cheap enough (<12 ms on this slow machine)',r<12,r);print('     ms a frame',round(r,2))
    r=await E("(()=>{const o=GFX;GFX=0;try{g.save();SQF=now()-5000;drawGoddessLumi({x:0},100);g.restore();return 1}finally{GFX=o}})()");T('low settings draw her too',r==1)
    r=await E("(()=>{const a=g.globalAlpha;SQF=now()-100;drawGoddessLumi({x:0},100);return g.globalAlpha===a})()");T('leaves the brush as it was',r)
    await E("(SQF=now()-31000,0)");await A.wait_for_timeout(400);T('Lumi is herself again after half a minute',not await E("sqGod()") and await E("window.L.skn")=='lumi');T('players cannot wear it',await E("!Object.values(IT).some(i=>i.skn==='lumina_g')"))
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
