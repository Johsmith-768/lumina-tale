import sys,asyncio;sys.path.insert(0,'/tmp')
from h import *
from PIL import Image
JS="""()=>{const G=__g,m=G.me;let n=0;const add=(id,r)=>m.inv.push({u:'e'+n++,id,q:1,r:r||0});for(const[id,r]of[['stham',7],['qhat',0],['stglass',0],['muffler',4],['boots',5],['chainm',4],['gearbangle',0],['starpend',0],['guard',3],['gmace',5],['red',0]])if(G.IT[id])add(id,r);else console.log(id);
 for(const x of [...m.inv])if(G.IT[x.id].k==='eq'&&x.id!=='gmace')G.equip(x);m._eb=null;m.z=184250;return m.inv.filter(G.isEq).map(x=>x.id)}"""
BL="""[{e:'🎯',n:'ล่าบอส',s:'STR + VIT',t:'วันนี้',st:{str:99,agi:1,vit:99,int:1,dex:60,luk:1},p:'',f:'',g:[]},{e:'🌀',n:'ฟาร์มฝูง',s:'STR + AGI',t:'28 ธ.ค.',st:{str:99,agi:92,vit:52,int:1,dex:30,luk:1},p:'⚔️ มือไว · STR + AGI',f:'กวาดวง · ตรึงแผ่นดิน · ปืนรัว',g:[['stham',7],['xh_coni',0,1],['muffler',4],['boots',5],['chainm',4],['gearbangle',0],['bring',0]],w:'หน้ากากไซเบอร์โอนิอยู่ในคลัง ช่องนี้จะใส่ของเดิมไว้ก่อน'},null]"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,has_touch=True,is_mobile=True,locale='th-TH')
        P=await page(ctx,errs,'x',sv('ทดสอบ','mt',117,'main',[],1000000,50,{'basic':9},{'str':99,'agi':1,'vit':99,'int':1,'dex':60,'luk':1}));print(await P.evaluate(JS))
        for f in('bag2','builds'):await P.add_script_tag(path=f'/home/claude/src/proj/handoff/drafts/{f}_draft.js')
        for n,c in enumerate(("{cur:0}","{cur:0,pick:1}","{cur:0,pick:2,y:200}")):
            await P.evaluate("()=>__b3(Object.assign({builds:"+BL+"},"+c+"))");await P.wait_for_timeout(900);await P.screenshot(path=f'/tmp/o/c{n}.png')
            print(await P.evaluate("(()=>{const d=document.querySelector('#dlg');return[d.scrollHeight,d.clientHeight]})()"))
        print(errs[:3]);await b.close()
    c=Image.new('RGB',(3*760-40,1496),'white')
    for k in range(3):c.paste(Image.open(f'/tmp/o/c{k}.png'),(k*760,0))
    c.save('/home/claude/src/proj/mockups/build-slots.png')
asyncio.run(main())
