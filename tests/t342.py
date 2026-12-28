# v0.9.981 new town: positions, stalls, tapping, fading, town map, letter, monsters outside
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("window.__duskT=0;localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',60,'main',[],50000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);ok=n=0
    def T(nm,c):
      nonlocal ok,n;n+=1;ok+=bool(c);print('ok  ' if c else 'FAIL',nm)
    W=A.wait_for_timeout;await E("(me.tut=0,me.qd=null,me.god=1,0)");await W(2500)
    for _ in range(30):
      if await E("mobs.size>20"):break
      await W(500)
    print('monsters',await E("mobs.size"));T('town radius',await E("TOWN.r")==400);T('all keepers inside',await E("NPC.every(n=>inTown(n.x,n.y))"));T('keepers apart',await E("NPC.every(a=>NPC.every(b=>a===b||dist(a.x,a.y,b.x,b.y)>70))"))
    T('no monster inside',await E("[...mobs.values()].every(m=>!inTown(m.x,m.y))&&mobs.size>20"))
    T('newbie monsters near the gate',await E("[...mobs.values()].filter(m=>dist(m.x,m.y,1600,1600)<800).length")>=8)
    T('letter once',await E("me.ml.filter(x=>x.id==='town981').length")==1);await E("(townMail(),0)");T('no second letter',await E("me.ml.filter(x=>x.id==='town981').length")==1)
    T('new character gets none',await E("(()=>{const k=me;let r;try{me=Object.assign({},k,{lv:1,cn:{},ml:[]});townMail();r=me.ml.length===0&&me.cn.tw===1}finally{me=k}return r})()"))
    async def go(x,y):
      await E("(closeDlg(),me.npc=null,me.x=me.tx=%d,me.y=me.ty=%d,cam.x=%d,cam.y=%d,0)"%(x,y,x,y-26));await W(500)
    async def tap(x,y):
      q=await E("(()=>{const r=cv.getBoundingClientRect();return[(%f-cam.x)*Z+W/2+r.left,(%f-cam.y)*Z+H/2+r.top]})()"%(x,y));await A.mouse.click(q[0],q[1]);await W(120)
    for k,dx,dy in(('shop',30,-70),('eqshop',-30,-80),('craft',-30,-70),('hair',30,-10),('refine',30,-60),('stor',-60,-50),('heal',-40,-90),('job',0,-20),('guild',0,-20),('tower',0,-20)):
      c=await E("(()=>{const n=NPC.find(n=>n.k==='%s');return[n.x,n.y]})()"%k);await go(c[0]-10,c[1]+90);await E("(mobs.clear(),0)");await tap(c[0]+dx,c[1]+dy);a=await E("me.npc?me.npc.k:dlgNpc?dlgNpc.k:''");await W(2200);o=await E("!$('#dlg').hidden");T('tap %s opens it'%k,a==k and o)
    await go(1790,1660);await W(1200);T('vault fades with us behind',await E("TSF.stor")<.5);await go(1790,1760);await W(1200);T('vault solid again',await E("TSF.stor")==1)
    T('stalls baked',await E("TSS.size")>=8)
    await go(1600,1710);await A.evaluate("()=>{if(!document.querySelector('#mm').classList.contains('big'))__g.WM.pass=1;document.querySelector('#mm').click();__g.WM.pass=0}");await W(500);T('town map',await E("$('#mm').width")==720);await A.screenshot(path='/tmp/o/t342_map.png');await A.evaluate("()=>{if(!document.querySelector('#mm').classList.contains('big'))__g.WM.pass=1;document.querySelector('#mm').click();__g.WM.pass=0}");await W(500);T('small map again',await E("$('#mm').width")==270)
    await E("(setMap('forest'),0)");await W(1500);T('town pictures stay (3 MB, v0.9.9948), stalls kept',0<await E("TSP.size")<=260 and 8<=await E("TSS.size")<=24);T('no stalls elsewhere',await E("tsHit({x:1432,y:1380})===null"))
    T('no page errors',not errs);print(errs[:3]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
