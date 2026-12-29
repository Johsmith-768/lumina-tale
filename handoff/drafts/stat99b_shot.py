import sys,asyncio;sys.path.insert(0,'/tmp')
from h import *
from PIL import Image
GEAR=[('weapon','stkatar',None),('head','xh_coni',None),('garment','muffler',None),('acc1','starpend','c_luck'),('acc2','starpend','c_luck'),('wing','wprism',None)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,has_touch=True,is_mobile=True,locale='th-TH')
        P=await page(ctx,errs,'x',sv('ทดสอบ','gx',120,'main',[],1000000,50,{'basic':9,'aid':1},{'str':90,'agi':99,'vit':32,'int':1,'dex':6,'luk':90}))
        await P.add_script_tag(path='/home/claude/src/proj/handoff/drafts/stat99b_draft.js')
        print(await P.evaluate("L=>{const G=__g,m=G.me;let i=0,o=[];for(const[s,id]of L){if(!G.IT[id]){o.push(id);continue}const u='q'+i++;m.inv.push({u,id,q:1});m.eq[s]=u}m._eb=null;const c=document.createElement('style');c.textContent='#toast,.toast{display:none!important}';document.head.append(c);return o}",[g[:2] for g in GEAR]))
        await P.wait_for_timeout(3500)
        for n,c in enumerate(("__s99b(['agi'])","__s99b(['agi','luk'])","__s99b(['agi','luk'],{open:1})","__s99b(['agi','luk'],{y:999})")):
            await P.evaluate('()=>{'+c+'}');await P.wait_for_timeout(500);await P.screenshot(path=f'/tmp/o/y{n}.png')
        await P.evaluate("()=>{const m=__g.me;m.st.luk=87;m.free=60;__s99b(['agi'],{plan:{luk:3}})}");await P.wait_for_timeout(400);await P.screenshot(path='/tmp/o/y9.png')
        print(await P.evaluate("[...document.querySelectorAll('#dB .yr .m')].map(e=>[...e.children].map(c=>c.scrollWidth-c.clientWidth))"),errs[:2]);await b.close()
asyncio.run(main())
D='/home/claude/src/proj/mockups/'
for n,L in((1,(1,3)),(2,(9,2))):
    c=Image.new('RGB',(2220,2244),'white')
    for k,i in enumerate(L):c.paste(Image.open(f'/tmp/o/y{i}.png'),(k*1140,0))
    c.resize((1480,1496)).save(f'{D}stat-one-page-{n}.png')
