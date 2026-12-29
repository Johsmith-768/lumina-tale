import sys,asyncio;sys.path.insert(0,'/tmp')
from h import *
from PIL import Image
GEAR=[('weapon','stkatar',None),('head','xh_coni',None),('garment','muffler',None),('acc1','starpend','c_luck'),('acc2','starpend','c_luck'),('wing','wprism',None)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH')
        P=await page(ctx,errs,'x',sv('ทดสอบ','gx',120,'main',[],1000000,50,{'basic':9,'aid':1},{'str':90,'agi':99,'vit':32,'int':1,'dex':6,'luk':90}))
        await P.add_script_tag(path='/home/claude/src/proj/handoff/drafts/stat99_draft.js')
        print(await P.evaluate("L=>{const G=__g,m=G.me;let i=0,o=[];for(const[s,id]of L){if(!G.IT[id]){o.push(id);continue}const u='q'+i++;m.inv.push({u,id,q:1});m.eq[s]=u}m._eb=null;const c=document.createElement('style');c.textContent='#toast,.toast{display:none!important}';document.head.append(c);return o}",[g[:2] for g in GEAR]))
        await P.wait_for_timeout(3500)
        await P.evaluate("()=>{__g.statUI();document.querySelectorAll('.fkban small').forEach(e=>e);__s99ban()}");await P.wait_for_timeout(500);await P.screenshot(path='/tmp/o/z0.png')
        print(await P.evaluate("()=>__s99(['agi'],{f:'<div class=\"fkf\"><span>เลือกแล้ว <b>AGI</b><br>เลือกได้อีก 1 อย่าง</span><button class=\"kgo\">ใช้แบบนี้</button></div><small class=\"fkn\">สลับได้ฟรีเมื่ออยู่ในเมือง</small>'})"));await P.wait_for_timeout(500);await P.screenshot(path='/tmp/o/z1.png')
        await P.evaluate("()=>__s99(['agi','luk'])");await P.wait_for_timeout(500);await P.screenshot(path='/tmp/o/z2.png')
        await P.evaluate("()=>{document.querySelector('#dlg').scrollTop=9999}");await P.wait_for_timeout(300);await P.screenshot(path='/tmp/o/z3.png')
        print(await P.evaluate("[...document.querySelectorAll('#dB *')].filter(e=>e.scrollWidth>e.clientWidth+1&&e.clientWidth>0&&getComputedStyle(e).display!=='inline').map(e=>e.className).slice(0,8)"),errs[:2]);await b.close()
asyncio.run(main())
D='/home/claude/src/proj/mockups/';import os;os.makedirs(D,exist_ok=True)
for n,L in((1,(0,1)),(2,(2,3))):
    c=Image.new('RGB',(1600,1688),'white')
    for k,i in enumerate(L):c.paste(Image.open(f'/tmp/o/z{i}.png'),(k*820,0))
    c.save(f'{D}stat99-{n}.png')
