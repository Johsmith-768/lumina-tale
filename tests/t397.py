# v0.9.9956 round skill buttons: a sign for every skill, fan right/left or one row, taps in the gaps reach the ground, moving, aiming, waiting ring, machine
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
OV="""()=>{const B=[...document.querySelectorAll('#hotrow button')].filter(b=>b.offsetParent!==null||getComputedStyle(b).position==='absolute').map(b=>b.getBoundingClientRect()),o=[];B.forEach((a,i)=>{if(a.left<0||a.right>innerWidth||a.bottom>innerHeight)o.push('out'+i);B.slice(0,i).forEach((b,j)=>{if(Math.hypot((a.left+a.right-b.left-b.right)/2,(a.top+a.bottom-b.top-b.bottom)/2)<(a.width+b.width)/2-1)o.push(i+'x'+j)});for(const q of['#wsB','#mm','#log','#info','#side'])for(const e of document.querySelectorAll(q)){if(e.hidden)continue;const r=e.getBoundingClientRect();if(r.width&&a.left<r.right-1&&a.right>r.left+1&&a.top<r.bottom-1&&a.bottom>r.top+1&&!(q==='#log'&&!r.height))o.push(i+q)}});return[B.length,o]}"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ok=n=0
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK  ' if c else 'FAIL',t,'' if c else x)
    async def mk(w,h,touch=True):
      ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1,locale='th-TH',has_touch=touch,is_mobile=touch);await ctx.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('ลูน่า','rk',120,'main',[],900000,42));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      await E("(()=>{me.tut=9;me.god=1;for(const k of['hsp','ib','thq','end','prov','bb'])me.sk[k]=10;['hsp','ib','thq','end','prov','a:tgt','bb','a:lf'].forEach((k,i)=>me.hot[i]=k);renderBar();return 0})()");await A.wait_for_timeout(1200);return ctx,A,E
    ctx,A,E=await mk(360,748)
    r=await E("Object.keys(SKL).filter(k=>!SKL[k].pas&&!SKSG.has(k)).concat(Object.keys(BAC).filter(a=>!SKSG.has('a:'+a)))");T('a sign for every skill and basic button',r==[],r)
    T('fan on a touch screen',await E("FAN.on===1&&!FAN.left"))
    r=await A.evaluate("()=>[...document.querySelectorAll('#slotrow .sq')].map(b=>+b.className.match(/fp(\\d)/)[1])");T('big = target, blows around it, help on the left',r==[1,2,5,6,3,0,4,7],r)
    await E("(()=>{for(let i=0;i<8;i++)logAdd('ข้อความยาวมากสำหรับทดสอบแชต '+i);return 0})()")
    for w,h in((360,748),(748,360),(320,600),(412,860),(915,412),(568,320)):
      for uz in(0,1,2):
        for md in('r','l','row'):
          if uz==2 and min(w,h)==320:continue # smallest phones with the largest size: touching is allowed
          await A.set_viewport_size({'width':w,'height':h});await E(f"(uzSet({uz}),fanSet('{md}'),0)");await A.wait_for_timeout(130);r=await A.evaluate(OV)
          if r[0]!=9 or r[1]:T(f'{w}x{h} size {uz} {md}',False,r)
          else:ok+=1;n+=1
    await A.set_viewport_size({'width':360,'height':748});await E("(uzSet(1),fanSet('r'),0)");await A.wait_for_timeout(200)
    r=await A.evaluate("()=>{const a=document.elementFromPoint(200,700),b=document.elementFromPoint(262,690);return[a.id,b.id]}");T('gaps in the fan are ground',r==['cv','cv'],r)
    BX=lambda k:A.evaluate("k=>{const r=document.querySelector(`#bar [data-slot=\"${k}\"]`).getBoundingClientRect();return[(r.left+r.right)/2,(r.top+r.bottom)/2]}",k)
    await E("(window.US_=[],window.uo_=useSk,useSk=id=>{US_.push(id)},0)")
    x,y=await BX(0);await A.touchscreen.tap(x,y);await A.wait_for_timeout(100);x,y=await BX(6);await A.mouse.move(x,y);await A.mouse.down();await A.mouse.move(x-12,y+4);await A.mouse.up();await A.wait_for_timeout(100)
    r=await A.evaluate('US_');T('tap casts, also with a thumb that slides a little',r==['hsp','bb'],r)
    await A.wait_for_timeout(500);x,y=await BX(0);X,Y=await BX(2);await A.mouse.move(x,y);await A.mouse.down();await A.wait_for_timeout(600);await A.mouse.move(X,Y,steps=6);await A.mouse.up();await A.wait_for_timeout(300)
    r=await A.evaluate("()=>[...document.querySelectorAll('#slotrow .sq')].map(b=>+b.className.match(/fp(\\d)/)[1])");h=await E("me.hot.slice(0,3)");T('dragged buttons change places and stay',r==[1,2,5,6,3,0,4,7] and h==['thq','ib','hsp'],[r,h])
    x,y=await BX(0);await A.mouse.move(x,y);await A.mouse.down();await A.wait_for_timeout(600);await A.mouse.move(262,690,steps=6);await A.mouse.up();await A.wait_for_timeout(200);T('let go in a gap: not lost',await E("me.hot[0]")=='thq')
    x,y=await BX(0);await A.mouse.move(x,y);await A.mouse.down();await A.wait_for_timeout(600);await A.mouse.move(180,300,steps=6);await A.mouse.up();await A.wait_for_timeout(200);T('let go far away: taken off',await E("me.hot[0]")=='')
    await E("(me.c='wz',me.sk.sg=10,me.hot[0]='sg',renderBar(),window.CA_=null,castAt=(i,x,y)=>{CA_=[i,x,y]},0)");await A.wait_for_timeout(200)
    x,y=await BX(0);await A.mouse.move(x,y);await A.mouse.down();await A.mouse.move(x-40,y-20,steps=3);await A.mouse.move(180,250,steps=4);await A.mouse.up();T('ground skill: drag out of the fan to aim',(await A.evaluate('CA_&&CA_[0]'))=='sg')
    await A.evaluate('CA_=null');await A.mouse.move(x,y);await A.mouse.down();await A.mouse.move(x-60,y-60,steps=3);await A.mouse.move(x,y,steps=3);await A.mouse.up();T('back on the button: not cast',await A.evaluate('CA_===null'))
    await E("(me.c='rk',me.hot[0]='hsp',renderBar(),me.acd=now()+3000,0)");await A.wait_for_timeout(250);r=await A.evaluate("()=>{const c=document.querySelector('#slotrow .sq[data-sk=prov] .cd');return[c.textContent,getComputedStyle(c).display]}");T('waiting: ring and seconds',r==['3','grid'],r)
    r=await A.evaluate("async()=>{let k=0;const o=new MutationObserver(L=>k+=L.length);o.observe(document.querySelector('#slotrow'),{subtree:true,attributes:true,childList:true,characterData:true});await new Promise(f=>setTimeout(f,1000));o.disconnect();return k/6}");T('ring: at most 10 changes a second and button',r<=10,r);print('   changes/s/button',round(r,1))
    await A.wait_for_timeout(2300);r=await A.evaluate("async()=>{let k=0;const o=new MutationObserver(L=>k+=L.length);o.observe(document.querySelector('#slotrow'),{subtree:true,attributes:true,childList:true,characterData:true});for(let i=0;i<5;i++){__g.renderBar();await new Promise(f=>setTimeout(f,200))}o.disconnect();return k}");T('nothing happens: nothing is changed',r==0,r)
    await E("(warp('desert',1500,1950),0)");await A.wait_for_timeout(2500);await E("(lfS().own[LFK[0]]=1,lfS().c=3,lfS().cd=0,lfMapAt='',me.god=0,me.hp=der(me).mhp*.2,lfCall(LFK[0]),me.hp=der(me).mhp,me.god=1,0)");await A.wait_for_timeout(1800)
    r=await A.evaluate("()=>[...document.querySelectorAll('#slotrow .sq')].map(b=>(b.dataset.lfs?'m':b.dataset.lfx?'x':'')+b.className.match(/fp(\\d)/)[1])");T('machine: signs, not names on the buttons',await A.evaluate("()=>[...document.querySelectorAll('#slotrow .lfs .bai')].every(e=>[...e.textContent].length<=3)&&document.querySelector('#slotrow .lfs .key').textContent==='1'"));T('machine: its three skills on the right, leave on the left',r[0]=='m0' and r[1]=='m1' and r[2]=='m2' and r[7][0]=='x' and int(r[7][1])>4,r);await A.screenshot(path='/tmp/t397_m.png');r=await A.evaluate(OV);T('machine: no overlap',not r[1],r)
    await E("(lfEnd('out'),soundUI(),0)");await A.wait_for_timeout(500);await A.click('[data-barm=l]');await A.wait_for_timeout(200);T('setting: left',await E("FAN.left===1&&JSON.parse(localStorage.getItem('lumina-feel')).bm==='l'"))
    # v0.9.9957 no numbers; the skill window has the fan's shape
    for md in('l','r'):
      await E("(closeDlg(),fanSet('%s'),me.hpg=0,delete FAN.o[me.n],['hsp','ib','thq','end','prov','a:tgt','','a:lf'].forEach((k,i)=>me.hot[i]=k),renderBar(),skillUI(),0)"%md);await A.wait_for_timeout(500)
      T(md+': no numbers on the buttons',await A.evaluate("()=>[...document.querySelectorAll('#hotrow .key')].every(e=>!e.getClientRects().length)"))
      r=await A.evaluate("()=>{const q=s=>[...document.querySelectorAll(s)].map(b=>b.className.match(/fp\\d/)[0]),B=[...document.querySelectorAll('.skbar .hs')].map(e=>e.getBoundingClientRect()),o=[],H=document.querySelector('.skbar .hint').getBoundingClientRect(),K=document.querySelector('.skbar').getBoundingClientRect();B.forEach((a,i)=>{if(a.left<0||a.right>innerWidth||a.bottom>innerHeight||a.top<K.top)o.push('out'+i);if(a.left<H.right&&a.right>H.left&&a.top<H.bottom&&a.bottom>H.top)o.push('hint'+i);B.slice(0,i).forEach((b,j)=>{if(Math.hypot((a.left+a.right-b.left-b.right)/2,(a.top+a.bottom-b.top-b.bottom)/2)<(a.width+b.width)/2-1)o.push(i+'x'+j)})});return[q('.skbar .hs[data-hs]').join()===q('#slotrow .sq').join(),o]}");T(md+': same places in the skill window, nothing overlaps',r==[True,[]],r)
      await A.click('[data-sksel=thq] b');await A.wait_for_timeout(200);p0=await A.evaluate("()=>document.querySelector('.skbar [data-hs=\"6\"]').className.match(/fp\\d/)[0]");await A.click('.skbar [data-hs="6"]');await A.wait_for_timeout(300)
      r=await A.evaluate("()=>[document.querySelector('#slotrow [data-sk=thq]').className.match(/fp\\d/)[0],document.querySelector('.skr[data-sksel=thq] .hk').textContent]");T(md+': the skill lands where the player tapped',r==[p0,'บนปุ่ม · หน้า 1'],[p0,r])
      await A.screenshot(path='/tmp/t397_%s.png'%md)
    await E("(closeDlg(),soundUI(),0)");await A.wait_for_timeout(400)
    await A.click('[data-barm=row]');await A.wait_for_timeout(200);T('setting: one row',await E("FAN.on===0")and not await A.evaluate("document.documentElement.classList.contains('fan')"));T('a new choice forgets the dragged places',await E("!FAN.o[me.n]"))
    await ctx.close();ctx,A,E=await mk(1280,720,False);T('with a mouse: the row',await E("FAN.on===0"));await E("(window.US_=[],useSk=id=>{US_.push(id)},0)");await A.keyboard.press('1');T('the row keeps its numbers',await A.evaluate("()=>document.querySelector('#hotrow .key').getClientRects().length===1"));T('key 1 still casts',await A.evaluate('US_')==['hsp']);r=await A.evaluate(OV);T('row: no overlap on a computer',not r[1],r)
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
