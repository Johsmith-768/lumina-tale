"""v0.9.9951: status bar top left."""
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
ok=n=0
def T(c,m):
  global ok,n;n+=1;ok+=bool(c);print('ok ' if c else 'BAD',m)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/dbg.html';e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,has_touch=True);await ctx.add_init_script("localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('ลูน่า','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,warp('desert',1500,1650),0)");await A.wait_for_timeout(4500)
    T(await E("Object.keys(BUFN).concat(Object.keys(STN)).every(k=>BFI[k])"),'every buff and ailment has its own sign')
    R="(s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return[r.left,r.top,r.right,r.bottom].map(x=>Math.round(x*10)/10)})"
    r=await A.evaluate("()=>['#iMenu','.lvb','#info .cap .trk','#info .cap .trk.sp','#bfq .sqh'].map(%s)"%R);T(r[1][3]<=r[4][1] and r[2][3]-r[2][1]>=16.5 and r[2][3]-r[2][1]>r[3][3]-r[3][1]+3 and r[2][2]<200,'HP thicker than SP, level clear of the quest line %s'%r)
    # numbers fit: widest values
    r=await E("(()=>{const a=$('#tHp'),o=a.textContent;a.textContent='99999 / 99999';const g=document.createRange();g.selectNodeContents(a);const w=g.getBoundingClientRect().width,p=a.parentNode.getBoundingClientRect().width;a.textContent=o;return[w,p]})()");T(r[0]<r[1]-4,'five figures fit %s'%r)
    # trace, with slow healing going on
    await E("(()=>{clearInterval(window.IV_);const D=der(me);window.HP_=1;window.J_=0;window.IV_=setInterval(()=>{J_++;me.hp=Math.round(D.mhp*HP_)+(J_%20)*2;me.sts={}},25);return 0})()");await A.wait_for_timeout(1500)
    X="[$('#bHp'),$('#bHpT')].map(e=>+e.style.transform.replace(/[^-\\d.]/g,''))"
    await E("(HP_=.6,0)");await A.wait_for_timeout(280);a=await E(X);await A.wait_for_timeout(900);c=await E(X);T(a[0]<-35 and a[1]>-3 and c[1]<-35,'the white trace waits, then follows: %s -> %s'%(a,c))
    await E("(window.K_=setInterval(()=>{HP_-=.01},100),0)");await A.wait_for_timeout(1900);r=await E(X);await E("(clearInterval(K_),0)");T(r[1]-r[0]<15,'many small blows: the trace does not hang for ever %s'%r)
    await E("(HP_=.9,0)");await A.wait_for_timeout(500);r=await E(X);T(abs(r[0]-r[1])<1,'healed: no trace')
    await E("(HP_=.2,0)");await A.wait_for_timeout(400);T(await E("$('#info .cap').classList.contains('lowc')"),'under 25 %: red and beating');await E("(HP_=.4,0)");await A.wait_for_timeout(400);T(not await E("$('#info .cap').classList.contains('lowc')"),'over it: off')
    # signs
    await E("(clearInterval(IV_),me.buffs={bless:{v:10,until:now()+130000},agi:{v:12,until:now()+20000}},0)");await A.wait_for_timeout(500);await E("(()=>{window.EL_=[...$('#bfs').children];return 0})()");T(await E("$('#bfs').innerText.replace(/\\s+/g,' ')")in('2:10 20','2:09 20','2:10 19','2:09 19'),'minutes and seconds')
    await A.wait_for_timeout(3000);r=await E("[EL_.every((x,i)=>x===$('#bfs').children[i]),$('#bfs').children[1].style.getPropertyValue('--p'),$('#bfs').children[1].innerText]");T(r[0] and r[1] in('84%','88%','80%') and r[2] in('16','17'),'the ring runs down on the same element %s'%r)
    await E("(me.buffs.agi.until=now()+20000,0)");await A.wait_for_timeout(300);T(await E("$('#bfs').children[1].style.getPropertyValue('--p')")=='100%','cast again: full ring')
    await E("(me.sts={psn:now()+8000},0)");await A.wait_for_timeout(300);T(await E("$('#bfs').children[0].dataset.bf==='psn'&&$('#bfs').children[0].classList.contains('bad')"),'ailment first, red')
    pos=await E("[me.x,me.y,me.tx]");await A.click('[data-bf=bless]');await A.wait_for_timeout(200);r=await A.inner_text('#toast');T('อวยพร' in r and '+10' in r and 'วิ' in r and await E("[me.x,me.y,me.tx]")==pos,'a tap names it and does not walk: '+r)
    await E("(me.buffs={},me.sts={},0)");await A.wait_for_timeout(300);T(await E("$('#bfs').hidden"),'nothing on: row gone')
    await A.click('#info .ib');await A.wait_for_timeout(250);r=await E("[$('#info').classList.contains('op'),$('#iName').offsetParent!==null,$('#info .xt').offsetParent!==null]");T(all(r),'tap the bar: name, job, EXP, money');await A.click('#info .ib');await A.wait_for_timeout(250);T(await E("$('#iName').offsetParent===null"),'tap again: small')
    await A.click('#iMenu .lvb');await A.wait_for_timeout(300);T(await E("!$('#menupop').hidden"),'the level sign belongs to the menu button')
    T(not e,'no errors %s'%e[:2]);await b.close();print(f'{ok}/{n}')
asyncio.run(m())
