import asyncio,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
def ch(n,c,lv):return json.loads(sv(n,c,lv,'roomSL',[],100,jlv=10))['slots'][0]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    S=[ch('A%d'%i,['sw','mg','ar','ac','th','mc','kn','wz'][i],10+i) for i in range(8)]+[None]*4
    data=json.dumps({'slots':S,'sel':7})
    P=await ctx.new_page();P.on('pageerror',lambda e:errs.append(str(e)))
    await P.add_init_script("if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('lumina-online-v2',"+json.dumps(data)+");localStorage.removeItem('lumina-storage');}")
    await P.goto(U);await P.wait_for_timeout(500);await P.click('#sxTitle');await P.wait_for_timeout(1200)
    E=P.evaluate
    r=await E("()=>[document.querySelector('#saveSt').textContent,[...document.querySelectorAll('#slots [data-slot]')].map(b=>+b.dataset.slot),document.querySelector('.sxPg span').textContent]")
    print(r);ck('8 / 12' in r[0],'counts out of 12');ck(r[1]==[6,7,8,9,10,11],'opens on page 2 (selected slot 8)');ck('2/2' in r[2],'pager says page 2')
    await P.screenshot(path='/tmp/sl_p2.png')
    await P.click('[data-spg="-1"]');await P.wait_for_timeout(300)
    r=await E("()=>[...document.querySelectorAll('#slots [data-slot]')].map(b=>+b.dataset.slot)");ck(r==[0,1,2,3,4,5],f'page 1 {r}')
    await P.screenshot(path='/tmp/sl_p1.png')
    await P.click('[data-spg="1"]');await P.wait_for_timeout(300)
    await P.click('[data-slot="11"]');await P.wait_for_timeout(400);print('scr',await E("()=>[sxScr=typeof sxScr,document.querySelector('#nm')&&document.querySelector('#nm').offsetParent!==null,document.querySelector('#bGo').disabled]"))
    await P.fill('#nm','Twelve');await P.wait_for_timeout(100)
    await P.click('#bGo');await P.wait_for_timeout(2500);await P.screenshot(path='/tmp/sl_go.png');await P.click('text=Lumina Central Plaza');await P.wait_for_timeout(2500);await P.evaluate("()=>{try{__g.writeLocal()}catch(e){}}")
    r=await E("()=>{const o=__g.slots;return [o.length,o[11]&&o[11].n,__g.me&&__g.me.slot]}");print(r)
    ck(r[0]==12 and r[1]=='Twelve' and r[2]==11,f'new character saved in slot 12 {r}')
    ck(not errs,f'no errors {errs[:2]}')
    await b.close()
  print(f'\n{len(ok)} pass, {len(bad)} fail');print('ERR',bad)
asyncio.run(main())
