# v0.9.72 ยายเห็ดหอม (mwq) + spore bloom: NPC, 3 story steps, daily, exchange, bloom window/bottle/bonus, save sanitizer, HUD, screenshots
import asyncio
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Granny','kn',38,'roomMQ',[],1000,jlv=40))
    await A.wait_for_timeout(2500);E=A.evaluate
    await E("()=>{__g.me.tut=0;__g.me.god=1;__g.me.mwb=0}")
    await E("()=>__g.warp('mushwood',1300,2080)");await A.wait_for_timeout(3000)
    r=await E("()=>{const n=__g.NPCS;return (Array.isArray(n)?n:[]).map(x=>x.k)}")
    print('npcs',r);ck('mwq' in r,'Granny Shroom stands in Glowcap Wood')
    # step 1 not ready → disabled; give items → step
    await E("()=>__g.openNpc(__g.MWN)");await A.wait_for_timeout(300)
    r=await E("()=>[!!document.querySelector('[data-mwq=s]'),document.querySelector('[data-mwq=s]').disabled,document.querySelectorAll('[data-mwq^=x]').length]")
    ck(r==[True,True,4],'dialog: story button locked without items, 4 trades '+str(r))
    await A.screenshot(path='/tmp/t263_dlg.png')
    r=await E("""()=>{const me=__g.me,z0=me.z;__g.addItem('mwcap',20);__g.mwqUI(__g.MWN);document.querySelector('[data-mwq=s]').click();
      return [me.mwq.st,__g.invCount('mwcap'),__g.invCount('blue')>=5,me.z-z0]}""")
    ck(r[0]==1 and r[1]==0 and r[2] and r[3]==15000,'step 1 takes 20 caps, gives reward '+str(r))
    r=await E("""()=>{const me=__g.me;__g.addItem('mwdust',15);__g.addItem('mwslime',15);__g.mwqUI(__g.MWN);document.querySelector('[data-mwq=s]').click();return [me.mwq.st,__g.invCount('mwbloom')]}""")
    ck(r==[2,2],'step 2 gives 2 bloom bottles '+str(r))
    r=await E("""()=>{const me=__g.me;__g.addItem('mwfur',10);__g.mwqUI(__g.MWN);const d1=document.querySelector('[data-mwq=s]').disabled;
      __g.mwKill(__g.MINI.mushwood.t);__g.mwqUI(__g.MWN);const d2=document.querySelector('[data-mwq=s]').disabled;document.querySelector('[data-mwq=s]').click();
      return [d1,d2,me.mwq.st,__g.invCount('mwamul'),__g.IT.mwamul.sl,__g.IT.mwamul.luk]}""")
    ck(r==[True,False,3,1,'acc',3],'step 3 needs the mini-boss kill, gives the pendant '+str(r))
    r=await E("()=>{__g.mwqUI(__g.MWN);return [!!document.querySelector('[data-mwq=s]'),document.querySelector('#dlg,.dlg,body').innerText.includes('สำเร็จแล้ว')]}")
    ck(r==[False,True],'story shows complete '+str(r))
    # daily
    r=await E("""()=>{const me=__g.me,q=__g.mwqGet();q.k=0;q.cl=0;for(let i=0;i<39;i++)__g.mwKill(__g.MW0);const k39=q.k;__g.mwKill(5);const notMw=q.k;__g.mwKill(__g.MW0+2);
      const b0=__g.invCount('mwbloom');__g.mwqUI(__g.MWN);document.querySelector('[data-mwq=d]').click();const r1=[k39,notMw,q.k,q.cl,__g.invCount('mwbloom')-b0];
      for(let i=0;i<5;i++)__g.mwKill(__g.MW0);r1.push(q.k);q.day='x';__g.mwqGet();r1.push(q.k,q.cl);return r1}""")
    ck(r==[39,39,40,1,1,40,0,0],'daily: only Glowcap kills count, reward once, resets next day '+str(r))
    # exchange
    r=await E("""()=>{const me=__g.me;me.z+=10000;__g.addItem('mwdust',10);__g.addItem('mwcap',10);const b0=__g.invCount('mwbloom'),z0=me.z;__g.mwqUI(__g.MWN);document.querySelector('[data-mwq=x0]').click();
      return [__g.invCount('mwbloom')-b0,z0-me.z,__g.invCount('mwdust'),__g.invCount('mwcap')]}""")
    ck(r==[1,3000,0,0],'exchange makes a bloom bottle '+str(r))
    await E("()=>__g.closeDlg&&__g.closeDlg(true)")
    # bloom window maths
    r=await E("""()=>{const RN=Date.now;const out=[];const base=Math.floor(RN()/1800000)*1800000;const me=__g.me;me.mwb=0;
      for(const m of[22,23,26,27,52,53,56]){Date.now=()=>base+m*60000+5000;out.push(__g.mwBloomEnd()>Date.now()?1:0)}
      Date.now=()=>base+23*60000+30000;const left=Math.round((__g.mwBloomEnd()-Date.now())/1000);Date.now=()=>base+10*60000;const nxt=Math.round((__g.mwNextBloom()-Date.now())/60000);Date.now=RN;return [out,left,nxt]}""")
    ck(r[0]==[0,1,1,0,0,1,1] and r[1]==210 and r[2]==13,'bloom window :23–:26 and :53–:56 '+str(r))
    # bottle + bonus
    r=await E("""()=>{const me=__g.me,RN=Date.now;const base=Math.floor(RN()/1800000)*1800000;Date.now=()=>base+10*60000;me.mwb=0;const k0=__g.mwBK(__g.MT[__g.MW0]);
      const n0=__g.invCount('mwbloom');__g.useItem('mwbloom');const used=n0-__g.invCount('mwbloom');const k1=__g.mwBK(__g.MT[__g.MW0]),k2=__g.mwBK(__g.MT[5]),left=Math.round((me.mwb-Date.now())/1000);
      __g.mwUseBloom();__g.mwUseBloom();__g.mwUseBloom();const cap=Math.round((me.mwb-Date.now())/1000);Date.now=RN;return [k0,used,k1,k2,left,cap]}""")
    ck(r[0]==1 and r[1]==1 and r[2]==1.3 and r[3]==1 and r[4]==180,'bottle starts a 3-min bloom; only Glowcap mobs get ×1.3 '+str(r[:5]))
    ck(r[5]==600,'stacked bottles cap at 10 min (%ds)'%r[5])
    r=await E("""()=>{const me=__g.me;let g=0;const sv=__g.gainExp;__g.gainExp=(e)=>{g=e};const m=[...__g.mobs.values()].find(x=>__g.MT[x.t].mw&&!__g.MT[x.t].mini);__g.gainExp=sv;
      const T=__g.MT[m.t];return [T.exp,__g.mwBloom()]}""")
    print('bloom on in map',r)
    # bottle refused outside the map
    await E("()=>__g.warp('dungeon',1200,300)");await A.wait_for_timeout(2500)
    r=await E("()=>{const n=__g.invCount('mwbloom');__g.useItem('mwbloom');return [n-__g.invCount('mwbloom'),__g.mwBloom(),document.getElementById('mwT')?document.getElementById('mwT').hidden:true]}")
    ck(r==[0,False,True],'bottle refused and HUD hidden outside Glowcap Wood '+str(r))
    # HUD + visuals in map during bloom
    await E("()=>__g.warp('mushwood',1200,1500)");await A.wait_for_timeout(3000)
    r=await E("()=>{__g.me.mwb=Date.now()+60000;__g.mwHud();const e=document.getElementById('mwT');return [!!e,e&&e.hidden,e&&e.classList.contains('on'),e&&e.textContent,(()=>{const a=e.getBoundingClientRect(),l=document.getElementById('log').getBoundingClientRect();return a.left>=l.right-2||a.bottom<=l.top+2||l.width==0})()]}")
    ck(r[0] and r[1] is False and r[2],'bloom HUD chip shows '+str(r))
    await A.wait_for_timeout(800);await A.screenshot(path='/tmp/t263_bloom.png')
    r=await E("()=>{const t0=performance.now();for(let i=0;i<60;i++){__g.g.save();__g.mwBloomFx(__g.now()+i*16);__g.g.restore()}return (performance.now()-t0)/60}")
    ck(r<4,'bloom fx %.2f ms/frame'%r)
    # save sanitizer
    r=await E("""()=>{const s=JSON.parse(JSON.stringify(__g.ser()));s.mwq={st:9,day:5,k:999,cl:'x',bk:2};s.mwb=Date.now()+9e9;const ns=window.__nosane;window.__nosane=0;try{__g.migrate(s)}finally{window.__nosane=ns}
      return [s.mwq,(s.mwb-Date.now())<=600000+5]}""")
    ck(r[0]=={'st':3,'day':'','k':40,'cl':1,'bk':1} and r[1],'save check clamps quest state and bottle timer '+str(r))
    r=await E("()=>{const s=__g.ser();return [s.mwq&&s.mwq.st,s.mwb>0]}")
    ck(r==[3,True],'quest state is saved '+str(r))
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
