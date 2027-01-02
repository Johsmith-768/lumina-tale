# v0.9.934 townsfolk letters + letters to your future self
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ<b>','sw',60,'main',[{'id':'red','q':3,'r':0,'u':'u1'}],100))
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    E=lambda s:A.evaluate("s=>__g['(('+s+'))']",s)
    await A.wait_for_timeout(2600);await E("(me.ml=[],me.cn=Object.assign(me.cn||{},{m915:1}),me.tut=9,0)")
    LT="me.ml.filter(m=>m.k)"
    await E("(nmTick(),0)");chk(await E(LT+".length")==0,'nothing in the first minute')
    await E("(NMT0=0,nmTick(),0)");chk(await E(LT+".length===1&&me.ml.some(m=>m.id==='nm_hi')"),'first letter = Lumi hello')
    await E("(nmTick(),nmTick(),0)");chk(await E(LT+".length")==1,'one per day')
    await E("(me.cn.dth=6,me.nml.d='x',nmTick(),0)");chk(await E("me.ml.some(m=>m.id==='nm_n5')"),'next day: nurse after 5 falls')
    # story letters: only the newest chapter, older marked as sent
    await E("(me.sq={c:4,s:0,n:0,g:0},me.nml.d='x',nmTick(),0)");chk(await E("me.ml.some(m=>m.id==='nm_c3')&&me.nml.n.c1===1&&!me.ml.some(m=>m.id==='nm_c1')"),'chapter letter = newest only')
    await E("(me.jmp=['field','forest'],me.nml.my=1,me.nml.d='x',nmTick(),0)");chk(await E("me.ml.some(m=>m.id==='nm_m1')"),'mystery letter')
    await E("(me.nml.d='x',nmTick(),0)");chk(await E("!me.ml.some(m=>m.id==='nm_m2')"),'mystery letters keep 5 days apart')
    await E("(me.nml.ls=Date.now()-9*864e5,NMME=null,nmTick(),NMT0=0,me.nml.d='x',nmTick(),0)");chk(await E("me.ml.some(m=>/^nm_bk/.test(m.id))"),'welcome back after 9 days')
    # UI: open nurse letter, claim items
    await E("(mlSel='',mailUI(),0)");await A.wait_for_timeout(300);await A.screenshot(path='/tmp/t295_list.png')
    await A.click("#dB button[data-mlo='m:nm_n5']");await A.wait_for_timeout(200);q=await E("invCount('orange')")
    await A.screenshot(path='/tmp/t295_nurse.png')
    await A.click("#dB [data-mlc]");chk(await E("invCount('orange')")==q+3,'attached potions claimed');chk(await A.locator('#dB [data-mlf]').count()==1,'stays on the letter with a keep button')
    await A.click("#dB [data-mlc]") if await A.locator('#dB [data-mlc]').count() else None
    chk(await E("invCount('orange')")==q+3,'cannot claim twice')
    await A.click("#dB [data-mlf]");chk(await E("me.ml.find(m=>m.id==='nm_n5').fv===1"),'kept')
    await A.click("#dB [data-mlb]");await A.click("#dB button[data-mlo='m:nm_m1']");chk(await E("me.ml.find(m=>m.id==='nm_m1').got===1"),'reading marks as read');await A.wait_for_timeout(500);await A.screenshot(path='/tmp/t295_myst.png');await A.click("#dB [data-mlb]")
    await A.click("#dB [data-mlt=kp]");chk(await A.locator("#dB .mlR").count()==1,'kept tab');await A.click("#dB [data-mlt=sy]");chk(await A.locator("#dB .mlR svg").count()==0,'system tab has no letters');await A.click("#dB [data-mlt=all]")
    # future letter
    await A.click("#dB [data-mlw]");await A.click("#dB [data-mls]");chk(await E("me.nml.f.length")==0,'empty letter refused')
    await A.click('#nmTx');await A.keyboard.type('i k q <img src=x onerror=boom()>');await A.keyboard.press('Enter');await A.keyboard.type('สวัสดี')
    chk(await E("dlgKind==='mail'"),'typing does not trigger hotkeys')
    await A.click("#dB [data-mld='7']");chk('สวัสดี' in await A.input_value('#nmTx'),'text stays when the day changes');await A.screenshot(path='/tmp/t295_write.png')
    await A.click("#dB [data-mls]");chk(await E("me.nml.f.length===1&&Math.abs(me.nml.f[0].op-me.nml.f[0].at-7*864e5)<5"),'sealed for 7 days');await A.screenshot(path='/tmp/t295_sealed.png')
    await E("(me.nml.f.push({...me.nml.f[0],id:'b'},{...me.nml.f[0],id:'c'}),nmWr=1,mailUI(),0)");chk(await A.locator('#dB [data-mls][disabled]').count()==1,'max 3');await E("(me.nml.f.length=1,nmWr=0,0)")
    await E("(nmTick(),0)");chk(await E("me.nml.f.length")==1,'not opened early')
    # save + reload
    await E("(save(true),0)");await A.wait_for_timeout(400);await A.reload();await A.wait_for_timeout(500);await A.click('#sxTitle');await A.click('#bEnter');await A.click('[data-sx=lcode]');await A.fill('#lbCode','main');await A.click('[data-sx=lcodego]');await A.wait_for_timeout(1200)
    chk(await E("me.nml.f.length===1&&me.nml.f[0].s.includes('\\n')&&me.nml.n.hi===1&&me.ml.find(m=>m.id==='nm_n5').fv===1"),'survives reload')
    await E("(me.nml.f[0].op=Date.now()-1,me.nml.f[0].at=Date.now()-7*864e5,nmTick(),0)");chk(await E("me.nml.f.length===0&&me.ml.some(m=>m.k==='self')"),'delivered when due')
    await E("(mlSel='m:'+me.ml.find(m=>m.k==='self').id,mailUI(),0)");await A.wait_for_timeout(300);chk(await A.locator('#dB img[src=x]').count()==0 and 'onerror' in await A.inner_text('#dB'),'text is escaped');await A.screenshot(path='/tmp/t295_self.png')
    # cap keeps favourites, old kept letters stay visible
    chk(await E("(()=>{const L=[{id:'k',got:1,fv:1}];for(let i=0;i<70;i++)L.push({id:'x'+i,got:i%2});const r=mlTrim(L);return r.length===50&&r[0].id==='k'&&r.filter(m=>!m.got).length===35})()"),'50 cap drops read letters first')
    await E("(me.ml.find(m=>m.id==='nm_n5').at=Date.now()-90*864e5,me.ml.find(m=>m.id==='nm_m1').at=Date.now()-90*864e5,0)");chk(await E("mailList().some(m=>m.mid==='nm_n5')&&!mailList().some(m=>m.mid==='nm_m1')"),'30-day expiry skips kept letters')
    # corrupt save data
    await E("(me.nml={n:[],f:[null,{s:5},{s:'ok',op:9e15}]},me.ml.push({id:'zz',k:'__proto__',t:'t',s:'s',got:0}),nmS(),mlSel='',nmTab='all',mailUI(),0)");chk(await E("me.nml.f.length===1&&dlgKind==='mail'"),'bad data is cleaned')
    # GM
    k=await E(LT+".length");await E("(me.gm=1,GX.lt='st',gmUI(),0)");await A.click('[data-gma=nmall]');chk(await E(LT+".length")==k+4,'GM test letters');await A.click('[data-gma=nmfut]');chk(await E("me.nml.f.length")==0,'GM opens sealed')
    for i,t in enumerate(['s7','hi']):
      await E("(mlSel='m:'+me.ml.filter(m=>m.id.startsWith('nmt_%s')).pop().id,mailUI(),0)"%t);await A.wait_for_timeout(300);await A.screenshot(path=f'/tmp/t295_{t}.png')
    chk(len(errs)==0,'no page errors %s'%errs[:2])
    print(f'{ok}/{n}');await b.close()
asyncio.run(m())
