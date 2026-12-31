# v0.99627 the tale from the salon's picture book (38zzd2)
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
      A=await page(ctx,e,'x',sv('ทดสอบ','kn',19,'main',[],1000,30));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout
      await E("(me.tut=9,me.god=1,0)")
      async def hair():await E("(closeDlg(),window.__n=NPCS.find(n=>n.k==='hair'),me.x=me.tx=__n.x+40,me.y=me.ty=__n.y+40,openNpc(window.__n),0)".replace('=__n.','=window.__n.'));await W(250)
      txt=[]
      async def dlg(pick=0):
        for i in range(30):
          if await E("dlgKind")!='ss':return
          txt.append(await A.inner_text('#dB'));B=await A.query_selector_all('[data-ss]');await B[min(pick,len(B)-1)].click();await W(30)
      async def book(pick=0,shot=''):
        pics=[];n=0
        for i in range(60):
          if not await A.query_selector('#tal'):return pics,n
          txt.append(await A.inner_text('#tal .t'));k=await A.evaluate("()=>[...document.querySelectorAll('#tal img')].findIndex(m=>m.classList.contains('on'))")
          C=await A.query_selector_all('[data-tlc]')
          if k not in pics or C:
            pics.append(k) if k not in pics else 0
            if shot:await W(700);await A.screenshot(path=f'/tmp/o/w_{lang}{len(pics)}{"c" if C else ""}.png')
          r=await A.evaluate("()=>{const t=document.querySelector('#tal .t').getBoundingClientRect(),p=document.querySelector('#tal p');return[t.bottom<=innerHeight+1,p.scrollWidth<=p.clientWidth+1,[...document.querySelectorAll('#tal .b button')].every(b=>b.getBoundingClientRect().height>=44&&b.scrollWidth<=b.clientWidth+1)]}")
          if not all(r):T(lang+' page fits',False,[r,txt[-1]])
          n+=1;await W(240)
          if C:await C[min(pick,len(C)-1)].click()
          else:await A.touchscreen.tap(180,300) if i%2 else await A.click('#tal .go')
          await W(20)
        return pics,n
      if lang=='th':
        await hair();T('level 19: nothing',not await A.query_selector('[data-tlgo]') and not await E("tlNew()") and await E("tlPage()")=='')
      await E("(me.lv=20,0)");await hair();T(lang+' level 20: offered, salon still works',bool(await A.query_selector('[data-tlgo]')) and bool(await A.query_selector('[data-hok]')));await A.screenshot(path=f'/tmp/o/w_{lang}0.png')
      await A.click('[data-tlgo]');await W(100);T(lang+' her window first',await E("dlgKind")=='ss');await dlg(1 if lang=='en' else 0);T(lang+' then the book',bool(await A.query_selector('#tal')) and await E("$('#dlg').hidden"))
      if lang=='th':
        await A.click('#tal .x');T('closed early: no keepsake, still offered',not await A.query_selector('#tal') and await E("tlNew()&&!me.inv.some(x=>x.id==='tale_thread')"));await hair();await A.click('[data-tlgo]');await dlg()
        x0=await E("me.tx");await A.touchscreen.tap(60,300);await W(80);T('a tap on the page does not walk',await E("me.tx")==x0)
      pics,n=await book(1 if lang=='th' else 0,'1');T(lang+' all five pictures in order',pics==[0,1,2,3,4],pics)
      T(lang+' Lumi came',await E("dlgKind")=='ss');await dlg();T(lang+' keepsake, once, locked',await E("[me.tal,me.inv.filter(x=>x.id==='tale_thread').length,me.inv.find(x=>x.id==='tale_thread').lk].join()")=='1,1,1')
      T(lang+' window closed',await E("$('#dlg').hidden"));await hair();T(lang+' not offered again',not await A.query_selector('[data-tlgo]'))
      await E("(tlEnd(),0)");T(lang+' no second one',await E("me.inv.filter(x=>x.id==='tale_thread').length")==1)
      await E("(sqUI(),0)");await W(200);R=await A.query_selector('[data-tlgo="2"]');T(lang+' on the story page',bool(R));await R.scroll_into_view_if_needed();await A.screenshot(path=f'/tmp/o/w_{lang}p.png');await R.click();await book(2);T(lang+' read again: back on the story page',await E("dlgKind")=='sq')
      if lang=='en':
        q=[t for t in txt if re.search('[ก-๙]',t)];T('no Thai left',not q,q[:3])
      else:
        a=' '.join(txt);T('three answers at the door seen',all(k in a for k in('เคาะแล้วถาม','เปิดประตู','นั่งรอหน้าประตู','ฉันชอบนะ','ฆ่าเวลา')))
        f='/home/claude/src/proj/private/tale1_words.txt';L=open(f).read().split() if os.path.exists(f) else [];T('checked against the private word list',not [w for w in L if w in a])
        T('saved',await E("ser().tal")==1);await E("(save(true),0)");await A.reload();await W(600);T('kept after a reload',await A.evaluate("()=>JSON.parse(localStorage.getItem('lumina-online-v2')).slots[0].tal")==1)
      await ctx.close()
    ctx=await b.new_context(viewport={'width':740,'height':360},locale='th-TH');A=await page(ctx,e,'x',sv('t','kn',30,'main',[],1000,30));await A.evaluate("()=>{__g.me.tut=9;__g.taleOpen(()=>{})}");await A.wait_for_timeout(900);r=await A.evaluate("()=>{const t=document.querySelector('#tal .t').getBoundingClientRect();return[t.bottom,innerHeight,t.top]}");T('phone on its side: words on the screen',r[0]<=r[1]+1 and r[2]>60,r);await A.keyboard.press('Escape');T('Esc closes',not await A.query_selector('#tal'))
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
