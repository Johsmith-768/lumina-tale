import asyncio,sys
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
    A=await page2(ctx,errs,'A',sv('Johstar','rk',120,'roomSIG',[],1000,jlv=60))
    await A.wait_for_timeout(1500);E=A.evaluate
    r=await E("()=>{const P=__g.poseOf,o={name:'T1',ws:'flame',atkA:0,mv:false,x:0};const a=P(o,100000,'sword','kn');o.mv=true;P(o,100100,'sword','kn');o.mv=false;const b=P(o,100150,'sword','kn');const c=P(o,101200,'sword','kn');return [a.ww,b.ww,c.ww]}")
    print(r);ck(abs(r[0]-2.05)<.01 and abs(r[1]-2.98)<.1 and abs(r[2]-2.05)<.01,'unique sword: low guard idle, normal grip right after walking, back after ~1s')
    r=await E("()=>{const P=__g.poseOf,o={name:'T2',ws:'',atkA:0,mv:false,x:0};return P(o,100000,'sword','kn').ww}");ck(abs(r-2.98)<.1,'normal sword keeps class idle')
    r=await E("()=>{const P=__g.poseOf,o={name:'T3',ws:'lg_great',atkA:0,mv:false,x:0};const p=P(o,100000,'sword','rk');return [p.nh,Math.round(p.wx),!!p.aura]}");ck(r==[1,12,True],'legendary floats beside the right hand')
    r=await E("()=>{const P=__g.poseOf,o={name:'T4',ws:'lg_great',atkA:99900,mv:false,x:0};const p=P(o,100000,'sword','rk');return p.nh||0}");ck(r==0,'attacking uses normal grip')
    # in-game screenshots
    for ws,c in [('lg_great','rk'),('flame','kn')]:
      await E(f"()=>{{const me=__g.me;me.inv.push({{u:'w_{ws}',id:'{ws}',q:1,r:0,c:[]}});__g.equip(me.inv.find(x=>x.u==='w_{ws}'));me.tut=0}}")
      await A.wait_for_timeout(1500);await A.screenshot(path=f'/tmp/skn/sig_{ws}.png',clip={'x':110,'y':330,'width':170,'height':170})
    print('errs',errs[:3]);ck(not errs,'no errors');await b.close()
  print(f'{len(ok)} pass {len(bad)} fail');sys.exit(1 if bad else 0)
asyncio.run(main())
