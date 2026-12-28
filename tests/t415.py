"""0.99618: the explorers' map, guidance, townspeople's lines, icon store key"""
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    if c:ok+=1
    else:bad+=1;print('FAIL',n,x)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':360,'height':748},has_touch=True,locale='th-TH');miss=[];ctx.on('response',lambda r:r.status>=400 and '/map/' in r.url and miss.append(r.url))
    d=json.loads(sv('ก้อง','kn',10,'main',[{'id':'red','q':5},{'id':'orange','q':5}],1000));P=await page(ctx,errs,'a',json.dumps(d));await P.wait_for_timeout(1500)
    E=lambda s:P.evaluate("s=>{const r=__g['(('+s+'))'];return r===undefined?null:JSON.parse(JSON.stringify(r))}",s)
    F=lambda s:P.evaluate(s)
    await F("()=>{for(const q of ['#news','#newsAll'])document.querySelector(q)&&document.querySelector(q).remove()}")
    tx=await E('[me.tx,me.ty]')
    await P.click('#mm');await P.wait_for_timeout(600)
    T('minimap opens the map',await E('WM.on')==1);T('not enlarged',not await F("()=>document.querySelector('#mm').classList.contains('big')"))
    T('one page only at first',await F("()=>!document.querySelector('#wmT')"))
    R=await E('wmState()');T('new: town open',R['town']==2);T('new: near shadows',all(R[k]==1 for k in('forest','desert','arena','tower','peak')),R);T('new: rest under clouds',all(R[k]==0 for k in('dungeon','cathedral','icecastle','canyon','volcano','mushwood','abyss','starfall','mfactory')),R)
    t=await F("()=>document.querySelector('#wmB').innerText");T('names of unseen places stay hidden','ปราสาทน้ำแข็ง' not in t and 'โรงงาน' not in t,t)
    await P.click('[data-wmk="volcano"]',force=True);T('cloud card has no guide',await F("()=>!document.querySelector('[data-wm=go]')"))
    await P.click('[data-wmk="forest"]',force=True);t=await F("()=>document.querySelector('#wmC').innerText");T('shadow card',"ที่ที่ยังไม่เคยไป" in t and 'Lv 14–20' in t and 'เมืองลูมินา' in t,t)
    await P.click('[data-wmk="hole"]',force=True);T('hole card','หลุมใหญ่' in await F("()=>document.querySelector('#wmC').innerText"));await P.click('[data-wmk="lamp"]',force=True);T('lamp card','ปลายทางมีตะเกียง' in await F("()=>document.querySelector('#wmC').innerText"))
    T('the player did not walk',await E('[me.tx,me.ty]')==tx)
    await P.wait_for_timeout(500);T('fonts',await F("()=>document.fonts.check('16px Itim','แผนที่')&&[...document.fonts].some(f=>/Itim/.test(f.family)&&f.status==='loaded')"));T('no missing files',not miss,miss)
    await P.click('#wmX');T('closes',await E('WM.on')==0)
    await P.keyboard.press('n');T('N opens',await E('WM.on')==1);await P.keyboard.press('Escape');T('Esc closes',await E('WM.on')==0)
    await F("()=>{__g.me.x=__g.me.tx=1600;__g.me.y=__g.me.ty=1650}")
    await P.keyboard.press('n');await P.wait_for_timeout(300);await P.click('[data-wm="near"]');await P.wait_for_timeout(300);T('near map',await F("()=>document.querySelector('#mm').classList.contains('big')"));await P.click('#mm');await P.wait_for_timeout(200);T('tap closes near map',not await F("()=>document.querySelector('#mm').classList.contains('big')") and await E('WM.on')==0)
    # guide
    await E("wmGo('dungeon')");q=await E('qNavT()');T('guide to desert gate first',q and q['x']==3110,q)
    await E("warp('desert',400,1200)");await P.wait_for_timeout(2600);q=await E('qNavT()');T('then the crypt gate',q and q['x']==1900,q)
    T('desert opened',(await E('wmState()'))['desert']==2 and 'desert' not in (await E('me.wm.s')))
    await P.keyboard.press('n');await P.wait_for_timeout(300);T('cloud parts',await F("()=>!!document.querySelector('[data-wmk=desert].nw .cl.off')"));T('way drawn',await F("()=>document.querySelectorAll('#wmB svg path').length")==1);await P.wait_for_timeout(1200);T('remembered','desert' in await E('me.wm.s'));await P.keyboard.press('n')
    await E("warp('dungeon',1200,2000)");await P.wait_for_timeout(2600);await E('qNavT()');T('arrived',await E('WM.to')=='')
    await P.keyboard.press('n');await P.wait_for_timeout(300);T('underground page',await E('WM.l')==2 and 'ใต้ดิน' in await F("()=>document.querySelector('#wmT').innerText"))
    await P.click('.wma');await P.wait_for_timeout(200);T('arrow up',await E('WM.l')==1);await P.keyboard.press('n')
    await E("wmGo('town')");q=await E('qNavT()');T('way home',q and q['x']==1200 and q['y']==2290,q)
    await E("wmGo('tower')");await E("warp('field',1600,1700)");await P.wait_for_timeout(2600);q=await E('qNavT()');n=await E("NPC.find(n=>n.k==='tower')");T('tower keeper',q and q['x']==n['x'],q)
    await E("QNV={m:questsToday()[0].m}");await E('qNavT()');T('quest guide takes over',await E('WM.to')=='')
    await E('QNV=null')
    # save
    s=await E('ser()');T('saved',s['wm'] and 'desert' in s['wm']['s'],s['wm']);r=await P.evaluate("s=>{const o=JSON.parse(s);o.gm=0;o.wm={o:[1,'forest'],s:'x'};window.__nosane=0;__g.migrate(o);window.__nosane=1;return JSON.stringify(o.wm)}",json.dumps(s));T('cleaned',r=='{"o":["forest"],"s":[]}',r)
    # falling
    await E('die()');await P.wait_for_timeout(200);await P.keyboard.press('n');await P.wait_for_timeout(1300);T('closed when down',await E('WM.on')==0);await P.click('#bRes');await P.wait_for_timeout(500);T('gentle words','แสงพาคุณกลับมา' in await F("()=>document.body.innerText"))
    # lines fit in two rows
    L=await P.evaluate("""()=>{const c=document.createElement('canvas').getContext('2d');c.font='13px Mitr,sans-serif';const o=[];for(const k in __g.NPCL)for(const s of __g.NPCL[k])if(c.measureText(s).width>340)o.push(k+':'+s+Math.round(c.measureText(s).width));return o}""");T('lines fit',not L,L)
    await E('save(true)');await P.wait_for_timeout(500)
    # icons kept over releases
    await F("()=>{const g=__g;for(const x of ['red','orange','blue'])g.icMake(x)}");await P.wait_for_timeout(2500)
    K=await P.evaluate("()=>new Promise(r=>{const q=indexedDB.open('lumina-icons',1);q.onsuccess=()=>{const s=q.result.transaction('i').objectStore('i').getAllKeys();s.onsuccess=()=>r(s.result)}})");T('icon key without version',K and not any('0.99' in k for k in K) and any('|red~' in k for k in K),K[:3])
    await P.reload();await P.wait_for_timeout(1500);T('icons come back',await E('ICS.n')>=3,await E('ICS.n'))
    print('errs',errs);await ctx.close();await b.close();print(f't415 {ok}/{ok+bad}')
asyncio.run(m())
