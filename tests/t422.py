# v0.99625 the bonus line and its sheet in the wear tab (31f)
import sys,asyncio;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
JS="""()=>{const G=__g,m=G.me;let n=0;for(const[id,r,c]of[['xh_coni',5,['c_mercap']],['stglass',0],['dmask',0],['fcape',4,['c_skking']],['gearbangle',0,['c_bat']],['dring',0,['c_shard']],['stham',7,['c_fknight']],['xs_coni',4,['c_worm']],['darmor',5,['c_kbear']],['dboots',4,['c_shunt']],['wdragon',0],['w4dag',4,['c_bear','c_bear','c_wolf']]])m.inv.push({u:'e'+n++,id,q:1,r:r||0,c:c||[]});
 for(const x of [...m.inv])if(G.IT[x.id].k==='eq'&&x.id!=='w4dag')G.equip(x);m.eq.acc1='e4';m.eq.acc2='e5';m._eb=null;m.z=184250}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        for lang in('th','en'):
            ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH' if lang=='th' else 'en-US')
            if lang=='en':await ctx.add_init_script("try{localStorage.setItem('lumina-lang','en')}catch(e){}")
            P=await page(ctx,errs,'x',sv('ทดสอบ','mt',117,'main',[],1000000,50,{'basic':9},{'str':99,'agi':1,'vit':99,'int':1,'dex':60,'luk':1}));ev=P.evaluate
            async def tap(sel):
                await ev("s=>document.querySelector(s).scrollIntoView({block:'center'})",sel);await P.wait_for_timeout(120)
                r=await ev("s=>{const b=document.querySelector(s).getBoundingClientRect();return[b.x+b.width/2,b.y+b.height/2]}",sel);await P.touchscreen.tap(*r);await P.wait_for_timeout(300)
            has=lambda s:ev("s=>!!document.querySelector(s)",s)
            await ev("()=>{const m=__g.me;for(const k in m.eq)m.eq[k]=null;m.inv=[];m.pet=null;m.cdx=[];m._eb=null;__g.bgTab='wear';__g.invUI()}")
            if lang=='th':T('no bonus → no line',not await has('.bv1') and not await has('.pst.bv0'))
            await ev(JS);await ev("()=>{__g.bgTab='wear';__g.invUI()}");await P.wait_for_timeout(700)
            await P.screenshot(path=f'/tmp/o/v_{lang}1.png')
            if lang=='th':
                l=await ev("()=>{const a=document.querySelector('.bv1').getBoundingClientRect(),z=document.querySelectorAll('#dB .z3 button')[0].getBoundingClientRect();return[document.querySelector('.bv1').innerText,a.height,z.bottom,innerHeight,document.querySelectorAll('#dB .setc').length]}")
                T('line shows the biggest bonuses','ATK +30%' in l[0].replace('\n',' ') and 'DEX +20' in l[0],l);T('build slots still on the screen',l[2]<=l[3]+4,l);T('old set lines are gone',l[4]==0,l)
                r=await ev("""()=>{const G=__g,m=G.me,{L,T}=G.bvSrc(),eb=G.eqBonus(m),D=G.der(m),bad=[];for(const k in T){const ref=L.filter(q=>q[0]===k&&/^ตีบวก/.test(q[3])).reduce((a,q)=>a+q[1],0);if(T[k]-ref!==(eb[k]||0))bad.push([k,T[k],ref,eb[k]])}for(const k of G.BK)if(eb[k]&&typeof eb[k]==='number'&&!T[k])bad.push(['missing',k]);return[bad,Object.keys(T).length,T.def,T.dex]}""")
                T('sums = the numbers the fight uses',r[0]==[],r);print(r)
                T('refine: DEF 5+4+4+5+4 is in',await ev("()=>__g.bvSrc().L.filter(q=>q[0]==='def'&&/^ตีบวก/.test(q[3])).reduce((a,q)=>a+q[1],0)")==22)
                q=await ev("()=>{const G=__g,m=G.me,o=m.eq.weapon,s=m.eq.shield;m.eq.weapon='e11';m._eb=null;const {L,T}=G.bvSrc();const r=[L.filter(q=>q[2]==='c_bear'&&q[0]==='atk').map(q=>q[1]),T.crit];m.eq.weapon=o;m._eb=null;return r}")
                T('second card of a kind counts less',len(q[0])==2 and q[0][0]==20 and q[0][1]<20,q)
                t=await ev("()=>{const G=__g;let a=performance.now();for(let i=0;i<40;i++)G.bvLine();return(performance.now()-a)/40}");T('cheap',t<4,t);print('line ms',round(t,2))
                w=await ev("()=>{const G=__g,m=G.me,a=G.der(m).atk,w=m.eq.weapon,x=G.invFind(w),I=G.IT[x.id],o=I.atk;I.atk=o+100;m._eb=null;const b=G.der(m).atk;I.atk=o;m._eb=null;const P=G.der(m).eb.atkP;return[a,b,(b-a)/(1+P/100)]}");print('ATK from +100 on the weapon itself',w)
            await tap('.bv1');T(lang+' sheet opens',await has('.bvs'))
            tx=await ev("()=>document.querySelector('.bvs').innerText")
            T(lang+' icons sit in their frames',await ev("()=>{document.querySelector('[data-bvk=dex]').click();const r=[...document.querySelectorAll('.bv5 .ico')].every(e=>{const a=e.getBoundingClientRect(),b=e.querySelector('img').getBoundingClientRect();return b.left>=a.left&&b.right<=a.right&&b.bottom<=a.bottom});document.querySelector('[data-bvk=dex]').click();return r}"))
            if lang=='en':
                import re;T('no Thai left in English',not re.search('[ก-๙]',tx),re.findall('.*[ก-๙].*',tx))
            else:T('groups',all(g in tx for g in('สเตตัส','โจมตี','ป้องกัน','พิเศษ','เซ็ตไซเบอร์โอนิ','เซ็ตเกล็ดมังกร')),tx)
            await tap('[data-bvk=dex]');r=await ev("()=>[...document.querySelectorAll('.bv5 b')].map(e=>+e.textContent)");T(lang+' where DEX comes from',sum(r)==20 and len(r)==7,r);await P.wait_for_timeout(500);await P.screenshot(path=f'/tmp/o/v_{lang}2.png')
            await tap('[data-bvk=atkP]');r=await ev("()=>[[...document.querySelectorAll('.bv5 b')].map(e=>parseInt(e.textContent)),document.querySelectorAll('.bv5').length]");T(lang+' another one, only one open',sum(r[0])==30 and r[1]==1,r);await P.wait_for_timeout(300);await P.screenshot(path=f'/tmp/o/v_{lang}3.png')
            y=await ev("()=>{const k=document.querySelector('.bvs');k.scrollTop=9999;return[k.scrollTop,document.documentElement.scrollWidth<=innerWidth,[...document.querySelectorAll('.bv4 button,.bv7 button')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.innerText)]}");await P.wait_for_timeout(200);await P.screenshot(path=f'/tmp/o/v_{lang}4.png');T(lang+' nothing too wide',y[1] and not y[2],y)
            await ev("()=>document.querySelector('.bvs [data-bvk]:last-of-type')&&(document.querySelector('.bvs').scrollTop=9999)");k=await ev("()=>{const l=[...document.querySelectorAll('.bvs [data-bvk]')];return l[l.length-1].dataset.bvk}");a=await ev("()=>document.querySelector('.bvs').scrollTop");await ev("k=>document.querySelector(`[data-bvk=${k}]`).click()",k);z=await ev("()=>document.querySelector('.bvs').scrollTop");T(lang+' stays where it was',a>0 and z>0,[a,z])
            await tap('[data-bvk=str]');await tap('[data-bvk=str]');T(lang+' second tap closes the list',not await has('.bv5'))
            await tap('[data-bvx]');T(lang+' ✕ closes only the sheet',not await has('.bvs') and await has('.bv1'))
            await tap('.bv1');await ev("()=>document.querySelector('[data-isl=head]').click()");T(lang+' a tap on a place shows the place',not await has('.bvs') and await has('.kdet'))
            await tap('[data-iclose],.kdet .shx') if await has('.kdet .shx') else None
            await tap('.bv1');await ev("()=>document.querySelector('[data-bgt=bag]').click()");T(lang+' bag tab closes it',not await has('.bvs'))
            await ev("()=>document.querySelector('[data-bgt=wear]').click()");T(lang+' back: closed',not await has('.bvs'))
            await ev("()=>document.querySelector('.bv1').click()");await ev("()=>{__g.closeDlg();__g.invUI()}");T(lang+' new opening: closed',not await has('.bvs'))
            await ctx.close()
        T('no page errors',not errs,errs[:3]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
