# v0.9.941: bugs after the 3rd job release (mastery of flying swords, salon colour, title portrait, combo skip), and every active skill of every job used once on real targets with no page error.
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=1);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    A=await page(ctx,errs,'A',sv('มะลิ','jm',110,'hx',[],999999,50,{'basic':9,'aid':1,'jym':10,'jyb':10,'jyd':10,'jyg':10,'jyp':10,'jmm':10,'jmf':10,'jmd':10,'jmu':10}));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout
    A.on('console',lambda c:errs.append('console '+c.text[:160]) if c.type=='error' and 'net::' not in c.text and 'Failed to load' not in c.text else None)
    await W(1500);await EA("(gUser=true,me.tut=9,window.__duskT=0,equip(addItem('sword',1)),me.x=me.tx=TOWN.x+640,me.y=me.ty=TOWN.y+15,0)")
    SP="(()=>{for(const k of[...mobs.keys()])mobs.delete(k);const t=MT.findIndex(T=>!T.boss&&T.lv>=20&&T.lv<40&&!T.mg),m=spawnMob(t,me.x+70,me.y,-1);m.hp=m.mhp=9e6;window.__m=m.id;me.at=0;me.sts={};me.hp=99999;me.sp=9999;return 1})()"
    # 1 mastery
    r=await A.evaluate("""()=>__g[`((()=>{const q=[0,0];const o=pd;let p=[];for(const k of[0,5]){for(const i of[...mobs.keys()])mobs.delete(i);const m=spawnMob(MT.findIndex(T=>!T.boss&&T.lv>=20&&T.lv<40),me.x+70,me.y,-1);m.hp=9e6;me.at=m.id;me.skm={jmf:k};me.buffs.jmf={v:10,until:now()+9e5};let s=0;for(let i=0;i<400;i++){me.jmFT=0;const h=m.hp;jmFly(now());s+=h-m.hp}p.push(s)}delete me.buffs.jmf;me.skm={};return p[1]/p[0]})())`]""");chk(1.05<r<1.16,f'mastery +10% works on flying swords ({r:.3f})')
    chk(await EA("(()=>{const m=[...mobs.values()][0],h=m.hp;me.buffs.jmf={v:10,until:now()+9e5};me.lfk='valk';for(let i=0;i<20;i++){me.jmFT=0;jmFly(now())}me.lfk='';delete me.buffs.jmf;return m.hp===h})()"),'no flying swords from inside a robot')
    # 2 salon
    await EA("(me.z=99999,me.hairFree=1,me.jmh=0,hairSel=null,me.x=me.tx=NPC.find(n=>n.k==='hair').x,me.y=me.ty=NPC.find(n=>n.k==='hair').y+45,hairUI(NPC.find(n=>n.k==='hair')),0)");px="(()=>{const c=document.getElementById('hairPv').getContext('2d').getImageData(0,40,240,90).data;let r=0,b=0;for(let i=0;i<c.length;i+=4)if(c[i+3]>200){r+=c[i];b+=c[i+2]}return r/b})()"
    a=await EA(px);await A.click('[data-hhr="1"]');await W(100);b1=await EA(px);chk(b1>a*1.12,f'preview shows the chosen colour ({a:.2f} → {b1:.2f})');await A.click('[data-hok]');chk(await EA("me.hr===1&&me.jmh===1"),'paid colour is worn, silver off');await EA("(closeDlg(),0)")
    chk(await EA("(()=>{const o=lookOf(ser());return o.jh===1&&o.c==='jm'})()"),'title portrait keeps it')
    # 3 combo
    await EA(SP);await EA("(me.jmC=now()+8000,me.jmU=0,me.jyS=0,me.acd=0,me.cmb=[{n:'x',ic:'⚔',s:['jmd','jmu','jyb','jmf']}],window.__tt=0,cbN(),0)");await EA("(me.x=me.tx=TOWN.x+640,me.y=me.ty=TOWN.y+15,0)");await EA(SP);await EA("(cbRun(0),0)");await W(1900)
    chk(await EA("(me.buffs.jyb||{}).until>now()&&(me.buffs.jmf||{}).until>now()"),'combo goes straight past the two skills that are not ready')
    # 4 every active skill of every job
    WT={}
    cs=await EA("Object.keys(CLS).filter(c=>Object.values(SKL).some(s=>s.j===c&&!s.pas))");bad=[];used=0
    for c in cs:
      ids=await EA("Object.keys(SKL).filter(k=>SKL[k].j===%s&&!SKL[k].pas)"%json.dumps(c))
      await EA("(()=>{me.c=%s;me._jbk='';me._eb=null;me.eq={};me.inv=[];me.sk={basic:9};for(const k in SKL)if(!SKL[k].pas)me.sk[k]=SKL[k].max;const w=Object.entries(IT).find(([k,I])=>I.k==='eq'&&I.sl==='weapon'&&I.wt===(DEFW[me.c]||'dagger')&&!I.two&&canJob(I,me.c));if(w){const x=addItem(w[0],1);if(x)equip(x)}return 1})()"%json.dumps(c))
      for k in ids:
        await EA(SP);e0=len(errs);await EA("(me.cast=null,me.pend='',me.acd=0,me.jyC=me.jmC=me.jmU=0,me.jyS=10,me.jyT=now(),me.at=window.__m,me.z=1e6,me.hid=%d,useSk('%s'),0)"%(0,k));await W(420);used+=1
        if len(errs)>e0:bad.append((c,k,errs[e0]))
    chk(not bad,f'{used} skills of {len(cs)} jobs used without an error {bad[:4]}')
    chk(await EA("(()=>{const o=ser(),m=migrate(JSON.parse(JSON.stringify(o)));return !!m&&m.c===me.c})()"),'still saves')
    chk(not errs,'no page errors %s'%errs[:3]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
