exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.8.25: owner tools via shared db doc gm/state — notice (now/scheduled), pin, bonus, gifts, mute/kick, invisible
async def pg(ctx,errs,tag,data,by,owner,slot=0):
    if slot:
        d=json.loads(data);d['slots']=[None]*3;d['slots'][slot]=json.loads(data)['slots'][0];d['sel']=slot;data=json.dumps(d)
    P=await ctx.new_page();P.on('pageerror',lambda e:errs.append(tag+' '+str(e)))
    await P.add_init_script(f"window.__fakeBy='{by}';window.__fakeOwner={1 if owner else 0};")
    await P.add_init_script(path='/tmp/fakedb.js')
    await P.add_init_script("if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-online-v2',"+json.dumps(data)+");localStorage.removeItem('lumina-storage');}")
    await P.goto(U);await P.wait_for_timeout(400);await P.click('#sxTitle');await P.click('#bEnter');await P.click('[data-sx=lcode]');await P.fill('#lbCode',[x for x in json.loads(data)['slots'] if x][0].get('code') or 'main');await P.click('[data-sx=lcodego]');await P.wait_for_timeout(800);return P
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await pg(ctx,errs,'A',sv('Owner','kn',99,'roomGM',[],1000,jlv=50),'uOwner',True)
    B=await pg(ctx,errs,'B',sv('Bob','ab',99,'roomGM',[],1000,jlv=50),'uBob',False,slot=1)
    await A.wait_for_timeout(2500)
    # open owner tools via menu action
    await A.evaluate("()=>{document.querySelector('[data-act=menu]').click();document.querySelector('[data-act=mod]').click()}");await A.wait_for_timeout(300)
    tabs=await A.evaluate("()=>[...document.querySelectorAll('[data-gmtab]')].map(e=>e.dataset.gmtab)");print('tabs',tabs);assert len(tabs)==5
    await A.evaluate("()=>document.querySelector('[data-gmtab=ev]').click()");await A.wait_for_timeout(300)
    btn=await A.evaluate("()=>[...document.querySelectorAll('[data-gmxm]')].map(e=>e.dataset.gmxm)");print('xm buttons',btn);assert btn==['auto','on','off']
    await A.evaluate("()=>document.querySelector('[data-gmxm=on]').click()");await A.wait_for_timeout(2500)
    r=[await P.evaluate("()=>[__g.XMA,__g.NPC.some(n=>n.k==='santa'),__g.GMS.xm]") for P in (A,B)];print('after on',r);assert all(x[0]==1 and x[1] and x[2]=='on' for x in r)
    ban=await B.evaluate("()=>{const e=document.getElementById('gmBan');return e?e.textContent:''}");print('B banner',ban)
    await A.evaluate("()=>{document.querySelector('[data-act=menu]').click();document.querySelector('[data-act=mod]').click()}");await A.wait_for_timeout(300)
    await A.evaluate("()=>document.querySelector('[data-gmtab=ev]').click()");await A.wait_for_timeout(300)
    await A.evaluate("()=>document.querySelector('[data-gmxm=auto]').click()");await A.wait_for_timeout(2500)
    r=[await P.evaluate("()=>[__g.XMA,__g.NPC.some(n=>n.k==='santa'),__g.GMS.xm||null]") for P in (A,B)];print('after auto',r);assert all(x[2] is None and bool(x[0])==bool(x[1]) for x in r)  # auto follows the date (Christmas season is on from mid-Dec)
    print('errs',errs);assert not errs;print('PASS gmxm')
    await b.close()
asyncio.run(main())
