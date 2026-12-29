import sys,asyncio;sys.path.insert(0,'/tmp')
from h import *
from PIL import Image
JS="""()=>{const G=__g,m=G.me;let n=0;for(const[id,r,c]of[['xh_coni',5,['c_mercap']],['stglass',0],['dmask',0],['fcape',4,['c_skking']],['gearbangle',0,['c_bat']],['dring',0,['c_shard']],['stham',7,['c_fknight']],['xs_coni',4,['c_worm']],['darmor',5,['c_kbear']],['dboots',4,['c_shunt']],['wdragon',0]])m.inv.push({u:'e'+n++,id,q:1,r:r||0,c:c||[]});
 m.eq.acc2=null;for(const x of [...m.inv])if(G.IT[x.id].k==='eq')G.equip(x);m.eq.acc1='e4';m.eq.acc2='e5';m._eb=null;m.z=184250;return Object.keys(m.eq).filter(k=>m.eq[k])}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH')
        P=await page(ctx,errs,'x',sv('ทดสอบ','mt',117,'main',[],1000000,50,{'basic':9},{'str':99,'agi':1,'vit':99,'int':1,'dex':60,'luk':1}));print(await P.evaluate(JS));await P.wait_for_timeout(3500)
        await P.add_script_tag(path='/home/claude/src/proj/handoff/drafts/bonus_draft.js')
        for n,c in enumerate(("{}","{open:1,key:'dex'}","{open:1,key:'atkP',y:140}")):
            print(await P.evaluate("()=>__bn("+c+")"));await P.wait_for_timeout(900);await P.screenshot(path=f'/tmp/o/n{n}.png')
        print(errs[:3]);await b.close()
    c=Image.new('RGB',(3*760-40,1496),'white')
    for k in range(3):c.paste(Image.open(f'/tmp/o/n{k}.png'),(k*760,0))
    c.save('/home/claude/src/proj/mockups/wear-bonus.png')
asyncio.run(main())
