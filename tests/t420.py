# v0.99623 limit powers (31d): page, plan, switch, town rule, pairs, old saves, what each pair power does, SP back
import sys,asyncio,json;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print('ok ' if c else 'BAD',n,'' if c else x)
GEAR=[['weapon','stkatar'],['head','xh_coni'],['garment','muffler'],['acc1','starpend'],['acc2','starpend'],['wing','wprism']]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH')
        P=await page(ctx,errs,'x',sv('ทดสอบ','gx',120,'main',[],1000000,50,{'basic':9,'aid':1},{'str':90,'agi':99,'vit':32,'int':1,'dex':6,'luk':87}));ev=P.evaluate
        async def tap(sel):
            await ev("s=>document.querySelector(s).scrollIntoView({block:'center'})",sel);await P.wait_for_timeout(150)
            r=await ev("s=>{const b=document.querySelector(s).getBoundingClientRect();return[b.x+b.width/2,b.y+b.height/2]}",sel);await P.touchscreen.tap(*r);await P.wait_for_timeout(300)
        shot=lambda n:P.screenshot(path=f'/tmp/o/l_{n}.png')
        T('old save: base 99 is on by itself',await ev("__g.me.lim")==['agi'])
        await ev("L=>{const G=__g,m=G.me;let i=0;for(const[s,id]of L){const u='q'+i++;m.inv.push({u,id,q:1});m.eq[s]=u}m._eb=null;m.free=60;G.statUI()}",GEAR);await P.wait_for_timeout(600);await shot('a')
        T('STR 90 + job + gear can be switched on, LUK 97 cannot',await ev("[!!document.querySelector('#dlg button[data-lim=str]'),!!document.querySelector('#dlg button[data-lim=luk]')]")==[True,False])
        T('no missing points are named',await ev("!/ขาด/.test(document.querySelector('#dlg').textContent)"))
        for _ in range(3):await tap('#dlg [data-stp=luk]')
        T('plan reaches 99: ready sign, gain line',await ev("!!document.querySelector('#dlg span.c')&&!!document.querySelector('#dlg .plan .g')"));await shot('b')
        await tap('#dlg [data-stok]');T('points spent',await ev("[__g.me.st.luk,__g.me.free]")==[90,30],await ev("[__g.me.st.luk,__g.me.free]"))
        c0=await ev("__g.der(__g.me).crit");await tap('#dlg [data-lim=luk]');T('LUK on, pair dodge, crit up',await ev("__g.der(__g.me).x9.pair")=='dodge' and await ev("__g.der(__g.me).crit")>c0+4);await shot('c')
        T('saved',await ev("JSON.parse(localStorage.getItem('lumina-online-v2')).slots[0].lim")==['agi','luk'])
        await tap('#dlg [data-lim=str]');T('a third one is refused',await ev("__g.me.lim")==['agi','luk'])
        await tap('#dlg [data-limo]');await shot('d');T('six pairs',await ev("document.querySelectorAll('#dlg [data-limp]').length")==6)
        await tap('#dlg [data-limp=flow]');T('pair out of reach is refused',await ev("__g.me.lim")==['agi','luk'])
        await tap('#dlg [data-limp=quick]');T('pair by one tap',await ev("__g.der(__g.me).x9.pair")=='quick')
        T('texts fit',await ev("[...document.querySelectorAll('#dlg .yr .m,#dlg .yt,#dlg .yp button,#dlg .yg div,#dlg .c')].every(e=>e.scrollWidth<=e.clientWidth+1)"))
        # out of town
        await ev("()=>{const m=__g.me;m.x=m.tx=1600;m.y=m.ty=2700;__g.statUI()}");await tap('#dlg [data-lim=str]');T('no switching off outside town',await ev("__g.me.lim.length")==2)
        await ev("()=>{const m=__g.me;m.eq.wing=null;m._eb=null;m.eq.acc1=null;m.eq.acc2=null;m.eq.head=null;m.st.str=86;m._eb=null;__g.statUI()}");T('gear off: the power sleeps',await ev("[__g.limOn(__g.me),__g.der(__g.me).x9.pair]")==[['agi'],''],await ev("__g.limOn(__g.me)"))
        await ev("()=>{const m=__g.me;m.eq.wing='q5';m.eq.acc1='q3';m.eq.acc2='q4';m.eq.head='q1';m.st.str=90;m._eb=null}");T('gear on: it wakes',await ev("__g.der(__g.me).x9.pair")=='quick')
        T('buffs do not count',await ev("()=>{const m=__g.me,l=m.lim;m.lim=['dex'];m.st.dex=80;m.buffs.bless={v:10,until:__g.now()+1e6};const r=__g.limOn(m).length;m.st.dex=6;m.buffs={};m.lim=l;return r}")==0)
        await ev("()=>{__g.closeDlg()}")
        # powers
        Q="""const G=__g,m=G.me;G.mobs.clear();const q=G.spawnMob(G.MT.findIndex(T=>T.d==='wolf'),m.x+40,m.y,-2);q.rx=q.x;q.ry=q.y;q.hp=1e9;q.ex=0;q.tg=G.my6();"""
        T('quick: hit 11 is double',await ev("()=>{"+Q+"G.LMS.n=10;const r=G.limBlow(G.der(m),0);return[r,G.LMS.n,G.limBlow(G.der(m),0)]}")==[[1,True],0,[1,False]])
        T('not in the arena',await ev("()=>{G=__g;G.LMS.n=10;return G.limBlow(G.der(G.me),1)}")==[1,False])
        T('SP back, 3 at most',await ev("()=>{"+Q+"m.sp=10;let n=0;while(m.sp===10&&n++<30)G.basic(q);return m.sp-10}")<=3 and await ev("__g.me.sp")>10)
        await ev("__g.me.lim=['agi','luk']");T('dodge: next hit 1.5, once, with a pause',await ev("()=>{const G=__g,m=G.me;G.LMS.cd=0;G.LMS.up=0;G.limDodge();const D=G.der(m),a=G.limBlow(D,0)[0];G.limDodge();return[a,G.limBlow(D,0)[0]]}")==[1.5,1])
        S="()=>{const G=__g,m=G.me;m.st={str:99,agi:1,vit:99,int:99,dex:99,luk:99};m._eb=null;"
        T('stand: 20 % less under 30 %',await ev(S+"m.lim=['str','vit'];const D=G.der(m);m.hp=D.mhp*.31;G.LMS.stT=0;const a=G.limGuard(D,1000);m.hp=D.mhp;G.LMS.stU=0;return[a,G.limGuard(D,1000)]}")==[800,1000])
        T('kind: healing past full is a shield, 10 % at most',await ev(S+"m.lim=['vit','int'];const D=G.der(m);m.hp=D.mhp-10;m.dead=false;G.applySup('heal',9000,0);const s=G.LMS.sh,c=Math.round(D.mhp*.1);const d=G.limGuard(D,100);return[m.hp===D.mhp,s===c||s<=c&&s>0,d,G.LMS.sh===s-100]}")==[True,True,0,True])
        T('eye: first hit only',await ev(S+"m.lim=['dex','luk'];G.LMS.map=null;"+Q.replace('const G=__g,m=G.me;','')+"const a=G.limEye(q);G.dealt(q,5);return[a,G.limEye(q)]}")==[1.25,1])
        T('flow: another skill only',await ev(S+"m.lim=['dex','int'];G.LMS.sk='';return[G.limFlow('a')[0],G.limFlow('b')[0],G.limFlow('b')[0]]}")==[1,.8,1])
        T('bad saves',await ev("()=>{const f=(lim,st)=>{const s={lim,st};__g.limFix(s);return s.lim.join()};return[f(undefined,{agi:99,luk:99,str:99}),f(['x','agi','agi','dex','luk'],{}),f('zz',{}),f([],{agi:99})]}")==['str,agi','agi,dex','',''],await ev("()=>{const s={st:{agi:99,luk:99,str:99}};__g.limFix(s);return s.lim}"))
        T('bots keep base 99',await ev("()=>__g.limOn({st:{str:99,agi:1,vit:1,int:1,dex:1,luk:1}})")==['str'])
        await ev("()=>{const m=__g.me;m.st={str:98,agi:1,vit:1,int:1,dex:1,luk:1};m.lim=[];m.free=99;m._eb=null;__g.statUI()}");await tap('#dlg [data-stp=str]');await tap('#dlg [data-stok]');T('reaching base 99 fills an empty place',await ev("__g.me.lim")==['str'])
        await ev("()=>{const m=__g.me;m.c='nv';m.lv=5;m.jlv=5;m.st={str:9,agi:5,vit:1,int:1,dex:1,luk:1};m.lim=[];m.free=9;for(const k in m.eq)m.eq[k]=null;m._eb=null;__g.statUI()}");await P.wait_for_timeout(400);await shot('e');T('beginner page is plain',await ev("!document.querySelector('#dlg .yt')&&!document.querySelector('#dlg [data-lim]')"))
        T('no page errors',not errs,errs[:3]);await b.close()
    print(f'{ok}/{ok+bad}')
asyncio.run(main())
