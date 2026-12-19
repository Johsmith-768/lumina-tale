# v0.9.82 painted murals: the chapter-3 wall dialog shows 4 painted canvases, chapter-7 shows 1; all drawn (not blank), fade in, no errors.
import asyncio,json,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=0;bad=0
def chk(n,c):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print(('PASS ' if c else 'FAIL ')+n)
BL="""()=>[...document.querySelectorAll('#dB canvas[data-mur]')].map(cv=>{const c=cv.getContext('2d'),d=c.getImageData(0,0,cv.width,cv.height).data;let s=new Set();for(let i=0;i<d.length;i+=4*997)s.add(d[i]>>4<<8|d[i+1]>>4<<4|d[i+2]>>4);return [cv.dataset.mur,cv.width,cv.height,s.size,getComputedStyle(cv).opacity]})"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('ภาพ','kn',80,'main',[],100))
    chk('VER 0.9.82+',await A.evaluate("__g['(VER)']>='0.9.82'"))
    st=await A.evaluate("__g['(SQC.map(c=>((c&&c.steps)||[]).filter(s=>s.pics).map(s=>s.pics.join())).flat())']")
    chk('two mural steps have pics '+str(st),st==['m1,m2,m3,m4','m5'])
    await A.evaluate("__g['(sqMural(SQC.flatMap(c=>(c&&c.steps)||[]).find(s=>s.pics&&s.pics.length==4)))']");await A.wait_for_timeout(2500)
    r=await A.evaluate(BL);print(r)
    chk('ch3 dialog has 4 canvases',len(r)==4 and [x[0] for x in r]==['m1','m2','m3','m4'])
    chk('ch3 canvases painted (many colours)',all(x[3]>25 for x in r))
    chk('ch3 canvases visible after fade',all(float(x[4])>.95 for x in r))
    chk('caption text kept',await A.evaluate("document.querySelector('#dB').innerText.includes('ภาพที่ 1')"))
    await A.screenshot(path='/tmp/t274a.png')
    await A.evaluate("__g.closeDlg()");await A.evaluate("__g['(sqMural(SQC.flatMap(c=>(c&&c.steps)||[]).find(s=>s.pics&&s.pics[0]==\\'m5\\')))']");await A.wait_for_timeout(1200)
    r=await A.evaluate(BL);print(r)
    chk('ch7 dialog has painting m5',len(r)==1 and r[0][0]=='m5' and r[0][3]>25)
    chk('m5 taller aspect',r and r[0][2]/r[0][1]>.65)
    await A.screenshot(path='/tmp/t274b.png')
    await A.evaluate("__g.closeDlg()");await A.evaluate("__g['(sqMural(SQC.flatMap(c=>(c&&c.steps)||[]).find(s=>s.k===\\'mural\\'&&!s.pics)))']");await A.wait_for_timeout(300)
    chk('other mural steps unchanged (no canvas)',len(await A.evaluate(BL))==0)
    chk('no page errors '+str(errs),not errs)
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
