# v0.9.9941 lost graphics chip: light ground looks like the normal one (all maps, middle and edges, after walking), fresh canvas first, light mode, back by itself, finger still works
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    for gf in(0,2):
      ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','%d');localStorage.setItem('lumina-lang','th')"%gf);await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      await E("(me.tut=9,me.god=1,fpWarm=()=>true,0)");worst=[]
      for mp in await E("Object.keys(MAPS)"):
        await E("(setMap('%s'),0)"%mp);await A.wait_for_timeout(500)
        r=await E("""(()=>{const out=[],K=()=>DPR*Z;const snap=()=>main.getImageData(0,0,cv.width,cv.height).data,at=(x,y)=>{cam.x=Math.round(x*K())/K();cam.y=Math.round(y*K())/K()};g=main;
          const nor=()=>{EDK=0;main.setTransform(K(),0,0,K(),Math.round(DPR*(W/2-cam.x*Z)),Math.round(DPR*(H/2-cam.y*Z)));g=main;gndPaint(cam.x-W/2/Z-90,cam.y-H/2/Z-90,cam.x+W/2/Z+90,cam.y+H/2/Z+160);EDK=.45;return snap()},lay=()=>{g=main;gndLay(DPR*(W/2-cam.x*Z),DPR*(H/2-cam.y*Z));return snap()};
          for(const[n,x,y]of[['mid',WS/2,WS/2],['l',30,WS/2],['r',WS-30,WS/2],['t',WS/2,30],['b',WS/2,WS-30],['lt',20,20],['rb',WS-20,WS-20]]){gndDrop();at(x-150,y-90);lay();for(let i=1;i<=15;i++){at(x-150+i*10,y-90+i*6);lay()}const a=lay(),c=nor();let q=0,w=0;for(let i=0;i<a.length;i+=4){const d=Math.abs(a[i]-c[i])+Math.abs(a[i+1]-c[i+1])+Math.abs(a[i+2]-c[i+2]);q+=d;if(d>90)w++}out.push([n,+(q/a.length*4/3).toFixed(2),+(w*400/a.length).toFixed(2)])}return out})()""")
        x=max(r,key=lambda v:v[2]);worst.append([mp]+x)
      worst.sort(key=lambda v:-v[3]);T(f'gfx{gf} light ground = normal ground on every map',worst[0][3]<.6 and max(w[2] for w in worst)<2.5,worst[:3]);await ctx.close()
    # the watcher
    ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2,has_touch=True);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-lang','th');window.__gwT=1");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,me.god=1,setMap('starfall'),me.x=me.tx=300,me.y=me.ty=1500,0)");await A.wait_for_timeout(2500)
    T('healthy: nothing happens',await E("GW.st===0&&gwLog.length===0"))
    await E("(()=>{window.C0=cv;window.SL=1;const f=edgeRim;edgeRim=()=>{f();if(SL===1&&cv===C0||SL===2){const t=performance.now();while(performance.now()-t<90);}};return 1})()");await A.wait_for_timeout(5000)
    r=await E("[GW.st,cv!==C0,document.querySelectorAll('#cv').length,GFX,gwLog.length,gwLog[0]&&gwLog[0].r,gwLog[0]&&gwLog[0].s]");T('slow only on the old canvas: fresh one heals it',r[0]==0 and r[1] and r[2]==1 and r[3]==2 and r[4]==1 and 'swap ok' in r[5] and r[6][1]>60,r)
    x0=await E("me.x");await A.touchscreen.tap(300,300);await A.wait_for_timeout(700);T('tapping the new canvas walks',abs(await E("me.x")-x0)>3 or abs(await E("me.tx")-x0)>3)
    await E("(window.SL=2,0)");await A.wait_for_timeout(5500);r=await E("[GW.st,GFX,gwLog.length,gwLog[1]&&gwLog[1].r,!!GNL.a]");T('still slow: light mode',r[0]==2 and r[1]==0 and r[4] and 'light' in r[3],r);await A.screenshot(path='/tmp/o/t383_light.png')
    r=await E("(()=>{const L=[];for(let i=0;i<20;i++){const a=performance.now();draw0();L.push(performance.now()-a)}L.sort((a,b)=>a-b);return L[10]})()");T('and quick, standing',r<30,r)
    await E("(window.SL=0,0)");await A.wait_for_timeout(6500);r=await E("[GW.st,GFX,!!GNL.a,gwLog[1].r]");T('back by itself, own graphics level again',r[0]==0 and r[1]==2 and not r[2] and 'back' in r[3],r)
    await E("(cloud.gm=true,smoStart(),0)");await A.wait_for_timeout(1500);await E("(smoStop(),smoShow(),0)");await A.wait_for_timeout(300);r=await A.evaluate("()=>document.querySelector('#smosum').textContent.includes('การ์ดจอหลุด 2 ครั้ง')");T('written on the owner page',r and await E("smoText(SMOD).includes('gpu [')"));await A.screenshot(path='/tmp/o/t383_page.png')
    T('no errors',not e,e[:3]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
