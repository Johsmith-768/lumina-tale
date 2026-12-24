import asyncio,sys,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
SH='/tmp/ls/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Johstar','lu',120,'roomMS',[],10000000,jlv=50))
    await A.wait_for_timeout(1500);E=A.evaluate
    await E("()=>{const me=__g.me;me.tut=0;me.sq={c:9,s:0,n:0,g:0,nv:0};__g.addItem('mshard',200)}")
    await E("()=>{const me=__g.me,S=__g.SQS;me.x=me.tx=S.x;me.y=me.ty=S.y+160}");await A.wait_for_timeout(500)
    await E("()=>{const me=__g.me,S=__g.SQS;me.x=me.tx=S.x;me.y=me.ty=S.y+56;__g.openNpc(__g.TPST);}");await A.wait_for_timeout(600)
    r=await E("()=>[document.querySelector('#dlg').hidden,document.querySelector('#dT').textContent,document.querySelectorAll('[data-msc]').length]")
    ck(r[0]==False and 'แท่นจันทรา' in r[1] and r[2]==6,f'moon altar opens at the statue {r}')
    await A.screenshot(path=SH+'t_altar.png')
    for id in ['ms_sword','ms_helm','ms_armor','ms_shield','ms_cape','ms_boots']:
      await A.click(f'[data-msc={id}]');await A.wait_for_timeout(150)
    r=await E("()=>[['ms_sword','ms_helm','ms_armor','ms_shield','ms_cape','ms_boots'].map(i=>__g.invCount(i)),__g.invCount('mshard'),__g.me.z]")
    ck(r[0]==[1]*6 and r[1]==40 and r[2]==10000000-3500000,f'crafted all 6 {r}')
    await A.screenshot(path=SH+'t_altar2.png')
    r=await E("()=>document.querySelectorAll('[data-msc]').length");ck(r==0,'owned pieces cannot be crafted again')
    await E("()=>__g.closeDlg()")
    d0=await E("()=>{__g.me._eb=null;return __g.der(__g.me).def}")
    await E("()=>{const me=__g.me;for(const id of ['ms_sword','ms_helm','ms_armor','ms_shield','ms_cape','ms_boots'])__g.equip(me.inv.find(x=>x.id===id));me._eb=null}")
    r=await E("()=>{const me=__g.me,D=__g.der(me);return[D.def,D.eb.hlP,D.eb.hrcv,D.eb.msb,D.eb.msP,D.el,__g.sknOf(me),Object.values(me.eq).filter(Boolean).length]}")
    print(r);ck(r[1]==15 and r[2]==15 and r[3]==30 and r[4]==10 and r[5]=='h' and r[6]=='lset',f'set bonuses + holy weapon + full look {r}')
    ck(r[0]-d0>=100,f'DEF up a lot ({d0}->{r[0]})')
    # last stand
    r=await E("()=>{const me=__g.me,T=__g.MT[__g.MAPS.field.bands[0].t[0][0]],D=__g.der(me);me.buffs={};me.sk.tpm=0;me.msbT=0;me.hp=Math.floor(D.mhp*.32);__g.hurtMe(Math.floor(D.mhp*.05),T);const a=[me.hp>=D.mhp*.3,me.msbI>performance.now()];const h=me.hp;__g.hurtMe(5000,T);a.push(me.hp>=h);me.msbI=0;const h2=me.hp;__g.hurtMe(500,T);a.push(me.hp<h2);return a}")
    ck(r==[True,True,True,True],f"moon's blessing: heal + 3s invulnerable, once per cooldown {r}")
    await A.wait_for_timeout(400);await A.screenshot(path=SH+'t_blessing.png')
    r=await E("()=>{const me=__g.me,T=__g.MT[__g.MAPS.field.bands[0].t[0][0]],D=__g.der(me);me.hp=Math.floor(D.mhp*.2);const h=me.hp;__g.hurtMe(100,T);return me.hp<h}");ck(r,'blessing on cooldown does not retrigger')
    # oath stronger with the set
    r=await E("()=>{const me=__g.me,T=__g.MT[__g.MAPS.field.bands[0].t[0][0]],D=__g.der(me);me.buffs={dvo:{v:10,until:performance.now()+1e6}};me.hp=D.mhp;__g.hurtMe(1000,T);return D.mhp-me.hp}");ck(r==650,f'oath cut 35% with full set ({r})')
    # shards from the world boss
    n0=await E("()=>__g.invCount('mshard')")
    await E("()=>{__g.onKill('wbx1',__g.WBT,__g.me.x,__g.me.y,[__g.my6()],__g.my6(),0)}");await A.wait_for_timeout(300)
    n1=await E("()=>__g.invCount('mshard')");ck(6<=n1-n0<=8,f'world boss hero gives 6-8 shards ({n1-n0})')
    # visuals: others / partial set / shield + sword
    r=await E("()=>{const c=document.createElement('canvas');c.width=c.height=200;const x=c.getContext('2d');try{__g.drawCharTo(x,'lu',{c:'lu',f:1,wk:0,hv:'',skn:'lset',wt:'sword',ws:'ms_sword',sd:'M10',ax:[]},0,100,170,2);__g.drawCharTo(x,'tp',{c:'tp',f:1,wk:0,hv:'moon',wt:'sword',ws:'ms_sword',sd:'M0',ax:[]},0,100,170,2);return 'ok'}catch(e){return String(e)}}")
    ck(r=='ok',f'draw full set / moon helm on tp {r}')
    await E("()=>{const me=__g.me;me.x=me.tx=1600;me.y=me.ty=1760;me.hp=__g.der(me).mhp}");await A.wait_for_timeout(1800)
    await A.screenshot(path=SH+'t_field_full.png',clip={'x':95,'y':300,'width':200,'height':240})
    await E("()=>{const me=__g.me;me.eq.armor=null;me._eb=null}");await A.wait_for_timeout(900)
    r=await E("()=>__g.sknOf(__g.me)");ck(r=='','5 pieces: normal Guardian look')
    await A.screenshot(path=SH+'t_field_5.png',clip={'x':95,'y':300,'width':200,'height':240})
    # non-templar gets no shards
    await E("()=>{__g.me.c='kn'}");n0=await E("()=>__g.invCount('mshard')");await E("()=>{__g.onKill('wbx2',__g.WBT,__g.me.x,__g.me.y,[__g.my6()],__g.my6(),0)}");n1=await E("()=>__g.invCount('mshard')");ck(n1==n0,'other jobs get no shards');await E("()=>{__g.me.c='lu'}")
    ck(not errs,f'no page errors {errs[:3]}')
    await b.close()
  print(f'\n{len(ok)} pass, {len(bad)} fail');print('ERR',bad)
asyncio.run(main())
