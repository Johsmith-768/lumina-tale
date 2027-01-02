# v0.9.9938 owner's smoothness log: start in the GM menu, right buckets, right cause of a stall, goes on after a reload, one page fits a phone, no cost when off
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2,locale='th-TH');await ctx.grant_permissions(['clipboard-read','clipboard-write'],origin='http://localhost:8765');await ctx.add_init_script("localStorage.setItem('lumina-gfx','1');localStorage.setItem('lumina-lang','th')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(gUser=true,me.tut=9,me.god=1,cloud.gm=true,0)");await A.wait_for_timeout(1500)
    T('off: nothing kept',await E("SMOON===0&&!SMOD&&localStorage.getItem('lumina-prec')===null"))
    await E("(gmTab='tool',gmUI2(),0)");await A.wait_for_timeout(200);await A.screenshot(path='/tmp/o/t380_gm.png')
    r=await A.evaluate("()=>[...document.querySelectorAll('[data-gmrec]')].map(b=>[b.textContent,b.getBoundingClientRect().right<=innerWidth])");T('two buttons',len(r)==2 and all(x[1] for x in r),r)
    await A.click('[data-gmrec=go]');await A.wait_for_timeout(300);T('on, window shut, dot shown',await E("SMOON===1&&$('#dlg').hidden&&!$('#smodot').hidden"))
    await E("(setMap('forest'),0)");await A.wait_for_timeout(9000)
    await E("(()=>{window.FI_=setInterval(()=>{me.atkA=now()},300);return 1})()");await A.wait_for_timeout(4500);await E("clearInterval(window.FI_)")
    # a stall inside the drawing of objects, and one in a timer
    await E("(()=>{const f=drawDeco;let n=0;drawDeco=function(d){if(!n++){const t=performance.now();while(performance.now()-t<180);}return f(d)};setTimeout(()=>{drawDeco=f},900);return 1})()");await A.wait_for_timeout(1500)
    await A.evaluate("()=>new Promise(r=>setTimeout(function slowTimer(){const t=performance.now();while(performance.now()-t<230);r()},100))");await A.wait_for_timeout(1200)
    r=await E("({k:Object.keys(SMOD.b),h:SMOD.h.slice().sort((a,b)=>b.d-a.d).slice(0,4),n:Object.values(SMOD.b).reduce((a,b)=>a+b.n,0),T:SMOD.T})")
    T('buckets',{'forest|in','forest|no','forest|ft'}<=set(r['k']),r['k']);T('stall in objects named',any(h['c']=='วัตถุ' and h['d']>=180 for h in r['h']),r['h']);T('stall in a timer named',any('สคริปต์' in h['c'] and h['d']>=230 for h in r['h']))
    T('time adds up',14000<r['T']<26000 and r['n']>100,[r['T'],r['n']])
    await E("(openDlg('x','<p>y</p>'),0)");await A.wait_for_timeout(800);T('window bucket',await E("!!SMOD.b['forest|ui']"));await E("(closeDlg(),0)")
    await E("(()=>{for(let i=0;i<4;i++)others.set('z'+i,{p:{n:'z',c:'nv',x:0,y:0},rx:-9e3,ry:-9e3,lu:now()+1e6,s:{}});return 1})()");await A.wait_for_timeout(500);r=await E("Object.keys(SMOD.b)");T('crowd bucket','forest|pp' in r,r)
    await E("smoSave()");n0=await E("SMOD.T");await A.reload();await A.wait_for_timeout(5000)
    r=await E("[SMOON,SMOD.T,Object.keys(SMOD.b).filter(k=>k.endsWith('|st'))]");T('goes on after a reload, start screen counted',r[0]==1 and r[1]>n0 and 'title|st' in r[2],r)
    # many buckets: the page still fits
    await E("(()=>{let i=0;const B=SMOD.b['forest|ft'];for(const k of Object.keys(MAPS)){if(i++>12)break;SMOD.b[k+'|ft']=JSON.parse(JSON.stringify(B));SMOD.b[k+'|ft'].T*=1+i/6}for(let j=0;j<25;j++)SMOD.m[j]=[3000-j*70,60000];smoStop();smoShow();return 1})()");await A.wait_for_timeout(500)
    r=await A.evaluate("()=>{const e=document.querySelector('#smosum');return[e.scrollHeight,innerHeight,e.scrollWidth,innerWidth,e.querySelectorAll('tr').length]}");T('one page',r[0]<=r[1]+40 and r[2]<=r[3],r);await A.screenshot(path='/tmp/o/t380_sum.png')
    await A.click('[data-smo=copy]');await A.wait_for_timeout(300);t=await A.evaluate("navigator.clipboard.readText()");T('text copied',t.startswith('LUMINA-PERF v') and 'worst' in t,t[:300]);print(t[:1500])
    await A.click('[data-smo=x]');T('closed',await E("!$('#smosum')&&SMOON===0&&$('#smodot').hidden"))
    T('no errors',not e,e[:3]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
