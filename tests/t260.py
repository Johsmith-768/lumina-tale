# v0.9.70 new-player path: level-gated menu + unlock toast/chip, story arrow default, multi-map route, kill target,
# boss timers hidden far below boss level, menu hint below the story line
import asyncio,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
VIS="()=>[...document.querySelectorAll('#menupop [data-act]')].filter(b=>!b.hidden).map(b=>b.dataset.act)"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Newbie','nv',1,'roomN1',[],0))
    await A.wait_for_timeout(2500);E=A.evaluate
    await E("()=>{__g.me.tut=0}");await A.wait_for_timeout(400)
    v=await E(VIS)
    ck('inv' in v and 'skill' in v and 'stat' in v and 'sound' in v,'Lv1: core menu shown')
    ck(not any(a in v for a in ['friend','pet','guild','lf','star','album','vend']),'Lv1: later menus hidden '+str([a for a in v]))
    # story arrow on by default for a new character
    r=await E("()=>{const q=__g.sqS();return [q.nv,q.nd]}")
    ck(r==[1,1],'new character: story arrow on '+str(r))
    # level up to 5 -> toast, chip, menu opens
    await E("()=>{const me=__g.me;me.exp=0;let n=0;while(me.lv<5&&n++<20)__g.gainExp(__g.need(me.lv)-me.exp+1,0)}")
    await A.wait_for_timeout(400)
    v=await E(VIS);r=await E("()=>[__g.me.lv,document.getElementById('iMenu').classList.contains('mnew'),getComputedStyle(document.getElementById('iMenu')).position,[...document.querySelectorAll('#toast,.toast')].map(e=>e.textContent).join('|')]")
    ck(r[0]==5 and 'friend' in v and 'ach' in v and 'pet' not in v,'Lv5: friend + achievements open, pet still hidden')
    ck(r[1],'"ใหม่" chip on ☰ after an unlock')
    ck(r[2]!='static','menu button can hold the chip (position %s)'%r[2])
    await A.click('#iMenu');await A.wait_for_timeout(300)
    ck(not await E("()=>document.getElementById('iMenu').classList.contains('mnew')"),'chip cleared when the menu is opened')
    await A.screenshot(path='/tmp/t260_menu.png')
    await A.click('#iMenu');await A.wait_for_timeout(200)
    # third job sees ดาว, Lv30 sees จักรกลจันทรา
    await E("()=>{const me=__g.me;me.lv=30;__g.mlkKey=''}");await A.wait_for_timeout(300);v=await E(VIS)
    ck('lf' in v and 'guild' in v and 'star' not in v,'Lv30: mech + guild open, star needs 3rd job')
    # route across maps: from field to a map 2+ hops away
    r=await E("""()=>{const M=__g.MAPS,adj=new Set((M.field.portals||[]).map(p=>p.to));let far=null;for(const k of Object.keys(M)){if(k==='field'||adj.has(k))continue;const h=__g.mapHop('field',k);if(h){far=[k,h,adj.has(h)];break}}return far}""")
    ck(r and r[2],'multi-map route: next hop from field is a neighbour '+str(r))
    # arrow target for a kill step = nearest monster
    r=await E("""()=>{const q=__g.sqS();q.c=1;q.s=2;q.n=0;const S=__g.sqSt();const T=__g.sqTarget();let bd=1e9;for(const m of __g.mobs.values()){const t=__g.MT[m.t];if(t.boss||t.minion)continue;bd=Math.min(bd,__g.dist(__g.me.x,__g.me.y,m.rx,m.ry))}return [S&&S.k,!!T,T?Math.round(__g.dist(__g.me.x,__g.me.y,T.x,T.y)-bd):null]}""")
    ck(r[0]=='kill' and r[1] and r[2]==0,'kill step: arrow points at the nearest monster '+str(r))
    # existing high-level character keeps the arrow off
    r=await E("()=>{const q={c:3,s:0,n:0,g:0};const me=__g.me,lv=me.lv;me.lv=60;__g.sqNavDefault(q);me.lv=lv;return [q.nv||0,q.nd]}")
    ck(r==[0,1],'Lv60 character: arrow stays off, choice remembered '+str(r))
    # world boss timer hidden far below its level
    r=await E("()=>{const me=__g.me,lv=me.lv;me.lv=1;__g.mlkApply();const w=document.getElementById('wbI');const a=w?w.style.display:'none';me.lv=200;__g.mlkApply();const b2=w?w.style.display:'';me.lv=lv;__g.mlkApply();return [a,b2,__g.WBT>=0?__g.MT[__g.WBT].lv:null]}")
    ck(r[0]=='none' and r[1]=='','world boss timer hidden at Lv1, shown at Lv200 '+str(r))
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    # fresh character in tutorial: menu hint does not cover the HUD lines
    ctx2=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2);await ctx2.add_init_script(path='/tmp/fake3.js')
    B=await page2(ctx2,errs,'B',sv('Fresh','nv',1,'roomN2',[],0))
    await B.wait_for_timeout(3500)
    r=await B.evaluate("""()=>{const h=document.getElementById('mhint');if(!h)return null;const hr=h.getBoundingClientRect();let y=0;for(const s of['#info','.sqh','.tut']){const e=document.querySelector(s);if(e&&e.offsetParent!==null)y=Math.max(y,e.getBoundingClientRect().bottom)}return [Math.round(hr.top),Math.round(y)]}""")
    print('hint',r)
    ck(r is not None and r[0]>=r[1],'menu hint sits below the HUD/story lines')
    await B.screenshot(path='/tmp/t260_fresh.png')
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
