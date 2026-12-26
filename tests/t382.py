# v0.9.9940 opening the game: small page + code file, English fetched only for English, missing file reloads once, heroes come in one by one, town complete on entering
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import sv
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();U='http://localhost:8765/st/index.html'
    for l in('th','en'):
      e=[];req=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2);await ctx.add_init_script("if(!sessionStorage.__l){sessionStorage.__l=1;localStorage.setItem('lumina-lang','%s');localStorage.setItem('lumina-online-v2',%s)}"%(l,json.dumps(sv('m','rk',60,'main',[],900))));A=await ctx.new_page();A.on('pageerror',lambda x:e.append(str(x)));A.on('request',lambda r:req.append(r.url.split('/')[-1]))
      await A.goto(U);await A.wait_for_timeout(150);await A.screenshot(path=f'/tmp/o/t382_{l}_0.png');await A.wait_for_timeout(5000);await A.screenshot(path=f'/tmp/o/t382_{l}_1.png')
      T(l+' files',sum(r.startswith('game-') for r in req)==1 and any(r.startswith('en-') for r in req)==(l=='en'),req)
      t=await A.evaluate("()=>[document.querySelector('#sxSub').textContent,document.querySelector('#sxGo').textContent,!!document.getElementById('ldS')]");T(l+' words',t[0]==('เรื่องราวที่สูญหาย' if l=='th' else 'The Stories We Lost') and not t[2],t)
      T(l+' no errors',not e,e[:2]);await ctx.close()
    # a file that is gone: one reload, then no loop
    ctx=await b.new_context();n=[0];A=await ctx.new_page()
    async def gone(r):n[0]+=1;await r.fulfill(status=404,body='')
    await ctx.route('**/js/game-*',gone);await A.goto(U);await A.wait_for_timeout(2500);T('missing file: tried twice, no loop',n[0]==2 and '?r=' in A.url,[n[0],A.url]);await ctx.close()
    # debug page: heroes one by one, town
    e=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script("sessionStorage.__ld||(sessionStorage.__ld=1,localStorage.setItem('lumina-online-v2',%s))"%json.dumps(sv('m','rk',60,'main',[],900)));A=await ctx.new_page();A.on('pageerror',lambda x:e.append(str(x)));await A.goto('http://localhost:8765/dbg.html');await A.wait_for_timeout(700)
    E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    T('stalls not made behind the title',await E("TP.length===0&&MAP.id==='field'"))
    r=await E("(()=>{const o=[];sxFree();SXS1='';for(let i=0;i<8;i++){sxLive(now()+i*33);o.push([...SXF.values()].filter(E=>E.f.length).length)}return o})()");T('heroes one by one',r[:5]==[1,2,3,4,5] and r[-1]==5,r)
    await A.click('#sxTitle');await A.wait_for_timeout(400);await A.click('#bEnter');await A.click('[data-sx=lcode]');await A.fill('#lbCode','main');await A.click('[data-sx=lcodego]');await A.wait_for_timeout(1800)
    r=await E("[!!me,MAP.id,TP.length,NPCS.length]");T('town complete on entering',r[0] and r[1]=='field' and r[2]>20 and r[3]>5,r);await A.screenshot(path='/tmp/o/t382_town.png')
    await E("(setMap('forest'),0)");a=await E("TP.length");await E("(setMap('field'),0)");T('and on coming back',a==0 and await E("TP.length")==r[2]);T('no errors',not e,e[:2])
    await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
