# v0.99666 the legend of the bread: names by trade, offered from Lv 10 by the girl of the bread shop, 13 pictures with their lines, keepsake once, shelf, the boy's new line
import sys,re;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
AT={1:'นาฬิกาปลุก',2:'ลือกันทั้งเมือง',3:'ร้านก็ไม่เปิด',4:'เตาระเบิด',5:'นอนตื่นสาย',6:'กำเหรียญ',7:'ใส่ตอนไหน',8:'จอมมาร',9:'ไม่เหลือแม้แต่เศษ',10:'อันดับสองสิครับ',11:'มองซ้าย',12:'วางเหรียญ',13:'หายดีแล้ว'}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    for lang,vw in(('th',(360,748)),('en',(320,568))):
      ctx=await b.new_context(viewport={'width':vw[0],'height':vw[1]},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script(f"localStorage.setItem('lumina-lang','{lang}')")
      A=await page(ctx,e,'x',sv('ทดสอบ','kn',9,'main',[],1000,30));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout;txt=[]
      await E("(me.tut=9,me.god=1,0)")
      async def go(k):await E(f"(brdClose&&BMU.on&&brdClose(),closeDlg(),me.x=me.tx=NPC.find(n=>n.k==='{k}').x,me.y=me.ty=NPC.find(n=>n.k==='{k}').y+50,0)");await W(300);await E(f"(openNpc(NPC.find(n=>n.k==='{k}')),0)");await W(500)
      async def book(pick):
        P=[];L=[];N=set()
        for i in range(90):
          if not await A.query_selector('#tal'):break
          t=await A.inner_text('#tal .t p span');q=await A.query_selector('#tal .t small');N.add(await q.inner_text() if q else '');k=await A.evaluate("()=>[...document.querySelectorAll('#tal img')].findIndex(m=>m.classList.contains('on'))");L.append((k+1,t));txt.append(await A.inner_text('#tal .t'))
          if not P or P[-1]!=k+1:
            P.append(k+1);await W(600);w=await A.evaluate("()=>document.querySelector('#tal img.on').naturalWidth");w==720 or T(f'{lang} picture {k+1} loaded',0,w);await A.screenshot(path=f'/tmp/o/b_{lang}{k+1}.png')
          r=await A.evaluate("()=>{const t=document.querySelector('#tal .t').getBoundingClientRect(),p=document.querySelector('#tal p');return[t.bottom<=innerHeight+1,p.scrollWidth<=p.clientWidth+1,p.scrollHeight<=p.clientHeight+1,t.height<innerHeight*.58,[...document.querySelectorAll('#tal .b button')].every(b=>b.scrollWidth<=b.clientWidth+1)]}")
          if not all(r):T(lang+' page fits',False,[r,t])
          await W(235);C=await A.query_selector_all('[data-tlc]')
          await (C[pick] if C else await A.query_selector('#tal .go')).click();await W(15)
        return P,L,N
      if lang=='th':T('names by trade',await E("[BKD.n,BKG.n,SUQC].join()")=='คนอบขนมปัง,คนขายขนม,คนขายขนม')
      await go('bkg');T(lang+' Lv 9: she opens the menu, nothing offered',await E("BMU.on")and await E("brtPage()")=='');await W(200)
      await E("(me.lv=10,0)");await go('bkg');T(lang+' Lv 10: she offers the story',bool(await A.query_selector('[data-brtgo]')) and not await E("!!BMU.on"));txt.append(await A.inner_text('#dlg'));await A.screenshot(path=f'/tmp/o/b_{lang}a.png')
      await A.click('#dlg [data-brd]');await W(600);T(lang+' the menu is one button away',await E("!!BMU.on"));await go('bkd');T(lang+' he has it in his window too',bool(await A.query_selector('[data-brtgo]')))
      await A.click('[data-brtgo]');await W(500);await A.click('#tal .x');T(lang+' closed early: nothing given',await E("brtNew()&&invCount('bread_devil')===0"))
      await go('bkg');await A.click('[data-brtgo]');P,L,N=await book(0);T(lang+' 13 pictures in order',P==list(range(1,14)),P);T(lang+' speakers',len(N)==9,N)
      if lang=='th':
        for k,w in AT.items():a=[q for q,t in L if w in t];T(f'picture {k} with its line',a[:1]==[k],a)
        T('the demon waits for its line',all(q!=8 for q,t in L if 'ก้อนแรก' in t))
      T(lang+' keepsake once, locked; others untouched',await E("[me.tal,invCount('bread_devil'),me.inv.find(x=>x.id==='bread_devil').lk].join()")=='16,1,1');T(lang+' she hands it over',await E("dlgKind")=='inn' and bool(await A.query_selector('#dlg [data-brd]')));await W(300);txt.append(await A.inner_text('#dlg'));await A.screenshot(path=f'/tmp/o/b_{lang}z.png')
      await E("(achCheck(),0)");T(lang+' title',await E("!!me.ach.bread13"))
      await go('bkg');T(lang+' afterwards a tap is the menu again',await E("!!BMU.on"))
      await go('fkB');t=await A.inner_text('#dlg');txt.append(t);T(lang+' the boy brags',('อันดับหนึ่ง' if lang=='th' else 'best in the whole world') in t or await E("fokNight()"),t[:80])
      await E("(closeDlg(),me.x=me.tx=1600,me.y=me.ty=1720,0)");await W(400);await E("(shOpen(),0)");await W(500);await A.screenshot(path=f'/tmp/o/b_{lang}s.png');T(lang+' on the shelf',await E("SHB.length===7&&SHB[6].ok()"));await A.click('[data-shb="6"]');await W(700);await A.screenshot(path=f'/tmp/o/b_{lang}o.png');txt.append(await A.inner_text('#shf'));await A.click('[data-shr]');P,L,N=await book(2);T(lang+' read again from the shelf',P==list(range(1,14)) and await E("invCount('bread_devil')")==1,[P,await E("invCount('bread_devil')")]);await E("(shClose(),0)")
      if lang=='en':T('no Thai left',not(q:=[t for t in txt if re.search('[ก-๙]',t)]),q[:4])
      else:
        await E("(save(true),0)");await A.reload();await W(600);T('kept after a reload',await A.evaluate("()=>JSON.parse(localStorage.getItem('lumina-online-v2')).slots[0].tal")==16)
        T('a save whose mark was lost gets it back from the keepsake',await A.evaluate("()=>{const s=JSON.parse(localStorage.getItem('lumina-online-v2')).slots[0];return s.inv.some(x=>x.id==='bread_devil')}"))
      await ctx.close()
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
