import asyncio,json,random,sys
from playwright.async_api import async_playwright
U='http://localhost:8765/dbg.html'
SEED=int(sys.argv[1]) if len(sys.argv)>1 else 1;random.seed(SEED)
def sv(n,c,lv):return json.dumps({'slots':[{'n':n,'c':c,'lv':lv,'exp':0,'jlv':40,'jexp':0,'skp':20,'sk':{'basic':9,'aid':1},'hot':['aid','i:red'],'hr':2,'st':{'str':30,'agi':30,'vit':30,'int':30,'dex':30,'luk':20},'free':40,'z':50000,'inv':[{'u':'r1','id':'red','q':40},{'u':'f1','id':'fly','q':20},{'u':'b1','id':'bfly','q':5},{'u':'cs','id':'c_scorp','q':2},{'u':'cg','id':'c_gloop','q':1},{'u':'g1','id':'guard','q':1}],'eq':{},'code':'fz','ts':9},None,None],'sel':0})
CHECK="""()=>{const m=__g.me,bad=[];for(const k of['x','y','hp','sp','tx','ty','exp','jexp','z'])if(!isFinite(m[k]))bad.push(k+'='+m[k]);const D=__g.der(m);for(const k in D)if(typeof D[k]==='number'&&!isFinite(D[k]))bad.push('der.'+k);
 for(const mo of __g.mobs.values())if(!isFinite(mo.x)||!isFinite(mo.y)||!isFinite(mo.rx)||!isFinite(mo.hp)){bad.push('mob '+mo.id+' '+mo.x+','+mo.y+','+mo.hp);break}
 if(m.inv.some(x=>!x.u||!(x.q>0)))bad.push('inv');return bad.concat(window.__perr.splice(0))}"""
