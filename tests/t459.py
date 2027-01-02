# v0.99668 my own books on the shelf: the journal (name and figure on its cover) and the prologue; the view button sits with the system buttons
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
      A=await page(ctx,e,'x',sv('WWWWWWWWWWWW','kn',60,'main',[],1000,30));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout;txt=[]
      await E("(me.tut=9,me.god=1,me.tal=19,0)");await W(300)
      await A.click('#iMenu');await W(300);await A.screenshot(path=f'/tmp/o/k_{lang}0.png');g=await A.evaluate("()=>[...document.querySelectorAll('#menupop .mng')].map(m=>[...m.querySelectorAll('button')].filter(x=>x.offsetParent).map(x=>x.dataset.act))");T(lang+' four buttons or fewer in every group',all(len(x)<=4 for x in g) and g[2]==['map','sq','shelf','ny'] and 'view' in g[4],g)
      T(lang+' no word is cut',await A.evaluate("()=>[...document.querySelectorAll('#menupop button')].filter(x=>x.offsetParent).every(x=>{const s=x.querySelector('span:not(.badge)'),r=s.getBoundingClientRect(),q=x.getBoundingClientRect();return s.scrollWidth<=s.clientWidth+1||getComputedStyle(s).display==='inline'||r.right<=q.right})"))
      await A.click('#menupop [data-act=shelf]');await W(900);txt.append((await A.inner_text('#shf')).replace('WWWWWWWWWWWW',''));await A.screenshot(path=f'/tmp/o/k_{lang}1.png')
      T(lang+' my two books, covers loaded',await A.evaluate("()=>[...document.querySelectorAll('#shf .my img')].map(i=>i.naturalWidth).join()")=='312,312');T(lang+' my figure is on it',await A.evaluate("()=>{const c=document.querySelector('.my canvas');return[...c.getContext('2d').getImageData(0,0,236,262).data].filter((v,i)=>i%4===3&&v>200).length}")>5000)
      T(lang+' a long name stays on the cover',await A.evaluate("()=>{const a=document.querySelector('.my em').getBoundingClientRect(),q=document.querySelector('.my .cv').getBoundingClientRect();return a.left>=q.left&&a.right<=q.right&&a.bottom<=q.bottom&&a.height<22}"));T(lang+' they are not counted',await E("shCount()+'/'+SHB.length")=='3/8')
      await A.click('[data-shm=prl]');await W(400);T(lang+' prologue over the shelf',await A.locator('#prl').count()==1 and await E("SH.on")==1);await A.keyboard.press('Escape');await W(300);T(lang+' Escape closes the prologue only',await A.locator('#prl').count()==0 and await E("SH.on")==1)
      await A.click('[data-shm=jr]');await W(400);T(lang+' the journal opens',await E("dlgKind")=='jr' and await E("SH.on")==0);txt.append((await A.inner_text('#dlg')).replace('WWWWWWWWWWWW',''));await A.screenshot(path=f'/tmp/o/k_{lang}2.png')
      await A.click('#dlg [data-shelf]');await W(400);T(lang+' and back to the shelf',await E("SH.on")==1 and await A.evaluate("()=>document.querySelector('#dlg').hidden"))
      # a monster beside me: the journal still opens
      await E("(me.x=me.tx=400,me.y=me.ty=400,0)");await W(200);await A.click('[data-shm=jr]');await W(300);T(lang+' opens anywhere',await E("dlgKind")=='jr')
      if lang=='en':T('no Thai left',not(q:=[l for t in txt for l in t.split('\n') if re.search('[ก-๙]',l)]),q[:4])
      await ctx.close()
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
