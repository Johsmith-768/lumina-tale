# v0.9.937 lantern (find, grow, bonus, life save, save/reload, sync), party help for อสนีกาฬ (2 players), poses sheet.
import asyncio,sys,json,base64
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
SHEET=r"""()=>{const c=document.createElement('canvas');c.width=1800;c.height=1240;const x=c.getContext('2d');x.fillStyle='#86b873';x.fillRect(0,0,1800,1240);const bad=[];const D=(k,o,t,X,Y,S)=>{x.save();x.setTransform(S,0,0,S,X,Y);try{window.__d(x,k,o,t)}catch(e){bad.push(k+e.message)}x.restore()};const B={f:1,wk:0,mv:false,atkA:-1e9,x:0,y:0,hair:'#a8502a',hs:1};
 ['ac','pr','ab','sw','nv','mc','bs','ro'].forEach((k,i)=>D(k,{...B,hs:i%5},700,120+i*220,330,4));for(let i=0;i<8;i++)D('sw',{...B,mv:true,wk:i/8*6.283},700,120+i*220,690,4);
 x.fillStyle='#1c2450';x.fillRect(0,760,1800,480);for(let s=1;s<=5;s++){x.save();x.setTransform(6,0,0,6,190+(s-1)*355,1020);window.__l(x,s,1500+s*300);x.restore()}return{u:c.toDataURL(),bad}}"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    A=await page(ctx,errs,'A',sv('มะลิ','kn',72,'hx',[],9999));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s)
    await A.wait_for_timeout(1500);await EA("(window.__d=(x,k,o,t)=>{const s=g;g=x;try{drawChar0(k,o,t)}finally{g=s}},window.__l=(x,s,t)=>{const o=g;g=x;try{lnDraw(s,t)}finally{g=o}},gUser=true,me.tut=9,0)")
    r=await A.evaluate(SHEET);open('/tmp/t298_sheet.png','wb').write(base64.b64decode(r['u'].split(',')[1]));chk(not r['bad'],'poses + 5 lantern stages draw %s'%r['bad'][:2])
    # ---- lantern
    chk(await EA("(()=>{const nb=new Set(MT.filter(T=>T.boss&&!T.xm&&T.lv<=80).map(T=>T.n)).size,nm=Object.values(MAPS).filter(M=>!M.arena&&!M.tower).length;return[2,3,4,5].every(k=>lnNeed(k).every(e=>e[2]<=(e[0]===lnNeed(2)[0][0]?nb:e[0]===lnNeed(2)[1][0]?nm:e[0]===lnNeed(3)[1][0]?SQN:1e9)))})()"),'every stage can really be reached (bosses, maps, chapters that exist)')
    await EA("(lnUI(),0)");chk('ยังไม่มีแสง' in await A.inner_text('#dB'),'no lantern yet');await EA("(closeDlg(),0)")
    await EA("(window.__dn=Date.now,Date.now=()=>17*6e4+20*6e4*1e6,0)") if False else None
    await EA("(warp('forest',900,900),0)");await A.wait_for_timeout(1800)
    await EA("(()=>{const G=MAP.garden;me.x=me.tx=G.x;me.y=me.ty=G.y+20;me.nml=me.nml||{};me.nml.n=me.nml.n||{};window.__real=Date.now;const base=Math.floor(Date.now()/12e5)*12e5+16*6e4,t0=performance.now();Date.now=()=>base+(performance.now()-t0)|0||base;Date.now=()=>Math.floor(base+performance.now()-t0)})()")
    chk(await EA("spNight()&&inGarden(me.x,me.y)"),'garden at night');await A.wait_for_timeout(7600);chk(await EA("lnS()")==0,'nothing without the letter')
    await EA("(me.nml.n.m1=1,0)");await A.wait_for_timeout(3500);chk(await EA("lnS()")==0,'needs patience');await A.wait_for_timeout(4200);chk(await EA("lnS()===1&&me.ln.n==='มะลิ'&&me.jr.some(e=>e.s.includes('ตะเกียง'))"),'found the lantern by standing still, engraved')
    await A.wait_for_timeout(1300);await A.screenshot(path='/tmp/t298_found.png')
    h0=await EA("der(me).mhp");await EA("(me.jbs=['a','b'],me.jmp=['a','b','c','d','e'],lnTick(),0)");chk(await EA("lnS()===2&&der(me).mhp>%d"%h0),'stage 2: bosses + maps, HP bonus')
    await EA("(lnTick(),0)");chk(await EA("lnS()")==2,'does not skip ahead')
    await EA("(me.jbs='abcd'.split(''),me.jmp='abcdefg'.split(''),me.sq={c:3,s:0,n:0,g:0},lnTick(),0)");chk(await EA("lnS()")==3,'stage 3')
    await EA("(me.cn.k=3000,me.jdy.n=7,lnTick(),0)");chk(await EA("lnS()")==3,'stage 4 needs company');await EA("(me.ah={h:1},lnTick(),0)");chk(await EA("lnS()")==4,'helping a hunted friend counts')
    await EA("(lnUI(),0)");await A.wait_for_timeout(300);await A.screenshot(path='/tmp/t298_ui4.png');await EA("(closeDlg(),0)")
    await EA("(me.jbs='abcdef'.split(''),me.sq.c=6,me.jdy.n=21,lnTick(),0)");chk(await EA("lnS()===5&&Array.isArray(gsOut())"),'stage 5 + news')
    K="hurtMe(9e6,MT[3],null)"
    await EA("(me.hp=100,%s,0)"%K);chk(await EA("!me.dead&&me.hp>1&&me.lfInv>now()&&me.ln.u===1"),'fatal hit survived');await EA("(me.lfInv=0,%s,0)"%K);chk(await EA("!!me.dead"),'only once per 30 minutes')
    await EA("(me.dead=false,me.hp=500,me.ln.cd=0,window.__ar=MAP.arena,MAP.arena=1,me.lfInv=0,0)");await EA("(%s,0)"%K);chk(await EA("!!me.dead"),'not in the arena');await EA("(MAP.arena=window.__ar,me.dead=false,me.hp=2000,me.ln.cd=0,0)")
    await EA("(save(true),0)");chk(await EA("(()=>{const o=ser();return o.ln.s===5&&o.ah.h===1&&lnSan({s:99,n:'<b>'.repeat(20),cd:9e15}).s===5&&lnSan({s:0})===null&&lnSan([])===null})()"),'saved and sanitised')
    await A.evaluate("()=>{Date.now=window.__real}")
    # ---- second player
    B=await page(ctx,errs,'B',sv('บี','sw',70,'hx',[],100));EB=lambda s:B.evaluate("s=>__g['(('+s+'))']",s)
    await EB("(gUser=true,me.tut=9,warp('forest',900,1500),0)");await EA("(warp('forest',1000,1500),0)");await B.wait_for_timeout(3500)
    chk(await EB("[...others.values()].some(o=>o.p.ln===5)"),'others see my lantern');await EA("(me.x=me.tx=1000,me.y=me.ty=1500,0)");await EB("(me.x=me.tx=1090,me.y=me.ty=1500,0)");await B.wait_for_timeout(900);await B.screenshot(path='/tmp/t298_b.png')
    await EA("(me.god=1,me.gm=1,ahStart(),AH.m.x=AH.m.rx=1200,AH.m.y=AH.m.ry=1450,AH.m.fz=now()+60000,0)");await B.wait_for_timeout(900)
    chk(await EB("[...mobs.values()].filter(m=>m.ah===2).length===1&&AH.s===0"),'party member sees the hunter');await B.screenshot(path='/tmp/t298_hunt.png')
    h=await EA("AH.m.hp");await EB("(dealt([...mobs.values()].find(m=>m.ah===2),700),0)");await B.wait_for_timeout(900);h2=await EA("AH.m.hp");chk(h-h2==700,f'helper damage reaches the owner ({h-h2})')
    await B.wait_for_timeout(700);chk(await EA("AH.m.hp")==h2,'a hit counts once')
    await EA("(AH.hl.forEach((v,k)=>AH.hl.set(k,AH.mhp)),0)");z=await EB("me.z");hh=await EB("(me.ah&&me.ah.h)|0");await EB("(dealt([...mobs.values()].find(m=>m.ah===2),700),0)");await EA("(AH.m.hp=50,0)");await B.wait_for_timeout(1500)
    chk(await EA("AH.s===0&&me.ah.k===1&&invCount('ah_fang')===1"),'owner wins');chk(await EB("me.z")==z+5000 and await EB("me.ah.h===%d&&!"%(hh+1)+"[...mobs.values()].some(m=>m.ah)"),'helper is rewarded once, copy removed')
    await B.wait_for_timeout(1500);chk(await EB("me.z")==z+5000,'no second reward')
    # escape removes the copy
    await EA("(ahStart(),0)");await B.wait_for_timeout(900);a=await EB("[...mobs.values()].some(m=>m.ah===2)");await EA("(ahEnd('time'),0)");await B.wait_for_timeout(900);chk(a and not await EB("[...mobs.values()].some(m=>m.ah===2)"),'copy leaves when the hunt ends')
    await EA("(ahStart(),0)");await B.wait_for_timeout(900);await A.close();await B.wait_for_timeout(6500);chk(not await EB("[...mobs.values()].some(m=>m.ah===2)"),'copy leaves when the owner disconnects')
    chk(await EB("(()=>{const pr={n:'<i>x</i>',gs:[5,'constructor',Date.now()]};gsIngest('zz',pr);const a=GSS.has('zz');pr.gs=[6,'asani',Date.now()];gsIngest('zz',pr);return !a&&GSS.get('zz')===6&&!document.querySelector('#log i')})()"),'news: unknown kinds ignored, names escaped')
    chk(not errs,'no page errors %s'%errs[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
