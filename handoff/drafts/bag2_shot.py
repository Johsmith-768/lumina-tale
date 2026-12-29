import sys,asyncio;sys.path.insert(0,'/tmp')
from h import *
from PIL import Image
JS="""()=>{const G=__g,m=G.me,I=Object.entries(G.IT).filter(([k,i])=>!i.uq&&!i.nt&&i.sl!=='skin'&&i.w<=130);let n=0;const add=(id,q,r)=>{if(G.IT[id])m.inv.push({u:'e'+n++,id,q:q||1,r:r||0})};
 m.st.str=99;for(const[id,q]of[['red',60],['orange',48],['blue',35],['fly',20],['bfly',6],['green',8]])add(id,q);
 for(const[id,r]of[['kunai',0],['gladius',7],['ddag',0],['hood',0],['cap',0],['muffler',4],['mantle',0],['boots',5],['sandal',0],['chainm',4],['ring',0],['clip',0],['guard',0],['xh_coni',0],['mmask',0],['rose',0],['bring',0],['starpend',0]])add(id,1,r);
 for(const[k]of I.filter(([k,i])=>i.k==='card').filter((x,j)=>j%11===0).slice(0,9))add(k,1);for(const[k]of I.filter(([k,i])=>i.k==='etc').slice(0,17))add(k,3+(n*7)%60);
 for(const id of['gladius','cap','muffler','boots','chainm','clip'])G.equip(m.inv.find(x=>x.id===id));m._eb=null;m.z=184250;return[m.inv.length,G.weight(m)/G.der(m).maxw]}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH')
        P=await page(ctx,errs,'x',sv('ทดสอบ','gx',117,'main',[],1000000,50,{'basic':9}));print(await P.evaluate(JS))
        await P.add_script_tag(path='/home/claude/src/proj/handoff/drafts/bag2_draft.js')
        O="lock:['ddag','bring'],fresh:['starpend','fly']"
        for n,c in enumerate((f"__b2('bag',{{{O}}})",f"__b2('bag',{{{O},cat:'eq',sel:'ddag'}})","__b2('wear')",f"__b2('wear',{{{O},slot:'head'}})")):
            await P.evaluate('()=>{'+c+'}');await P.wait_for_timeout(900);await P.screenshot(path=f'/tmp/o/b{n}.png')
        print(errs[:3]);await b.close()
    for n,L in((1,(0,1)),(2,(2,3))):
        c=Image.new('RGB',(1480,1496),'white')
        for k,i in enumerate(L):c.paste(Image.open(f'/tmp/o/b{i}.png'),(k*760,0))
        c.save(f'/home/claude/src/proj/mockups/bag-two-tabs-{n}.png')
asyncio.run(main())