ACTS=["tap","tap","tap","skill","skill","item","pick","dlg","warp","die","job","card","refine","shop","keys","chat","sit","stat","lvl"]
async def act(pg,who,log):
    a=random.choice(ACTS)
    try:
        if a=="tap":await pg.mouse.click(random.randint(10,380),random.randint(150,700))
        elif a=="skill":await pg.keyboard.press(str(random.randint(1,9)))
        elif a=="item":await pg.keyboard.press(random.choice('zcv'))
        elif a=="pick":await pg.keyboard.press('g')
        elif a=="dlg":await pg.keyboard.press(random.choice('ikqm'));await pg.wait_for_timeout(80);bs=await pg.query_selector_all('#dB button:not([disabled])');
        elif a=="warp":await pg.evaluate("m=>__g.warp(m,700+Math.random()*1000,700+Math.random()*1000)",random.choice(['field','forest','desert','dungeon']))
        elif a=="die":await pg.evaluate("()=>{const m=__g.me;if(!m.dead){m.hp=1}}")
        elif a=="job":await pg.evaluate("c=>{const m=__g.me;if(m.c==='nv'){m.jlv=10;m.sk.basic=9;__g.changeJob(c)}else{for(const id in __g.SKL){const s=__g.SKL[id];if(s.j===m.c&&!s.pas&&!m.sk[id]){m.sk[id]=5;if(m.hot.length<9)m.hot.push(id)}}__g.renderBar()}}",random.choice(['sw','mg','ar','ac']))
        elif a=="card":await pg.evaluate("()=>{const c=__g.me.inv.find(x=>__g.IT[x.id].k==='card');const e=__g.me.inv.find(x=>__g.IT[x.id].k==='eq'&&c&&__g.IT[x.id].sl===__g.IT[c.id].for);if(c&&e)__g.insertCard(c.u,e.u);const q=__g.me.inv.find(x=>__g.IT[x.id].k==='eq');if(q)__g.equip(q)}")
        elif a=="refine":await pg.evaluate("()=>{const n=__g.NPC.find(n=>n.k==='refine');if(__g.MAP.id==='field'){const m=__g.me;m.x=n.x;m.y=n.y+30;m.tx=m.x;m.ty=m.y;__g.openNpc(n)}}");b=await pg.query_selector('#doRef');b and await b.click()
        elif a=="shop":await pg.evaluate("()=>{const n=(k=>__g.NPC.find(n=>n.k===k))(Math.random()<.5?'shop':'eqshop');if(__g.MAP.id==='field'){const m=__g.me;m.x=n.x;m.y=n.y+30;m.tx=m.x;m.ty=m.y;__g.openNpc(n)}}");bs=await pg.query_selector_all('#dB button:not([disabled])');bs and await random.choice(bs).click()
        elif a=="keys":k=random.choice('wasd');await pg.keyboard.down(k);await pg.wait_for_timeout(300);await pg.keyboard.up(k)
        elif a=="chat":await pg.evaluate("t=>{document.querySelector('#chatIn').value=t;document.querySelector('#chatSend').click()}",random.choice(['สวัสดี','/gg','/heh','ลองดู'*20,'<b>x</b>','/sit']))
        elif a=="sit":await pg.keyboard.press('x')
        elif a=="stat":await pg.evaluate("()=>{__g.me.free+=3}");await pg.keyboard.press('q');bs=await pg.query_selector_all('[data-st]:not([disabled])');bs and await random.choice(bs).click()
        elif a=="lvl":await pg.evaluate("()=>{__g.gainExp(5000,3000)}")
        # also click a random visible dialog button sometimes
        if random.random()<.35:
            bs=await pg.query_selector_all('#dB button:not([disabled]), #dB .ir')
            if bs:
                try: await random.choice(bs).click(timeout=500)
                except Exception: pass
        if random.random()<.2:await pg.keyboard.press('Escape')
        if await pg.evaluate("!document.querySelector('#dead').hidden"):await pg.click('#bRes')
    except Exception as e:
        m=str(e);i=m.find('intercepts');log.append(f'{who} act {a}: '+(m[max(0,i-160):i+20] if i>0 else m[:100]))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];log=[]
    ctx=await b.new_context(viewport={'width':390,'height':780});ctx.set_default_timeout(4000);await ctx.add_init_script(path='/tmp/fake3.js')
    pages=[]
    for i,(n,c) in enumerate([('บอทเอ','nv'),('บอทบี','sw')]):
        pg=await ctx.new_page();pg.on('pageerror',lambda e,n=n:errs.append(f'{n}: {e}'))
        await pg.goto(U);await pg.evaluate("s=>localStorage.setItem('lumina-online-v2',s)",sv(n,c,20+i*10));await pg.reload();await pg.wait_for_timeout(400);await pg.click('#sxTitle');await pg.click('#bEnter');await pg.click('[data-sx=lcode]');await pg.fill('#lbCode','fz');await pg.click('[data-sx=lcodego]');await pg.wait_for_timeout(600);pages.append(pg)
    await pages[0].evaluate("()=>{__g.me.x=1600;__g.me.y=1150}")
    inv=[]
    for step in range(int(sys.argv[2]) if len(sys.argv)>2 else 220):
        await act(pages[step%2],'AB'[step%2],log)
        await pages[step%2].wait_for_timeout(random.randint(40,220))
        if step%10==0:
            for i,pg in enumerate(pages):
                bad=await pg.evaluate(CHECK)
                if bad:inv.append((step,'AB'[i],bad[:5]))
    print('page errors:',len(errs));[print('  ',e[:300]) for e in dict.fromkeys(errs)]
    print('invariant problems:',len(inv));[print('  ',x) for x in inv[:15]]
    print('action failures:',len(log));[print('  ',x) for x in list(dict.fromkeys(log))[:8]]
    for pg in pages:print('final:',await pg.evaluate("[__g.MAP.id,__g.me.c,__g.me.lv,__g.me.dead,__g.mobs.size,__g.others.size,__g.lobOthers.size]"))
    await b.close()
asyncio.run(main())
