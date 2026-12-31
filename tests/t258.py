# v0.9.68 flight pose: the idle pose used while flying no longer jumps when x changes (weapon shake when flying diagonally)
import asyncio,io,base64
from PIL import Image,ImageChops
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Flyer','rk',120,'roomFL',[],1000,jlv=70))
    await A.wait_for_timeout(2500);E=A.evaluate
    # pose while flying = idle pose (o.mv false); step x like a diagonal flight and look at consecutive frames
    r=await E("""()=>{const rows=[];for(const c of ['rk','kn','mg','ac','mc','hu','sw']){const o={name:'Flyer',c,x:1600,y:1600,mv:false,wk:0,f:1,ws:'',wt:'sword'};
      let mx=0,prev=null;for(let i=0;i<60;i++){const t=10000+i*33;o.x=1600+i*9;o.y=1600+i*9;const P=__g.poseOf(o,t,o.wt,c)||{};const v=[P.arm||0,P.dy||0,P.ww||0,P.wy||0,P.lean||0];if(prev)mx=Math.max(mx,...v.map((a,j)=>Math.abs(a-prev[j])));prev=v}
      rows.push([c,+mx.toFixed(3)])}return rows}""")
    print(r)
    ck(all(x[1]<0.12 for x in r),'idle pose changes smoothly frame to frame while x moves '+str(r))
    # the phase is fixed per character, different between characters
    r=await E("()=>[__g.idPh({name:'Flyer',x:1}),__g.idPh({name:'Flyer',x:999}),__g.idPh({name:'Other',x:1}),__g.idPh({x:42})]")
    ck(r[0]==r[1] and r[0]!=r[2] and r[3]==42 and 0<=r[0]<6.29,'idPh: same name same phase, other name differs, nameless falls back to x '+str(r))
    # live: wings on, fly diagonally, weapon region frame-to-frame jump stays small
    await E("()=>{const me=__g.me;me.tut=0;me.god=1;const id=Object.keys(__g.IT).find(k=>__g.IT[k].ev==='ws');me.inv=me.inv||[];me.inv.push({id,u:'wtest'});me.eq=me.eq||{};me.eq.wing='wtest';const o=__g.poseOf;window.__pr=[];__g.poseOf=function(oo,t,wt,c){const P=o.apply(this,arguments);if(__g.WFLY&&oo.name==='Flyer'&&P&&!P.fl&&!P.cast&&!(oo.atkA&&t-oo.atkA<460&&t>=oo.atkA)&&!(oo.huT&&t-oo.huT<400&&t>=oo.huT))window.__pr.push([t,P.arm||0,P.dy||0,P.ww||0,P.wy||0]);return P}}")
    await E("()=>{const me=__g.me;me.x=me.tx=1200;me.y=me.ty=1200;me.tx=2900;me.ty=2900}")
    await A.wait_for_timeout(3500)
    r=await E("()=>{/* since v0.9.971 these are the kept pictures: made once each, in any order, so they are put in the order they are shown */const a=window.__pr.slice(-120).sort((p,q)=>p[0]-q[0]);let mx=0;for(let i=1;i<a.length;i++)for(let j=1;j<5;j++)mx=Math.max(mx,Math.abs(a[i][j]-a[i-1][j]));return [__g.me.mv,!!__g.WST['Flyer'],a.length,+mx.toFixed(3)]}")
    ck(r[0] and r[1] and r[2]>10,'flying with wings, diagonal '+str(r))
    ck(r[3]<0.12,'live flight: weapon/arm pose steady frame to frame (max step %s)'%r[3])
    await A.screenshot(path='/tmp/t258_fly.png')
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
