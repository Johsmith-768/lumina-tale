exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.9.9915 owner gives lost items back: parcel of several items with levels, filter, search, players seen lately, once per player, own bag, failed send keeps the parcel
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
    b=await p.chromium.launch();errs=[];ok=n=0
    def chk(c,t):
        nonlocal ok,n
        n+=1;ok+=bool(c);print('OK ' if c else 'BAD',t)
    ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await pg(ctx,errs,'A',sv('Owner','kn',99,'roomGM',[],1000,jlv=50),'uOwner',True);B=await pg(ctx,errs,'B',sv('Bob','ab',99,'roomGM',[],1000,jlv=50),'uBob',False,slot=1)
    EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);EB=lambda q:B.evaluate("s=>__g['(('+s+'))']",q);C=lambda s:A.evaluate("s=>document.querySelector(s).click()",s)
    await A.wait_for_timeout(2500);await EA("(gmTab='gift',gmUI2(),0)");await A.wait_for_timeout(200)
    k0=await EA("document.querySelectorAll('#gmGi option').length");await C('[data-gmcf]');await A.wait_for_timeout(80);k1=await EA("[document.querySelectorAll('#gmGi option').length,[...document.querySelectorAll('#gmGi option')].every(o=>!IT05.has(o.value)),ITLATE('sk_knb')&&ITLATE('ms_armor')&&ITLATE('cg_cape'),ITLATE('red')]")
    chk(20<k1[0]<k0 and k1[1:]==[True,True,False],'filter: only items that could be lost %s of %s'%(k1[0],k0))
    await A.fill('#gmGs','จันทรา');k2=await EA("[...document.querySelectorAll('#gmGi option')].map(o=>o.text)");chk(k2 and all('จันทรา' in x for x in k2),'search %s'%k2[:4]);await A.fill('#gmGs','')
    async def add(i,q=1,r=0):
        await A.select_option('#gmGi',i);await A.fill('#gmGq',str(q));await A.select_option('#gmGr',str(r));await C('[data-gmcadd]');await A.wait_for_timeout(80)
    await add('ms_armor',1,7);await add('sk_knb',1,9);await add('xsock',12,0);c=await EA("JSON.stringify(GF.cart)");chk(c=='[["ms_armor",1,7],["sk_knb",1],["xsock",12]]','parcel keeps levels, an outfit has none %s'%c)
    await A.select_option('#gmGto','uBob');await C('[data-gmcmsg]');await A.wait_for_timeout(100);chk(await EA("[$('#gmGto').value,$('#gmGd').value,$('#gmGm').value.length>5,GF.cart.length].join()")=='uBob,30,true,3','the form is kept');await A.screenshot(path='/tmp/t358a.png')
    await EA("(()=>{window.__D=cloud.db;cloud.db={doc:()=>({set:()=>Promise.reject({code:'permission-denied'})})};return 0})()");await C('[data-gmgift]');await A.wait_for_timeout(300);chk(await EA("GF.cart.length")==3 and 'ส่งไม่สำเร็จ' in await A.inner_text('#dB'),'a refused send says so and keeps the parcel');await EA("(cloud.db=window.__D,0)")
    await C('[data-gmgift]');await A.wait_for_timeout(1500);chk(await EA("GF.cart.length")==0 and 'Bob' in await A.inner_text('#dB'),'sent')
    chk(not await EA("mailList().some(m=>m.gid&&!m.got)"),'the owner does not get it');gid=await EB("(mailList().find(m=>m.gid)||{}).id");await EB("(mlSel='%s',mailUI(),0)"%gid);await B.wait_for_timeout(150);t=await B.inner_text('#dB');chk('+7' in t,'the letter shows +7');await B.screenshot(path='/tmp/t358b.png')
    r=await EB("[mailClaim('%s'),mailClaim('%s'),(me.inv.find(x=>x.id==='ms_armor')||{}).r,me.inv.filter(x=>x.id==='sk_knb').length,invCount('xsock')>=12]"%(gid,gid));chk(r==[True,False,7,1,True],'claimed once with its level %s'%r)
    r=await EB("(()=>{const o=me.gc;me.gc=[];const a=mailList().find(m=>m.gid).got;me.gc=o;return[a,storClean(JSON.parse(localStorage.getItem(STK))).gc.length]})()");chk(r==[1,1],'another character of the same player cannot claim it again %s'%r)
    await A.select_option('#gmGto','all');await A.select_option('#gmGi','xcane');await EA('(GX.ok=1,0)');await C('[data-gmgift]');await A.wait_for_timeout(1200);await EA('(GX.ok=0,0)');r=await EB("(()=>{const m=mailList().find(m=>m.gid&&!m.got);mailClaim(m.id);const o=me.gc;me.gc=[];const a=mailList().find(x=>x.id===m.id).got;me.gc=o;return a})()");chk(r==0,'a gift for all stays one per character')
    await add('ms_cape',1,4);await C('[data-gmcself]');await A.wait_for_timeout(200);chk(await EA("(me.inv.find(x=>x.id==='ms_cape')||{}).r")==4,'straight into the own bag')
    await B.close(run_before_unload=True);await A.wait_for_timeout(3000);await EA("(gmUI2(),0)");o=await EA("[...document.querySelectorAll('#gmGto option')].map(o=>o.value)");chk('uBob' in o,'a player seen before can be chosen when offline %s'%o)
    chk(not await EA("gmClean({gifts:[{id:'x',to:'all',it:[['ms_armor',1,99],['sk_knb',1,5]]}]}).gifts[0].it.some(e=>e[2]>10||e[0]==='sk_knb'&&e[2])"),'levels are limited');chk(not errs,'no page errors %s'%errs[:2]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(main())
