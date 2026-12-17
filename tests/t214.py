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
    A=await page2(ctx,errs,'A',sv('Johstar','rk',120,'roomSTA',[],2000000,jlv=60))
    await A.wait_for_timeout(2000);E=A.evaluate
    r=await E("()=>{const me=__g.me;me.exp=0;__g.gainExp(9000000,0);return [me.stp,me.exp,me.lv]}");print(r);ck(r[0]==2 and r[1]==1000000 and r[2]==120,'9M EXP at Lv120 third job -> 2 stars, 1M carried')
    await A.wait_for_timeout(300)
    r=await E("()=>document.getElementById('pEx').textContent");print(r);ck(r.startswith('⭐'),'EXP bar shows star progress')
    a0=await E("()=>__g.der(__g.me).atk")
    await E("()=>__g.starUI()");await A.wait_for_timeout(300)
    await A.click('[data-stu=atk]');await A.wait_for_timeout(200)
    a1=await E("()=>__g.der(__g.me).atk");print(a0,a1);ck(a1-a0>=3,'+1 ATK star raises ATK')
    r=await E("()=>!!document.querySelector('[data-stu=\"hp:5\"]')&&document.querySelector('[data-stu=\"hp:5\"]').disabled");ck(r==True,'+5 disabled with only 1 free star')
    await E("()=>{__g.me.gm=1}")
    await E("()=>{__g.me.stp+=10;__g.starUI()}");await A.wait_for_timeout(200)
    h0=await E("()=>__g.der(__g.me).mhp");await A.click('[data-stu=\"hp:5\"]');await A.wait_for_timeout(200);h1=await E("()=>__g.der(__g.me).mhp")
    r=await E("()=>[__g.me.sta.hp,__g.me.sta.atk,__g.ser().sta.hp,__g.ser().stp]");print(r,h0,h1);ck(r==[5,1,5,12] and h1>h0,'+5 HP stars, saved')
    await A.screenshot(path='/tmp/skn/star.png')
    z0=await E("()=>__g.me.z");await A.click('[data-stu=reset]');await A.wait_for_timeout(200)
    r=await E("()=>[__g.me.sta.hp,__g.me.sta.atk,__g.me.z]");ck(r[0]==0 and r[1]==0 and z0-r[2]==500000,'reset refunds stars for 500k z')
    # not third job: no stars
    r=await E("()=>{const me=__g.me,c=me.c,l=me.lv,s=me.stp;me.c='kn';me.lv=99;me.exp=0;__g.gainExp(9000000,0);const out=[me.stp===s];me.c=c;me.lv=l;me.exp=0;return out}");ck(r==[True],'2nd job at 99 gets no stars')
    # cap
    r=await E("()=>{const me=__g.me;me.stp=169;me.exp=0;__g.gainExp(20000000,0);return [me.stp,me.exp<__g.SPN]}");print(r);ck(r==[170,True],'stars cap at 170')
    print('errs',errs[:3]);ck(not errs,'no errors');await b.close()
  print(f'{len(ok)} pass {len(bad)} fail');sys.exit(1 if bad else 0)
asyncio.run(main())
