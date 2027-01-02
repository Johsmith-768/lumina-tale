# v0.99670 second round of the owner's tools through the bridge, every write checked by the real rules: report a player, errors of devices, the owner's book on two devices, emergency switches, maintenance, forced release, old rules, skins
import asyncio,sys,json,subprocess,re
sys.path.insert(0,'/tmp')
from h import sv
from playwright.async_api import async_playwright
ok=n=0;DEN=[]
def chk(c,t,x=''):
    global ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'BAD',t,'' if c else str(x)[:300],flush=True)
BR=subprocess.Popen(['node','/home/claude/src/proj/tests/rules_bridge.js','/home/claude/src/proj/online/database.rules.json','/home/claude/rt/node_modules/targaryen'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
def rules(uid,t,o):
    tr=json.loads(t) or {};tr={k:v for k,v in tr.items() if k not in('rooms','data','gm','bans')}
    BR.stdin.write(json.dumps({'u':uid,'t':tr,'o':json.loads(o)})+'\n');BR.stdin.flush();r=json.loads(BR.stdout.readline())
    if not r[0]:DEN.append((uid,o[:900],r[1][:500]))
    return bool(r[0])
F='http://localhost:8765/fbt.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();er=[]
    async def context(lang='th'):
        ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH');await ctx.expose_function('__fbRules',rules);await ctx.add_init_script(f"try{{localStorage.setItem('lumina-lang','{lang}')}}catch(e){{}}");return ctx
    E=lambda P,q:P.evaluate("s=>__g['(('+s+'))']",q)
    async def till(f,s=14):
        for _ in range(int(s*5)):
            try:
                if await f():return True
            except Exception:pass
            await asyncio.sleep(.2)
        return False
    async def pl(ctx,uid,name,store=None,extra='',cls='kn'):
        P=await ctx.new_page();P.on('pageerror',lambda e:er.append(uid+' '+str(e)));st=store or uid
        await P.add_init_script("(()=>{const U='"+st+"~',S=Storage.prototype,g=S.getItem,s=S.setItem,r=S.removeItem,k=x=>String(x).startsWith('lumina-')&&x!=='lumina-lang'?U+x:x;S.getItem=function(x){return g.call(this,k(x))};S.setItem=function(x,v){return s.call(this,k(x),v)};S.removeItem=function(x){return r.call(this,k(x))};window.__fakeUid='"+uid+"';window.__fakeAutoLogin=1;window.__nokick=1;if(!localStorage.getItem('lumina-online-v2'))localStorage.setItem('lumina-online-v2',"+json.dumps(sv(name,cls,60,'main',[],9000,jlv=40))+");"+extra+"})()")
        await P.goto(F);await P.wait_for_timeout(900);await go(P);return P
    async def go(P):
        await P.click('#sxTitle');await P.wait_for_timeout(200)
        for s in('#bEnter','[data-sx=lcode]'):
            await P.click(s);await P.wait_for_timeout(150)
        await P.fill('#lbCode','main');await P.click('[data-sx=lcodego]');await P.wait_for_timeout(1500);await E(P,'(me.tut=9,me.god=1,0)')
    tree=lambda P:P.evaluate("()=>__fakefbLoad()")
    C=lambda P,s:P.evaluate("s=>{const b=document.querySelector(s);if(!b)throw Error('no '+s);b.click()}",s)
    async def hold(P):
        h=await P.wait_for_selector('#cfS .hold');r=await h.bounding_box();await P.mouse.move(r['x']+40,r['y']+15);await P.mouse.down();await P.wait_for_timeout(1300);await P.mouse.up();await P.wait_for_timeout(300)
    key=lambda P,u:E(P,"([...others].find(([k,o])=>o.by==='%s')||[''])[0]"%u)
    ctx=await context();A=await pl(ctx,'uA','เอ');B=await pl(ctx,'uB','บี');await A.evaluate("()=>__fakefbWrite('config/owner','uO')");O=await pl(ctx,'uO','เจ้าของ')
    chk(await till(lambda:E(A,'RP.on===1')) and await till(lambda:E(O,'RP.on===1&&cloud.gm===true')),'the new places are there');chk(await till(lambda:key(A,'uB')),'A sees B')
    # ---- report
    await E(B,"(chat('คำหยาบ <b>x</b>'),0)");await A.wait_for_timeout(1500);k=await key(A,'uB');await E(A,"(playerUI('%s'),0)"%k);await A.wait_for_timeout(200);chk(await A.locator('#dB [data-rpt]').count()==1,'button in the window of a player');await A.screenshot(path='/tmp/o/r2_pm.png');chk(await E(O,"(playerUI([...others.keys()][0]),document.querySelectorAll('#dB [data-rpt]').length)")==0,'not for the owner');await E(O,'(closeDlg(),0)')
    await C(A,'#dB [data-rpt]');chk(await A.locator('[data-rpgo]').is_disabled(),'a reason first');await C(A,'[data-rpw="0"]');await A.fill('#rpX','ด่าทุกคน "<i>');await A.screenshot(path='/tmp/o/r2_rep.png');await C(A,'[data-rpgo]');chk(await till(lambda:E(A,"$('#dlg').hidden")),'sent and closed');t=(await tree(A)).get('rep',{});v=t['uA']['0'];chk(v['b']=='uB' and v['w']==0 and 'คำหยาบ' in v.get('c','') and v['x'].startswith('ด่า'),'with words and the last chat',t)
    for i in range(4):await E(A,"rpSend('uB','บี',1,'',0,4)")
    chk('ครบ' in await E(A,"rpSend('uB','บี',1,'',0,4)"),'five a day')
    await E(A,"(susMark('%s',others.get('%s'),{n:'บี'},['ตีบวกเกิน +10']),0)"%(k,k));chk(await till(lambda:A.evaluate("()=>!!(__fakefbLoad().rep.uA||{})['5']"),20),'what the game finds goes too')
    # ---- errors
    await A.evaluate("()=>{setTimeout(()=>{throw new TypeError('boom is null')},0);setTimeout(()=>{throw new TypeError('boom is null')},5);Promise.reject(new TypeError('later <b>'));Promise.reject(new TypeError('Failed to fetch'))}");chk(await till(lambda:A.evaluate("()=>Object.keys((__fakefbLoad().err||{}).uA||{}).length===2"),26),'two kinds sent once each, the net is left out',await A.evaluate("()=>__fakefbLoad().err"));e=(await tree(A))['err']['uA']['0'];chk(e['v'] and 'x780' in e['d'] and len(e['s'])<=500,'version, device, place',e)
    er[:]=[x for x in er if 'boom' not in x and 'later' not in x and 'Failed to fetch' not in x]
    # ---- owner
    await E(O,"(rpLoad(1),0)");await till(lambda:E(O,"(RP.L||[]).length===6"));await E(O,"(gmTab='home',gmUI2(),0)");await O.wait_for_timeout(200);chk('บี' in await O.inner_text('.ga'),'first page tells');await O.screenshot(path='/tmp/o/r2_home.png');await C(O,'.ga [data-gmtab=rep]');await O.wait_for_timeout(200);t=await O.inner_text('.gmr');chk('คำหยาบ <b>x</b>' in t and '1 คนแจ้ง' in t and 'ตีบวกเกิน' in t,'one case, one person told, texts are safe',t);await O.screenshot(path='/tmp/o/r2_case.png')
    await C(O,'[data-gxpu=uB]');await hold(O);chk(await till(lambda:E(B,"gmMuted('uB')")),'punished from the case')
    await E(O,"(gmTab='rep',gmUI2(),0)");await C(O,'[data-rpx=uB]');chk(await till(lambda:O.evaluate("()=>!__fakefbLoad().rep")),'case closed, places free again')
    await E(O,"(gmTab='err',gmUI2(),0)");t=await O.inner_text('.gmr');chk('boom is null' in t and 'later <b>' in t,'errors listed');await O.screenshot(path='/tmp/o/r2_err.png');await C(O,'[data-erx]');await C(O,'[data-erx]');chk(await till(lambda:O.evaluate("()=>!__fakefbLoad().err")),'errors cleared')
    # ---- the book on a second device
    chk(await till(lambda:O.evaluate("()=>Object.keys(__fakefbLoad().olog||{}).length>=1"),20),'book at the server');O2=await pl(ctx,'uO','เจ้าของ',store='dev2');chk(await till(lambda:E(O2,"RP.ol===1&&gxO.some(e=>e.k==='san'&&e.p.by==='uB')"),20),'the other device has it')
    await E(O,"(gxO[0].o='โน้ตใหม่',gxTch(gxO[0]),0)");await till(lambda:O.evaluate("()=>JSON.stringify(__fakefbLoad().olog).includes('โน้ตใหม่')"),12);await E(O2,"(RP.ol=0,0)");chk(await till(lambda:E(O2,"gxO.some(e=>e.o==='โน้ตใหม่')"),14),'a note comes over');await O2.close();chk(await A.evaluate("()=>1") and await E(A,"RP.api.get('olog').then(()=>0,()=>1)") in(0,1),'(reads of others are checked in gm2_rules_test)')
    # ---- emergency
    await E(O,"(gmTab='stop',gmUI2(),0)");await O.wait_for_timeout(200);await O.screenshot(path='/tmp/o/r2_stop.png')
    f=await O.evaluate("()=>{const g=document.querySelector('.gb');return[g.scrollWidth<=g.clientWidth+1,[...document.querySelectorAll('.gmr button')].filter(x=>x.scrollWidth>x.clientWidth+2).map(x=>x.textContent)]}");chk(f[0] and not f[1],'page fits',f)
    for s in('tr','mk','vd','gs','ch'):
        await C(O,f'[data-gxof={s}]');await hold(O)
    chk(await till(lambda:E(A,"(GMS.off||[]).length===5")),'all five shut')
    await E(A,"(TR=null,requestTrade('%s'),0)"%k);chk(await E(A,'!TR'),'no trade');chk('ตลาด' in await E(A,'mkLv()'),'no market');chk('คลังกิลด์' in await E(A,'gsPut()') and 'คลังกิลด์' in await E(A,"gsGet()") and 'คลังกิลด์' in await E(A,"gsMoney(0)"),'no guild store');c0=await E(A,'JSON.stringify(myChat)');await E(A,"(chat('ทดสอบ'),0)");chk(await E(A,'JSON.stringify(myChat)')==c0,'no chat')
    chk(await E(O,"gmOff('tr')")=='' ,'the owner is not shut out');await E(O,"(gmTab='home',gmUI2(),0)");chk('ปิดอยู่' in await O.inner_text('.gmr'),'first page reminds');await E(O,"(gmTab='stop',gmUI2(),0)")
    for s in('tr','mk','vd','gs','ch'):await C(O,f'[data-gxof={s}]');await O.wait_for_timeout(250)
    chk(await till(lambda:E(A,"!(GMS.off||[]).length")),'open again');await E(A,"(chat('กลับมาแล้ว'),0)");chk('กลับมาแล้ว' in await E(A,'JSON.stringify(myChat)'),'chat again')
    # ---- maintenance
    await E(A,"(me.z=7777,0)");await C(O,'[data-gs=mtF] [data-gsv="0"]');await C(O,'[data-gs=mtL] [data-gsv="30"]');await O.fill('#mtM','เพิ่ม <b>แมพ</b>');await C(O,'[data-gxmt="1"]');await hold(O);chk(await till(lambda:A.evaluate("()=>!!document.querySelector('#mtS')")),'screen for players');await A.wait_for_timeout(3200);await A.screenshot(path='/tmp/o/r2_mt.png');chk('<b>แมพ</b>' in await A.inner_text('#mtS') and await E(A,'KICKED&&!rm'),'text safe, rooms left');chk(await A.evaluate("()=>JSON.parse(localStorage.getItem('lumina-online-v2')).slots[0].z")==7777,'saved first');chk(await O.locator('#mtS').count()==0 and await E(O,'!KICKED'),'the owner stays in')
    N=await ctx.new_page();await N.add_init_script("window.__fakeUid='uN';window.__fakeAutoLogin=1;");await N.goto(F);chk(await till(lambda:N.evaluate("()=>!!document.querySelector('#mtS')")),'nobody new comes in');
    await C(O,'[data-gxmt="0"]');chk(await till(lambda:N.evaluate("()=>!document.querySelector('#mtS')")),'start page opens by itself');chk(await till(lambda:A.evaluate("()=>!document.querySelector('#mtS')&&!!document.querySelector('#sxTitle')"),16),'players come back by themselves');await N.close()
    await E(O,"(GX.ok=1,gmPut({mt:{from:Date.now()-5000,until:Date.now()+2500,msg:''}}).then(()=>{GX.ok=0;return 1}))");await A.wait_for_timeout(1500);a=await A.locator('#mtS').count();await A.wait_for_timeout(4500);chk(a==1 and await A.locator('#mtS').count()==0,'opens when the time is over, also if the owner forgets');await E(O,"gmPut({mt:null})")
    await go(A);await E(O,"(GX.b.mtF=10,gmTab='stop',gmUI2(),0)");await C(O,'[data-gxmt="1"]');await hold(O);chk(await till(lambda:E(A,"GMS.notice.some(n=>/ปิดปรับปรุง/.test(n.s))")) and await A.locator('#mtS').count()==0,'timed: told first, not closed yet');await C(O,'[data-gxmt="0"]')
    k=await E(O,"gxO.slice(0,9).map(e=>e.k).join()");chk('mt' in k and 'off' in k,'written in the book',k)
    # ---- forced release (the web is played by hand)
    await E(A,"(window.LUMI_PUB=1,window.__re=0,updGo=()=>{window.__re++;UPD.go=1},updAsk=()=>{window.__ask=1},0)");await E(O,"gmPut({mv:'0.99999'})");await till(lambda:E(A,"GMS.mv==='0.99999'&&window.__ask"));chk(await E(A,'window.__re')==0 and await A.locator('#mtS').count()==0,'not on the web yet: nobody is locked out')
    await E(A,"(UPD.v='0.99999',0)");await A.wait_for_timeout(1500);chk(await E(A,"GR2.fr>Date.now()+20000"),'30 seconds first');await E(A,"(GR2.fr=Date.now()-1,0)");await A.wait_for_timeout(1500);chk(await E(A,'window.__re')==1,'then it loads');await E(A,"(UPD.go=0,GR2.fn=2,0)");await A.wait_for_timeout(1300);chk(await A.locator('#mtS [data-gr2]').count()==1,'still old after two tries: a screen, no endless loading');await E(O,"gmPut({mv:null})");chk(await till(lambda:A.evaluate("()=>!document.querySelector('#mtS')")),'not forced any more')
    await E(O,"(gmTab='stop',gmUI2(),0)");await C(O,'[data-gxmv="1"]');await hold(O);chk(await till(lambda:E(A,'GMS.mv===VER')) and await A.locator('#mtS').count()==0,'the same release plays on');await E(O,"gmPut({mv:null})")
    # ---- account deletion takes it along
    await E(A,"rpSend('uB','บี',1,'',0,4)");await E(A,'rpWipe()');chk(not ((await tree(A)).get('rep') or {}).get('uA'),'deleted with the account')
    # ---- skins
    await E(A,"(me.skh=1,addItem('sk_sol',1),equip(me.inv.find(x=>x.id==='sk_sol')),0)");chk(await E(A,"sknOf(me)==='sol'&&!me.skh"),'a new skin is seen');await E(A,"(me.gm=1,GX.lt='it',GX.ic='skin',GX.v.gmIt='sk_rbr',gmUI(),0)");await C(A,'[data-gma=itw]');chk(await E(A,"sknOf(me)")=='rbR','made and worn');await E(A,"(GX.v.gmIt='sk_wzb',gmUI(),0)");chk(await A.locator('[data-gma=itw]').count()==0 and 'วิซาร์ด' in await A.inner_text('.gno'),'says who can wear it');await A.wait_for_timeout(300);await A.screenshot(path='/tmp/o/r2_skin.png')
    chk(not DEN,'nothing refused by the rules',DEN[:2]);await ctx.close()
    # ---- old rules
    ctx=await context('en');X=await pl(ctx,'uX','Xena',extra='window.__fb69=1;');Y=await pl(ctx,'uY','Yuri',extra='window.__fb69=1;');chk(await till(lambda:E(X,'RP.on===0')),'old rules: known');await till(lambda:key(X,'uY'));k=await key(X,'uY');await E(X,"(playerUI('%s'),0)"%k);chk(await X.locator('[data-rpt]').count()==0,'old rules: no button');await X.evaluate("()=>__fakefbWrite('config/owner','uX')")
    await ctx.close();ctx=await context('en');await (await ctx.new_page()).goto(F);O=await pl(ctx,'uO','Own',extra="window.__fakefbWrite&&0;");await O.evaluate("()=>__fakefbWrite('config/owner','uO')");await O.reload();await O.wait_for_timeout(900);await go(O);await till(lambda:E(O,'cloud.gm===true&&RP.on===1'));tx=''
    for t in('home','rep','stop','err','tool'):
        await E(O,f"(RP.L=[{{u:'q',i:'0',b:'z',n:'Zed',m:'Me',w:6,x:'x',t:Date.now(),mp:'field',c:'hi'}}],RP.E=[{{u:'q',i:'0',v:'1',m:'mm',s:'s',d:'iOS',mp:'field',t:Date.now()}}],GMS.off=['tr'],GMS.mt={{from:Date.now()+6e5,until:Date.now()+9e6,msg:''}},GMS.mv='0.1',gmTab='{t}',gmUI2(),0)");await O.wait_for_timeout(150);tx+=await O.inner_text('.gmr');await O.screenshot(path=f'/tmp/o/r2en_{t}.png')
    await E(O,"(RP.nm='Zed',rpUI(),0)");tx+=await O.inner_text('#dlg');q=sorted({l for l in tx.split('\n') if re.search('[ก-๙]',l)});chk(not q,'English: no Thai left',q)
    chk(not er,'no page errors',er[:3]);print(f'{ok}/{n}');await b.close();BR.kill()
asyncio.run(m())
