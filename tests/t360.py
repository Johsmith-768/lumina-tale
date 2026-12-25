# v0.9.9917 guild round 1 through the Firebase bridge, every write checked by the real rules: found, crest, ask / accept, invite on the map, ranks, points, notice, hand over, remove, take over, leave, disband, delete account; also the old way without rules and in Claude
import asyncio,sys,json,subprocess,time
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
    if not r[0]:DEN.append((uid,o[:300],r[1][:900]))
    return bool(r[0])
F='http://localhost:8765/fbt.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();er=[]
    ctx=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=2,locale='th-TH');await ctx.expose_function('__fbRules',rules);await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    # one browser = one database; the players keep their own saves apart through a patched localStorage
    async def pl(uid,name,cls,lv,z=90000,extra=''):
        P=await ctx.new_page();P.on('pageerror',lambda e:er.append(uid+' '+str(e)))
        await P.add_init_script("(()=>{const U='"+uid+"~',S=Storage.prototype,g=S.getItem,s=S.setItem,r=S.removeItem,k=x=>String(x).startsWith('lumina-')&&x!=='lumina-lang'?U+x:x;S.getItem=function(x){return g.call(this,k(x))};S.setItem=function(x,v){return s.call(this,k(x),v)};S.removeItem=function(x){return r.call(this,k(x))};window.__fakeUid='"+uid+"';window.__fakeAutoLogin=1;window.__nokick=1;if(!localStorage.getItem('lumina-online-v2'))localStorage.setItem('lumina-online-v2',"+json.dumps(sv(name,cls,lv,'main',[],z))+");"+extra+"})()")
        await P.goto(F);await P.wait_for_timeout(900);await go(P);return P
    async def go(P):
        await P.click('#sxTitle');await P.wait_for_timeout(200)
        for s in('#bEnter','[data-sx=lcode]'):
            await P.click(s);await P.wait_for_timeout(150)
        await P.fill('#lbCode','main');await P.click('[data-sx=lcodego]');await P.wait_for_timeout(1500)
    E=lambda P,q:P.evaluate("s=>__g['(('+s+'))']",q)
    async def tap(P,s):
        await P.evaluate("s=>{const b=document.querySelector('#dB '+s);if(!b)throw new Error('no '+s);b.click()}",s);await P.wait_for_timeout(350)
    T=lambda P:P.inner_text('#dB')
    async def till(f,s=8):
        for _ in range(int(s*5)):
            try:
                if await f():return True
            except Exception:pass
            await A.wait_for_timeout(200)
        return False
    tree=lambda P:P.evaluate("()=>{const t=__fakefbLoad();return{g:t.guilds||{},l:t.glist||{},n:t.gname||{},u:t.guser||{}}}")
    npc=lambda P:E(P,"(()=>{const n=NPC.find(n=>n.k==='guild');me.x=me.tx=n.x;me.y=me.ty=n.y+45;openNpc(n);return 0})()")
    A=await pl('uA','อารี','rk',120);await A.wait_for_timeout(2300);chk(await E(A,'GU.on')==1,'the bridge answers: online guild %s'%await E(A,'GU.err'))
    await npc(A);await A.wait_for_timeout(600);chk('ยังไม่มีกิลด์' in await T(A),'empty registry');await tap(A,'[data-gutab=n]');await A.fill('#gName','แสงจันทรา');await tap(A,'[data-gucr="4:paw"]');await tap(A,'[data-gucr="0:gem"]');await tap(A,'[data-gucs="0"]');await tap(A,'[data-gucr="1:4"]');chk(await E(A,"GU.cr")=='gem|4|9|half|paw|8' and await A.input_value('#gName')=='แสงจันทรา','crest maker keeps the name %s'%await E(A,"GU.cr"));await A.screenshot(path='/tmp/t360_new.png')
    z=await E(A,'me.z');await tap(A,'[data-gmk]');await A.wait_for_timeout(700);t=await tree(A);gid=list(t['g'])[0] if t['g'] else '';chk(gid and t['n']=={'แสงจันทรา':gid} and t['u']['uA']['g']==gid and t['l'][gid]['c']==1 and await E(A,'me.z')==z-5000,'founded, 5,000 z %s'%DEN[-1:]);chk(await E(A,'guR()')==4 and 'จันทร์เพ็ญ' in await T(A),'the founder leads');await A.screenshot(path='/tmp/t360_main.png')
    B=await pl('uB','บีม','ab',100);await B.wait_for_timeout(2500)
    await npc(B);await B.wait_for_timeout(500);chk('แสงจันทรา' in await T(B),'the guild is in the list');await tap(B,'[data-gutab=n]');await B.fill('#gName','แสง จันทรา');await tap(B,'[data-gmk]');await B.wait_for_timeout(500);chk('มีกิลด์ชื่อนี้แล้ว' in await T(B) and await E(B,'me.z')==90000,'a taken name costs nothing')
    await tap(B,'[data-gutab=f]');await B.wait_for_timeout(300);await B.screenshot(path='/tmp/t360_find.png');await tap(B,'[data-guap]');await B.wait_for_timeout(500);chk((await tree(B))['g'][gid].get('a',{}).get('uB') and 'ส่งคำขอ' in await T(B),'asked to join %s'%DEN[-1:])
    await E(A,"(guildUI(),GU.tab='m',guildUI(),0)");await A.wait_for_timeout(300);chk('บีม' in await T(A) and 'คำขอเข้ากิลด์' in await T(A),'the leader sees the request');await A.screenshot(path='/tmp/t360_req.png');await tap(A,'[data-guok]');await B.wait_for_timeout(1500);t=await tree(A);chk(t['g'][gid]['m'].get('uB',{}).get('r')==0 and not t['g'][gid].get('a') and not t['g'][gid].get('i') and t['l'][gid]['c']==2 and t['u']['uB']=={'g':gid},'accepted: walks in by himself %s'%DEN[-1:]);chk(await E(B,"me.gd&&me.gd.n==='แสงจันทรา'&&me.gd.o===1&&me.gd.cr.startsWith('gem')"),'name and crest in his save')
    # map: tag with rank
    await A.wait_for_timeout(1500);r=await E(A,"(()=>{const o=[...others.values()].find(o=>o.by==='uB');return o&&[guRankOf({gd:gdOf(o.p),gby:o.by}),guRankOf({gd:me.gd}),guRankOf({gd:Object.assign({},me.gd),gby:'uZ'})]})()");chk(r==[0,4,-1],'ranks on the map, a liar has none %s'%r)
    # points + promotion by itself
    W=lambda q:A.evaluate("([p,v])=>__fakefbWrite(p,v)",q);D=86400000;now=int(time.time()*1000)
    await E(B,"(closeDlg(),gpAdd(10),gpAdd(15),gpAdd(500),0)");chk(await E(B,'[GPT.n,GPT.q]')==[150,150],'150 points a day at most');await W(['guilds/%s/m/uB/j'%gid,now-4*D]);await W(['guilds/%s/m/uB/pt'%gid,now-D]);await B.wait_for_timeout(500);await E(B,'(gpT=0,GU.pr=0,guBeat(),0)');await till(lambda:E(B,'GPT.q===50'));t=await tree(A);chk(t['g'][gid]['m']['uB']['p']==100 and await E(B,'GPT.q')==50,'100 sent, the rest waits %s'%DEN[-1:]);chk(await till(lambda:E(B,'guR()===1')),'member by himself after 3 days and 100 points %s'%DEN[-1:])
    # captain needs stars
    await E(A,"(guildUI(),GU.tab='m',GU.sel='uB',guildUI(),0)");await A.wait_for_timeout(200);chk(await A.is_disabled('[data-gupk="2"]') and not await A.is_disabled('[data-gupk="4"]'),'captain is locked without stars');await W(['guilds/%s/m/uB/p'%gid,4200]);await A.wait_for_timeout(500);await E(A,"(guildUI(),0)");await A.screenshot(path='/tmp/t360_one.png');await tap(A,'[data-gupk="2"]');await tap(A,'[data-gurk]');await A.wait_for_timeout(400);chk(await E(B,'guR()')==2,'captain %s'%DEN[-1:])
    # captain writes a notice and invites on the map
    await E(B,"(guildUI(),0)");await tap(B,'[data-gued="1"]');chk(await B.query_selector('[data-guop]') is None,'a captain has no leader buttons');await B.fill('#gNote','คืนนี้ 2 ทุ่ม <b>บอส</b>');await tap(B,'[data-gunt]');await A.wait_for_timeout(400);chk((await tree(A))['g'][gid]['nt']['n']=='บีม' and '<b>บอส</b>' in await E(A,"(guildUI(),GU.sel='',GU.tab='o',guildUI(),$('#dB').innerText)"),'notice, shown as plain text')
    C=await pl('uC','ชาลี','ht',60);await C.wait_for_timeout(3000);k=await E(B,"[...others].find(([k,o])=>o.by==='uC')[0]");await E(B,"(playerUI('%s'),0)"%k);await B.wait_for_timeout(200);await tap(B,'[data-ginv]');await C.bring_to_front();chk(await till(lambda:E(C,"dlgKind==='ginv'"),12),'invitation arrives');await C.screenshot(path='/tmp/t360_inv.png');await tap(C,'[data-gacc]');chk(await till(lambda:E(C,'guR()===0')),'joined by invitation %s'%DEN[-1:]);chk(not await E(C,'guCanInv()'),'a newcomer cannot invite')
    # a forged rank is refused by the rules
    d0=len(DEN);r=await C.evaluate("async g=>{try{await (await window.claude.use('guild')).upd({['guilds/'+g+'/m/uC/r']:3});return 1}catch(e){return e.code}}",gid);chk(r=='PERMISSION_DENIED' and len(DEN)==d0+1,'raising your own rank is refused');del DEN[d0:]
    # member list, ranks page, crest change
    for tb in('m','r'):
        await E(A,"(guildUI(),GU.tab='%s',GU.sel='',guildUI(),0)"%tb);await A.wait_for_timeout(250);await A.screenshot(path='/tmp/t360_%s.png'%tb)
    await E(A,"(guildUI(),GU.tab='o',guildUI(),0)");await tap(A,'[data-gued="1"]');await A.screenshot(path='/tmp/t360_ed.png');await tap(A,'[data-gued="2"]');await tap(A,'[data-gucr="0:banner"]');await tap(A,'[data-gucrs]');await C.wait_for_timeout(2300);chk(await E(C,"me.gd.cr.startsWith('banner')") and (await tree(A))['l'][gid]['cr'].startswith('banner'),'new crest reaches everybody %s'%DEN[-1:])
    await E(A,"(guildUI(),0)");await tap(A,'[data-gued="1"]');await tap(A,'[data-guop]');chk((await tree(A))['l'][gid]['op']==False,'closed for requests')
    # deputy, remove, hand over
    await E(A,"(guildUI(),GU.ed=0,GU.tab='m',GU.sel='uB',guildUI(),0)");await tap(A,'[data-gupk="3"]');await tap(A,'[data-gurk]');await A.wait_for_timeout(300);chk(await E(B,'guR()')==3,'deputy');await E(B,"(guildUI(),GU.ed=0,GU.tab='m',GU.sel='uC',guildUI(),0)");await tap(B,'[data-gukick]');chk(await E(C,'guR()')==0,'removing asks twice');await tap(B,'[data-gukick]');await C.wait_for_timeout(2500);chk(await E(C,"GU.g===''&&!me.gd") and (await tree(A))['l'][gid]['c']==2 and 'uC' not in (await tree(A))['u'],'removed, his save knows %s'%DEN[-1:])
    await E(A,"(guildUI(),GU.tab='m',GU.sel='uB',guildUI(),0)");await tap(A,'[data-gupk="4"]');await tap(A,'[data-gurk]');chk(await E(A,'guR()')==4,'handing over asks twice');await tap(A,'[data-gurk]');await A.wait_for_timeout(500);chk([await E(A,'guR()'),await E(B,'guR()')]==[3,4],'handed over %s'%DEN[-1:])
    # leader away
    await B.close();await W(['guilds/%s/m/uB/s'%gid,now-15*D]);await A.wait_for_timeout(400);await E(A,"(guildUI(),GU.sel='',GU.tab='o',guildUI(),0)");await A.screenshot(path='/tmp/t360_away.png');await tap(A,'[data-gutake]');await tap(A,'[data-gutake]');await A.wait_for_timeout(400);t=await tree(A);chk(t['g'][gid]['m']['uA']['r']==4 and t['g'][gid]['m']['uB']['r']==3 and t['g'][gid]['info']['ld']=='uA','the deputy takes over after 14 days %s'%DEN[-1:])
    # reload: still there; another character of the same player too
    await E(A,'(save(true),0)');await A.reload();await A.wait_for_timeout(900);await go(A);await A.wait_for_timeout(2500);chk(await E(A,"guR()===4&&me.gd.o===1"),'after a restart')
    # delete account of the leader: the deputy inherits
    await E(A,"guWipe().then(()=>window.__w=1,e=>window.__w=String(e.code||e))");await A.wait_for_timeout(1200);t=await tree(A);chk(await A.evaluate("()=>window.__w")==1 and 'uA' not in t['g'][gid]['m'] and t['g'][gid]['m']['uB']['r']==4 and 'uA' not in t['u'],'deleted account leaves nothing behind %s'%DEN[-1:]);await A.close()
    B=await pl('uB','บีม','ab',100);await B.wait_for_timeout(2800);await E(B,"(guildUI(),0)");await tap(B,'[data-gued="1"]');await tap(B,'[data-gleave]');await tap(B,'[data-gleave]');await B.wait_for_timeout(600);t=await tree(B);chk(t['g']=={} and t['l']=={} and t['n']=={} and t['u']=={} and await E(B,'!me.gd'),'alone: leaving ends the guild %s'%DEN[-1:])
    # an old guild moves over for free
    await E(B,"(me.gd={id:'old1',n:'เก่าแก่',e:3},0)");await B.wait_for_timeout(2300);chk(await E(B,"me.gd&&me.gd.id==='old1'"),'an old guild is kept');await npc(B);await B.wait_for_timeout(300);await tap(B,'[data-gutab=n]');z=await E(B,'me.z');await tap(B,'[data-gmk]');await B.wait_for_timeout(700);t=await tree(B);chk('old1' in t['g'] and await E(B,'me.z')==z and await E(B,'guR()')==4,'old guild moved for free %s'%DEN[-1:])
    chk(not DEN,'the rules refused nothing the game does %s'%DEN[:2])
    # rules not in place: the old way with the new crest
    X=await pl('uX','เอ็กซ์','kn',50,extra="window.__fbNoGuild=1;");await X.wait_for_timeout(2500);chk(await E(X,'GU.on')==0,'no rules: old way');await npc(X);await X.fill('#gName','ลมหนาว');await tap(X,'[data-gucr="4:flame"]');await tap(X,'[data-gmk]');chk(await E(X,"me.gd&&!me.gd.o&&me.gd.cr.includes('flame')&&me.z===85000"),'old way: founded with a crest');await X.screenshot(path='/tmp/t360_old.png');await tap(X,'[data-gleave]');await tap(X,'[data-gleave]');chk(await E(X,'!me.gd'),'old way: left')
    chk(not er,'no page errors %s'%er[:3]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
