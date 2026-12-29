# v0.99624 bag in two tabs, locked items, build slots, several at once in the storage (31e)
import sys,asyncio,json;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print('ok ' if c else 'BAD',n,'' if c else x)
JS="""()=>{const G=__g,m=G.me;let n=0;const add=(id,q,r)=>m.inv.push({u:'e'+n++,id,q:q||1,r:r||0});for(const[id,q]of[['red',60],['orange',48],['blue',35],['fly',20]])add(id,q);
 for(const[id,r]of[['gladius',7],['ddag',0],['hood',0],['cap',0],['muffler',4],['mantle',0],['boots',5],['sandal',0],['ring',0],['clip',0],['guard',0],['xh_coni',0],['bring',0],['starpend',0],['dagger',0]])add(id,1,r);
 for(const id of['jel','spore','sting','fang','wood'])add(id,30);add('c_mercap',1);add('c_wolf',1);for(const id of['gladius','cap','muffler','boots','clip'])G.equip(m.inv.find(x=>x.id===id));m._eb=null;m.z=184250;m.lim=[];m.free=100}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH')
        P=await page(ctx,errs,'x',sv('ทดสอบ','gx',117,'main',[],1000000,50,{'basic':9},{'str':80,'agi':99,'vit':40,'int':1,'dex':20,'luk':60}));ev=P.evaluate;await ev(JS)
        async def tap(sel):
            await ev("s=>document.querySelector(s).scrollIntoView({block:'center'})",sel);await P.wait_for_timeout(120)
            r=await ev("s=>{const b=document.querySelector(s).getBoundingClientRect();return[b.x+b.width/2,b.y+b.height/2]}",sel);await P.touchscreen.tap(*r);await P.wait_for_timeout(300)
        shot=lambda n:P.screenshot(path=f'/tmp/o/g_{n}.png')
        U=lambda id:ev("id=>(__g.me.inv.find(x=>x.id===id)||{}).u",id)
        fit="[...document.querySelectorAll('#dB .kseg button,#dB .b2a button,#dB .z3 button,#dB .b2w1,#dB .z5>div,#dB .b2m,#dB .kdet')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.className+e.textContent.slice(0,20))"
        await P.keyboard.press('i');await P.wait_for_timeout(700);await shot('bag')
        T('opens on the items, grid in the first screen',await ev("document.querySelector('#bgGrid').getBoundingClientRect().top")<400)
        T('arrow on the better knife, none on the worse',await ev("[!!document.querySelector(`[data-bgi=${__g.me.inv.find(x=>x.id==='ddag').u}] .up`),!!document.querySelector(`[data-bgi=${__g.me.inv.find(x=>x.id==='dagger').u}] .up`)]")==[True,False])
        await tap('#dB [data-itab=eq]');n=await ev("document.querySelectorAll('#bgGrid .kc').length");T('kinds',n==10,n)
        await tap('#dB [data-itab=card]');T('cards on their own',await ev("document.querySelectorAll('#bgGrid .kc').length")==2)
        await tap('#dB [data-itab=all]');await P.fill('#bgQ','มีด');await P.wait_for_timeout(150);T('search',await ev("[...document.querySelectorAll('#bgGrid .kc')].every(e=>/มีด/.test(e.ariaLabel))&&document.querySelectorAll('#bgGrid .kc').length>0&&document.activeElement.id")=='bgQ');await P.fill('#bgQ','');await P.wait_for_timeout(100)
        # lock
        dd=await U('ddag');await tap(f'#dB [data-bgi={dd}]');await shot('item');T('sheet fits',await ev(fit)==[],await ev(fit));await tap(f'#dB [data-ilk={dd}]');T('locked, saved, cannot be destroyed',await ev("u=>__g.invFind(u).lk===1&&document.querySelector(`[data-idrop=${u}]`).disabled&&JSON.parse(localStorage.getItem('lumina-online-v2')).slots[0].inv.find(x=>x.u===u).lk===1",dd))
        T('not for sale, trade, stall, craft or deposit of all',await ev("""u=>{const G=__g,x=G.invFind(u),w=G.me.inv.find(q=>q.id==='wood');w.lk=1;G.dlgNpc=G.NPC[1];const z=G.me.z;G.doSell(u,1);const r=[G.me.z===z,!!G.invFind(u),!G.vsL().includes(x),!G.crPlain(x),!G.kMats().includes(w),G.kMats().length===4];delete w.lk;G.dlgNpc=null;return r}""",dd)==[True]*6)
        await ev("()=>{const n=__g.NPC.find(n=>n.k==='eqshop');__g.me.x=__g.me.tx=n.x;__g.me.y=__g.me.ty=n.y+40;__g.openNpc(n);__g.shopTab='sell';__g.shopUI(n)}");await P.wait_for_timeout(300);await tap(f'#dlg [data-shpick={dd}]');T('shop refuses it',await ev("u=>!__g.shPick.has(u)&&!__g.CF",dd));await ev("()=>document.querySelector('#dlg [data-shpk=eq]').click()");T('all gear skips it',await ev("u=>!__g.shPick.has(u)&&__g.shPick.size>0",dd));await ev("()=>{__g.shPick.clear();__g.closeDlg()}")
        # wear tab
        await ev("()=>__g.invUI()");await tap('#dB [data-bgt=wear]');await P.wait_for_timeout(500);await shot('wear');T('wear tab fits',await ev(fit)==[],await ev(fit));H=await ev("[document.querySelector('#dlg').scrollHeight,document.querySelector('#dlg').clientHeight]");T('one screen',H[0]<=H[1]+12,H)
        await tap('#dB [data-isl=head]');await P.wait_for_timeout(200);T('worn one shown first',await ev("!!document.querySelector('#dB [data-iuneq=head]')"));co=await U('xh_coni');await tap(f'#dB [data-bgi={co}]');await shot('slot');await tap('#dB [data-bgeq]');T('worn from the place',await ev("u=>__g.me.eq.head===u",co))
        await tap('#dB [data-iclose]');await tap('#dB [data-isl=acc2]');sp=await U('starpend');await tap(f'#dB [data-bgi={sp}]');await tap('#dB [data-bgeq]');T('second ring place is filled, first kept',await ev("u=>__g.me.eq.acc2===u&&__g.invFind(__g.me.eq.acc1).id==='clip'",sp))
        await tap('#dB [data-iuneq=acc2]');T('taken off',await ev("__g.me.eq.acc2")==None);await tap('#dB [data-iclose]')
        await tap('#dB [data-wssave=a]');T('quick set saved',await ev("__g.wsCur()")=='a')
        # builds
        await tap('#dB [data-bln="0"]');await P.fill('#blN','<b>คริ');await tap('#dB [data-bli="🔥"]');T('icon change keeps the typed name',await ev("document.querySelector('#blN').value")=='<b>คริ');await shot('new');await tap('#dB [data-blsv=new]')
        T('stored, name is plain text',await ev("[__g.me.bld[0].n,__g.me.bld[0].st.agi,Object.keys(__g.me.bld[0].eq).length,document.querySelectorAll('#dB .z3 b b').length]")==['<b>คริ',99,5,0],await ev("__g.me.bld[0]"))
        await tap('#dB [data-blx]')
        await ev("()=>{const G=__g,m=G.me;m.free+=G.spentSt(m.st);m.st={str:99,agi:20,vit:90,int:1,dex:1,luk:1};m.free-=G.spentSt(m.st);window.tot=G.spentSt(m.st)+m.free;m.lim=['str'];G.unequip('head');G.equip(m.inv.find(x=>x.id==='ddag'));G.invUI()}")
        await tap('#dB [data-bln="1"]');await P.fill('#blN','ถึก');await tap('#dB [data-blsv=new]');await tap('#dB [data-blx]');await tap('#dB [data-bln="0"]');await P.wait_for_timeout(200);await shot('build');T('switch sheet fits',await ev(fit)==[],await ev(fit))
        await tap('#dB [data-blgo]');T('switched: stats, gear, points kept',await ev("()=>{const G=__g,m=G.me;return[m.st.agi,m.st.str,G.invFind(m.eq.weapon).id,G.invFind(m.eq.head).id,G.spentSt(m.st)+m.free===window.tot,m.free>=0,G.blSame(m.bld[0])]}")==[99,80,'gladius','xh_coni',True,True,True])
        # a piece in the storage: named, the old one stays
        await ev("()=>{const G=__g,m=G.me;G.blUse(1);const x=m.inv.find(q=>q.id==='xh_coni');G.equip(m.inv.find(q=>q.id==='cap'));G.storPut(x.u,true);G.STOR2.inv[0].lk=0;G.blSel=0;G.invUI()}");T('missing piece is named',await ev("/อยู่ในคลัง/.test(document.querySelector('#dB .z6').textContent)"));await shot('missing');await tap('#dB [data-blgo]');T('the old hat stays on',await ev("__g.invFind(__g.me.eq.head).id")=='cap')
        await ev("()=>{const G=__g;G.storGet(G.STOR2.inv[0].u,true);G.blUse(0)}");T('found again after the storage',await ev("__g.invFind(__g.me.eq.head).id")=='xh_coni')
        T('no piece worn twice',await ev("()=>{const v=Object.values(__g.me.eq).filter(Boolean);return new Set(v).size===v.length}"))
        await ev("()=>{const m=__g.me;m.x=m.tx=1600;m.y=m.ty=2700;__g.blSel=1;__g.invUI()}");T('not outside town',await ev("document.querySelector('#dB [data-blgo]').disabled&&__g.blUse(1)===false"));T('nor in a map without a town',await ev("()=>{const G=__g,t=G.TOWN;G.TOWN=null;const r=G.blUse(1)||G.limTown();G.TOWN=t;return r}")==False)
        T('too few points: refused',await ev("()=>{const G=__g,m=G.me;m.x=m.tx=1600;m.y=m.ty=1700;const b=m.bld[2]={e:'🔥',n:'x',t:1,st:{str:99,agi:99,vit:99,int:99,dex:99,luk:99},lim:[],fk:{},eq:{}};const r=G.blUse(2);m.bld[2]=null;return r}")==False)
        T('bad saves',await ev("()=>{const f=b=>{const s={bld:b};__g.blSan(s);return s.bld};const a=f([{st:{str:500,agi:-3},n:'๑'.repeat(40),e:'<img>',lim:['x','str'],fk:{crv:9},eq:{weapon:{u:'a',id:'nope'},head:{u:'b',id:'cap',r:99}}},5,'x',{}]);return[a.length,a[0].st.str,a[0].st.agi,a[0].n.length<=12,a[0].e,a[0].lim.join(),Object.keys(a[0].fk).length,Object.keys(a[0].eq).join(),a[0].eq.head.r,a[1],f(null).length]}")==[3,99,1,True,'⚔️','str',0,'head',10,None,3])
        T('round trip of a save',await ev("()=>{const G=__g,s=JSON.parse(JSON.stringify(G.ser()));G.migrate(s);return s.bld[0].n===G.me.bld[0].n&&s.bld[0].eq.weapon.u===G.me.bld[0].eq.weapon.u&&s.bld[2]===null}"))
        # card, new sign
        await ev("()=>{__g.closeDlg();__g.addItem('ring',1);__g.invTab='all';__g.bgTab='bag';__g.invUI()}");T('new sign',await ev("document.querySelectorAll('#bgGrid .nw').length")>=1);await ev("()=>{__g.closeDlg();__g.invUI()}");T('gone the next time',await ev("document.querySelectorAll('#bgGrid .nw').length")==0)
        c=await U('c_mercap');await tap(f'#dB [data-bgi={c}]');await shot('card');await tap('#dB [data-icard]');T('card goes in',await ev("__g.me.inv.some(x=>(x.c||[]).includes('c_mercap'))"))
        # storage, several at once
        await ev("()=>{__g.closeDlg();__g.STOR2.inv.length=0}");await ev(npc('stor'));await P.wait_for_timeout(400);await tap('#dlg [data-kv=stor]');await P.wait_for_timeout(300);await tap('#dlg [data-kside=bag]');await tap('#dlg [data-ksm=on]')
        for i in('jel','fang','hood'):await tap(f"#dlg [data-ksel={await U(i)}]")
        await tap(f'#dlg [data-ksel={dd}]');T('three chosen, the locked one refused',await ev("__g.kMany.size")==3);await shot('stor');await tap('#dlg [data-ksm=go]');await P.wait_for_timeout(500);T('three stored',await ev("__g.STOR2.inv.map(x=>x.id).sort().join()")=='fang,hood,jel',await ev("__g.STOR2.inv.map(x=>x.id)"))
        await tap('#dlg [data-kside=stor]');await tap('#dlg [data-ksm=on]');await tap('#dlg [data-ksm=all]');await tap('#dlg [data-ksm=go]');await P.wait_for_timeout(500);T('all taken back',await ev("[__g.STOR2.inv.length,__g.invCount('jel')]")==[0,30])
        await ev("u=>__g.storPut(u,true)",dd);T('a lock survives the storage',await ev("()=>{const G=__g,x=G.STOR2.inv[0];const a=x.lk===1&&G.storClean(JSON.parse(JSON.stringify(G.STOR2))).inv[0].lk===1;G.storGet(x.u,true);return a&&G.me.inv.find(q=>q.id==='ddag').lk===1}"))
        T('no page errors',not errs,errs[:3]);await b.close()
    print(f'{ok}/{ok+bad}')
asyncio.run(main())
