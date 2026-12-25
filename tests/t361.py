# v0.9.9918 fair trading through the bridge, every write checked by the real rules: trade, shop, line lost midway, closed page, caps, level, wrong goods, bans, the owner's book and growth list; also the old way without rules
import asyncio,sys,json,subprocess
sys.path.insert(0,'/tmp')
from h import sv
from playwright.async_api import async_playwright
ok=n=0;DEN=[]
def chk(c,t):
    global ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'BAD',t,flush=True)
BR=subprocess.Popen(['node','/home/claude/src/proj/tests/rules_bridge.js','/home/claude/src/proj/online/database.rules.json','/home/claude/rt/node_modules/targaryen'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
def rules(uid,t,o):
    tr=json.loads(t) or {};tr={k:v for k,v in tr.items() if k in('guilds','glist','gname','guser','config','tlog','tday','grow','ban','uniq','uday','purse','mkt','mbuy','msold','gst','gbank','glog','gtake','gwk')}
    BR.stdin.write(json.dumps({'u':uid,'t':tr,'o':json.loads(o)})+'\n');BR.stdin.flush();r=json.loads(BR.stdout.readline())
    if not r[0]:DEN.append((uid,o[:1500],r[1][:700]))
    return bool(r[0])
F='http://localhost:8765/fbt.html'
I=lambda u,id,q=1,r=0,c=None:{'u':u,'id':id,'q':q,'r':r,'c':c or []}
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();er=[]
    async def context():
        ctx=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=2,locale='th-TH');await ctx.expose_function('__fbRules',rules);await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}");return ctx
    ctx=await context()
    async def pl(uid,name,cls,lv,inv,z=1000,extra='',c=None):
        P=await (c or ctx).new_page();P.on('pageerror',lambda e:er.append(uid+' '+str(e)))
        await P.add_init_script("(()=>{const U='"+uid+"~',S=Storage.prototype,g=S.getItem,s=S.setItem,r=S.removeItem,k=x=>String(x).startsWith('lumina-')&&x!=='lumina-lang'?U+x:x;S.getItem=function(x){return g.call(this,k(x))};S.setItem=function(x,v){return s.call(this,k(x),v)};S.removeItem=function(x){return r.call(this,k(x))};window.__fakeUid='"+uid+"';window.__fakeAutoLogin=1;window.__nokick=1;if(!localStorage.getItem('lumina-online-v2'))localStorage.setItem('lumina-online-v2',"+json.dumps(sv(name,cls,lv,'main',inv,z,jlv=40 if lv>40 else 10))+");"+extra+"})()")
        await P.goto(F);await P.wait_for_timeout(900);await go(P);return P
    async def go(P):
        await P.click('#sxTitle');await P.wait_for_timeout(200)
        for s in('#bEnter','[data-sx=lcode]'):
            await P.click(s);await P.wait_for_timeout(150)
        await P.fill('#lbCode','main');await P.click('[data-sx=lcodego]');await P.wait_for_timeout(1500)
    E=lambda P,q:P.evaluate("s=>__g['(('+s+'))']",q)
    async def till(f,s=10):
        for _ in range(int(s*5)):
            try:
                if await f():return True
            except Exception:pass
            await asyncio.sleep(.2)
        return False
    tree=lambda P:P.evaluate("()=>__fakefbLoad()")
    inv=lambda P:E(P,"[me.z,Object.fromEntries(me.inv.map(x=>[x.id,x.q])),(me.tpn||[]).length]")
    key=lambda P,u:E(P,"([...others].find(([k,o])=>o.by==='%s')||[''])[0]"%u)
    A=await pl('uA','อารี','rk',100,[I('a1','red',5),I('a2','w4swd',1,7,['c_gloop'])]);B=await pl('uB','บีม','pr',60,[I('b1','blue',4)])
    chk(await till(lambda:E(A,'TL.on===1'))and await till(lambda:E(B,'TL.on===1')),'the book is open on both sides');chk(await till(lambda:key(A,'uB')) and await till(lambda:key(B,'uA')),'they see each other')
    async def start(X,Y,u):
        ux='uA' if u=='uB' else 'uX'
        await till(lambda:E(X,"SN.on!==null"));await till(lambda:E(Y,"SN.on!==null&&[...others.values()].some(o=>o.by==='%s'&&(o.p.lg|0)===lgV())"%ux))
        await till(lambda:E(X,"[...others.values()].some(o=>o.by==='%s'&&(o.p.lg|0)===lgV())"%u))
        await E(X,"(TR=null,requestTrade('%s'),0)"%await key(X,u))
        if not await till(lambda:E(Y,"dlgKind==='treq'")):print('no request',await E(X,'[TL.on,TL.uid,[...others.values()].map(o=>[o.by,o.p.lg,o.p.lv,Object.keys(o.p).length])]'),await E(Y,'[TL.on,tlOn(),!!rm]'),(await tree(X)).get('rooms') and [ (k,v.get('by'),v['p'].get('lg')) for r in (await tree(X))['rooms'].values() for k,v in r.items()],await E(X,'[TR,(document.querySelector("#toast")||{}).innerText]'),await E(Y,'[TR,dlgKind,my6(),[...others.values()].map(o=>[o.p.tr,o.p.fid,o.sus])]'))
        await Y.evaluate("()=>document.querySelector('[data-tracc]').click()");r=await till(lambda:E(X,"TR&&TR.s==='open'"))
        if not r:print(await E(Y,'[TR,(document.querySelector("#toast")||{}).innerText,[...others.values()].map(o=>o.p.tr)]'),await E(X,'[TR,[...others.values()].map(o=>o.p.tr)]'),await E(X,'[TR&&TR.s,$("#toast")&&$("#toast").innerText]'))
        return r
    async def deal(X,Y,ox,oy,zx=0,zy=0,stop=False):
        await E(X,"(TR.offer=%s,TR.z=%d,TR.lockO=trOffer(),TR.s='lock',0)"%(json.dumps(ox),zx));await E(Y,"(TR.offer=%s,TR.z=%d,TR.lockO=trOffer(),TR.s='lock',0)"%(json.dumps(oy),zy));w="others.get(TR.peer).p.tr.s==='lock'"
        await till(lambda:E(X,w));await till(lambda:E(Y,w));await X.wait_for_timeout(300)
        if stop:return
        for Q in(X,Y):await E(Q,"(tradeUI(),0)")
        await X.evaluate("()=>document.querySelector('[data-trok]').click()");await Y.wait_for_timeout(500);await E(Y,"(tradeUI(),0)");await Y.evaluate("()=>document.querySelector('[data-trok]').click()")
    await till(lambda:E(A,"SN.on===1&&snAll().every(x=>snWhy(x)==='')"),20)
    chk(await start(A,B,'uB'),'trade opens');await deal(A,B,[{'u':'a1','q':2},{'u':'a2','q':1}],[{'u':'b1','q':4}],0,300,True);await E(A,'(tradeUI(),0)');await A.screenshot(path='/tmp/t361_trade.png');await deal(A,B,[{'u':'a1','q':2},{'u':'a2','q':1}],[{'u':'b1','q':4}],0,300)
    chk(await till(lambda:E(A,"TR.s==='done'")) and await till(lambda:E(B,"TR.s==='done'")),'both done %s'%DEN[-1:]);a,c=await inv(A),await inv(B);chk(a==[1300,{'red':3,'blue':4},0] and c==[700,{'red':2,'w4swd':1},0],'goods and money moved once %s %s'%(a,c));chk(await E(B,"(x=>x.r===7&&x.c[0]==='c_gloop')(me.inv.find(x=>x.id==='w4swd'))"),'the sword keeps +7 and its card')
    t=await tree(A);L=list(t['tlog'].values());chk(len(L)==1 and L[0]['a']['u']=='uA' and L[0]['b']['z']==300 and t['tday']['uB']['o']==300 and t['tday']['uA']['i']==300 and t['tday']['uA']['n']==1,'one record, day counts')
    # one side never writes: everything comes back
    await A.wait_for_timeout(300);chk(await start(A,B,'uB'),'second trade');await deal(A,B,[{'u':'a1','q':3}],[],0,0,True);await E(B,"(tlTrade=()=>{},0)");await E(A,'(tradeUI(),0)');await E(B,'(tradeUI(),0)');await A.evaluate("()=>document.querySelector('[data-trok]').click()");await B.wait_for_timeout(500);await E(B,'(tradeUI(),0)');await B.evaluate("()=>document.querySelector('[data-trok]').click()")
    chk(await till(lambda:E(A,"(me.tpn||[]).length===1&&!me.inv.some(x=>x.id==='red')")),'held while waiting');s=await A.evaluate("()=>localStorage.getItem('lumina-online-v2')");chk('"tpn"' in s,'the save remembers it')
    # A closes the page now and comes back: refunded
    await A.reload();await A.wait_for_timeout(900);await go(A);chk(await till(lambda:E(A,"(me.tpn||[]).length===0&&me.inv.some(x=>x.id==='red'&&x.q===3)"),15),'after a restart the goods are back %s'%await inv(A));x=[v for v in(await tree(A))['tlog'].values() if v.get('x')];chk(len(x)==1 and not x[0].get('b'),'called off in the book');await B.reload();await B.wait_for_timeout(900);await go(B);await till(lambda:E(B,'TL.on===1'))
    # A is gone after both halves are in: he gets his goods at the next start
    await till(lambda:key(A,'uB'));await till(lambda:key(B,'uA'));await till(lambda:E(A,"others.get('%s').p.lg===1"%'x') if 0 else E(A,"[...others.values()].some(o=>o.by==='uB'&&o.p.lg===lgV())"));chk(await start(A,B,'uB'),'third trade');await deal(A,B,[{'u':'a1','q':1}],[],0,200,True) if 0 else None
    ua=await E(A,"me.inv.find(x=>x.id==='red').u");await deal(A,B,[{'u':ua,'q':1}],[],0,200,True);await E(A,"(tradeUI(),0)");await E(B,"(tradeUI(),0)")
    await A.evaluate("()=>{const g=__g;g['((TL.api=Object.assign({},TL.api,{watch:()=>()=>{},get:(f=>async p=>{const v=await f(p);if(v&&v.a&&v.b)await new Promise(()=>{});return v})(TL.api.get)}),0))'];document.querySelector('[data-trok]').click()}");await B.wait_for_timeout(500);await E(B,'(tradeUI(),0)');await B.evaluate("()=>document.querySelector('[data-trok]').click()");chk(await till(lambda:E(B,"TR.s==='done'")),'B is done');chk((await inv(A))[2]==1 and (await inv(A))[0]==1300,'A saw nothing yet');await A.reload();await A.wait_for_timeout(900);await go(A);chk(await till(lambda:E(A,'(me.tpn||[]).length===0'),15) and (await inv(A))[:2]==[1500,{'red':2,'blue':4}],'and gets the 200 z at the next start %s'%await inv(A));await A.reload();await A.wait_for_timeout(900);await go(A);await A.wait_for_timeout(2500);chk((await inv(A))[0]==1500,'only once')
    # shop: A sells
    await till(lambda:key(A,'uB'));await till(lambda:key(B,'uA'));await till(lambda:E(A,'TL.on===1'));await E(A,"(me.x=me.tx=1620,me.y=me.ty=1710,0)");await E(A,"(vendSetupUI(),0)");await E(A,"(VS.s=Object.fromEntries(me.inv.map(x=>[x.u,{q:x.q,pr:x.id==='red'?50:20}])),VS.u=me.inv[0].u,vendSetupUI(),0)");await A.wait_for_timeout(250);await A.screenshot(path='/tmp/t361_shop.png');await E(A,'(vendStart(),0)');chk(await E(A,'!!me.vd'),'stall open');k=await key(B,'uA');await till(lambda:E(B,"!!others.get('%s').p.vd"%k));u=await E(B,"others.get('%s').p.vd.it.find(a=>a[1]==='blue')[0]"%k);z=(await inv(B))[0]
    await E(B,"(SUS.clear(),others.forEach(o=>{o.sus=false;o.ac=null}),0)");await E(B,"(vendUI('%s'),vendBuy('%s','%s',2),0)"%(k,k,u));chk(await till(lambda:E(B,"me.inv.some(x=>x.id==='blue'&&x.q===2)&&!me.tpn.length")) and (await inv(B))[0]==z-40,'bought 2 for 40 z %s'%DEN[-1:]);chk(await till(lambda:E(A,'me.z===1540&&!me.tpn.length&&me.vd.it.find(e=>e.pr===20).q===2')),'the seller has the money %s'%await inv(A))
    # the seller tries to send something else: the rules refuse, the buyer keeps his money
    await B.wait_for_timeout(300);z=(await inv(B))[0];d0=len(DEN);await E(A,"(tlSell=async(p6,o,pr,r)=>{const v=await TL.api.get('tlog/'+r[5]);const w='[[\"red\",1,0,[],0]]';window.__c=await tlHalf({id:r[5],sd:'b',k:'v',to:o.by,o:w,w:'[]',z:0,r:r[4]})},0)");u=await E(B,"others.get('%s').p.vd.it.find(a=>a[1]==='blue')[0]"%k);await E(B,"(vendUI('%s'),vendBuy('%s','%s',1),0)"%(k,k,u));chk(await till(lambda:A.evaluate("()=>window.__c==='no'")),'wrong goods are refused by the rules');chk((await inv(B))[0]==z-20,'money held');chk(await till(lambda:E(B,'!me.tpn.length'),35) and (await inv(B))[0]==z,'no answer: money back');del DEN[d0:]
    # limits
    chk('Lv 20' in await E(B,"(()=>{const l=me.lv;me.lv=19;const w=tlWhy(0,0);me.lv=l;return w})()"),'level 20');chk('เพดาน' in await E(B,'tlWhy(TRCAP,0)') and await E(B,'tlWhy(1000,0)')=='','5,000,000 z in 24 hours');chk('เวอร์ชันเก่า' in await E(B,"(()=>{const o=others.get('%s');const p=o.p;o.p=Object.assign({},p,{lg:0});vendBuy('%s','x',1);o.p=p;return tlOldT})()"%(k,k)),'old game on the other side')
    d0=len(DEN);r=await B.evaluate("async()=>{try{await (await window.claude.use('guild')).upd({'tday/uB/o':0});return 1}catch(e){return e.code}}");chk(r=='PERMISSION_DENIED','the day count cannot be lowered');del DEN[d0:]
    # growth
    await E(B,'(TL.gt=0,growTick(),0)');await B.wait_for_timeout(600);f=await E(B,'me.fid');g=(await tree(B))['grow']['uB'][f];chk(g['lv']==60 and g['lv1']==60 and g['gz']==0,'first numbers %s'%g);await E(B,'(me.z+=3e7,TL.gt=0,growTick(),0)');await B.wait_for_timeout(600);g=(await tree(B))['grow']['uB'][f];chk(g['gz']>=3e7-1000,'a money jump is kept %s'%DEN[-1:]);await E(B,'(me.z-=3e7,TL.gt=0,growTick(),0)');await B.wait_for_timeout(600);chk((await tree(B))['grow']['uB'][f]['gz']>=3e7-1000,'also after it is spent')
    # the owner
    await A.evaluate("()=>__fakefbWrite('config/owner','uO')");O=await pl('uO','เจ้าของ','kn',99,[]);await till(lambda:E(O,'TL.on===1&&cloud.gm'));await E(O,"(gmTab='log',gmUI2(),0)");chk(await till(lambda:E(O,"document.querySelectorAll('.lgr').length>=4")),'the owner reads the book');tx=await O.inner_text('#dB');chk('อารี' in tx and '+7' in tx and 'ซื้อจากร้าน' in tx and 'ยกเลิก' in tx,'names, goods, state');await O.screenshot(path='/tmp/t361_log.png');await O.fill('#lgQ','ยาฟ้า');await O.press('#lgQ','Tab');await O.wait_for_timeout(300);chk(0<await E(O,"document.querySelectorAll('.lgr').length")<=5,'search')
    await O.evaluate("()=>document.querySelector('[data-gmtab=grow]').click()");chk(await till(lambda:E(O,"document.querySelectorAll('.lgr.w').length===1")),'the jump is marked');await O.screenshot(path='/tmp/t361_grow.png')
    await E(O,"banSet('uB','บีม',true)");chk(await till(lambda:O.evaluate("()=>__fakefbLoad().ban&&__fakefbLoad().ban.uB>3e15")),'ban reaches the server %s'%DEN[-1:]);d0=len(DEN);r=await B.evaluate("async()=>{try{await (await window.claude.use('guild')).upd({'guser/uB/a':'g1'});return 1}catch(e){return e.code}}");chk(r=='PERMISSION_DENIED','the server refuses a banned account');del DEN[d0:]
    chk(await B.query_selector('#kick') is not None,'banned screen');await E(O,"banSet('uB','บีม',false)");chk(await till(lambda:O.evaluate("()=>!(__fakefbLoad().ban||{}).uB")),'unban');chk('0' in await E(O,"(TL.rows=null,gmTab='log',ledgUI(),'0')"),'reload');await till(lambda:E(O,"!!document.querySelector('[data-lgclr]')"));await O.evaluate("()=>{const t=__fakefbLoad(),k=Object.keys(t.tlog)[0];window.__k=k;__fakefbWrite('tlog/'+k+'/t',Date.now()-70*864e5)}")
    for _ in range(2):
        await O.evaluate("()=>document.querySelector('[data-lgclr]').click()");await O.wait_for_timeout(400)
    chk(await O.evaluate("()=>!__fakefbLoad().tlog[window.__k]"),'old records cleared');await E(A,"tlWipe()");chk('uA' not in(await tree(A)).get('grow',{}),'account deletion')
    DEN[:]=[d for d in DEN if '/k":"t"' not in d[1]]
    chk(not DEN,'the rules refused nothing the game does %s'%DEN[:2])
    # without the rules: old way, but the buyer looks at what he gets
    c2=await context();X=await pl('uX','เอ็กซ์','kn',50,[I('x1','red',5)],extra="window.__fbNoLog=1;",c=c2);Y=await pl('uY','วาย','kn',50,[I('y1','blue',5)],extra="window.__fbNoLog=1;",c=c2);chk(await till(lambda:E(X,'TL.on===0'),15) and await till(lambda:E(Y,'TL.on===0'),15),'no rules: old way');await till(lambda:key(X,'uY'));await till(lambda:key(Y,'uX'))
    chk(await start(X,Y,'uY'),'trade');await deal(X,Y,[{'u':'x1','q':1}],[{'u':'y1','q':2}],100,0);chk(await till(lambda:E(X,"TR.s==='done'")) and (await inv(X))[:2]==[900,{'red':4,'blue':2}] and await E(X,'tlLeft().o')==5e6-100,'works and counts')
    await E(X,"(me.x=me.tx=1620,me.y=me.ty=1710,vendSetupUI(),VS.s={x1:{q:4,pr:10}},vendStart(),0)");k=await key(Y,'uX');await till(lambda:E(Y,"!!others.get('%s').p.vd"%k));z=(await inv(Y))[0];await E(Y,"(vendBuy('%s','x1',1),0)"%k);chk(await till(lambda:E(Y,"me.z===%d&&me.inv.some(x=>x.id==='red'&&x.q===2)"%(z-10))),'shop %s'%await inv(Y))
    await E(X,"(me.vd.it[0].u='zz',vendIngest=()=>{},0)");await E(Y,"(vendBuy('%s','x1',1),0)"%k);s=await E(Y,'vqS');await E(X,"(vPush(VA,[%d,'%s'.slice(0,6),1,'orange',1,0,[],0]),netTick(true),0)"%(s,await key(X,'uY')));chk(await till(lambda:E(Y,"SUS.size===1")) and (await inv(Y))[0]==z-10 and 'orange' not in(await inv(Y))[1],'wrong goods refused, money back, marked %s'%await inv(Y))
    chk(not er,'no page errors %s'%er[:3]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
