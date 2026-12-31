# v0.99634 every character chooses its own guild, every write checked by the real rules: old saves stay in, new characters start without, one leaves alone, three guilds, limits per account, day of waiting, one chest a week, points for the right guild; without the new rules one guild per account
import asyncio,sys,json,subprocess,time
sys.path.insert(0,'/tmp')
from h import sv
from playwright.async_api import async_playwright
ok=n=0;DEN=[]
def chk(c,t):
    global ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'BAD',t,flush=True)
BR=subprocess.Popen(['node','/home/claude/src/proj/tests/rules_bridge.js',sys.argv[1] if len(sys.argv)>1 else '/home/claude/src/proj/online/database.rules.json','/home/claude/rt/node_modules/targaryen'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
def rules(uid,t,o):
    tr=json.loads(t) or {};tr={k:v for k,v in tr.items() if k in('guilds','glist','gname','guser','config','tlog','tday','grow','ban','uniq','gst','gbank','glog','gtake','gwk')}
    BR.stdin.write(json.dumps({'u':uid,'t':tr,'o':json.loads(o)})+'\n');BR.stdin.flush();r=json.loads(BR.stdout.readline())
    if not r[0]:DEN.append((uid,o[:300],r[1][:600]))
    return bool(r[0])
F='http://localhost:8765/fbt.html'
def ch(name,lv=60,**k):
    s=[x for x in json.loads(sv(name,'kn',lv,'main',[],90000))['slots'] if x][0];s.update(k);return s
async def run(b,tag,extra):
    er=[];ctx=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=2,locale='th-TH');await ctx.expose_function('__fbRules',rules);await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    async def pl(uid,L):
        P=await ctx.new_page();P.on('pageerror',lambda e:er.append(uid+' '+str(e)));P.uid=uid
        await P.add_init_script("(()=>{const U='"+uid+"~',S=Storage.prototype,g=S.getItem,s=S.setItem,r=S.removeItem,k=x=>String(x).startsWith('lumina-')&&x!=='lumina-lang'?U+x:x;S.getItem=function(x){return g.call(this,k(x))};S.setItem=function(x,v){return s.call(this,k(x),v)};S.removeItem=function(x){return r.call(this,k(x))};window.__fakeUid='"+uid+"';window.__fakeAutoLogin=1;window.__nokick=1;"+extra+"if(!localStorage.getItem('lumina-online-v2'))localStorage.setItem('lumina-online-v2',"+json.dumps(json.dumps({'slots':L+[None]*(12-len(L)),'sel':0}))+")})()")
        await go(P,0);return P
    async def go(P,i):
        if P.url!='about:blank':await E(P,'(save(true),0)');await P.wait_for_timeout(300)
        await P.goto(F);await P.wait_for_timeout(900);await E(P,'(selSlot=%d,writeLocal(),0)'%i);await P.click('#sxTitle');await P.wait_for_timeout(200)
        for s in('#bEnter','[data-sx=lcode]'):
            await P.click(s);await P.wait_for_timeout(150)
        await P.fill('#lbCode','main');await P.click('[data-sx=lcodego]');await P.wait_for_timeout(1300);await till(lambda:E(P,'GU.on===1&&GU.mx!==null&&GU.pm===me&&(!GU.g||!!GU.d)&&(GU.g||!(me.gd&&me.gd.o))'),14);await P.wait_for_timeout(300)
    E=lambda P,q:P.evaluate("s=>__g['(('+s+'))']",q)
    async def tap(P,s):
        await P.evaluate("s=>{const b=document.querySelector('#dB '+s);if(!b)throw new Error('no '+s);if(b.disabled)throw new Error('off '+s);b.click()}",s);await P.wait_for_timeout(450)
    T=lambda P:P.inner_text('#dB')
    async def till(f,s=8):
        for _ in range(int(s*5)):
            try:
                if await f():return True
            except Exception:pass
            await asyncio.sleep(.2)
        return False
    tree=lambda P:P.evaluate("()=>{const t=__fakefbLoad();return{g:t.guilds||{},l:t.glist||{},n:t.gname||{},u:t.guser||{}}}")
    npc=lambda P:E(P,"(()=>{const n=NPC.find(n=>n.k==='guild');me.x=me.tx=n.x;me.y=me.ty=n.y+45;openNpc(n);return 0})()")
    async def found(P,nm):
        await npc(P);await P.wait_for_timeout(400);await tap(P,'[data-gutab=n]');await P.fill('#gName',nm);await tap(P,'[data-gmk]');await P.wait_for_timeout(700);return next((k for k,v in (await tree(P))['g'].items() if v['info']['n']==nm),'')
    async def inv(P,g,u):# the leader invites
        await E(P,"GU.api.upd({['guilds/%s/i/%s']:{by:'x',t:guT}}).then(()=>1)"%(g,u))
    toastT=lambda P:E(P,"$('#toast').innerText")
    D=DEN.__len__
    # two other players with guilds of their own
    X=await pl('uX',[ch('เอ็กซ์')]);gX=await found(X,'กิลด์เอ็กซ์');Y=await pl('uY',[ch('วาย')]);gY=await found(Y,'กิลด์วาย');Z=await pl('uZ',[ch('แซด')]);gZ=await found(Z,'กิลด์แซด');chk(gX and gY and gZ,tag+'three guilds of others')
    # an account from before: three old characters, link only in guser g
    A=await pl('uA',[ch('หนึ่ง'),ch('สอง'),ch('สาม')]);gA=await found(A,'บ้านเรา');chk(await E(A,'me.gx')==gA and await E(A,'guR()')==4,tag+'founded by the first character')
    await go(A,1);chk(await E(A,'me.gx')==gA,tag+'a second old character follows the account')
    # make them real old saves: no gx at all
    await E(A,"(delete me.gx,delete slots[0].gx,delete slots[2].gx,save(true),0)");await go(A,1);chk(await E(A,"me.gx===%s&&guR()===4&&me.gd.n==='บ้านเรา'"%json.dumps(gA)),tag+'an old save stays in the guild of the account')
    # it leaves alone
    await E(A,'(guildUI(),0)');await tap(A,'[data-gued="1"]');t=await T(A);chk('ให้ สอง ออกจากกิลด์ (ตัวเดียว)' in t and 'อีก 2 ตัว' in t,tag+'button for one character');await A.screenshot(path='/tmp/t431_ed%s.png'%tag.strip());await tap(A,'[data-guoff]');chk(await E(A,'!!me.gd'),tag+'asks twice');await tap(A,'[data-guoff]');await A.wait_for_timeout(2500)
    t=await tree(A);chk(await E(A,"!me.gd&&GU.g===''&&me.gx==='-'") and t['g'][gA]['m']['uA']['r']==4 and t['u']['uA']['g']==gA,tag+'out alone, the account stays leader')
    await go(A,1);chk(await E(A,"!me.gd&&me.gx==='-'"),tag+'still without after a restart')
    await npc(A);await A.wait_for_timeout(700);t=await T(A);chk('กิลด์ของตัวละครอื่นของคุณ' in t and 'หนึ่ง' in t and 'บ้านเรา' in t,tag+'the guild of my others is on top');chk('เพิ่งออกจากกิลด์' in t,tag+'a day of waiting is shown');await A.screenshot(path='/tmp/t431_find%s.png'%tag.strip())
    await go(A,2);chk(await E(A,"guR()===4&&me.gd.n==='บ้านเรา'"),tag+'the third is still in');await go(A,1)
    await inv(X,gX,'uA');r=await E(A,"guJoin('%s')"%gX);chk(r is False and 'เพิ่งออก' in await toastT(A),tag+'not into another within a day')
    await npc(A);await A.wait_for_timeout(400);await tap(A,'[data-guwear]');await A.wait_for_timeout(600);chk(await E(A,"me.gx===%s&&!!GU.d&&guR()===4"%json.dumps(gA)),tag+'back into my own at once')
    # a new character starts without
    await E(A,"(slots[3]=Object.assign(newChar('สี่',1,'main'),{lv:60,z:90000,ts:Date.now()}),writeLocal(),0)");await go(A,3);await A.wait_for_timeout(2300);chk(await E(A,"me.n==='สี่'&&me.gx==='-'&&!me.gd&&GU.g===''"),tag+'a new character has no guild %s'%await E(A,'[me.n,me.gx,GU.g]'))
    mx=await E(A,'GU.mx')
    if tag:
        chk(mx==0,tag+'no mark: one guild per account');await inv(X,gX,'uA');r=await E(A,"guJoin('%s')"%gX);chk(r is False and '1 บัญชีอยู่ได้ 1 กิลด์' in await toastT(A),tag+'a second guild is not possible, said so');await npc(A);await A.wait_for_timeout(600);chk('1 บัญชีอยู่ได้ 1 กิลด์' in await T(A) and await A.evaluate("()=>[...document.querySelectorAll('[data-guap]')].every(b=>b.disabled)"),tag+'asking is off');await tap(A,'[data-guwear]');chk(await E(A,"me.gx===%s"%json.dumps(gA)),tag+'joins my own')
        chk(not DEN,tag+'nothing refused %s'%DEN[:2]);chk(not er,tag+'no page errors %s'%er[:3]);await ctx.close();return
    chk(mx==1,'the mark of the new rules is seen')
    await inv(X,gX,'uA');r=await E(A,"guJoin('%s')"%gX);await A.wait_for_timeout(700);t=await tree(A);chk(r is True and t['u']['uA']=={'g':gA,'g2':gX} and await E(A,"guR()===0&&me.gd.n==='กิลด์เอ็กซ์'") and t['g'][gA]['m']['uA']['r']==4,'a second guild for the new character %s %s'%(t['u']['uA'],DEN[-1:]))
    # asking to join from the list: a character of its own
    await E(A,"(slots[4]=Object.assign(newChar('ห้า',1,'main'),{lv:60,z:90000,ts:Date.now()}),writeLocal(),0)");await go(A,4);await npc(A);await A.wait_for_timeout(700);await A.screenshot(path='/tmp/t431_two.png');await tap(A,'[data-guap="%s"]'%gY);chk((await tree(A))['u']['uA'].get('a')==gY and await E(A,'me.gap')==gY,'asked %s'%DEN[-1:])
    await go(A,0);await E(Y,"GU.api.upd({['guilds/%s/a/uA']:null,['guilds/%s/i/uA']:{by:'y',t:guT}}).then(()=>1)"%(gY,gY));await A.wait_for_timeout(2500);chk(await E(A,"me.gx===%s"%json.dumps(gA)) and 'uA' not in (await tree(A))['g'][gY]['m'],'accepted while another character plays: that one stays where it is')
    await go(A,4);chk(await till(lambda:E(A,"me.gx===%s&&guR()===0"%json.dumps(gY))),'the one that asked walks in');t=await tree(A);chk(t['u']['uA']=={'g':gA,'g2':gX,'g3':gY},'three guilds %s'%t['u']['uA'])
    # a fourth
    await E(A,"(slots[5]=Object.assign(newChar('หก',1,'main'),{lv:60,z:90000,ts:Date.now()}),writeLocal(),0)");await go(A,5);await inv(Z,gZ,'uA');r=await E(A,"guJoin('%s')"%gZ);chk(r is False and 'ครบ 3 กิลด์' in await toastT(A),'no fourth guild');z=await E(A,'me.z');await npc(A);await A.wait_for_timeout(400);await tap(A,'[data-gutab=n]');await A.fill('#gName','สี่กิลด์');await tap(A,'[data-gmk]');await A.wait_for_timeout(500);chk(await E(A,'me.z')==z and 'ครบ 3 กิลด์' in await T(A),'no fourth by founding, costs nothing')
    # points go where they were earned, 150 a day for the account
    await go(A,3);await E(A,"(gpT=now()+1e6,gpAdd(60),0)");await go(A,0);await E(A,"(gpT=now()+1e6,gpAdd(500),0)");chk(await E(A,"[GPT.n,GPT.q,GPT.o['%s']]"%gX)==[150,90,60],'90 for this guild, 60 wait for the other %s'%await E(A,'JSON.stringify(GPT)'));await go(A,3);await E(A,'(gpAdd(5),0)');chk(await E(A,'[GPT.n,GPT.q]')==[150,60],'and come back')
    # chest: once for the account
    await go(A,0);w=await E(A,'gwW()');await E(A,'(me.gwc=gwW(),save(true),0)');await go(A,3);chk(await E(A,'gwGot()&&me.gwc!==gwW()'),'the chest of the week is gone for the others too')
    # put out while away
    await E(Y,"GU.api.upd({['guilds/%s/m/uA']:null}).then(()=>1,e=>String(e.code))"%gY);await go(A,4);chk(await till(lambda:E(A,"me.gx==='-'&&!me.gd&&GU.s.g3===''")),'put out while another played: no guild, place free %s'%(await tree(A))['u']['uA'])
    # switch by an invitation on the map
    await go(A,3);await inv(Z,gZ,'uA');await E(A,"guAccept({id:'%s',n:'กิลด์แซด',e:0,cr:crFix(''),o:1}).then(()=>1)"%gZ);await A.wait_for_timeout(700);t=await tree(A);chk(await E(A,"me.gx===%s"%json.dumps(gZ)) and 'uA' not in t['g'][gX]['m'] and sorted(t['u']['uA'].values())==sorted([gA,gZ]),'last character there: switched and left %s %s'%(t['u']['uA'],DEN[-1:]))
    # whole account out of the first (alone in it = the guild ends)
    await go(A,0);await E(A,'(guildUI(),0)');await tap(A,'[data-gued="1"]');await tap(A,'[data-gleave]');await tap(A,'[data-gleave]');await A.wait_for_timeout(900);t=await tree(A);chk(gA not in t['g'] and gA not in t['u']['uA'].values() and await E(A,"!me.gd&&me.gx==='-'"),'the leader ends the guild %s'%DEN[-1:]);await go(A,2);chk(await till(lambda:E(A,"me.gx==='-'&&!me.gd")),'his other characters are out too')
    # start page shows the crest; delete account
    await go(A,3);await E(A,'(save(true),0)');await A.goto(F);await A.wait_for_timeout(900);await E(A,'(selSlot=3,0)');await A.click('#sxTitle');await A.wait_for_timeout(700);chk('กิลด์แซด' in await A.inner_text('#sxPl'),'guild on the start page');await A.screenshot(path='/tmp/t431_start.png')
    await go(A,3);await inv(X,gX,'uA');await go(A,0);r=await E(A,"(me.gl=null,guJoin('%s'))"%gX);await A.wait_for_timeout(500);await E(A,"guWipe().then(()=>window.__w=1,e=>window.__w=String(e.code||e))");await A.wait_for_timeout(1500);t=await tree(A);chk(await A.evaluate('()=>window.__w')==1 and 'uA' not in t['u'] and not any('uA' in g['m'] for g in t['g'].values()),'deleted account: gone from every guild %s %s'%(r,DEN[-1:]))
    chk(not DEN,'nothing refused %s'%DEN[:2]);chk(not er,'no page errors %s'%er[:3]);await ctx.close()
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();await run(b,'','');await run(b,'old rules: ','window.__fb1G=1;');print('%d/%d'%(ok,n));await b.close()
asyncio.run(m())
