exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
U2='http://localhost:8765/fbt.html'
async def pg(ctx,errs,tag,data,uid,slot=0):
    if slot:
        d=json.loads(data);d['slots']=[None]*3;d['slots'][slot]=json.loads(data)['slots'][0];d['sel']=slot;data=json.dumps(d)
    P=await ctx.new_page();P.on('pageerror',lambda e:errs.append(tag+' '+str(e)))
    await P.add_init_script("window.__fakeUid="+json.dumps(uid)+";if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-online-v2',"+json.dumps(data)+")}")
    await P.goto(U2);await P.wait_for_timeout(400);await P.evaluate("()=>window.__fakefbWrite('config/owner','uOwn')")
    await P.click('#fbA');await P.wait_for_timeout(800)
    await P.click('#sxTitle');await P.click('#bEnter');await P.wait_for_timeout(1200);await P.click('[data-lbj=main]');await P.wait_for_timeout(2500)
    return P
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
    A=await pg(ctx,errs,'A',sv('Owner','kn',99,'main',[],1000,jlv=50),'uOwn')
    B=await pg(ctx,errs,'B',sv('Guest','ab',50,'main',[],1000,jlv=30),'uG',slot=1)
    print('owner gm',await A.evaluate("()=>__g.cloud.gm"),'guest gm',await B.evaluate("()=>__g.cloud.gm"))
    # owner opens tools and toggles the bar
    await A.evaluate("()=>{gmTab='tool';gmUI2()}");await A.wait_for_timeout(300)
    await A.click('[data-gmperf]');await A.wait_for_timeout(300)
    lbl=await A.inner_text('[data-gmperf]');print('btn',lbl);assert 'เปิด' in lbl
    await A.evaluate("()=>closeDlg&&closeDlg()") if await A.evaluate("()=>typeof closeDlg==='function'") else None
    await A.wait_for_timeout(2600)
    t=await A.evaluate("()=>{const e=document.getElementById('perf');return e&&!e.hidden?e.innerText:null}");print('bar:',t);assert t and 'FPS' in t and 'ping' in t
    await A.screenshot(path='/tmp/perf.png')
    # guest: no bar even if the flag is set locally
    await B.evaluate("()=>{localStorage.setItem('lumina-perf','1')}");await B.wait_for_timeout(1500)
    gb=await B.evaluate("()=>{const e=document.getElementById('perf');return !!(e&&!e.hidden)}");print('guest bar',gb);assert not gb
    gbtn=await B.evaluate("()=>{try{gmUI2()}catch(e){};return !!document.querySelector('[data-gmperf]')}");print('guest btn',gbtn);assert not gbtn
    # off again
    await A.evaluate("()=>{gmUI2()}");await A.click('[data-gmperf]');await A.wait_for_timeout(1300)
    off=await A.evaluate("()=>{const e=document.getElementById('perf');return !e||e.hidden}");print('off',off);assert off
    print(errs);assert not errs;await b.close();print('PASS t198')
asyncio.run(main())
