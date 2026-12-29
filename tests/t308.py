# v0.9.947 friendship cards: full request of each of the 6 townspeople, heart tab and mark, slot, list, stats, the six perks, saves, broken saves.
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    A=await page(ctx,errs,'A',sv('มะลิ','kn',60,'nc',[],100));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1200)
    go=lambda k:EA("(()=>{const n=NPC.concat(ARN).find(n=>n.k==='%s');me.x=me.tx=n.x;me.y=me.ty=n.y+40;openNpc(n);return 1})()"%k)
    await EA("(gUser=true,me.tut=9,window.__duskT=0,setInterval(()=>mobs.clear(),30),0)")
    await go('heal');await W(300);r=await A.evaluate("()=>{const e=document.getElementById('ncTb'),d=document.getElementById('dlg');return[e.hidden,e.textContent,e.getBoundingClientRect().bottom-d.getBoundingClientRect().top]}");chk(not r[0] and abs(r[2])<8 and not await A.evaluate("()=>document.getElementById('ncTb').classList.contains('hot')"),f'heart tab sits on the dialog {r}');await A.screenshot(path='/tmp/t308_tab.png')
    for k in('shop','refine','stor','job','eqshop'):
      await go(k);await W(500);r=await A.evaluate("()=>{const e=document.getElementById('ncTb'),d=document.getElementById('dlg');return[e.hidden,e.getBoundingClientRect().bottom-d.getBoundingClientRect().top,e.getBoundingClientRect().top]}");chk(not r[0] and abs(r[1])<10 and r[2]>=0,f'tab on {k} {r}')
    await A.screenshot(path='/tmp/t308_tab2.png');await go('guild');await W(200);chk(not await A.evaluate("()=>document.getElementById('ncTb').hidden"),'the guild registrar has one too (0.9.957)')
    await EA("(closeDlg(),0)");chk(await A.evaluate("()=>document.getElementById('ncTb').hidden"),'tab gone when closed')
    # Lumi is locked until 3 friends
    await go('stor');await A.click('#ncTb');await W(200);chk('🔒' in await A.inner_text('#dB') and await A.query_selector('[data-ncq="go:stor"]') is None,'Lumi waits for three friends')
    arn=await EA("ARN.concat(NPC).map(n=>n.k)")
    for i,k in enumerate(['heal','shop','refine','job','eqshop','stor']):
      z0=await EA("me.z");await go(k);await A.click('#ncTb');await W(150)
      if k=='heal':await A.screenshot(path='/tmp/t308_q0.png')
      await A.click('[data-ncq="go:%s"]'%k);bad=[]
      for s in(1,2,3):
        S=await EA("ncStep('%s')"%k)
        if await EA("ncReady('%s')"%k):bad.append(f'{s} ready too early')
        if S['ty']=='bring':
          await EA("(NCQ['%s'].st[%d].need.forEach(([i,n])=>addItem(i,n)),0)"%(k,s-1))
        elif S['ty']=='talk':
          await go(S['to']);await W(200);t=await A.inner_text('#ncTb')
          if 'ของฝากจาก' not in t:bad.append('no delivery tab '+t)
          await A.click('#ncTb');await W(150)
          if k=='heal':await A.screenshot(path='/tmp/t308_talk.png')
          await A.click('[data-ncq="talk:%s"]'%k)
        else:
          await EA("(()=>{for(let j=0;j<%d;j++)ncKill(%d);ncKill(0);return 1})()"%(S['n'],S['m']))
        await go(k);await W(150);await A.click('#ncTb');await W(120)
        if s==1 and k=='refine':await A.screenshot(path='/tmp/t308_ready.png')
        await A.click('[data-ncq="give:%s"]'%k);await W(150)
      r=await EA("[!!me.nc.h['%s'],me.nc.q['%s']===undefined,me.z-%d,me.nc.e]"%(k,k,z0));chk(r[0] and r[1] and r[2]==21000 and not bad and r[3]=='heal',f'{k}: 3 steps → card {r} {bad}')
      if k=='heal':await W(500);await A.screenshot(path='/tmp/t308_card.png');r=await A.evaluate("()=>{const d=document.getElementById('dlg').getBoundingClientRect(),b=document.querySelector('#dB [data-ncc]').getBoundingClientRect();return[d.bottom,b.bottom,innerHeight]}");chk(r[0]<=r[2] and r[1]<=r[0],f'whole card and its buttons fit the screen {r}')
    chk(await EA("invCount('spore')===0&&invCount('pelt')===0&&invCount('wcry')===0"),'things handed over are taken')
    chk(await EA("(()=>{const h=NCD;const base=(()=>{me.nc.e='';me._eb=null;const D=der(me);return{s:{...D.s},hp:D.mhp,def:D.def,atk:D.atk}})(),o={};for(const k in NCD){me.nc.e=k;me._eb=null;const D=der(me);o[k]=[D.s.str-base.s.str,D.s.vit-base.s.vit,D.s.int-base.s.int,D.mhp-base.hp,+(D.atk-base.atk).toFixed(0)]}window.__o=o;return o.stor[0]===2&&o.stor[2]===2&&o.heal[1]===3&&o.shop[3]>=300&&o.job[2]===2&&o.eqshop[0]===2&&o.refine[4]>0})()"),'stats of all six '+json.dumps(await A.evaluate("()=>window.__o")))
    wear=lambda k:EA("(me.nc.e='%s',me._eb=null,0)"%k)
    # perks
    await wear('');await go('shop');a=await EA("buyP('orange')");await wear('shop');c=await EA("[buyP('orange'),buyP('blue')]");await EA("(closeDlg(),0)");o=await EA("buyP('orange')");chk(c[0]==-(-a*9//10) and o==a,f'potion shop 10% off, only there {a} → {c[0]} / elsewhere {o}')
    await wear('');a=await EA("sellP('fang')*100+sellP('stsword')");await wear('eqshop');c=await EA("sellP('fang')*100+sellP('stsword')");chk(1.03<c/a<1.06,f'sell 5% more {a} → {c}')
    chk(await EA("Object.keys(IT).filter(i=>(IT[i].b||0)>0).every(i=>{me.nc.e='shop';dlgNpc={k:'shop'};const b=buyP(i);me.nc.e='eqshop';const s=sellP(i);dlgNpc=null;return s<b||IT[i].s>IT[i].b})"),'swapping cards never earns money on shop goods')
    await wear('');await EA("(window.__w=addItem('stsword',1),0)");a=await EA("rfCost(window.__w)");await wear('refine');c=await EA("rfCost(window.__w)");chk(c==round(a*.9),f'refining 10% cheaper {a} → {c}')
    r=await EA("(()=>{me.jlv=20;me.jexp=0;const D=[];for(const k of['','job']){me.nc.e=k;me.jexp=0;gainExp(10,1000);D.push(me.jexp)}return D})()");chk(r==[1000,1050],f'job exp {r}')
    r=await EA("(()=>{const D=[];for(const k of['','heal']){me.nc.e=k;me._eb=null;me.dead=true;respawn();D.push(+(me.hp/der(me).mhp).toFixed(2))}return D})()");chk(r==[.5,1],f'revive HP {r}')
    # storage anywhere
    await wear('stor');await EA("(warp('desert',700,700),0)");await W(900);await EA("((bgTab='wear',invUI()),0)");await W(200);await A.click('#dB .xsl .xn');await W(300);await A.screenshot(path='/tmp/t308_list.png');await A.click('[data-ncc=stor]');await W(700);r=await EA("[dlgKind,kv,dlgNpc&&dlgNpc.rm,ncLeft()]");chk(r==['stor','stor',1,2],f"Lumi's storage opens in the desert {r}");await A.screenshot(path='/tmp/t308_stor.png')
    await EA("(me.x+=400,me.tx=me.x,0)");await W(400);chk(await EA("dlgKind==='stor'"),'stays open while walking')
    await EA("(kv='hub',storUI(dlgNpc),0)");chk(await EA("dlgKind===''"),'back closes it: no warp or bank from afar')
    r=await EA("(()=>{ncStor();ncStor();closeDlg();ncStor();return[ncLeft(),dlgKind]})()");chk(r==[0,''],f'three a day {r}');chk(await EA("(me.nc.d='x',ncLeft())")==3,'new day → 3 again')
    await EA("(warp('field',1600,1600),0)");await W(700)
    # slot
    await EA("(me.nc.e='heal',me._eb=null,(bgTab='wear',invUI()),0)");await W(300);r=await A.inner_text('#dB .xsl .xn');chk('ป้าพยาบาล' in r and await A.evaluate("()=>document.querySelector('#dB .xsl').offsetHeight<=44"),f'slot shows the card {r!r}');await A.screenshot(path='/tmp/t308_inv.png')
    await A.click('#dB .xsl .xn');await W(200);await A.click('[data-ncc="view:shop"]');await W(300);await A.click('[data-ncc="eq:shop"]');await W(200);chk(await EA("me.nc.e==='shop'"),'change card from the list')
    # save
    r=await EA("(()=>{const m=migrate(JSON.parse(JSON.stringify(ser())));const x=JSON.parse(JSON.stringify(ser()));x.nc={e:'guild',h:{zz:1,heal:'1'},q:{shop:{s:99,k:-4},heal:{s:1},job:5}};const y=migrate(x).nc;x.nc='boo';const z=migrate(x).nc;delete x.nc;return[m.nc.e,Object.keys(m.nc.h).length,(delete y.g,delete y.hd,y),z,migrate(x).nc.e]})()");chk(r[0]=='shop' and r[1]==6 and r[2]['e']=='' and r[2]['h']=={'heal':1} and r[2]['q']=={'shop':{'s':3,'k':0}} and r[3]['h']=={} and r[4]=='',f'saves, broken ones too {r[2]}')
    # mark over NPC only when something can be handed in
    r=await EA("(()=>{const og=g,c=document.createElement('canvas');c.width=c.height=200;const D=(n)=>{g=c.getContext('2d');g.clearRect(0,0,200,200);try{ncMark({k:n,x:100,y:180},0)}finally{g=og}return c.getContext('2d').getImageData(0,0,200,200).data.some(v=>v>0)};me.nc=ncSan({q:{heal:{s:2,k:0}}});const a=[D('heal'),D('refine'),D('shop')];me.nc.q.heal.k=1;return a.concat(D('heal'),D('refine'))})()");chk(r==[False,True,False,True,False],f'heart marks {r}')
    chk(await EA("NCK.every(k=>NCQ[k].st.length===3&&NCQ[k].st.every(S=>S.ty==='talk'?NPC.concat(ARN).some(n=>n.k===S.to):ncWhere(S)))"),'every step can be done: people exist, monsters are on a map')
    chk(not errs,'no page errors %s'%errs[:3]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
