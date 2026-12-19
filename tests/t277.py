# v0.9.85 Garden <-> murals: arch button near the stone arch; before mural 4 = plain text; after = mural 4 + reveal,
# gold butterfly gives First Petal once + mural 6; Lumi in the garden uses garden lines; button hides away from the arch.
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=0;bad=0
def chk(n,c):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print(('PASS ' if c else 'FAIL ')+n)
PAINT="""()=>[...document.querySelectorAll('#dB canvas[data-mur]')].map(cv=>{const c=cv.getContext('2d'),d=c.getImageData(0,0,cv.width,cv.height).data;let s=new Set();for(let i=0;i<d.length;i+=4*997)s.add(d[i]>>4<<8|d[i+1]>>4<<4|d[i+2]>>4);return [cv.dataset.mur,s.size]})"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('ซุ้ม','kn',60,'main',[],100))
    chk('VER 0.9.85+',await A.evaluate("__g['(VER)']>='0.9.85'"))
    await A.evaluate("__g.warp('forest',1200,1320)");await A.wait_for_timeout(2500)
    await A.evaluate("()=>{const m=__g.me;m.sq={c:1,s:0,n:0,g:0};m.cn=m.cn||{};delete m.cn.fpetal;m.x=1137;m.y=1150;m.tx=m.x;m.ty=m.y}");await A.wait_for_timeout(700)
    chk('arch button shows near the arch',await A.evaluate("(()=>{const b=document.getElementById('bfgA');return !!b&&getComputedStyle(b).display!=='none'})()"))
    await A.click('#bfgA');await A.wait_for_timeout(500)
    r=await A.evaluate("[document.querySelector('#dB').innerText.includes('ซุ้มหินเก่าแก่'),document.querySelectorAll('#dB canvas').length,!!document.getElementById('bfgP')]")
    chk('before mural 4: plain text, no painting, no petal',r[0] and r[1]==0 and not r[2])
    await A.evaluate("__g.closeDlg()")
    ci=await A.evaluate("__g['(SQC.findIndex(c=>c&&c.steps&&c.steps.some(s=>s.pics&&s.pics.length===4)))']");print('chapter',ci)
    await A.evaluate("c=>{__g.me.sq={c:c+1,s:0,n:0,g:0}}",ci)
    await A.click('#bfgA');await A.wait_for_timeout(1500)
    pr=await A.evaluate(PAINT);print(pr)
    chk('after mural 4: shows painted m4',len(pr)==1 and pr[0][0]=='m4' and pr[0][1]>25)
    chk('reveal text shown',await A.evaluate("document.querySelector('#dB').innerText.includes('ที่นี่คือที่ที่นางแตะพื้นเป็นครั้งแรก')"))
    await A.click('#bfgP');await A.wait_for_timeout(1500)
    pr=await A.evaluate(PAINT);print(pr)
    chk('petal dialog paints m6',len(pr)==1 and pr[0][0]=='m6' and pr[0][1]>25)
    q=await A.evaluate("[__g.me.inv.filter(x=>x.id==='fpetal').reduce((a,x)=>a+x.q,0),!!(__g.me.cn&&__g.me.cn.fpetal),__g.IT.fpetal&&__g.IT.fpetal.nt]");print(q)
    chk('First Petal given once (non-trade)',q[0]==1 and q[1] and q[2]==1)
    await A.screenshot(path='/tmp/t277.png')
    await A.evaluate("__g.closeDlg()");await A.evaluate("__g['(bfgPetal())']");await A.click('#bfgA');await A.wait_for_timeout(1200)
    q2=await A.evaluate("[__g.me.inv.filter(x=>x.id==='fpetal').reduce((a,x)=>a+x.q,0),!!document.getElementById('bfgP')]");pr=await A.evaluate(PAINT)
    chk('second visit: no second petal, shows m4+m6',q2==[1,False] and [x[0] for x in pr]==['m4','m6'])
    await A.evaluate("__g.closeDlg()")
    L=await A.evaluate("__g['(BFGL)']")
    await A.evaluate("()=>{__g['(NPCB=0)'];__g['(mapT0=0)']}")
    said=await A.evaluate("(()=>{const n=__g['(kOut(MAP)[0])'];__g['(npcSay)'](n,performance.now()+1e7);return n._b})()");print(said)
    chk('garden Lumi uses garden lines',said in L)
    await A.evaluate("()=>{const m=__g.me;m.x=1200;m.y=1320;m.tx=m.x;m.ty=m.y}");await A.wait_for_timeout(700)
    chk('button hidden away from the arch',await A.evaluate("getComputedStyle(document.getElementById('bfgA')).display==='none'"))
    chk('no page errors '+str(errs[:2]),not errs)
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
