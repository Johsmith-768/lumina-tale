# v0.9.9935 golden guardians: chance adds up (40, 70, sure), a last roll when caught, own help of each one, saved misses, picture made before he comes, frame cost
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
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':700},device_scale_factor=3);await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','kn',90,'main',[],90000));await A.wait_for_timeout(1200);E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout
    await E("(me.tut=9,me.x=TOWN.x+700,me.y=TOWN.y+640,me.tx=me.x,me.ty=me.y,0)")
    async def hunt():
        await E("(AH.s=0,me.ahInv=0,me.dead=false,AH.g=null,AH.fe=null,mobs.delete(AHID),me.hp=der(me).mhp,0)");await A.evaluate("__ahGo()");await E("(AH.t=now(),0)");await W(250)
    # the rolls: Math.random is held at .99 (never under 40 or 70)
    await E("(me.ah={},window.__R0=R,0)")
    T('chances',await E("AHGP.join()")=='0.4,0.7,1')
    async def lim(v): await E("(AHGP.splice(0,3,%s),0)"%v)
    roll=lambda hp:"(()=>{me.hp=Math.round(der(me).mhp*%s);me.ahInv=0;AH.m.fz=0;me.ahShk=0;ahBite(AH.m);return[!!AH.g,me.ah.gs|0,AH.s,AH.gr]})()"%hp
    await lim('0,0,1')
    await hunt();T('miss 1',await E(roll('.35'))==[False,1,2,1])
    r=await E(roll('.2'));T('caught, no second roll in the same hunt',r==[False,1,0,1],r)
    await hunt();r=await E(roll('.2'));T('caught without a roll before: rolls once, misses, is caught',r==[False,2,0,1],r)
    T('misses are saved',await E("ser().ah.gs")==2)
    await hunt();r=await E(roll('.2'));T('third time: sure, instead of being caught',r==[True,0,2,1],r)
    T('hp stays above zero, not shocked',await E("me.hp>0&&!(me.ahShk>now())"))
    r=await E("(()=>{AH.g=null;me.ahInv=0;me.ah.gs=2;me.hp=Math.round(der(me).mhp*.2);AH.gr=0;ahBite(AH.m);return[!!AH.g,AH.s]})()");T('once a day',r==[False,0],r)
    await hunt();await E("(me.ah.gd='',me.ah.gs=0,0)");await lim('1,0,0');r=await E(roll('.35'));T('the first step of the list is used after a rescue',r[0],r);await lim('.4,.7,1')
    # each one helps in his own way
    for k,h,s,run,sp in((0,9000,1.4,9000,0),(1,6000,1.6,12000,0),(2,6000,1.4,8000,.5)):
        await hunt();await E(f"(AH.gk={k},AH.gf=1,me.sp=0,me.hp=Math.round(der(me).mhp*.35),0)");r=await E("(()=>{const t=now();ahBite(AH.m);const G=AH.g;return[G.k,me.ahInv-t,me.ahSpk,me.ahSpd-t,me.sp/der(me).msp,G.until-t,AH.m.fz-t]})()")
        T('helper %d'%k,r[0]==k and abs(r[1]-h)<60 and r[2]==s and abs(r[3]-run)<60 and abs(r[4]-sp)<.02 and abs(r[5]-h)<60 and abs(r[6]-h)<60,r)
        await W(700);h0=await E("AH.g&&AH.g.hit");await W(1700);T(' shield is hit again',await E("AH.g&&AH.g.hit")!=h0);await A.screenshot(path=f'/tmp/o/t377_{k}.png')
    T('stars show the way after c',await E('AH.pw>now()'))
    T('speed used',await E("me.ahSpk")==1.4)
    r=await E("(()=>{const a=Math.atan2(TOWN.y-me.y,TOWN.x-me.x);AH.m.x=me.x+Math.cos(a)*200;AH.m.y=me.y+Math.sin(a)*200;const b=ahWay(),d=Math.abs(Math.atan2(Math.sin(b-a),Math.cos(b-a)));AH.m.x=me.x+900;AH.m.y=me.y+900;return d})()");T('the stars go around the hunter',abs(r-1.1)<.05,r);await E('(AH.m=null,mobs.delete(AHID),AH.s=0,0)')
    # the way out, in the field and in another map
    T('way to town',abs(await E("ahWay()-Math.atan2(TOWN.y-me.y,TOWN.x-me.x)"))<.01)
    r=await E("(async()=>{const a=MAPS.desert.arrive;await warp('desert',a.x,a.y);const p=sqWay('field');return[!!p,Number.isFinite(ahWay())]})()");T('way to the gate in the desert',r==[True,True],r)
    # pictures are made before the bite, and the cost of a frame
    await W(1500);await hunt();await E("(me.ah.gd='',0)")
    r=await E("""(()=>{const c=document.createElement('canvas'),o={};c.width=cv.width;c.height=cv.height;const G=g;g=c.getContext('2d');try{for(const k of['a','b','c']){const m=[];for(let n=0;n<4;n++){const t=performance.now();GD3.warm(k,n);m.push(+(performance.now()-t).toFixed(1))}const t0=performance.now();for(let i=0;i<200;i++){g.setTransform(2,0,0,2,300,500);GD3.auraBack(k,i*16,.5,{side:-1});g.drawImage(GD3.img(k),-115,-165,230,190);GD3.auraFront(k,i*16,.5,{side:-1})}g.getImageData(0,0,1,1);o[k]=[+((performance.now()-t0)/200).toFixed(2),m,GD3.img(k).width]}}finally{g=G}return o})()""")
    T('a frame costs little',all(v[0]<3 for v in r.values()),r)
    for gfx in(0,1):
        await E(f"(GFX={gfx},AH.gf=1,me.ahInv=0,me.hp=Math.round(der(me).mhp*.35),ahBite(AH.m),0)");await W(500);T(f'low picture setting {gfx}',await E("!!AH.g"));await E("(AH.g=null,AH.m&&(AH.m.fz=0),0)")
    T('no errors',not e,e[:3]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
