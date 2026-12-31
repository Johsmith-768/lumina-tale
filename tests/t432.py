# v0.99636 Berk's vegetable patch and his tale (38zzd3)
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
      A=await page(ctx,e,'x',sv('ทดสอบ','kn',11,'main',[],1000,30));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout;txt=[]
      await E("(me.tut=9,me.god=1,0)")
      async def go():await E("(closeDlg(),me.x=me.tx=1790,me.y=me.ty=1185,0)");await W(500);await E("(me.npc=NPCS.find(n=>n.k==='berk'),0)");await W(500);txt.append(await A.inner_text('#dlg'))
      async def book(pick=0):
        pics=[]
        for i in range(60):
          if not await A.query_selector('#tal'):return pics
          txt.append(await A.inner_text('#tal .t'));k=await A.evaluate("()=>[...document.querySelectorAll('#tal img')].findIndex(m=>m.classList.contains('on'))")
          if not pics or pics[-1]!=k:
            pics.append(k);await W(700);await A.screenshot(path=f'/tmp/o/b_{lang}{len(pics)}.png')
          C=await A.query_selector_all('[data-tlc]')
          if C:await W(500);await A.screenshot(path=f'/tmp/o/b_{lang}c.png')
          r=await A.evaluate("()=>{const t=document.querySelector('#tal .t').getBoundingClientRect(),p=document.querySelector('#tal p');return[t.bottom<=innerHeight+1,p.scrollWidth<=p.clientWidth+1,p.scrollHeight<=p.clientHeight+1,t.height<innerHeight*.45]}")
          if not all(r):T(lang+' page fits',False,[r,txt[-1]])
          await W(240)
          if C:await C[pick].click()
          else:await A.click('#tal .go')
          await W(20)
      await go();T(lang+' Lv 11: he talks, no tale',await E("dlgKind")=='berk' and not await A.query_selector('[data-bkgo]') and await E("bkPage()")=='')
      await E("(me.lv=12,0)");await go();await A.screenshot(path=f'/tmp/o/b_{lang}0.png');T(lang+' Lv 12: offered, mark over his head',bool(await A.query_selector('[data-bkgo]')) and await E("bkNew()"));T(lang+' his portrait is drawn',await A.evaluate("()=>{const c=document.querySelector('#nwPor');return[...c.getContext('2d').getImageData(0,0,186,186).data].filter((v,i)=>i%4===3&&v>200).length}")>9000)
      await A.click('[data-bkgo]');await W(100);T(lang+' two pictures in the book',await A.evaluate("()=>document.querySelectorAll('#tal img').length")==2)
      await A.click('#tal .x');T(lang+' closed early: nothing given',await E("bkNew()&&invCount('berk_quill')===0"));await go();await A.click('[data-bkgo]')
      T(lang+' pictures 0 1 0',(q:=await book(0 if lang=='th' else 1))==[0,1,0],q);T(lang+' keepsake once and locked, the other tale untouched',await E("[me.tal,invCount('berk_quill'),me.inv.find(x=>x.id==='berk_quill').lk,tlKnown()].join()")=='2,1,1,false')
      await E("(bkEnd(),0)");T(lang+' no second one',await E("invCount('berk_quill')")==1);await go();T(lang+' can be heard again',await A.get_attribute('[data-bkgo]','data-bkgo')=='1' and not await E("bkNew()"));await A.click('[data-bkgo]');await book();T(lang+' again: still one',await E("invCount('berk_quill')")==1)
      await E("(sqUI(),0)");await W(200);R=await A.query_selector('[data-bkgo="2"]');T(lang+' on the story page',bool(R));await R.scroll_into_view_if_needed();await A.screenshot(path=f'/tmp/o/b_{lang}p.png');await R.click();await book();T(lang+' back on the story page',await E("dlgKind")=='sq')
      T(lang+' other tale still works',await E("(taleOpen(()=>{}),document.querySelectorAll('#tal img').length)")==5);await A.click('#tal .x')
      if lang=='en':T('no Thai left',not(q:=[t for t in txt if re.search('[ก-๙]',t)]),q[:3])
      else:
        T('no tree or bush on the patch',await E("deco.filter(d=>d.x>1670&&d.x<1870&&d.y>1075&&d.y<1245).length")==0)
        # the salon's small story: red bark from himself
        await E("(me.lv=60,window.__sd=sqDone,0)");r=await E("(()=>{const s=sqS();s.c=SQN+1;s.s=0;me.sx=2;me.sg=0;return[sqDone(),ssHas('berk'),ssHas('quest')]})()");T('red bark: he is asked too',r==[True,True,True],r)
        await go();T('scene at his own place','วางถ้วยชา' in await A.inner_text('#dB'))
        for i in range(8):
          B=await A.query_selector('#dB [data-ss]')
          if not B or not await B.is_visible():break
          await B.click();await W(60)
        T('got the bark, once',await E("[me.sg&1,ssHas('berk'),ssHas('quest')].join()")=='1,false,false',await E("me.sg"))
        T('saved',await E("ser().tal")==2);await E("(save(true),0)");await A.reload();await W(600);T('kept after a reload',await A.evaluate("()=>JSON.parse(localStorage.getItem('lumina-online-v2')).slots[0].tal")==2)
        a=' '.join(txt);f='/home/claude/src/proj/private/tale1_words.txt';L=open(f).read().split() if os.path.exists(f) else [];T('checked against the private word list',not(q:=[w for w in L if w in a]),q)
      await ctx.close()
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
