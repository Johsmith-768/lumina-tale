"""v0.9.9953: light map, and the on-phone A/B test of each piece of the screen."""
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
ok=n=0
def T(c,m):
  global ok,n;n+=1;ok+=bool(c);print('ok ' if c else 'BAD',m)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/dbg.html';e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('ลูน่า','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=1,warp('starfall',1300,1100),0)");await A.wait_for_timeout(5000)
    T(await E("$('#mm').getContext('2d').getContextAttributes().willReadFrequently===true"),'the disc is drawn in main memory')
    r=await E("(()=>{logic=()=>{};let n=0;const q=$('#mm').getContext('2d'),f=q.fillRect;q.fillRect=function(){n++;return f.apply(this,arguments)};mmDraw(1);const a=n;for(let i=0;i<9;i++)mmDraw(2+i);const c=n;me.x+=40;mmDraw(20);const d=n;const m=[...mobs.values()].find(m=>!m.dead&&Math.abs(m.rx-me.x)<800&&Math.abs(m.ry-me.y)<800);m.rx+=40;mmDraw(21);const f2=n;q.fillRect=f;return[a,c-a,d-c,f2-d]})()");T(r[1]==0 and r[2]>0 and r[3]>0,'nothing moved: nothing drawn; a step or a monster: drawn %s'%r)
    # each setup does what it says and is taken back
    Q="(()=>[getComputedStyle($('#side')).display!=='none',getComputedStyle($('#info')).display!=='none',getComputedStyle($('#bar')).display!=='none',MMOFF,label('x',0,0)>0&&label!==GP.lb[0]?1:0])()"
    r=[]
    for c in('{mf:1}','{nr:1}','{nL:1}','{nb:1}','{nt:1}','{}'):await E("(gpSet(%s),0)"%c);r.append(await E(Q))
    T(r==[[True,True,True,1,0],[False,True,True,1,0],[True,False,True,0,0],[True,True,False,0,0],[True,True,True,0,1],[True,True,True,0,0]],'setups on and off %s'%r)
    # a short run
    await A.reload();await A.wait_for_timeout(800);e.clear();ctx2=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2);await ctx2.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx2.add_init_script(path='/tmp/fake3.js');A=await page(ctx2,e,'A',sv('ลูน่า','rk',120,'main',[],900000,70));await E("(me.tut=9,me.god=1,warp('desert',1500,1650),0)");await A.wait_for_timeout(5000)
    await E("(()=>{GPC.splice(2);smoStart();SMOD.T=5000;smoSave();window.LG_=[];setInterval(()=>LG_.push([GP.cfg&&GP.cfg.st?1:0,GP.cfg&&GP.cfg.rc?1:0,Math.round(me.x),Math.round(me.y),SMOON]),200);gpuProbe();return 0})()");await A.wait_for_timeout(26000);l=await A.evaluate("()=>LG_");w=[q for q in l if not q[0]];st=[q for q in l if q[0]][6:];T(max(q[2] for q in w)-min(q[2] for q in w)>250 and len({(q[2],q[3]) for q in st})<=2,'it walks round by itself and stands still for that setup');T(all(q[4]==q[1] for q in l if q[1]) and any(q[1] for q in l),'the log runs only in its own setup');T(await E("SMOON===1&&SMOD.T>=5000&&JSON.parse(localStorage.getItem('lumina-prec')).d.T>=5000"),'the player\'s own log is back afterwards')
    r=await E("[GP.on,GP.res.length,gpText()]");T(r[0]==0 and r[1]==2 and r[2].startswith('LUMINA-AB v') and 'long/min' in r[2] and 'ยืนนิ่ง' in r[2],'run finished, text to copy: %s'%r[2]);T(await A.evaluate("()=>!!document.querySelector('#gpC')&&document.querySelector('#gpP').getBoundingClientRect().right<=innerWidth"),'result panel fits')
    await A.screenshot(path='/tmp/ab.png');T(not e,'no errors %s'%e[:2]);await b.close();print(f'{ok}/{n}')
asyncio.run(m())
