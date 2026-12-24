# v0.9.81 credits: title credit, About section, meta/header/LICENSE, credit guard banner, hidden tables in use, icon watermark, no 'RO' wording
import asyncio
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  s=open('/home/claude/src/proj/dist.html').read()
  ck('name="author" content="JohSmith1768"' in s and '© 2026 JohSmith1768. All rights reserved.' in s,'meta author/copyright + header comment')
  ck('แบบ RO' not in s and 'RO-style' not in s,'no "RO-style" wording left')
  ck('JohSmith1768' in open('/home/claude/src/proj/LICENSE').read(),'LICENSE file')
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    P=await ctx.new_page();P.on('pageerror',lambda e:errs.append(str(e)))
    await P.goto(U);await P.wait_for_timeout(1500)
    r=await P.evaluate("()=>{const e=document.getElementById('sxCredit');const R=e&&e.getBoundingClientRect();return [!!e,e&&e.textContent,R&&R.height>0&&R.bottom<=innerHeight]}")
    ck(r[0] and 'JohSmith1768' in r[1] and r[2],'title credit shown on screen '+str(r[1]))
    await P.screenshot(path='/tmp/t273_title.png')
    await P.close()
    A=await page2(ctx,errs,'A',sv('Cr','kn',40,'roomCR',[],1000,jlv=40))
    await A.wait_for_timeout(2500);E=A.evaluate
    r=await E("()=>{__g['(wS=\"etc\",soundUI(),0)'];const t=document.querySelector('#dlg,.dlg,body').innerText;__g.closeDlg&&__g.closeDlg(true);return [t.includes('เกี่ยวกับเกม'),t.includes('JohSmith1768')]}")
    ck(r==[True,True],'Settings → About shows the maker')
    r=await E("()=>{__g.crCheck();const a=!!document.getElementById('crBan');const el=document.getElementById('sxCredit');const sv=el.textContent;el.textContent='x';__g.crCheck();const b=!!document.getElementById('crBan');el.textContent=sv;__g.crCheck();const c=!!document.getElementById('crBan');__g.CRH.length=0;__g.crCheck();const d=document.getElementById('crBan');return [a,b,c,!!d&&d.textContent]}")
    ck(r[0] is False and r[1] is True and r[2] is False and 'JohSmith1768' in r[3],'credit guard: banner when the credit is removed or on another host '+str(r))
    r=await E("()=>[__g.PHX.length,__g.WSEED.length,__g.GLS.length,__g.WMK.length,typeof __g.wmIcon]")
    ck(r==[8,8,8,8,'function'],'signature tables in place')
    r=await E("""()=>new Promise(res=>{const G=__g;let n=0,t=0;const ids=Object.keys(G.IT).slice(0,120);let k=0;const next=()=>{if(k>=ids.length){res([n,t]);return}const id=ids[k++];delete G.iconU[id];const im=new Image();im.onload=()=>{const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const x=c.getContext('2d');x.drawImage(im,0,0);const d=x.getImageData(0,0,c.width,c.height).data;for(let i=3;i<d.length;i+=4){if(d[i]===254)n++;t++}next()};im.src=G.iconURL(id)};next()})""")
    print('wm pixels',r)
    ck(r[0]>=10,'icon watermark pixels present (%d)'%r[0])
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
