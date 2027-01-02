# v0.99643 the guard post (38zzd6): three wolves by the south way of the forest, their round, sounds, the rock nobody stands in, the tale, and the saved bits of me.tal
import sys,re,os,math;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);e=[]
    for lang,vw in(('th',(360,748)),('en',(320,568))):
      ctx=await b.new_context(viewport={'width':vw[0],'height':vw[1]},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH');await ctx.add_init_script(f"localStorage.setItem('lumina-lang','{lang}')")
      A=await page(ctx,e,'x',sv('ทดสอบ','kn',13,'main',[],1000,30));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);W=A.wait_for_timeout;txt=[]
      await E("(me.tut=9,me.god=1,setMap('forest'),window.__nm=setInterval(()=>mobs.clear(),60),me.x=me.tx=1400,me.y=me.ty=2150,cam.x=1400,cam.y=2150,0)");await W(9000)
      T(lang+' pictures made ahead, one by one',await E("WFI>=WFB.length&&WFB.length>25"),await E("[WFI,WFB.length].join()"))
      T(lang+' the ground is free',await E("deco.filter(d=>SCART[propKind(d.k)]&&dist(d.x,d.y,1400,1640)<110).length")==0)
      if lang=='th':
        T('sound file loaded',await E("!!WFA.buf"),await E("[WFA.bad,AU.ctx&&AU.ctx.state].join()"));T('new monsters keep away',await E("(()=>{for(let i=0;i<900;i++){const q=pickSpawn(0);if(dist(q.x,q.y,1400,1650)<229)return 0}return 1})()")==1)
      await E("(me.x=me.tx=1400,me.y=me.ty=1725,cam.x=1400,cam.y=1640,WF.last=-1e9,0)");seen=set();n0=await E("WFA.n")
      for i in range(60):
        r=await E("[WF.m,WF.b&&WF.b[0]].join('|')")
        if r.startswith('2') :
          s=r.split('|')[1]
          if s and s not in seen:seen.add(s);await W(350);await A.screenshot(path=f'/tmp/o/w_{lang}{len(seen)}.png')
        if seen and r[0]!='2':break
        await W(170)
      T(lang+' the round: call, boast, moan, fall',len(seen)==4,seen);txt+=list(seen)
      if lang=='th':T('five sounds in the round',await E("WFA.n")-n0>=5,await E("WFA.n")-n0)
      await W(1500);T(lang+' no second round at once',await E("WF.m")!=2)
      q=await E("WFQ.flat().map(x=>x[1]).concat(WLF.n).join(' ')");txt.append(q)
      await E("(WF.nx=0,0)");await W(500);await A.screenshot(path=f'/tmp/o/w_{lang}5.png');T(lang+' they quarrel',await E("WF.m")==1)
      if lang=='th':
        # walk across the rock from the north and from the west
        for sx,sy,tx,ty in((1395,1500,1400,1760),(1200,1606,1600,1610)):
          await E(f"(me.at=0,me.x={sx},me.y={sy},me.tx={tx},me.ty={ty},0)");inside=0
          for i in range(60):
            inside+=await E("((me.x-1400)/132)**2+((me.y-1608)/26)**2<.7?1:0");await W(60)
            if i==8 and sx==1395:await A.screenshot(path='/tmp/o/w_behind.png')
          T(f'round the rock {sx}',inside<=2 and await E(f"dist(me.x,me.y,{tx},{ty})")<30,[inside,await E("[me.x,me.y].join()")])
      async def go():await E("(closeDlg(),me.x=me.tx=1400,me.y=me.ty=1735,0)");await W(500);await E("(me.npc=WLF,0)");await W(700);txt.append(await A.inner_text('#dlg'))
      async def book(pick):
        pics=[];lines=[];names=set()
        for i in range(120):
          if not await A.query_selector('#tal'):return pics,names,lines
          t=await A.inner_text('#tal .t');txt.append(t);lines.append(t);q=await A.query_selector('#tal .t small');names.add((await q.inner_text()) if q else '');k=await A.evaluate("()=>[...document.querySelectorAll('#tal img')].findIndex(m=>m.classList.contains('on'))")
          C=await A.query_selector_all('[data-tlc]')
          if not pics or pics[-1]!=k:pics.append(k);await W(650);await A.screenshot(path=f'/tmp/o/wt_{lang}{len(pics)}.png')
          if len(C)==3:await W(300);await A.screenshot(path=f'/tmp/o/wt_{lang}c.png')
          r=await A.evaluate("()=>{const t=document.querySelector('#tal .t').getBoundingClientRect(),p=document.querySelector('#tal p');return[t.bottom<=innerHeight+1,p.scrollWidth<=p.clientWidth+1,p.scrollHeight<=p.clientHeight+1,t.height<innerHeight*.58,[...document.querySelectorAll('#tal .b button')].every(b=>b.scrollWidth<=b.clientWidth+1)]}")
          if not all(r):T(lang+' page fits',False,[r,t])
          await W(235)
          if C:await C[min(pick,len(C)-1)].click()
          else:await A.click('#tal .go')
          await W(15)
      await go();T(lang+' Lv 13: only barking',await E("dlgKind")=='wolf' and not await A.query_selector('[data-wfgo]') and await E("wfPage()")=='')
      await E("(me.lv=14,0)");await go();await A.screenshot(path=f'/tmp/o/w_{lang}0.png');T(lang+' Lv 14: offered',bool(await A.query_selector('[data-wfgo="1"]')));T(lang+' portrait',await A.evaluate("()=>{const c=document.querySelector('#nwPor');return new Set(new Uint32Array(c.getContext('2d').getImageData(0,0,186,186).data.buffer)).size}")>800)
      await A.click('[data-wfgo]');await W(700);T(lang+' nine pictures, the first four fetched at once',await A.evaluate("()=>[...document.querySelectorAll('#tal img')].map(i=>i.src?i.naturalWidth:0).join()")=='720,720,720,720,0,0,0,0,0');T(lang+' a reader is safe',await E("s3Safe()"))
      await A.click('#tal .x');T(lang+' closed early: nothing',await E("wfNew()&&invCount('wolf_badge')===0"));await go();await A.click('[data-wfgo]');P,N,L0=await book(0)
      T(lang+' pictures in order',P==[0,1,2,3,4,5,6,1,7,8],P);T(lang+' five names and the teller',len(N)==6,N);T(lang+' keepsake once, locked',await E("[me.tal,invCount('wolf_badge'),me.inv.find(x=>x.id==='wolf_badge').lk,suqKnown()].join()")=='8,1,1,false')
      await E("(achCheck(),0)");T(lang+' title',await E("!!me.ach.wolf4"));R=[L0]
      for k in(1,2):
        await E("(closeDlg(),sqUI(),0)");await W(300);txt.append(await A.inner_text('#dlg'));await A.click('[data-wfgo="3"]');P,N,L=await book(k);R.append(L);T(f'{lang} again, answer {k+1}',P==[0,1,2,3,4,5,6,1,7,8] and await E("invCount('wolf_badge')")==1,P)
      if lang=='th':
        J=await E("(()=>{const o=[];const go=(q,p)=>{for(const b of q){if(b.p!=null){p=b.p;continue}if(b.c){let z=p;for(const c of b.c)z=go(c[1],p);p=z;continue}o.push([p,b[1]])}return p};go(WFTL.S,0);return o})()")
        at=lambda s:{p for p,l in J if s in l};T('no joke before its line',at('แล้วรวมกันยังไง')=={0} and at('กลิ้งลงเนินสองรอบ')=={1} and at('คุณยายคนหนึ่งเดิน')=={1} and at('คือ โฮ่ง')=={2} and at('แก้มตุ่ย')=={3} and at('ฝาหม้อขึ้นมา')=={4} and at('ตัวเท่ากระต่าย')=={5} and at('เท่าต้นไม้')=={6} and at('ทะเลาะกันอยู่ใต้')=={1} and at('ตุ๊บ!!!')=={7} and at('คาบป้าย')=={8},J)
      T(lang+' answers change the scenes, not the end',len({tuple(x) for x in R})==3 and len({x[-1] for x in R})==1)
      await go();T(lang+' may be read again there',bool(await A.query_selector('[data-wfgo="2"]')))
      if lang=='en':T('no Thai left',not(q:=[t for t in txt if re.search('[ก-๙]',t)]),q[:3])
      else:
        T('the picture of the badge',await E("typeof MATI.wolf_badge")=='function');T('saved tales survive the save check',await E("(()=>{const s=ser();s.tal=15;const o=JSON.parse(JSON.stringify(s));fixSave(o);return o.tal})()")==15 if await E("typeof fixSave")=='function' else True)
        await E("(save(true),0)");await A.reload();await W(600);await A.click('#sxTitle');await A.click('#bEnter');await A.click('[data-sx=lcode]');await A.fill('#lbCode','main');await A.click('[data-sx=lcodego]');await W(1500);T('known after coming back',await E("me.tal")==8 and await E("wfKnown()"),await E("me&&me.tal"))
        a=' '.join(txt);f='/home/claude/src/proj/private/tale1_words.txt';L=open(f).read().split() if os.path.exists(f) else [];T('checked against the private word list',not(q:=[w for w in L if w in a.replace('อาหาร','')]),q)
      await ctx.close()
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
