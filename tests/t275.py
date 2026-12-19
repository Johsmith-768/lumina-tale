# v0.9.83 Moonlight Butterfly Garden (Nilwan Forest centre): clearing without trees, HP/SP regen x3 (not right after a hit),
# HUD badge in/out, monsters pushed out of the garden, no page errors.
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=0;bad=0
def chk(n,c):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print(('PASS ' if c else 'FAIL ')+n)
GAIN="""async(a)=>{const[x,y,hu]=a;const m=__g.me;m.x=x;m.y=y;m.tx=x;m.ty=y;m.sit=false;for(const k of [...__g.mobs.keys()])__g.mobs.delete(k);
 await new Promise(r=>setTimeout(r,300));m.hp=1;m.sp=1;m.huT=hu?performance.now()+1e9:0;const h0=m.hp,s0=m.sp;await new Promise(r=>setTimeout(r,2000));return [m.hp-h0,m.sp-s0]}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('สวน','kn',60,'main',[],100))
    chk('VER 0.9.83+',await A.evaluate("__g['(VER)']>='0.9.83'"))
    await A.evaluate("__g.warp('forest',1200,1500)");await A.wait_for_timeout(2500)
    G=await A.evaluate("JSON.stringify(__g.MAP.garden)");print(G)
    chk('forest has garden',G and '1200' in G)
    r=await A.evaluate("__g['(JSON.stringify([deco.filter(d=>Math.hypot(d.x-1200,(d.y-1200)/.82)<210).length,deco.filter(d=>{const q=Math.hypot(d.x-1200,(d.y-1200)/.82);return q>260&&q<420}).length]))']");print(r)
    import json;r=json.loads(r)
    chk('no trees inside the garden',r[0]==0)
    chk('forest still dense around it',r[1]>20)
    gin=await A.evaluate(GAIN,[1200,1200,0]);gout=await A.evaluate(GAIN,[1200,1640,0]);ghit=await A.evaluate(GAIN,[1200,1200,1]);print(gin,gout,ghit)
    chk('HP regen ~3x inside',gout[0]>0 and 2.5<gin[0]/gout[0]<3.5)
    chk('SP regen ~3x inside',gout[1]>0 and 2.5<gin[1]/gout[1]<3.5)
    chk('no bonus right after a hit',ghit[0]<gout[0]*1.3)
    await A.evaluate("()=>{const m=__g.me;m.x=1200;m.y=1180;m.tx=m.x;m.ty=m.y;m.huT=0}");await A.wait_for_timeout(900)
    chk('badge shown inside',await A.evaluate("(()=>{const e=document.getElementById('bfgB');return !!e&&+getComputedStyle(e).opacity>.5})()"))
    await A.screenshot(path='/tmp/t275a.png')
    await A.evaluate("()=>{const m=__g.me;m.x=1200;m.y=1700;m.tx=m.x;m.ty=m.y}");await A.wait_for_timeout(900)
    chk('badge hidden outside',await A.evaluate("+getComputedStyle(document.getElementById('bfgB')).opacity<.5"))
    await A.evaluate("()=>{const m=__g.me;m.x=1200;m.y=1520;m.tx=m.x;m.ty=m.y;for(const k of [...__g.mobs.keys()])__g.mobs.delete(k);__g.spawnMob(5,1210,1205,0);__g.spawnMob(5,1100,1150,0)}");await A.wait_for_timeout(1500)
    q=await A.evaluate("[...__g.mobs.values()].map(m=>Math.round(Math.hypot(m.x-1200,(m.y-1200)/.82)))");print(q)
    chk('monsters pushed out of the garden',len(q)>=2 and min(q)>=215)
    chk('no page errors '+str(errs[:2]),not errs)
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
