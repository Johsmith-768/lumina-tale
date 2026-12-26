# v0.9.9927 guild tag keeps its place whatever font is left over; a resolution step does not repaint the prepared pictures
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
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':690},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('ฉันคือเรด','kn',99,'main',[],3000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,me.x=me.tx=TOWN.x+520,me.y=me.ty=TOWN.y+520,me.gd={id:'x',n:'PowerRanger',e:0,cr:crFix('')},guRankOf=()=>4,setInterval(()=>mobs.clear(),30),0)");await A.wait_for_timeout(5000)
    r=await E("""(()=>{const out=[];for(const[f,d]of[['500 8px Mitr',1],['700 40px serif',1],['13px Mitr',.85],['500 12px Mitr',.72],['600 22px Mitr',.6]]){DRS=d;resize();g=main;g.setTransform(DPR*Z,0,0,DPR*Z,0,0);g.font=f;const X=[],o=g.drawImage;g.drawImage=function(c,x,y,w,h){X.push([+x.toFixed(1),+(x+w).toFixed(1)])};gdTag({gd:{n:'PowerRanger',cr:crFix(''),e:0}},100,100);delete g.drawImage;out.push(X)}DRS=1;resize();return out})()""")
    T('name, crest and badge at the same place with any font and any step',all(x==r[0] for x in r),r[0]);n,c,k=r[0];T('crest and badge touch the name, name in the middle',0<=(n[0]+4)-c[1]<=6 and 0<=k[0]-(n[1]-4)<=6 and abs((n[0]+n[1])/2-100)<1,(n,c,k))
    for _ in range(20):
      if await E('BWQ.length+PWQ.length')==0:break
      await A.wait_for_timeout(1000)
    r=await E("(async()=>{const R=rcv,o=[];let n=0;rcv=(...a)=>{n++;return R(...a)};for(const d of[.85,.72,.6,.72,.85,1]){n=0;const s0=pxScale(),D=DCACHE;DRS=d;DRSP=1;await new Promise(r=>setTimeout(r,1200));o.push([d,n,pxScale()===s0,D===DCACHE,cv.width])}rcv=R;return o})()")
    T('a step keeps the pictures',all(x[2] and x[3] and x[1]<=20 for x in r),r);T('the canvas does get smaller',r[2][4]<r[0][4]<r[5][4],[x[4] for x in r])
    for d in('1','.6'):
        await E("(DRS=%s,DRSP=1,0)"%d);await A.wait_for_timeout(900);await A.screenshot(path='/tmp/o/au/tag%s.png'%d.replace('.','')[-1:],clip={'x':90,'y':270,'width':180,'height':170})
    await E("(setGfx(0),0)");await A.wait_for_timeout(900);await E("(setGfx(2),0)");await A.wait_for_timeout(900);T('changing graphics still works',await E("DPS")==2 and await E("dresK")>=1);T('no errors',not e,e[:2]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
