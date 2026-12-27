"""v0.9.9955: pictures made ready at the character list."""
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import sv
from playwright.async_api import async_playwright
ok=n=0
def T(c,m):
  global ok,n;n+=1;ok+=bool(c);print('ok ' if c else 'BAD',m)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    async def op(job='rk',extra=None,ini=''):
      e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js');d=json.loads(sv('ลูน่า',job,99,'main',[{'u':'w1','id':'sword','q':1,'r':8}] if extra else [],900000,50));s=d['slots'][0];s['map']='starfall'
      d['slots'][1]=json.loads(json.dumps(s));d['slots'][1].update(n='สอง',c='mg',lv=40,map='forest')
      await ctx.add_init_script("window.__noent=0;%s if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-online-v2',%s)}"%(ini,json.dumps(json.dumps(d))))
      A=await ctx.new_page();A.on('pageerror',lambda x:e.append(str(x)[:200]));await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(400);return A,(lambda q:A.evaluate("s=>__g['(('+s+'))']",q)),e,ctx
    A,E,e,ctx=await op();S="JSON.stringify([slots.map(s=>s&&Object.assign({},s,{fr:undefined,fid:undefined})),localStorage.getItem('lumina-online-v2')])";a=await E(S)
    T(await E("PW.done")==0,'title page: nothing yet');await A.click('#sxTitle');await A.wait_for_timeout(5000)
    r=await E("[PW.q.length,PW.done===PW.n&&PW.n>50,PW.err||'',PW.map,me===null,g===main,HWM,[...HFS.keys()].filter(k=>/\\|a\\d/.test(k)).length,[...HFS.keys()].filter(k=>/\\|h\\d/.test(k)).length,MSPR.size]");T(r[0]==0 and r[1] and r[2]=='' and r[3]=='starfall' and r[4] and r[5] and r[6]==0 and r[7]>=15 and r[8]>=12 and r[9]>=16,'all made: swings, hits, monsters; nobody in the game yet %s'%r)
    T(json.loads(await E(S))==json.loads(a),'the saves are untouched')
    r=await E("(()=>{const q=main.getTransform();return[q.a,main.globalAlpha,EMQ.length]})()");T(r[1]==1 and r[2]==0,'the picture and the light list are left as they were %s'%r)
    # another character: a new plan
    k=await E("PW.k");await E("(selSlot=1,renderSlots(),0)");await A.wait_for_timeout(3500);T(await E("PW.map==='forest'&&PW.k!==%s&&PW.q.length===0"%json.dumps(k)),'another character gets its own')
    await E("(selSlot=0,renderSlots(),0)");await A.wait_for_timeout(2500)
    ks=await E("[...HFS.keys()]")
    await A.click('#bEnter');await A.wait_for_timeout(300);await A.click('[data-sx=lcode]');await A.fill('#lbCode','main');await A.click('[data-sx=lcodego]');await A.wait_for_timeout(3000)
    T(await E("!!me&&me.n==='ลูน่า'&&!ENT.on&&PW.q.length===0"),'in the game, cover open')
    r=await E("(()=>{const h0=HFN,o=[];me.at=null;const t=now();for(let i=0;i<15;i++){me.atkA=t-15-i*30;const n=HFN;g.save();HMT=0;drawPlayer(meO(t),me.x,me.y,t,true);g.restore();o.push(HFN-n)}me.atkA=0;return o})()");T(sum(r)<=2,'the first swing needs no new pictures %s'%r)
    T(not e,'no errors %s'%e);await ctx.close()
    # other jobs, a refined weapon, and entering at once
    for j,x in(('ab',0),('ht',0),('as',0),('jy',0),('rk',1)):
      A,E,e,ctx=await op(j,x)
      if not await E("!!CLS['%s']"%j):await ctx.close();continue
      await A.click('#sxTitle');await A.wait_for_timeout(4500);r=await E("[PW.err||'',PW.done,PW.q.length,me===null]");T(r[0]=='' and r[1]>40 and r[3] and not e,'%s%s: %s %s'%(j,' +8' if x else '',r,e));await ctx.close()
    A,E,e,ctx=await op();await A.click('#sxTitle');await A.wait_for_timeout(250);await A.click('#bEnter');await A.wait_for_timeout(200);await A.click('[data-sx=lcode]');await A.fill('#lbCode','main');await A.click('[data-sx=lcodego]');await A.wait_for_timeout(3200);r=await E("[!!me,ENT.on,PW.q.length,PW.err||'',PW.done]");T(r[0] and not r[1] and r[2]==0 and r[3]=='' and not e,'entered at once: rest under the cover, then open %s %s'%(r,e));await ctx.close()
    await b.close();print(f'{ok}/{n}')
asyncio.run(m())
