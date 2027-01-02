# v0.99638 the rope story and Finn's story, played from start to end (38zzd4), and Berk's grave face
import sys,re,os;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    for lang in('th','en'):
      ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script(f"localStorage.setItem('lumina-lang','{lang}')")
      A=await page(ctx,e,'x',sv('ทดสอบ','kn',13,'main',[],1000,30));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout;txt=[]
      await E("(me.tut=9,me.god=1,0)")
      async def talk(k):await E(f"(closeDlg(),window.__n=NPCS.find(n=>n.k==='{k}'),me.x=me.tx=window.__n.x+20,me.y=me.ty=window.__n.y+40,openNpc(window.__n),0)");await W(150);txt.append(await A.inner_text('#dlg'))
      async def scene(pick=0):
        n=0
        while await E("dlgKind")=='ss' and not await E("$('#dlg').hidden"):
          txt.append(await A.inner_text('#dB'));B=[x for x in await A.query_selector_all('#dB [data-ss]') if await x.is_visible()]
          if not B:break
          await B[min(pick,len(B)-1)].click();await W(40);n+=1
          if n>40:break
        return n
      async def book(pick,name):
        pics=[];bad0=[]
        for i in range(60):
          if not await A.query_selector('#tal'):break
          txt.append(await A.inner_text('#tal .t'));k=await A.evaluate("()=>[...document.querySelectorAll('#tal img')].findIndex(m=>m.classList.contains('on'))");C=await A.query_selector_all('[data-tlc]')
          if k not in pics:pics.append(k);await W(700);await A.screenshot(path=f'/tmp/o/{name}_{lang}{k}.png')
          r=await A.evaluate("()=>{const t=document.querySelector('#tal .t').getBoundingClientRect(),p=document.querySelector('#tal p'),m=document.querySelector('#tal img.on');return[t.bottom<=innerHeight+1,p.scrollWidth<=p.clientWidth+1,p.scrollHeight<=p.clientHeight+1,t.height<innerHeight*.45,m.naturalWidth===720]}")
          if not all(r):bad0.append([r,txt[-1]])
          await W(235)
          if C:await C[pick].click()
          else:await A.click('#tal .go')
          await W(20)
        T(f'{lang} {name}: every page fits, pictures there',not bad0,bad0[:2]);return pics
      S=lambda:E("[rpS(),rpN(3,4),rpN(7,5)].join()")
      # ---- the rope
      await talk('shop');T(lang+' Lv 13: nothing offered',not await A.query_selector('[data-s3]') and await E("s3Page()")=='')
      await E("(me.lv=14,0)");await talk('shop');T(lang+' Lv 14: offered, the shop still works',bool(await A.query_selector('[data-s3="rp"]')) and bool(await A.query_selector('[data-shsel]')));await A.screenshot(path=f'/tmp/o/s3shop_{lang}.png')
      await A.click('[data-s3="rp"]');await scene(0 if lang=='th' else 1);T(lang+' started',await S()=='1,0,0');T(lang+' line on the screen',bool(await E("s3Line()")) and '/4' in await A.inner_text('#bfq'))
      for i,k in enumerate(['refine','heal','eqshop','quest']):
        T(f'{lang} {k} is marked, arrow set',await E(f"s3Has('{k}')&&!!s3At()"));await talk(k);await scene()
      T(lang+' four heard',await S()=='2,4,0',await S());await talk('refine');T(lang+' asked once only',await E("dlgKind")!='ss')
      await talk('shop');await scene();T(lang+' threads',await S()=='3,4,0');T(lang+' arrow to the forest gate',await E("(a=>a.x===1600&&a.y===90)(s3At())"))
      await E("(setMap('forest'),me.x=me.tx=1200,me.y=me.ty=2240,0)");await W(300);T('rim tree here, no story yet',await E("NPCS.some(n=>n.k==='rim')&&!s3Has('rim')"))
      for i in range(5):
        a=await E("s3At()");await E(f"(me.x=me.tx={a['x']}-20,me.y=me.ty={a['y']}+30,0)");await W(650)
        if i==1:await A.screenshot(path=f'/tmp/o/s3knot_{lang}.png')
      await E("(me.hp=300,0)")
      T(lang+' five lamps',await S()=='4,4,5',await S());await talk('rim');await A.screenshot(path=f'/tmp/o/s3rim_{lang}.png');await A.click('[data-s3="rim"]');await A.click('#tal .x');T(lang+' closed early: still waiting',await S()=='4,4,5')
      await talk('rim');await A.click('[data-s3="rim"]');h=await E("(()=>{const h=me.hp;hurtMe(50,MT[5],null);const a=me.hp===h;const x=me.x;me.x=300;hurtMe(5,MT[5],null);const b=me.hp<h;me.x=x;return[a,b]})()");T(lang+' a reader is safe at the tree only',h==[True,True],h);q=await book(0 if lang=='th' else 1,'rope');T(lang+' nine pictures',q==list(range(9)),q);await W(100);T(lang+' the basket scene',await E("dlgKind")=='ss');await scene();T(lang+' back to town',await S()=='5,4,5')
      T(lang+' basket is only told, not explained',await E("!!NPCS.find(n=>n.k==='rim')"))
      await E("(setMap('field'),0)");await W(300);await talk('shop');await scene(0 if lang=='th' else 1);T(lang+' finished, thread once and locked',await E("[rpS(),invCount('lise_thread'),me.inv.find(x=>x.id==='lise_thread').lk,s3Line()].join()")=='6,1,1,');await talk('shop');T(lang+' shop is a shop again',await E("dlgKind")=='shop' and not await A.query_selector('[data-s3]'))
      # ---- Finn
      await E("(setMap('dungeon'),0)");await W(300);await talk('finn');T(lang+' Lv 14: Finn has no time',not await A.query_selector('[data-s3]'));await E("(me.lv=25,0)");await talk('finn');T(lang+' Lv 25: offered',bool(await A.query_selector('[data-s3="finn"]')) and await E("s3Has('finn')"))
      await A.click('[data-s3="finn"]');q=await book(0 if lang=='th' else 1,'finn');T(lang+' five pictures',q==[0,1,2,3,4],q);T(lang+' carrying both',await E("me.fin")==1 and await E("!!s3Line()&&!!s3At()"));await talk('finn');await A.click('[data-s3="finn"]');await A.click('#tal .x');T(lang+' again gives nothing',await E("me.fin")==1)
      await E("(setMap('field'),0)");await W(300);O=['shop','quest'] if lang=='th' else ['quest','shop'];await talk(O[0]);await scene();T(f'{lang} {O[0]} first',await E("me.fin")==(3 if O[0]=='shop' else 5));await talk(O[1]);await scene();T(lang+' finished: compass once, locked',await E("[me.fin,invCount('finn_compass'),me.inv.find(x=>x.id==='finn_compass').lk].join()")=='7,1,1')
      await E("(closeDlg(),me.hp=500,me.dead=false,me.x=me.tx=1432,me.y=me.ty=1500,0)");await W(600);await A.screenshot(path=f'/tmp/o/s3bed_{lang}.png')
      # ---- the story page
      await E("(sqUI(),0)");await W(200);txt.append(await A.inner_text('#dB'))
      for k in('rp2','fn2'):
        await A.click(f'[data-s3="{k}"]');T(f'{lang} {k} opens again',bool(await A.query_selector('#tal')));await A.click('#tal .x');await E("(sqUI(),0)");await W(80)
      await E("(me.rop=1,S3N=0,sqUI(),0)");await W(80);await A.click('[data-s3="nv1"]');T(lang+' the way can be switched on',await E("S3N")==1 and await E("!!s3At()"));await A.click('[data-s3="nv1"]');T(lang+' and off',await E("s3Line()")=='')
      await E("(me.rop=6|15<<3|31<<7,0)")
      T(lang+' grave face differs from the smile',await E("ssFace('berk')!==ssFace('berk2')&&ssFace('berk2').length>2000&&ssPicUrl('envoy').length>9000&&!BKST"))
      if lang=='en':T('no Thai left',not(q:=[t for t in txt if re.search('[ก-๙]',t)]),q[:3])
      else:
        T('trees stay clear of the hole',await E("(genWorld(MAPS.forest),deco.filter(d=>hcIn(d.x,d.y,10)).length)")==0);await E("(genWorld(MAP),0)")
        T('bad values are cleaned',await E("(s=>{const a=Object.assign(JSON.parse(JSON.stringify(ser())),{rop:4095,fin:6});migrate(a);return a.rop+','+a.fin})()")=='0,0')
        T('saved',await E("[ser().rop,ser().fin].join()")=='4094,7',await E("ser().rop"));await E("(save(true),0)");await A.reload();await W(600);T('kept after a reload',await A.evaluate("()=>{const s=JSON.parse(localStorage.getItem('lumina-online-v2')).slots[0];return s.rop+','+s.fin}")=='4094,7')
        a=' '.join(txt);f='/home/claude/src/proj/private/tale1_words.txt';L=open(f).read().split() if os.path.exists(f) else [];T('checked against the private word list',not(q:=[w for w in L if w in a]),q)
      await ctx.close()
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
