exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
U2='http://localhost:8765/fbt.html'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
    P=await ctx.new_page();P.on('pageerror',lambda e:errs.append(str(e)))
    data=sv('Mek','nv',3,'main',[],600,jlv=5)
    await P.add_init_script("window.__fakeUid='uOwn';if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-online-v2',"+json.dumps(data)+")}")
    await P.goto(U2);await P.wait_for_timeout(400)
    await P.evaluate("()=>window.__fakefbWrite('config/owner','uOwn')")
    await P.click('#fbA');await P.wait_for_timeout(900);await P.click('#sxTitle');await P.wait_for_timeout(1800)
    await P.evaluate("()=>{const u=firebase.auth().currentUser;}")
    await P.click('#sxMore');await P.wait_for_timeout(1300)
    gm=await P.evaluate("()=>{const g=document.getElementById('bGM'),a=document.getElementById('fbAcc');if(!g||!a)return [!!g,!!a];const r1=g.getBoundingClientRect(),r2=a.getBoundingClientRect();return [r1.bottom,r2.top,r2.bottom,innerHeight,a.style.position]}")
    print('gm/acc',gm)
    await P.screenshot(path='/tmp/acc.png')
    # lobby screen: corner chip
    await P.click('#sxMore');await P.click('#bEnter');await P.wait_for_timeout(1200);print('lobby pos',await P.evaluate("()=>document.getElementById('fbAcc').hidden"))
    await P.screenshot(path='/tmp/acc2.png')
    print(errs);await b.close()
asyncio.run(main())
