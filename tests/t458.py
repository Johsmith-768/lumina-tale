# v0.99667 menu: cards + achievements = one collection window with two tabs; backup and full screen on top of the settings
import sys,re;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    for lang,vw in(('th',(360,780)),('en',(320,568))):
      ctx=await b.new_context(viewport={'width':vw[0],'height':vw[1]},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script(f"localStorage.setItem('lumina-lang','{lang}')")
      A=await page(ctx,e,'x',sv('ทดสอบ','kn',60,'main',[],1000,30));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout;txt=[]
      await E("(me.tut=9,me.god=1,mlkKey='',me.cdx=['c_golem'],me.ach={k100:1},0)");await W(300)
      async def menu():
        await E("(closeDlg(),closeMenu(),0)");await W(100);await A.click('#iMenu');await W(300)
      await menu();txt.append(await A.inner_text('#menupop'));await A.screenshot(path=f'/tmp/o/m_{lang}0.png')
      a=await A.evaluate("()=>[...document.querySelectorAll('#menupop [data-act]')].filter(x=>x.offsetParent).map(x=>x.dataset.act)");T(lang+' one book, no single buttons',a.count('col')==1 and not {'album','ach','bak','fs','jr','prl'}&set(a),a)
      T(lang+' no label cut',await A.evaluate("()=>[...document.querySelectorAll('#menupop button')].filter(x=>x.offsetParent).every(x=>{const s=[...x.children].filter(c=>c.matches('i,span:not(.badge)')).reduce((a,c)=>a+c.getBoundingClientRect().width,0);return s<=x.getBoundingClientRect().width-4})"))
      await A.click('#menupop [data-act=col]');await W(500);T(lang+' opens with the cards',await E("dlgKind")=='album' and await A.locator('[data-colt]').count()==2);txt.append(await A.inner_text('#dlg'));await A.screenshot(path=f'/tmp/o/m_{lang}1.png')
      await A.click('[data-colt=ach]');await W(300);T(lang+' other tab',await E("dlgKind")=='ach' and await A.locator('[data-colt].on').get_attribute('data-colt')=='ach');txt.append(await A.inner_text('#dlg'));await A.screenshot(path=f'/tmp/o/m_{lang}2.png')
      await A.click('[data-waf=got]');await W(200);T(lang+' filter keeps the tabs',await A.locator('[data-colt]').count()==2 and await A.locator('[data-ttl=k100]').count()==1);await A.click('[data-ttl=k100]');await W(200);T(lang+' title chosen',await E("me.ttl")=='k100')
      await menu();await A.click('#menupop [data-act=col]');await W(300);T(lang+' comes back where it was left',await E("dlgKind")=='ach');await A.click('[data-colt=album]');await W(300);await A.click('[data-alt=field]');await W(200);T(lang+' a page of cards keeps the tabs',await A.locator('[data-colt]').count()==2)
      n=await A.evaluate("()=>[...document.querySelectorAll('[data-colt] small')].map(x=>x.textContent).join()");T(lang+' counts',re.fullmatch(r'1/\d+,[12]/\d+',n),n)
      await menu();await A.click('#menupop [data-act=sound]');await W(400);txt.append(await A.inner_text('#dlg'));await A.screenshot(path=f'/tmp/o/m_{lang}3.png');T(lang+' never backed up: red',await A.locator('.sttp .late').count()==1)
      for k in('gfx','snd','etc','play'):
        await A.click(f'[data-wst={k}]');await W(150);v=await A.evaluate("()=>{const r=document.querySelector('[data-sttp=bak]').getBoundingClientRect(),d=document.querySelector('#dlg').getBoundingClientRect();return r.top-d.top<140&&r.height>=44}");T(f'{lang} backup on top: {k}',v)
      await A.click('[data-sttp=bak]');await W(300);T(lang+' backup opens',await A.locator('#bakUI').count()==1 and await A.evaluate("()=>document.querySelector('#dlg').hidden"));await A.evaluate("()=>localStorage.setItem('lumina-bak',Date.now()-3600e3*5)");await A.click('#bakUI [data-bk=x]')
      await E("(soundUI(),0)");await W(200);t=await A.inner_text('.sttp');txt.append(t);T(lang+' fresh backup: calm',await A.locator('.sttp .late').count()==0 and '5' in t,t)
      await A.click('[data-sttp=fs]');await W(500);f=await A.evaluate("()=>!!document.fullscreenElement");t=await A.inner_text('.sttp');T(lang+' full screen and its label',f and ('ออกเต็มจอ' if lang=='th' else 'Exit') in t,[f,t]);await A.click('[data-sttp=fs]');await W(400);T(lang+' and back',not await A.evaluate("()=>!!document.fullscreenElement"))
      # young characters
      await E("(closeDlg(),me.lv=7,mlkKey='',0)");await W(1200);await menu();await A.click('#menupop [data-act=col]');await W(300);T(lang+' Lv 7: achievements only, no empty tab',await E("dlgKind")=='ach' and await A.locator('[data-colt]').count()==0)
      await E("(closeDlg(),me.lv=3,mlkKey='',0)");await W(1200);await menu();T(lang+' Lv 3: no book yet',not await A.locator('#menupop [data-act=col]').is_visible())
      if lang=='en':T('no Thai left',not(q:=[l for t in txt for l in t.split('\n') if re.search('[ก-๙]',l) and 'ทดสอบ' not in l and l!='ไทย' and 'ภาษา' not in l]),q[:4])
      await ctx.close()
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
