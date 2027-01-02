# v0.99678 the letter without a name: offered from Lv 15 by the letter carrier, 12 pictures with their lines, keepsake once, shelf, his new lines
import sys,re;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
AT={1:'กฎสองข้อ',2:'ก้นกระเป๋ามีจดหมาย',3:'มีเงินไหม',4:'เก็บใส่ลิ้นชัก',5:'ฝนก็เทลงมา',6:'กาวหลุด',7:'ซองนิ่ม แปลว่า',8:'ฝนเข้าตา',9:'ปิดไม่ลง',10:'เคาะประตู',11:'ไม่เขียนชื่อ',12:'ก็ออกวิ่ง'}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    for lang,vw in(('th',(360,748)),('en',(320,568))):
      ctx=await b.new_context(viewport={'width':vw[0],'height':vw[1]},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script(f"localStorage.setItem('lumina-lang','{lang}')")
      A=await page(ctx,e,'x',sv('ทดสอบ','kn',14,'main',[],1000,30));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout;txt=[]
      await E("(me.tut=9,me.god=1,0)")
      async def go(k):await E(f"(brdClose&&BMU.on&&brdClose(),closeDlg(),me.x=me.tx=NPC.find(n=>n.k==='{k}').x,me.y=me.ty=NPC.find(n=>n.k==='{k}').y+50,0)");await W(300);await E(f"(openNpc(NPC.find(n=>n.k==='{k}')),0)");await W(500)
      async def book(pick):
        P=[];L=[];N=set()
        for i in range(90):
          if not await A.query_selector('#tal'):break
          t=await A.inner_text('#tal .t p span');q=await A.query_selector('#tal .t small');N.add(await q.inner_text() if q else '');k=await A.evaluate("()=>[...document.querySelectorAll('#tal img')].findIndex(m=>m.classList.contains('on'))");L.append((k+1,t));txt.append(await A.inner_text('#tal .t'))
          if not P or P[-1]!=k+1:
            P.append(k+1);await W(600);w=await A.evaluate("()=>document.querySelector('#tal img.on').naturalWidth");w==720 or T(f'{lang} picture {k+1} loaded',0,w);await A.screenshot(path=f'/tmp/o/l_{lang}{k+1}.png')
          r=await A.evaluate("()=>{const t=document.querySelector('#tal .t').getBoundingClientRect(),p=document.querySelector('#tal p');return[t.bottom<=innerHeight+1,p.scrollWidth<=p.clientWidth+1,p.scrollHeight<=p.clientHeight+1,t.height<innerHeight*.58,[...document.querySelectorAll('#tal .b button')].every(b=>b.scrollWidth<=b.clientWidth+1)]}")
          if not all(r):T(lang+' page fits',False,[r,t])
          await W(235);C=await A.query_selector_all('[data-tlc]')
          await (C[min(pick,len(C)-1)] if C else await A.query_selector('#tal .go')).click();await W(15)
        return P,L,N
      await E("(me.lv=14,0)");await go('fkM');T(lang+' Lv 14: nothing offered',not await A.query_selector('[data-ltrgo]') and await E("ltrPage()")=='')
      await E("(me.lv=15,0)");await go('fkM');T(lang+' Lv 15: he offers the story',bool(await A.query_selector('#dlg [data-ltrgo]')));txt.append(await A.inner_text('#dlg'));await A.screenshot(path=f'/tmp/o/l_{lang}a.png')
      await A.click('[data-fkq]');await W(300);T(lang+' still there when you talk on',bool(await A.query_selector('#dlg [data-ltrgo]')))
      await A.click('[data-ltrgo]');await W(500);await A.click('#tal .x');T(lang+' closed early: nothing given',await E("ltrNew()&&invCount('cock_stamp')===0"))
      await go('fkM');await A.click('[data-ltrgo]');P,L,N=await book(0);T(lang+' 12 pictures in order',P==list(range(1,13)),P);T(lang+' speakers',len(N)==10,N)
      if lang=='th':
        for k,w in AT.items():a=[q for q,t in L if w in t];T(f'picture {k} with its line',a[:1]==[k],a)
        T('the answer waits for its picture',all(q==7 for q,t in L if 'ถือกระเป๋าใบนี้”' in t))
      T(lang+' keepsake once, locked; others untouched',await E("[me.tal,invCount('cock_stamp'),me.inv.find(x=>x.id==='cock_stamp').lk].join()")=='32,1,1');T(lang+' he hands it over',(await E("dlgKind"))=='folk' and await A.is_visible('#dlg'),await E("[dlgKind,$('#dlg').hidden]"));await W(300);txt.append(await A.inner_text('#dlg'));await A.screenshot(path=f'/tmp/o/l_{lang}z.png')
      await E("(achCheck(),0)");T(lang+' title',await E("!!me.ach.letter12"))
      r=await E("[ltrL(FOKQ.M.d)[1]===LTRD||ltrL(FOKQ.M.d)[1]===LTRN1,ltrL(FOKQ.M.d).length===3,ltrL(FOKQ.M.n).length===2]");T(lang+' his lines changed',all(r),r)
      for i in(0,1,2):await E(f"(folkUI(FOKP.M.o,{i}),0)");await W(200);txt.append(await A.inner_text('#dlg'))
      T(lang+' afterwards nothing is offered',not await A.query_selector('#dlg [data-ltrgo]') and not await E("ltrNew()"))
      await E("(closeDlg(),me.x=me.tx=1600,me.y=me.ty=1720,0)");await W(400);await E("(shOpen(),0)");await W(500);await A.screenshot(path=f'/tmp/o/l_{lang}s.png');T(lang+' on the shelf',await E("SHB.length===8&&SHB[7].ok()"));await A.click('[data-shb="7"]');await W(700);await A.screenshot(path=f'/tmp/o/l_{lang}o.png');txt.append(await A.inner_text('#shf'));await A.click('[data-shr]');P,L,N=await book(2);T(lang+' read again from the shelf',P==list(range(1,13)) and await E("invCount('cock_stamp')")==1,[P,await E("invCount('cock_stamp')")]);await E("(shClose(),0)")
      if lang=='en':T('no Thai left',not(q:=[t for t in txt if re.search('[ก-๙]',t)]),q[:4])
      else:
        await E("(save(true),0)");await A.reload();await W(600);T('kept after a reload',await A.evaluate("()=>JSON.parse(localStorage.getItem('lumina-online-v2')).slots[0].tal")==32)
        T('a save whose mark was lost gets it back from the keepsake',await A.evaluate("()=>{const s=JSON.parse(localStorage.getItem('lumina-online-v2')).slots[0];return s.inv.some(x=>x.id==='cock_stamp')}"))
      await ctx.close()
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
