# v0.99622 skill forks (31c): page, choose, save, clear at the job master, what each way does, copied skills, host push, bad saves
import sys,asyncio,json;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print('ok ' if c else 'BAD',n,'' if c else x)
SK={'basic':9,'aid':1,'enw':10,'crv':10,'hmf':5,'acn':10,'mam':3}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport={'width':360,'height':780},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH')
        P=await page(ctx,errs,'x',sv('ทดสอบ','mt',110,'main',[],1000000,50,SK));ev=P.evaluate
        async def tap(sel):
            await ev("s=>document.querySelector(s).scrollIntoView({block:'center'})",sel);await P.wait_for_timeout(200)
            r=await ev("s=>{const b=document.querySelector(s).getBoundingClientRect();return[b.x+b.width/2,b.y+b.height/2]}",sel);await P.touchscreen.tap(*r);await P.wait_for_timeout(350)
        shot=lambda n:P.screenshot(path=f'/tmp/o/fk_{n}.png')
        SP="""(L)=>{const G=__g,m=G.me;G.mobs.clear();m.x=m.tx=1600;m.y=m.ty=2500;m.acd=0;m.sp=9999;m.cast=null;G.hurtMe=()=>{};return L.map(([d,x,y])=>{const t=G.MT.findIndex(T=>T.d===d&&(d!=='golem'||T.boss)),q=G.spawnMob(t,1600+x,2500+y,-2);q.rx=q.x;q.ry=q.y;q.hp=1e9;q.ex=0;q.tg=G.my6();return q.id})}"""
        async def cast(sk,L,wait=700):
            ids=await ev(SP,L);await ev("([s,i])=>__g.exec(s,s==='hmf'?null:__g.mobs.get(i),__g.me.sk[s])",[sk,ids[0]]);await P.wait_for_timeout(wait)
            return await ev("ids=>ids.map(i=>{const m=__g.mobs.get(i);return m?[Math.round(1e9-m.hp),m.x-1600,m.y-2500,m.rt||0]:null})",ids)
        R0=[]
        for _ in range(12):R0.append((await cast('crv',[['wolf',60,0],['wolf',160,60]],60))[0][0])
        await ev("()=>__g.skillUI()");await P.wait_for_timeout(300)
        T('banner on the skill page','3' in await ev("document.querySelector('#dlg [data-fkui]').textContent"));await shot('skill')
        await tap('#dlg [data-fkui]');await P.wait_for_timeout(1200)
        T('six ways, pictures made',await ev("[...document.querySelectorAll('#dlg .fk2 img')].filter(i=>i.src.length>2000).length")==6);await shot('page')
        T('no sideways scroll, texts fit',await ev("[...document.querySelectorAll('#dlg .fk2 button,#dlg .fkset button,#dlg .fkh')].every(e=>e.scrollWidth<=e.clientWidth+1)"))
        T('nothing chosen yet',await ev("JSON.stringify(__g.me.fk||{})")=='{}')
        await tap('#dlg [data-fkset=mob]');T('set marks three',await ev("document.querySelectorAll('#dlg .fk2 .sel').length")==3);await shot('set')
        await tap('#dlg [data-fkw=crv_2]');T('one changed by hand',await ev("document.querySelector('[data-fkw=crv_2]').classList.contains('sel')&&!document.querySelector('[data-fkw=crv_1]').classList.contains('sel')"))
        T('still not active before confirming',await ev("__g.fkOf('crv')")==0)
        await tap('#dlg [data-fkok]');T('chosen',await ev("__g.me.fk")=={'crv':2,'hmf':1,'acn':2});await shot('done')
        T('saved',await ev("JSON.parse(localStorage.getItem('lumina-online-v2')).slots[0].fk")=={'crv':2,'hmf':1,'acn':2})
        await tap('#dlg [data-fkw=crv_1]');T('locked outside the job master',await ev("__g.me.fk.crv")==2)
        await tap('#dlg [data-fkback]');T('chips in the skill rows',await ev("document.querySelectorAll('#dlg .fkc').length")==3)
        await ev("()=>{document.querySelector('#dlg [data-sksel=acn]').click()}");await P.wait_for_timeout(300);await shot('skill2')
        await ev("()=>__g.closeDlg()")
        # what the ways do
        r=await cast('crv',[['wolf',60,0],['wolf',80,10]],60);T('ram: one target, pushed',r[0][0]>0 and r[1][0]==0 and r[0][1]>120,r)
        r=await cast('crv',[['golem',60,0]],80);T('ram: boss stays',r[0][0]>0 and abs(r[0][1]-60)<15,r)
        X=[(await cast('crv',[['wolf',60,0]],40))[0][0] for _ in range(12)];k=(sum(X)/12)/(sum(R0)/12);T('ram about 1.6 x',1.45<k<1.78,k)
        now=await ev("__g.now()");r=await cast('hmf',[['wolf',60,0]],100);T('bind 5 s',4500<r[0][3]-now<5700,r)
        r2=await cast('acn',[['wolf',200,0],['wolf',300,60],['wolf',200,-120]],700);T('rapid: later shots reach the others',all(q[0]>0 for q in r2),r2)
        T('rapid: no cast time',await ev("__g.fkCast('acn',10)")==0)
        await ev("()=>{__g.me.fk={crv:1,hmf:2,acn:1}}")
        r=await cast('crv',[['wolf',60,0],['wolf',60,140]],60);T('wide reaches 140',all(q[0]>0 for q in r),r)
        a=(await cast('hmf',[['golem',50,0]],100))[0][0];b2=(await cast('hmf',[['golem',50,0]],700))[0];T('double quake hits twice, no hold',b2[0]>a*1.5 and not b2[3],[a,b2])
        # a real cast through the button: the heavy shell takes its time
        ids=await ev(SP,[['golem',200,0]]);await ev("i=>{__g.me.at=i;__g.useSk('acn')}",ids[0]);await P.wait_for_timeout(250)
        c=await ev("__g.me.cast&&__g.me.cast.end-__g.me.cast.t0");e=await ev("Math.round(1200*__g.castK(__g.der(__g.me)))");T('heavy cast time',c==e,[c,e]);await P.wait_for_timeout(1600);T('heavy shell landed',await ev("i=>__g.mobs.get(i).hp<1e9",ids[0]))
        # the way sleeps when the skill is below its top level; a copied skill has none
        T('sleeps below the top',await ev("()=>{__g.me.sk.crv=9;const r=__g.fkOf('crv');__g.me.sk.crv=10;return r}")==0)
        T('copied skill has no way',await ev("()=>{const m=__g.me,s=m.sk.crv;delete m.sk.crv;m.cp='crv';m.cpl=10;const r=__g.fkOf('crv');m.cp='';m.cpl=0;m.sk.crv=s;return r}")==0)
        # another player's ram arrives at the host as (st 4, distance)
        T('host push for another player',await ev("()=>{const G=__g;G.mobs.clear();const q=G.spawnMob(G.MT.findIndex(T=>T.d==='wolf'),1600,2500,-2);q.hp=1e9;G.others.set('zzzzzz-1',{p:{},rx:1500,ry:2500});G.hostHit(q.id,5,'zzzzzz',0,4,9999);G.others.delete('zzzzzz-1');return q.x}")==1720)
        # job master
        z=await ev("__g.me.z");await ev(npc('job'));await P.wait_for_timeout(400);await tap('#dlg [data-fkre]');T('asks once more',await ev("Object.keys(__g.me.fk).length")==3);await shot('job')
        await tap('#dlg [data-fkre]');T('first time free, cleared',await ev("[__g.me.z,Object.keys(__g.me.fk).length,__g.me.fkr]")==[z,0,1],await ev("[__g.me.z,__g.me.fk,__g.me.fkr]"));T('page is open to choose again',await ev("!!document.querySelector('#dlg [data-fkset]')"))
        await tap('#dlg [data-fkset=boss]');await tap('#dlg [data-fkok]');await ev(npc('job'));await P.wait_for_timeout(300);await tap('#dlg [data-fkre]');await tap('#dlg [data-fkre]');T('second time costs a skill reset',await ev("__g.me.z")==z-55000,await ev("__g.me.z"))
        # skill reset clears them, bad saves are cleaned
        T('bad saves',await ev("()=>{const f=(fk,sk)=>{const s={fk,sk,fkr:-3};__g.fkSan(s);return JSON.stringify([s.fk,s.fkr])};return[f({crv:7,hmf:2,xx:1},{crv:10,hmf:5}),f('x',{}),f({crv:1},{crv:4}),f(null,{crv:10})]}")==['[{"hmf":2},0]','[{},0]','[{},0]','[{},0]'])
        await ev("()=>{__g.me.fk={crv:1};__g.me.z=1e6}");await ev(npc('job'));await P.wait_for_timeout(300);await tap('#dlg [data-kreset]');await tap('#dlg [data-kreset]');T('skill reset clears the ways',await ev("JSON.stringify(__g.me.fk)")=='{}')
        await ev("()=>{__g.me.sk.enw=10;__g.me.sk.crv=9;__g.me.skp=5;__g.skillUI()}");await tap('#dlg [data-up=crv]');T('reaching the top opens the choice',await ev("document.querySelector('#dlg .fkban').classList.contains('new')"));await tap('#dlg [data-fkui]');T('others are locked',await ev("document.querySelectorAll('#dlg .fks.lock').length")==2);await P.wait_for_timeout(900);await shot('lock')
        T('other lines have no banner',await ev("()=>{const c=__g.me.c;__g.me.c='rk';__g.skillUI();const r=!document.querySelector('#dlg .fkban');__g.me.c=c;return r}"))
        T('no page errors',not errs,errs[:3]);await b.close()
    print(f'{ok}/{ok+bad}')
asyncio.run(main())
