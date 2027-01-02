# v0.99652 the book shelf (38zzd7): wrapped and open books, one book, reading, "new", quiet places, the scene at rest
import sys,re;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];miss=[]
    for lang in('th','en'):
      ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script(f"localStorage.setItem('lumina-lang','{lang}')")
      A=await page(ctx,e,'x',sv('ทดสอบ','kn',16,'main',[],1000,30));A.on('response',lambda r:miss.append(r.url) if r.status>=400 and 'map/' in r.url else 0);E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout;txt=[]
      n=lambda s:A.evaluate("s=>document.querySelectorAll(s).length",s)
      await E("(me.tut=9,me.god=1,0)")
      await A.click('#iMenu');await W(150);await A.screenshot(path=f'/tmp/o/s_{lang}m.png');txt.append(await A.inner_text('[data-act=shelf]'));await A.click('[data-act=shelf]');await W(400)
      T(lang+' empty: seven wrapped, no title given away',[await n('#shf .rw .wr'),await n('#shf img')]==[7,2]);txt.append(await A.inner_text('#shf'));await A.screenshot(path=f'/tmp/o/s_{lang}0.png')
      await A.click('[data-shb="3"]');await W(150);t=await A.inner_text('#shf');txt.append(t);T(lang+' wrapped book: who and from what level, no title, cannot be read','25' in t and not await n('[data-shr]') and await E("FNT.n") not in t,t);await A.screenshot(path=f'/tmp/o/s_{lang}1.png')
      await A.click('[data-shx]');T(lang+' back to the shelf',await n('#shf .rw')==4)
      await A.click('[data-shx]');T(lang+' closed',await E("SH.on")==0 and await A.evaluate("()=>document.querySelector('#shf').hidden"))
      await E("(me.tal=2,0)");await E("(shOpen(),0)");await W(300);T(lang+' a book heard after the first look is new',await n('#shf .cv i')==1 and await n('#shf .rw .wr')==6)
      await A.click('[data-shb="1"]');await W(500);t=await A.inner_text('#shf');txt.append(t);T(lang+' one book: title, words, keepsake',await E("BKT.n") in t and await n('#shf .kp img')==1,t);T(lang+' both covers loaded',await A.evaluate("()=>[...document.querySelectorAll('#shf .cv img')].map(i=>i.naturalWidth).join()")=='312,640');await A.screenshot(path=f'/tmp/o/s_{lang}2.png')
      await A.click('[data-shr]');await W(500);T(lang+' the tale opens over the shelf',await n('#tal img')==5);await A.click('#tal .x');T(lang+' closed: back at the book',await E("SH.on")==1 and await n('#shf h3')==1)
      await A.click('[data-shr]')
      for i in range(60):
        if not await n('#tal'):break
        await W(240);C=await A.query_selector('[data-tlc]')
        if C:await C.click()
        else:await A.click('#tal .go')
      T(lang+' read to the end: the book again, no second keepsake',await n('#shf h3')==1 and await E("invCount('berk_quill')")==0)
      await A.click('[data-shx]');await W(200);T(lang+' last book on top, not new any more',await A.get_attribute('#shf .tb [data-shr]','data-shr')=='1' and await n('#shf .cv i')==0)
      s=await E("me.shr");T(lang+' kept in the save',await E("(a=>{const s=JSON.parse(JSON.stringify(ser()));return s.shr})()")==s and s>0)
      # everything heard
      await E("(me.tal=31,me.rop=6,me.fin=7,shDraw(),0)");await W(900);T(lang+' all seven open',await n('#shf .rw .wr')==0 and await A.evaluate("()=>[...document.querySelectorAll('#shf .rw img')].every(i=>i.naturalWidth===312)"));txt.append(await A.inner_text('#shf'));await A.screenshot(path=f'/tmp/o/s_{lang}3.png')
      T(lang+' nothing sticks out',await A.evaluate("()=>{const s=document.querySelector('#shf');return s.scrollWidth<=s.clientWidth&&[...s.querySelectorAll('button,h2,p,b')].every(q=>{const r=q.getBoundingClientRect();return r.left>=-1&&r.right<=innerWidth+1&&q.scrollWidth<=q.clientWidth+2})}"))
      if lang=='th':
        for i in range(6):
          await E(f"(SH.sel={i},shDraw(),0)");await W(60);r=await A.evaluate("()=>{const b=document.querySelector('#shf .go').getBoundingClientRect();return b.bottom<innerHeight}")
          if not r:T('the button of book %d is on the screen'%i,False)
        await E("(SH.sel=-1,shDraw(),0)")
        # the scene rests, the world goes on
        r=await A.evaluate("()=>new Promise(d=>{const a=__g.SH.n;let k=0;const f=()=>{if(++k<40)requestAnimationFrame(f);else d(__g.SH.n-a)};f()})");T('the scene is not drawn behind it',r>=35,r)
        await A.keyboard.press('Escape');await W(100);T('Escape closes',await E("SH.on")==0);await W(200);T('drawn again',await E("SH.n")==0)
        # wound
        await E("(me.god=0,shOpen(),0)");await W(200);await E("(me.hp-=20,0)");await W(200);T('a wound closes it',await E("SH.on")==0);await E("(me.god=1,0)")
        # monsters near: no reading
        await E("(shOpen(),me.x=me.tx=3000,me.y=me.ty=3000,mobs.set('zz',{t:0,rx:me.x+100,ry:me.y,x:me.x+100,y:me.y,hp:50,mhp:50}),0)");r=await E("shCalm()");await E("(mobs.delete('zz'),0)");T('not beside a monster',r is False,r)
        await E("(shClose(),sqUI(),0)");await W(200);await A.evaluate("()=>document.querySelector('[data-shelf]').scrollIntoView()");await A.click('[data-shelf]');T('from the story page',await E("SH.on")==1 and await E("dlgKind")=='')
        await A.set_viewport_size({'width':1100,'height':620});await W(400);T('wide: my row and two rows',await n('#shf .rw')==3);await A.screenshot(path='/tmp/o/s_wide.png')
        await A.set_viewport_size({'width':748,'height':360});await W(300);await A.click('[data-shb="0"]');await W(400);await A.screenshot(path='/tmp/o/s_low.png')
      else:T('no Thai left',not(q:=[t for t in txt if re.search('[ก-๙]',t.replace('ทดสอบ',''))]),q[:3])
      await ctx.close()
    T('no cover missing',not miss,miss[:3]);T('no page errors',not e,e[:3]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
