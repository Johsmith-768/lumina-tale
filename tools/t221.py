import asyncio,sys,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
SH='/tmp/tp/'
SK={'basic':9,'aid':1,'swm':10,'bash':10,'prov':10,'mag':10,'end':10,'hpr':10}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Johstar','sw',60,'roomTP',[],100000,jlv=45,sk=SK))
    await A.wait_for_timeout(1500);E=A.evaluate
    await E("()=>{const me=__g.me;me.tut=0;me.skp=0;me.sq={c:1,s:0,n:0,g:0,nv:0}}")
    # job master: Knight only, Templar hint
    await E("()=>{const n=__g.NPCL.find(n=>n.k==='job');const me=__g.me;me.x=me.tx=n.x;me.y=me.ty=n.y+40;__g.openNpc(n)}");await A.wait_for_timeout(300)
    r=await E("()=>[!!document.querySelector('[data-job=kn]'),!!document.querySelector('[data-job=tp]'),document.querySelector('#dB').textContent.includes('เทมพลาร์')]")
    ck(r==[True,False,True],f'job master: knight button, no templar button, templar hint {r}')
    await E("()=>__g.closeDlg()")
    await E("()=>__g.changeJob('tp')");c=await E("()=>__g.me.c");ck(c=='sw','cannot become Templar before story ch.2')
    # statue: walk up -> oath dialog
    await E("()=>{__g.me.sq.c=3}")
    await E("()=>{const me=__g.me,S=__g.SQS;me.x=me.tx=S.x;me.y=me.ty=S.y+160}");await A.wait_for_timeout(500)
    await E("()=>{const me=__g.me,S=__g.SQS;me.x=me.tx=S.x;me.y=me.ty=S.y+20}");await A.wait_for_timeout(600)
    r=await E("()=>[document.querySelector('#dlg').hidden,document.querySelector('#dT').textContent,!!document.querySelector('[data-job=tp]')]")
    ck(r[0]==False and 'รูปปั้นลูมินา' in r[1] and r[2],f'statue oath dialog {r}')
    await A.screenshot(path=SH+'t_statue_dlg.png')
    await E("()=>{document.querySelector('#dlg').hidden=true;const me=__g.me;me.x=me.tx=__g.SQS.x+70;me.y=me.ty=__g.SQS.y+40}");await A.wait_for_timeout(700);await A.screenshot(path=SH+'t_statue.png',clip={'x':120,'y':260,'width':160,'height':200});await E("()=>__g.tpStUI()")
    await A.click('[data-job=tp]');await A.wait_for_timeout(300)
    r=await E("()=>[document.querySelector('#dT').textContent,!!document.querySelector('#jcH')]");ck(r[1],f'confirm page {r}')
    await A.screenshot(path=SH+'t_confirm.png')
    await A.click('[data-jback]');await A.wait_for_timeout(300)
    r=await E("()=>document.querySelector('#dT').textContent");ck('รูปปั้นลูมินา' in r,'back returns to statue')
    await E("()=>__g.changeJob('tp')");await A.wait_for_timeout(400)
    r=await E("()=>[__g.me.c,!!__g.me.eq.shield,__g.invCount('bshield')]");ck(r[0]=='tp' and r[1],f'became Templar with shield {r}')
    # skills
    await E("()=>{const me=__g.me;Object.assign(me.sk,{tpm:10,sms:10,hcr:10,dvo:10,kbl:10});me._eb=null;me.sp=9999;me.god=0}")
    d0=await E("()=>__g.der(__g.me).def")
    await E("()=>{const me=__g.me;me.sk.tpm=0;me._eb=null}");d1=await E("()=>__g.der(__g.me).def");await E("()=>{__g.me.sk.tpm=10;__g.me._eb=null}")
    ck(d0-d1==20,f'Holy Shield Mastery DEF +20 ({d0} vs {d1})')
    async def mob():
      return await E("()=>{const me=__g.me;let t=0;__g.MT.forEach((T,i)=>{if(!T.boss&&!T.mini&&!T.minion&&T.hp>__g.MT[t].hp&&T.hp<1e7)t=i});const m=__g.spawnMob(t,me.x+60,me.y,-1);return m.id}")
    for sk in ['sms','hcr','gns']:
      pass
    mid=await mob()
    for sk in ['sms','hcr']:
      r=await E(f"()=>{{const m=__g.mobs.get({mid});m.hp=__g.MT[m.t].hp;const a=m.hp;__g.exec('{sk}',m,10);return a-m.hp}}");await A.wait_for_timeout(300)
      ck(r>0,f'{sk} hits ({r})')
    st=await E(f"()=>__g.mobs.get({mid}).st");ck(st==2,f'shield bash holds the monster (st={st})')
    await E("()=>{const me=__g.me;me.buffs={};__g.exec('dvo',null,10);__g.exec('kbl',null,10)}")
    r=await E("()=>[!!__g.me.buffs.dvo,__g.me.buffs.dvo&&__g.me.buffs.dvo.v]");ck(r[0] and r[1]==10,f'oath buff {r}')
    # damage cut
    r=await E("()=>{const me=__g.me,T=__g.MT[__g.MAPS.field.bands[0].t[0][0]];me.sk.tpm=0;const D=__g.der(me);me.hp=D.mhp;const a=me.hp;__g.hurtMe(1000,T);const x=a-me.hp;me.buffs.aeg={v:10,until:Date.now()*0+performance.now()+1e6};me.hp=D.mhp;__g.hurtMe(1000,T);const y=D.mhp-me.hp;me.sk.tpm=10;return[x,y]}")
    print('dmg',r);ck(r[0]==750 and r[1]==450,f'oath 25% and wall 40% damage cut {r}')
    r=await E("()=>{const me=__g.me,T=__g.MT[__g.MAPS.field.bands[0].t[0][0]];me.buffs={};let b=0;for(let i=0;i<400;i++){me.hp=99999;__g.hurtMe(100,T);if(me.hp===99999)b++}return b}")
    ck(50<=r<=115,f'shield block ~20% ({r}/400)')
    await E("()=>{const me=__g.me,e=me.eq.shield;me.eq.shield=null;me._eb=null}");r=await E("()=>{const me=__g.me,T=__g.MT[__g.MAPS.field.bands[0].t[0][0]];let b=0;for(let i=0;i<200;i++){me.hp=99999;__g.hurtMe(100,T);if(me.hp===99999)b++}return b}")
    ck(r==0,'no block without a shield')
    r=await E(f"()=>{{const m=__g.mobs.get({mid});m.fl=0;__g.exec('sms',m,10);return m.fl}}");ck(r==0,'shield bash needs a shield')
    await E("()=>{const me=__g.me;const x=me.inv.find(q=>q.id==='bshield');me.eq.shield=x.u;me._eb=null;me.hp=__g.der(me).mhp}")
    await E("()=>{document.querySelector('#dlg').hidden=true;const me=__g.me;me.x=me.tx=1660;me.y=me.ty=1700}");await A.wait_for_timeout(900)
    await A.screenshot(path=SH+'t_field_tp.png',clip={'x':95,'y':300,'width':200,'height':220})
    # third job
    await E("()=>{const me=__g.me;me.jlv=45;me.skp=0}");await E("()=>__g.changeJob('lu')");await A.wait_for_timeout(400)
    c=await E("()=>__g.me.c");ck(c=='lu','became Lumina Guardian');await E("()=>__g.closeDlg()")
    await E("()=>{const me=__g.me;Object.assign(me.sk,{lum:10,gns:10,aeg:10});me._eb=null;me.sp=9999}")
    r=await E("()=>{const me=__g.me;const a=__g.der(me);me.sk.lum=0;me._eb=null;const b=__g.der(me);me.sk.lum=10;me._eb=null;return[a.def-b.def,a.mhp>b.mhp]}");ck(r==[30,True],f'Guardian Mastery DEF/HP {r}')
    mid=await mob();h0=await E(f"()=>__g.mobs.get({mid}).hp")
    await E(f"()=>__g.exec('gns',__g.mobs.get({mid}),10)");await A.wait_for_timeout(250);await A.screenshot(path=SH+'t_gns.png')
    await A.wait_for_timeout(500);h1=await E(f"()=>__g.mobs.get({mid}).hp");ck(h1<h0,f'heaven light hits ({h0-h1})')
    await E("()=>__g.exec('aeg',null,10)");r=await E("()=>!!__g.me.buffs.aeg");ck(r,'wall of faith buff')
    await A.wait_for_timeout(1500);await E("()=>{const me=__g.me;me.x=me.tx=1660;me.y=me.ty=1700}");await A.wait_for_timeout(900);await A.screenshot(path=SH+'t_field_lu.png',clip={'x':95,'y':300,'width':200,'height':220})
    # hats replace the helm; skins still win
    r=await E("()=>{const c=document.createElement('canvas');c.width=c.height=200;const x=c.getContext('2d');try{__g.drawCharTo(x,'tp',{c:'tp',f:1,wk:0,hv:'cap',hrf:0,wt:'sword',sd:'k0',ax:[]},0,100,170,2);__g.drawCharTo(x,'lu',{c:'lu',f:1,wk:0,hv:'',skn:'sol',wt:'sword',sd:'k5',ax:[]},0,100,170,2);return 'ok'}catch(e){return String(e)}}")
    ck(r=='ok',f'draw with hat / skin {r}')
    ck(not errs,f'no page errors {errs[:3]}')
    await b.close()
  print(f'\n{len(ok)} pass, {len(bad)} fail');print('ERR',bad)
asyncio.run(main())
