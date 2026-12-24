# v0.9.980 the other windows in the new frame: all kinds use it, settings switches, job master, trade / shop / player menu with two players on a phone, small request card
exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
import sys
OUT=sys.argv[1] if len(sys.argv)>1 else None
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=n=0
    def chk(c,l):
      nonlocal ok,n
      n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',l,flush=True)
    inv=[{'u':'a1','id':'red','q':50,'r':0,'c':[]},{'u':'a2','id':'sword','q':1,'r':7,'c':[]}]
    ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-hint-menu','1')")
    await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('มะลิ','rk',120,'rm341',inv,50000,jlv=50));B=None
    for _ in range(5):
      if B:await B.close();await A.wait_for_timeout(1500)
      B=await page2(ctx,errs,'B',sv('ก้องภพ','wz',90,'rm341',[],90000,jlv=50),slot=1)
      if await B.evaluate("()=>__g.me.n==='ก้องภพ'"):break
    await A.wait_for_timeout(2500)
    await B.evaluate("()=>{__g.me.fid='BBBBBB'}");await A.evaluate("()=>{__g.me.fid='AAAAAA'}")
    EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);EB=lambda q:B.evaluate("s=>__g['(('+s+'))']",q)
    for P in(A,B):await P.evaluate("()=>__g['(gUser=true,me.tut=0,0)']");await P.set_viewport_size({'width':360,'height':648})
    F="()=>{const d=document.getElementById('dlg'),R=d.getBoundingClientRect();return{o:!d.hidden,k:d.classList.contains('kafd'),sx:d.scrollWidth-d.clientWidth,b:Math.round(innerHeight-R.bottom),h:Math.round(R.height),x:!!d.querySelector('.kx')}}"
    async def shot(P,nm):
      if OUT:await P.evaluate("()=>document.getElementById('toast').style.visibility='hidden'");await P.screenshot(path=OUT+'/x_%s.png'%nm)
    bad=[]
    for e in("albumUI()","starUI()","jrUI()","nyUI()","logUI()","cbUI()","sqUI()","lnUI()","lfUI()","mailUI()","nmWriteUI()","ncUI()","msUI()","tpStUI()","friendUI()","guildUI()","petUI()","achUI()","invUI()","soundUI()"):
      for w,h in((360,648),(320,568)):
        await A.set_viewport_size({'width':w,'height':h});await EA("(closeDlg(true),%s,0)"%e);await A.wait_for_timeout(120);r=await A.evaluate(F)
        if not(r['o'] and r['k'] and r['sx']<=0 and r['b']==0):bad.append((e,w,r))
    chk(not bad,'20 windows in the new frame, no side scroll %s'%bad[:3]);await A.set_viewport_size({'width':360,'height':648});await EA("(closeDlg(true),0)")
    # settings
    await EA("(wS='play',soundUI(),0)");r=await EA("[me.ast.hp,AUTORT,me.ast.hpP]");await A.click('[data-ast=hp]');await A.click('[data-autort]');await A.click('[data-astv=hpP]');await A.wait_for_timeout(120);q=await EA("[me.ast.hp,AUTORT,me.ast.hpP]");chk(r[0]!=q[0] and bool(r[1])!=bool(q[1]) and r[2]!=q[2],'play switches %s %s'%(r,q));await A.click('[data-autort]')
    await A.click('[data-wst=gfx]');r=await EA("[AMB.on,AMB.shk,SCN.on,DNO.k]");
    for s in('[data-amb]','[data-shk]','[data-scn=on]','[data-dno=k]'):await A.click(s);await A.wait_for_timeout(80)
    q=await EA("[AMB.on,AMB.shk,SCN.on,DNO.k]");chk(all(bool(a)!=bool(c) for a,c in zip(r,q)),'picture switches %s %s'%(r,q))
    for s in('[data-amb]','[data-shk]','[data-scn=on]','[data-dno=k]'):await A.click(s);await A.wait_for_timeout(80)
    q=await EA("[AMB.on,AMB.shk,SCN.on,DNO.k]");chk([bool(x) for x in r]==[bool(x) for x in q],'and back');await A.click('[data-gfx="1"]');chk(await EA("GFX===1"),'graphics level');await EA("(closeDlg(true),0)")
    # player menu, request card, trade
    for P,x in((A,1500),(B,1530)):await P.evaluate("x=>{const m=__g.me;m.x=m.tx=x;m.y=m.ty=1700}",x)
    await A.wait_for_timeout(1200);k=await A.evaluate("[...__g.others.keys()][0]");await A.evaluate("k=>__g.playerUI(k)",k);await A.wait_for_timeout(200);r=await A.evaluate(F);chk(r['k'] and r['h']<460 and await A.evaluate("()=>{const c=document.getElementById('plPor'),d=c.getContext('2d').getImageData(0,0,186,186).data;let n=0;for(let i=3;i<d.length;i+=4)n+=d[i]>200;return n>4000}"),'player menu shows him %s'%r);await shot(A,'pmenu');await A.click('[data-trreq]')
    await B.wait_for_selector('[data-tracc]',timeout=18000);r=await B.evaluate(F);chk(r['b']>60 and r['h']<260,'request is a small card above the hotbar %s'%r);await shot(B,'treq');await B.click('[data-tracc]');await A.wait_for_selector('[data-trlock]',timeout=15000)
    await A.click('[data-wtp="a2"]');await A.wait_for_timeout(100);await A.click('[data-tradd="a2"]');await A.click('[data-wtp="a1"]');await A.click('[data-tradd="a1"][data-q="1"]');await A.fill('#trz','700');await A.click('[data-trlock]');await A.wait_for_timeout(4500);await shot(A,"trade_a");await shot(B,'trade_b');t=await B.inner_text('#dB');chk('+7' in t and '700' in t,'the other side sees item, plus and zeny')
    r=await A.evaluate(F);chk(r['sx']<=0,'trade fits');await A.click('[data-trcancel]');await A.wait_for_timeout(1500)
    # shop
    await EB("(closeDlg(true),0)");await EA("(closeDlg(true),me.vd={n:'ร้านมะลิ',it:[{u:'a1',q:20,pr:55},{u:'a2',q:1,pr:9000}]},me.vdInc=0,vendMineUI(),netTick(true),0)");await shot(A,'mine');await A.wait_for_timeout(1500);k=await B.evaluate("[...__g.others.keys()][0]");await B.evaluate("k=>__g.playerUI(k)",k);await B.wait_for_timeout(300);r=await B.evaluate("()=>[document.querySelectorAll('[data-vbuy]').length,document.querySelector('.knm').textContent]");chk(r[0]==3 and 'ร้านมะลิ' in r[1],'player shop %s'%r);await shot(B,'shop')
    chk((await B.evaluate(F))['sx']<=0,'shop fits')
    # job master
    J="(()=>{const n=NPC.find(x=>x.k==='job');me.x=me.tx=n.x;me.y=me.ty=n.y+40;openNpc(n)})()"
    await EA("(me._k=[me.c,me.jlv,me.sk],me.c='nv',me.jlv=5,me.sk={basic:3},me._eb=null,%s,0)"%J);await A.wait_for_timeout(150);r=await A.evaluate("()=>[document.querySelectorAll('[data-job]').length,document.querySelectorAll('[data-job][disabled]').length,document.querySelectorAll('[data-sreset],[data-kreset]').length]");chk(r==[6,6,2],'novice sees six jobs, locked %s'%r)
    await EA("(me.jlv=10,me.sk={basic:9},%s,0)"%J);await A.click('[data-job=mg]');await A.wait_for_timeout(200);chk(await A.evaluate("()=>!!document.querySelector('.jcf .hbtn')"),'job choice opens the hold-to-confirm page');await EA("(me.c=me._k[0],me.jlv=me._k[1],me.sk=me._k[2],me._eb=null,closeDlg(true),0)")
    if errs:print(errs[:4])
    print('%d/%d'%(ok,n),'errors',len(errs))
asyncio.run(main())
