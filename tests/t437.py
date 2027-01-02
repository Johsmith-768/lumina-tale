# v0.99642 the broker and the twelve soups (38zzd5): new look, offered in the market window, answers with several lines, names of speakers
import sys,re,os;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    for lang,vw in(('th',(360,748)),('en',(320,568))):
      ctx=await b.new_context(viewport={'width':vw[0],'height':vw[1]},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script(f"localStorage.setItem('lumina-lang','{lang}')")
      A=await page(ctx,e,'x',sv('ทดสอบ','kn',11,'main',[],1000,30));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout;txt=[]
      await E("(me.tut=9,me.god=1,0)")
      async def go():await E("(closeDlg(),me.x=me.tx=NPC.find(n=>n.k==='mkt').x,me.y=me.ty=NPC.find(n=>n.k==='mkt').y+45,0)");await W(400);await E("(me.npc=NPCS.find(n=>n.k==='mkt'),0)");await W(600);txt.append(await A.inner_text('#dlg'))
      async def book(pick):
        pics=[];n=0;names=set();lines=[]
        for i in range(120):
          if not await A.query_selector('#tal'):return pics,names,lines
          t=await A.inner_text('#tal .t');txt.append(t);lines.append(t);q=await A.query_selector('#tal .t small');names.add((await q.inner_text()) if q else '');k=await A.evaluate("()=>[...document.querySelectorAll('#tal img')].findIndex(m=>m.classList.contains('on'))")
          C=await A.query_selector_all('[data-tlc]')
          if not pics or pics[-1]!=k:pics.append(k);await W(650);await A.screenshot(path=f'/tmp/o/s_{lang}{len(pics)}.png')
          if len(C)==3:await W(300);await A.screenshot(path=f'/tmp/o/s_{lang}c.png')
          r=await A.evaluate("()=>{const t=document.querySelector('#tal .t').getBoundingClientRect(),p=document.querySelector('#tal p');return[t.bottom<=innerHeight+1,p.scrollWidth<=p.clientWidth+1,p.scrollHeight<=p.clientHeight+1,t.height<innerHeight*.58,[...document.querySelectorAll('#tal .b button')].every(b=>b.scrollWidth<=b.clientWidth+1)]}")
          if not all(r):T(lang+' page fits',False,[r,t])
          await W(235)
          if C:await C[min(pick,len(C)-1)].click()
          else:await A.click('#tal .go')
          await W(15)
      await go();T(lang+' Lv 11: the market only',await E("dlgKind")=='mkt' and not await A.query_selector('[data-suqgo],[data-spgo]') and await E("suqPage()")=='')
      await E("(me.lv=12,0)");await go();await A.screenshot(path=f'/tmp/o/s_{lang}0.png');T(lang+' Lv 12: offered',bool(await A.query_selector('[data-spgo]')) and await E("suqNew()"))
      T(lang+' his portrait is drawn',await A.evaluate("()=>{const c=document.querySelector('#nwPor');return[...c.getContext('2d').getImageData(0,0,186,186).data].filter((v,i)=>i%4===3&&v>200).length}")>9000)
      await A.click('[data-spgo]');await W(700);T(lang+' four pictures, all loaded',await A.evaluate("()=>[...document.querySelectorAll('#tal img')].map(i=>i.naturalWidth).join()")=='720,720,720,720,0,0,0')
      await A.click('#tal .x');T(lang+' closed early: nothing given',await E("suqNew()&&invCount('soup_spoon')===0"));await go();await A.click('[data-spgo]')
      P,N,L0=await book(0);T(lang+' pictures in order',P==[0,1,2,3,4,5,1,6],P);T(lang+' three names and the teller',len(N)==4,N)
      T(lang+' keepsake once, locked, the other tales untouched',await E("[me.tal,invCount('soup_spoon'),me.inv.find(x=>x.id==='soup_spoon').lk,tlKnown(),bkKnown()].join()")=='4,1,1,false,false')
      await E("(achCheck(),0)");T(lang+' title',await E("!!me.ach.soup12"))
      await go();T(lang+' market window is clean again',not await A.query_selector('[data-spgo]') and await E("dlgKind")=='mkt')
      R=[L0]
      for k in(1,2):
        await E("(closeDlg(),sqUI(),0)");await W(300);txt.append(await A.inner_text('#dlg'));await A.click('[data-spgo="2"]');P,N,L=await book(k);R.append(L);T(f'{lang} again from the story page, answer {k+1}',P==[0,1,2,3,4,5,1,6] and await E("dlgKind")!='' and await E("invCount('soup_spoon')")==1,P)
      T(lang+' three answers, three scenes, same end',len({tuple(x) for x in R})==3 and len({x[-1] for x in R})==1,[len(x) for x in R])
      T(lang+' the other tales still work',await E("(closeDlg(),taleOpen(()=>{},BKT),document.querySelectorAll('#tal img').length)")==5);await W(250);await A.click('#tal .x')
      if lang=='en':T('no Thai left',not(q:=[t for t in txt if re.search('[ก-๙]',t)]),q[:3])
      else:
        T('he speaks like a man, no old line left',not await E("NPCL.mkt.some(s=>/ฉัน/.test(s))"))
        T('saved',await E("ser().tal")==4);await E("(save(true),0)");await A.reload();await W(600);T('kept after a reload',await A.evaluate("()=>JSON.parse(localStorage.getItem('lumina-online-v2')).slots[0].tal")==4)
        a=' '.join(txt).replace('อาหาร','');f='/home/claude/src/proj/private/tale1_words.txt';L=open(f).read().split() if os.path.exists(f) else [];T('checked against the private word list',not(q:=[w for w in L if w in a]),q)
      await ctx.close()
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
