# v0.99609 the side story after chapter 8: hidden before, played through in th and en, saved between steps, keepsake once, read again, Lumi's hair
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
import re
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ok=n=0
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK  ' if c else 'FAIL',t,'' if c else x,flush=True)
    for lang in('th','en'):
      ctx=await b.new_context(viewport={'width':360,'height':748},locale='th-TH');await ctx.add_init_script(f"localStorage.setItem('lumina-lang','{lang}')");await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('l','rk',120,'main',[],900,42));await A.wait_for_timeout(1200);E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      async def go(k):await E(f"(closeDlg(),__n=NPCS.find(n=>n.k==='{k}'),me.x=me.tx=__n.x+40,me.y=me.ty=__n.y+40,openNpc(__n),0)".replace('__n=','window.__n=').replace('__n.','window.__n.').replace('openNpc(__n)','openNpc(window.__n)'))
      shots=0;texts=[]
      async def play(pick=0,shot=None):
        nonlocal shots
        for i in range(60):
          if await E("dlgKind")!='ss':return i
          t=await A.inner_text('#dB');texts.append(t)
          if shot and i in shot:
            await A.wait_for_timeout(250);await A.screenshot(path=f'/tmp/o/t408_{lang}_{shot[i]}.png')
          B=await A.query_selector_all('[data-ss]');await B[min(pick,len(B)-1)].click();await A.wait_for_timeout(15)
        return -1
      if lang=='th':
        await E("(me.tut=9,me.sq={c:8,s:0,n:0,g:0},me.sx=0,0)");await go('stor');T('not there before the end of chapter 8',not await A.query_selector('[data-sst]') and not await E("ssOn()"));await go('hair');T('salon works as always',await E("dlgKind")!='ss')
      await E("(me.tut=9,me.sq={c:9,s:0,n:0,g:0,nv:1,nd:1},me.sx=0,0)");await go('stor');T(lang+' Lumi offers it, storage still open',bool(await A.query_selector('[data-sst]')) and await E("dlgKind")=='stor')
      await A.screenshot(path=f'/tmp/o/t408_{lang}_offer.png');await E("(closeDlg(),0)");await A.wait_for_timeout(500);await A.screenshot(path=f'/tmp/o/t408_{lang}_town.png');T('roots show',await E("ssRoot()"))
      await go('stor');await A.click('[data-sst]');await play(0,{0:'root',3:'choice'});T('step 1',await E("me.sx")==1);T('window closed after the scene',await E("$('#dlg').hidden"))
      await go('shop');T('others work as always',await E("dlgKind")!='ss')
      if lang=='th':
        await go('hair');[await (await A.query_selector('[data-ss]')).click() for _ in range(3)];await E("(closeDlg(),0)");T('leaving early keeps the step',await E("me.sx")==1)
      await go('hair');await play(0,{1:'true',4:'glasses',6:'stache',9:'dyed'});T('step 2',await E("me.sx")==2);T('arrow points somewhere',await E("!!ssAt()"))
      T('hud line',('0/3' in await E("ssLine()")));await go('quest');await play();r=await E("[me.sx,me.sg]");T('bark',r==[2,1],r);await go('quest');T('guild window back',await E("dlgKind")!='ss')
      s=await E("JSON.stringify([ser().sx,ser().sg])");T('saved',s=='[2,1]',s)
      await go('refine');await play(1);r=await E("[me.sx,me.sg]");T('rust and Lumi asks',r==[2,3],r);T('Lumi asked',any(('ทำซุป' if lang=='th' else 'soup') in t for t in texts[-8:]))
      await go('shop');await play();T('all three',await E("me.sx")==3);await go('hair');await play(1,{1:'envoy',10:'envoy2'});T('step 4',await E("me.sx")==4)
      await go('stor');await A.click('[data-sst]');await play(1,{2:'sun'});T('finished, one keepsake',await E("[me.sx,me.inv.filter(x=>x.id==='lumi_stache').length].join()")=='5,1')
      T('roots gone',not await E("ssRoot()"));await E("(ssEnd(),0)");T('no second one',await E("me.inv.filter(x=>x.id==='lumi_stache').length")==1);await go('stor');T('no offer any more',not await A.query_selector('[data-sst]'))
      await E("(sqUI(),0)");await A.wait_for_timeout(200);R=await A.query_selector_all('[data-ssr]');T('can be read again',len(R)==5);await R[0].scroll_into_view_if_needed();await A.screenshot(path=f'/tmp/o/t408_{lang}_page.png');await R[1].click();await play();T('back on the story page, nothing changed',await E("[dlgKind,me.sx,me.inv.filter(x=>x.id==='lumi_stache').length].join()")=='sq,5,1')
      T('no empty pictures',await E("['root0','true','glasses','veil','stache','dyed','envoy','sun'].every(k=>ssPicUrl(k).length>9000)"));T('every speaker has a face',await E("['stor','heal','hair','berk','refine','shop','job','envoy','baker'].every(k=>ssFace(k).length>2000)"))
      if lang=='en':T('no Thai left',not [t for t in texts if re.search('[ก-๙]',t)],[t for t in texts if re.search('[ก-๙]',t)][:3])
      if lang=='th':
        T('hair colour',await E("[...NPC,...ARN].filter(n=>n.skn==='lumi').every(n=>n.hair==='#8a4232')"));T('people say it now and then',await E("(()=>{let c=0;for(let i=0;i<600;i++)c+=!!ssSay({k:'heal'});return c>40&&c<170&&!ssSay({k:'stor'})})()"))
        r=await E("(()=>{const x=me.inv.find(x=>x.id==='lumi_stache'),a=(me._eb=null,{...der(me)});equip(x);const b=der(me);return [me.eq.mouth===x.u,Object.keys(b).filter(k=>typeof b[k]==='number'&&a[k]!==b[k]).map(k=>k+a[k]+'>'+b[k]).join()||true,lookMv(me)]})()");T('worn on the face, no stats',r==[True,True,'lm'],r)
        await E("(closeDlg(),0)");await A.wait_for_timeout(600);await A.screenshot(path='/tmp/o/t408_worn.png')
        T('strange saves are cleaned',await E("(()=>{const s=JSON.parse(JSON.stringify(ser()));s.sx=99;s.sg=77;migrate(s);const z=JSON.parse(JSON.stringify(ser()));delete z.sx;delete z.sg;migrate(z);return s.sx===5&&s.sg<=7&&z.sx===0&&z.sg===0})()"))
      await ctx.close()
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
